#!/usr/bin/env python3
"""TCS motion – makes a finished 1080x1920 video from one JSON spec, with code only (no credits).
  python3 make.py specs/<name>.json OUT.mp4 [--stills 0,2.5,6]
Needs: node + playwright (preinstalled), ffmpeg, pip install --break-system-packages kokoro-onnx soundfile onnxruntime opencv-python-headless scipy"""
import json, os, re, shutil, subprocess, sys, tempfile, numpy as np, soundfile as sf
HERE = os.path.dirname(os.path.abspath(__file__)); PH = os.path.join(HERE, '..', '_assets', 'photos'); TTS = os.path.expanduser(os.environ.get('TCS_TTS_DIR', '~/tts')); SR = 44100

def fetch(path, url):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    if not os.path.exists(path) or os.path.getsize(path) < 1e6: subprocess.run(['curl', '-sL', '-m', '600', '-o', path, url], check=True)
    return path

# ---- voice ----
_k = None
def kokoro(text, speed):
    """Temporary local voice. Sofia's own voice (Sophia Grace, Magnific) goes in as spec["voiceover"]: one file, lines in order."""
    global _k
    if _k is None:
        B = 'https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/'
        from kokoro_onnx import Kokoro
        _k = Kokoro(fetch(TTS + '/kokoro-v1.0.int8.onnx', B + 'kokoro-v1.0.int8.onnx'), fetch(TTS + '/voices-v1.0.bin', B + 'voices-v1.0.bin'))
    s, sr = _k.create(text, voice=os.environ.get('TCS_VOICE', 'af_heart'), speed=speed, lang='en-us')
    return trim(np.interp(np.arange(0, len(s), sr / SR), np.arange(len(s)), s))
def trim(a):
    i = np.where(np.abs(a) > .01)[0]
    return a[max(0, i[0] - 1200): i[-1] + 3500] if len(i) else a
def split(path, n):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', path, '-ac', '1', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.float32).copy(); h = int(.02 * SR); en = np.array([np.sqrt((a[i:i + h] ** 2).mean()) for i in range(0, len(a) - h, h)]); q = en < max(.01, en.max() * .06); r = []; i = 0
    while i < len(q):
        j = i
        while j < len(q) and q[j]: j += 1
        if j - i >= 9 and i > 0 and j < len(q): r.append((j - i, (i + j) // 2))
        i = max(j, i + 1)
    cuts = sorted(c for _, c in sorted(r, reverse=True)[:n - 1])
    if len(cuts) != n - 1: sys.exit(f'voiceover: {n} lines expected, {len(cuts) + 1} found')
    b = [0] + [c * h for c in cuts] + [len(a)]; return [trim(a[b[k]:b[k + 1]]) for k in range(n)]

# ---- living photos (depth parallax) ----
def living(key, o, n, out):
    import cv2, onnxruntime as ort
    s = ort.InferenceSession(fetch(TTS + '/depth/midas-small.onnx', 'https://github.com/isl-org/MiDaS/releases/download/v2_1/model-small.onnx'), providers=['CPUExecutionProvider'])
    W, H, m = 1080, 1920, 1.14; Wm, Hm = int(W * m), int(H * m); im = cv2.imread(os.path.join(PH, o['photo'])); r = max(Wm / im.shape[1], Hm / im.shape[0])
    im = cv2.resize(im, (int(im.shape[1] * r) + 1, int(im.shape[0] * r) + 1), interpolation=cv2.INTER_LANCZOS4); x0, y0 = int((im.shape[1] - Wm) * o.get('x', .5)), int((im.shape[0] - Hm) * o.get('y', .4)); im = im[y0:y0 + Hm, x0:x0 + Wm]
    x = cv2.resize(im[:, :, ::-1], (256, 256), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; x = ((x - [.485, .456, .406]) / [.229, .224, .225]).astype(np.float32).transpose(2, 0, 1)[None]
    d = cv2.resize(s.run(None, {s.get_inputs()[0].name: x})[0].squeeze(), (Wm, Hm), interpolation=cv2.INTER_CUBIC); d = cv2.GaussianBlur((d - d.min()) / (d.max() - d.min()), (0, 0), 9).astype(np.float32) - .5
    gx, gy = np.meshgrid(np.arange(Wm, dtype=np.float32), np.arange(Hm, dtype=np.float32)); os.makedirs(out, exist_ok=True); D = o.get('dir', 1); ox, oy = (Wm - W) // 2, (Hm - H) // 2
    for i in range(n):
        e = i / (n - 1); sx = D * (e - .5) * 2 * .03 * W; z = 1 + .07 * e
        f = cv2.remap(im, (gx - Wm / 2) / z + Wm / 2 - sx * d, (gy - Hm * .35) / z + Hm * .35 + (e - .5) * .012 * H * d, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
        cv2.imwrite(f'{out}/{i:03d}.jpg', f[oy:oy + H, ox:ox + W], [cv2.IMWRITE_JPEG_QUALITY, 92])

# ---- music + picture-synced sound, all generated (royalty-free) ----
def sound(S, voices, sfx, path):
    from scipy.signal import butter, sosfilt
    D = S['dur']; n = int((D + 3) * SR); X = [np.zeros(n), np.zeros(n)]; rng = np.random.default_rng(S.get('seed', 4)); M = S.get('music', {}); bpm = M.get('bpm', 90); B = 60 / bpm; st = M.get('style', 'pluck'); key = M.get('key', 0)
    f_ = lambda x, a, b: sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x); lp = lambda x, c: sosfilt(butter(2, c, fs=SR, output='sos'), x); T = lambda d: np.arange(int(d * SR)) / SR; hz = lambda m: 440 * 2 ** ((m + key - 69) / 12)
    def add(s, t, g=1, pan=.5):
        o = int(t * SR)
        if o < 0: s = s[-o:]; o = 0
        if o >= n: return
        e = min(n, o + len(s)); X[0][o:e] += s[:e - o] * g * np.cos(pan * np.pi / 2) * 1.4; X[1][o:e] += s[:e - o] * g * np.sin(pan * np.pi / 2) * 1.4
    def keys(m, d=2.6, b=1): t = T(d); return np.minimum(t / .006, 1) * sum(a * np.sin(2 * np.pi * hz(m) * k * t) * np.exp(-t * q) for k, a, q in ((1, 1, 1.5), (2, .35 * b, 2.6), (3, .13 * b, 4.2), (4, .06 * b, 6)))
    def pluck(m, d=.9): t = T(d); return np.minimum(t / .003, 1) * (np.sin(2 * np.pi * hz(m) * t) * np.exp(-t * 6) + .4 * np.sin(2 * np.pi * hz(m) * 3.98 * t) * np.exp(-t * 16))
    def pad(m, d): t = T(d); return np.minimum(t / .8, 1) * np.clip((d - t) / .9, 0, 1) * sum(np.sin(2 * np.pi * hz(m) * (1 + x) * t) for x in (-.004, 0, .003)) / 3
    def wood(f=900): t = T(.12); return np.sin(2 * np.pi * f * t) * np.exp(-t * 60) + .5 * np.sin(2 * np.pi * f * 2.7 * t) * np.exp(-t * 95) + .5 * rng.standard_normal(len(t)) * np.exp(-t * 260)
    def kick(): t = T(.4); return np.sin(2 * np.pi * (52 * t + 2.6 * (1 - np.exp(-t * 32)))) * np.exp(-t * 9)
    def whoosh(d): t = T(d); x = rng.standard_normal(len(t)); k = t / d; return (f_(x, 250, 800) * (1 - k) + f_(x, 1200, 3600) * k) * np.sin(np.pi * k) ** 2
    def shake(): t = T(.07); return f_(rng.standard_normal(len(t)), 5000, 11000) * np.exp(-t * 55)
    def pen(d): t = T(d); x = f_(rng.standard_normal(len(t)), 1800, 5200); return x * (.35 + .65 * np.abs(np.sin(2 * np.pi * 5.2 * t + 1.3 * np.sin(2 * np.pi * 1.7 * t)))) * np.minimum(t / .03, 1) * np.clip((d - t) / .05, 0, 1)
    PR = {'warm': [[50, 57, 61, 66], [47, 54, 57, 62], [43, 50, 59, 66], [45, 52, 59, 64]], 'bright': [[48, 55, 64, 67], [43, 50, 59, 67], [45, 52, 60, 67], [41, 53, 57, 64]], 'reflective': [[45, 52, 60, 64], [41, 48, 57, 64], [48, 55, 64, 67], [43, 50, 59, 62]]}[M.get('mood', 'warm')]
    nb = int(D / (4 * B)) + 1
    for b in range(nb):
        c = PR[b % 4]; t0 = b * 4 * B; dd = 4 * B + .9; add(pad(c[0] - 12, dd), t0, .15); [add(pad(x, dd), t0, .06 if st == 'calm' else .05, .3 + .13 * i) for i, x in enumerate(c)]
        if st != 'beat': [add(keys(x, 3), t0 + i * (.05 if st == 'calm' else .018), .13, .35 + .1 * i) for i, x in enumerate(c)]
        if st in ('pluck', 'play') and t0 < D - 3:
            for i, ix in enumerate([2, 3, 1, 3, 2, 3, 1, 2] if st == 'pluck' else [0, 2, 3, 2, 1, 3, 2, 3]):
                if st == 'play' and i in (1, 6): continue
                add(pluck(c[ix] + 12), t0 + i * B / 2, .075 if i % 2 == 0 else .05, .3 + .4 * (i % 2))
        if st == 'beat' and t0 < D - 3:
            for q in (0, 1.5, 2.5): add(np.tanh(2 * keys(c[0] - 12, .5)) * np.clip(1 - T(.5) / .45, 0, 1), t0 + q * B, .16)
            for q in (1, 3): add(sum(keys(x, .5) for x in c), t0 + q * B, .05)
    if st != 'calm':
        for k in range(int((D - 3.2) / B)):
            if k % (1 if st == 'beat' else 2) == 0: add(kick(), k * B, .4)
            add(shake(), k * B + B / 2, .05, .6)
            if st == 'beat': add(shake(), k * B + B / 4, .03, .4); add(shake(), k * B + 3 * B / 4, .03, .65); (k % 2 == 1) and add(f_(rng.standard_normal(6000), 900, 4000) * np.exp(-np.arange(6000) / 900), k * B, .16)
    sc = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83]
    for t, k, g, x in [(a + [None] * 4)[:4] for a in sfx]:
        x = x or 0
        if k == 'wood': add(wood(600 + rng.random() * 150), t, .24 * g); add(wood(1000), t + .03, .1 * g)
        elif k == 'kick': add(kick(), t, .6 * g)
        elif k == 'whoosh': add(whoosh(.8), t - .25, .22 * g)
        elif k == 'tick': add(wood(1150), t, .17 * g); add(pluck(sc[int(x) % 10], .7), t, .17 * g, .35 + .03 * x)
        elif k == 'dot': add(pluck([74, 76, 78, 81, 83][int(x) % 5], .4), t, .05 * g)
        elif k == 'pop': add(wood(760), t, .16 * g); add(pluck(sc[2 + 2 * int(x) % 8], 1), t, .16 * g)
        elif k == 'pen': add(pen(max(.2, x)), t, .10 * g, .58)
        elif k == 'mark': add(pen(.2), t, .20 * g, .5); add(wood(520), t + .16, .08 * g)
        elif k == 'scribble': add(pen(max(.3, x)), t, .07 * g)
        elif k == 'page': add(f_(rng.standard_normal(int(.9 * SR)), 700, 6000) * np.sin(np.pi * T(.9) / .9) ** 1.5 * (.6 + .4 * np.sin(2 * np.pi * 7 * T(.9))), t, .16 * g); add(kick(), t + 1.15, .25)
        elif k == 'bell': [add(keys(m, 4, .5), t + i * .02, .14 * g) for i, m in enumerate((PR[0][3] + 12 - [0, 2, 4, 7, 9][int(x) % 5],))]
        elif k == 'chord': [add(keys(m, 4, 1.1), t + i * .03, .11 * g, .25 + .1 * i) for i, m in enumerate((PR[0][0], PR[0][1], PR[0][2], PR[0][3], PR[0][2] + 12, PR[0][3] + 12))]
    L, R = X; w = [np.zeros(n), np.zeros(n)]
    for d, g in ((.031, .2), (.047, .17), (.083, .15), (.137, .12), (.211, .1), (.317, .07), (.463, .05)): k = int(d * SR); w[0][k:] += R[:-k] * g; w[1][k:] += L[:-k] * g
    x = np.stack([L + lp(w[0], 5000), R + lp(w[1], 5000)], 1)[:int(D * SR)]; x = np.tanh(x / np.percentile(np.abs(x), 99.9) * .9)
    v = np.zeros(len(x))
    for t, a in voices: o = int(t * SR); e = min(len(v), o + len(a)); v[o:e] += a[:e - o] / np.abs(a).max()
    if voices: env = np.convolve(np.abs(v), np.ones(int(.3 * SR)) / int(.3 * SR), 'same'); x = x * (.42 * (1 - .5 * np.clip(env / (env.max() * .3), 0, 1)))[:, None] + lp(v, 12000)[:, None] * .8
    else: x = x * .8
    x *= np.clip((D - np.arange(len(x)) / SR) / .8, 0, 1)[:, None]; x *= .85 / np.abs(x).max(); sf.write(path, x, SR)

def main():
    spec, out = sys.argv[1], os.path.abspath(sys.argv[2]); S = json.load(open(spec)); B = os.environ.get('TCS_BUILD') or tempfile.mkdtemp(prefix='tcsm_'); os.makedirs(B, exist_ok=True)
    say = [s for s in S['scenes'] if s.get('say')]; clips = split(os.path.join(os.path.dirname(spec), S['voiceover']), len(say)) if S.get('voiceover') else [kokoro(s['say'], S.get('speed', .92)) for s in say]
    for s, a in zip(say, clips): s['_a'] = a
    t = 0; voices = []
    for s in S['scenes']:
        a = s.pop('_a', None); lead = s.get('lead', .15); s['t'] = t; s['d'] = max(s.get('min', 0), (len(a) / SR + lead + s.get('tail', .35)) if a is not None else 0)
        if s.get('beat'): q = 60 / S['music']['bpm'] * s['beat']; s['d'] = np.ceil(s['d'] / q - 1e-6) * q
        if a is not None:
            voices.append((t + lead, a)); w = s.get('text', s['say']).split(); c = [len(re.sub(r'\W', '', x)) + 1.6 + (3 if x[-1] in ',.?!' else 0) for x in w]; cum = np.cumsum([0] + c[:-1]) / sum(c) * len(a) / SR; s['words'] = [t + lead + float(q) for q in cum]
        t += s['d']
    S['dur'] = float(t); lv = {}
    for k, o in (S.get('living') or {}).items():
        lv[k] = o.get('frames', 130); living(k, o, lv[k], f'{B}/living/{k}')
    S['living'] = lv; json.dump(S, open(B + '/spec.json', 'w'), default=float); print(S['style'], round(t, 2), 's', [(s['id'], round(s['t'], 2)) for s in S['scenes']])
    if '--stills' in sys.argv:
        ts = sys.argv[sys.argv.index('--stills') + 1].split(','); subprocess.run(['node', HERE + '/render.js', B, 'stills', *ts], check=True)
        subprocess.run(['montage', *[f'{B}/st_{x}.jpg' for x in ts], '-geometry', '300x', '-tile', f'{len(ts)}x', out], check=True); return
    subprocess.run(['node', HERE + '/render.js', B, 'film'], check=True); sound(S, voices, json.load(open(B + '/sfx.json')), B + '/a.wav'); open(B + '/l.txt', 'w').write(f"file '{B}/p0.mp4'\nfile '{B}/p1.mp4'\n")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', B + '/l.txt', '-i', B + '/a.wav', '-map', '0:v', '-map', '1:a', '-c:v', 'copy', '-af', 'loudnorm=I=-15:TP=-1.5:LRA=11', '-ar', '48000', '-c:a', 'aac', '-b:a', '192k', '-t', f"{S['dur']:.3f}", '-movflags', '+faststart', out], check=True); print(out)
main()
