import pathlib
from playwright.sync_api import sync_playwright

import json, sys
HERE = pathlib.Path(__file__).resolve().parent
ASSETS = HERE.parent / '_assets'
FONT = (ASSETS / 'fonts').as_uri()
BRAND = (ASSETS / 'brand').as_uri()
A = BRAND  # wordmarks

COL = {'Skills': '#0f6e7a', 'Drills': '#d7263d', 'Thrills': '#4b5bd7', 'Gear & trips': '#15181b'}
INK = '#15181b'

CSS = f"""
@font-face {{ font-family: Archivo; src: url('{FONT}/archivo-latin-wdth-normal.woff2') format('woff2'); font-weight: 100 900; font-stretch: 62% 125%; }}
* {{ box-sizing: border-box; margin: 0; }}
body {{ width: 1080px; height: 1350px; font-family: Archivo, sans-serif; color: {INK}; overflow: hidden; -webkit-font-smoothing: antialiased; }}
.s {{ position: relative; width: 1080px; height: 1350px; padding: 84px; display: flex; flex-direction: column; }}
.photo {{ background-size: cover; background-position: center; color: #fff; justify-content: flex-end; }}
.photo::before {{ content: ''; position: absolute; inset: 0; background: linear-gradient(180deg, rgba(10,14,18,.08) 25%, rgba(10,14,18,.86) 100%); }}
.photo > * {{ position: relative; }}
.chip {{ position: absolute !important; top: 84px; left: 84px; display: inline-flex; align-items: center; gap: 14px; padding: 12px 26px 12px 18px; border-radius: 999px; background: #fff; color: {INK}; font-weight: 760; font-stretch: 82%; font-size: 34px; }}
.chip i {{ width: 22px; height: 22px; border-radius: 99px; }}
.count {{ position: absolute !important; top: 96px; right: 84px; font-weight: 700; font-size: 30px; opacity: .85; }}
h1 {{ font-stretch: 64%; font-weight: 880; font-size: 150px; line-height: .92; }}
h2 {{ font-stretch: 66%; font-weight: 860; font-size: 100px; line-height: .95; }}
.sub {{ font-size: 40px; line-height: 1.35; margin: 34px 0 96px; max-width: 26ch; opacity: .94; }}
.num {{ font-stretch: 62%; font-weight: 900; font-size: 260px; line-height: .8; }}
.body {{ font-size: 42px; line-height: 1.38; margin-top: 36px; color: #3a4046; }}
.tip {{ margin-top: auto; margin-bottom: 84px; padding: 30px 36px; border-radius: 24px; background: #f3f5f6; font-size: 34px; line-height: 1.4; }}
.tip b {{ font-weight: 760; }}
.mark {{ position: absolute !important; bottom: 70px; right: 84px; height: 46px; }}
.two {{ display: grid; grid-template-columns: 1fr 360px; gap: 56px; align-items: start; }}
.cap {{ font-size: 26px; color: #5a6168; text-align: center; margin-top: 10px; font-weight: 650; }}
.list {{ margin-top: 44px; display: grid; gap: 30px; }}
.row {{ display: grid; grid-template-columns: 210px 1fr; gap: 26px; align-items: baseline; border-top: 3px solid {INK}; padding-top: 20px; }}
.row b {{ font-stretch: 66%; font-weight: 860; font-size: 52px; }}
.row span {{ font-size: 38px; line-height: 1.35; color: #3a4046; }}
.bar {{ display: flex; height: 64px; border-radius: 14px; overflow: hidden; margin-top: 44px; }}
.bar div {{ display: grid; place-items: center; color: #fff; font-weight: 760; font-stretch: 80%; font-size: 30px; }}
.end {{ color: #fff; justify-content: space-between; }}
.end h2 {{ font-size: 116px; max-width: 12ch; }}
.end p {{ font-size: 42px; line-height: 1.4; max-width: 24ch; }}
.pill {{ display: inline-block; margin-top: 44px; padding: 22px 40px; border-radius: 999px; background: #fff; color: {INK}; font-weight: 760; font-size: 40px; }}
.tag {{ font-stretch: 70%; font-weight: 820; font-size: 46px; opacity: .9; }}
.big {{ font-stretch: 64%; font-weight: 880; font-size: 124px; line-height: .95; max-width: 11ch; }}
"""

def img(p):
    q = pathlib.Path(p)
    if not q.is_absolute():
        q = ASSETS / 'photos' / p
    return q.resolve().as_uri()

def page(inner):
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{inner}</body></html>"

# ---------- top-view board diagrams ----------
BOARD = "M180,20 C262,120 302,300 302,520 C302,720 272,840 222,884 L138,884 C88,840 58,720 58,520 C58,300 98,120 180,20 Z"
def board(c, marks, label='Top view'):
    defs = (f"<defs><marker id='ah' viewBox='0 0 10 10' refX='8' refY='5' markerWidth='7' markerHeight='7' orient='auto-start-reverse'>"
            f"<path d='M0,0 L10,5 L0,10 z' fill='{c}'/></marker></defs>")
    svg = (f"<svg viewBox='0 0 360 910' width='360' height='910' xmlns='http://www.w3.org/2000/svg'>{defs}"
           f"<path d='{BOARD}' fill='#f3f5f6' stroke='{INK}' stroke-width='5'/>"
           f"<line x1='180' y1='40' x2='180' y2='876' stroke='#c5ccd2' stroke-width='3' stroke-dasharray='10 12'/>"
           f"{marks}</svg>")
    return f"<div>{svg}<div class='cap'>{label}</div></div>"

def hand(x, y, c, op=1):
    return f"<rect x='{x-26}' y='{y-44}' width='52' height='88' rx='24' fill='{c}' opacity='{op}'/>"

def foot(x, y, c, rot=0, op=1):
    return f"<rect x='{x-30}' y='{y-62}' width='60' height='124' rx='28' fill='{c}' opacity='{op}' transform='rotate({rot} {x} {y})'/>"

def lbl(x, y, t, anchor='middle'):
    return f"<text x='{x}' y='{y}' font-family='Archivo' font-weight='760' font-size='26' fill='{INK}' text-anchor='{anchor}'>{t}</text>"

# ---------- slides ----------
def cover(p, photo, title, sub, total, pos='center'):
    return (f"<div class='s photo' style=\"background-image:url('{img(photo)}');background-position:{pos}\">"
            f"<div class='chip'><i style='background:{COL[p]}'></i>{p}</div><div class='count'>1/{total}</div>"
            f"<h1>{title}</h1><p class='sub'>{sub}</p><img class='mark' src='{A}/wordmark-white.svg'></div>")

def step(p, n, total, num, title, body, visual=None, tip=None):
    c = COL[p]
    t = f"<div class='tip'><b>Rider tip</b> · {tip}</div>" if tip else ""
    text = f"<div><div class='num' style='color:{c}'>{num}</div><h2 style='margin-top:28px'>{title}</h2><p class='body'>{body}</p></div>"
    inner = f"<div class='two'>{text}{visual}</div>" if visual else text
    return (f"<div class='s' style='background:#fff;border-top:24px solid {c}'><div class='count' style='color:#5a6168'>{n}/{total}</div>"
            f"{inner}{t}<img class='mark' src='{A}/wordmark-black.svg'></div>")

def photo_line(p, n, total, photo, big, small, pos='center'):
    return (f"<div class='s photo' style=\"background-image:url('{img(photo)}');background-position:{pos}\">"
            f"<div class='count'>{n}/{total}</div><div class='big'>{big}</div>"
            f"<p class='sub' style='max-width:24ch'>{small}</p><img class='mark' src='{A}/wordmark-white.svg'></div>")

def table(p, n, total, title, rows, bar=None, tip=None):
    c = COL[p]
    r = ''.join(f"<div class='row'><b>{a}</b><span>{b}</span></div>" for a, b in rows)
    t = f"<div class='tip'><b>Rider tip</b> · {tip}</div>" if tip else ""
    b = ''
    if bar:
        shades = [c, c + 'd0', c + 'a0', c + '78']
        b = "<div class='bar'>" + ''.join(f"<div style='flex:{m};background:{shades[i % 4]}'>{m} min</div>" for i, m in enumerate(bar)) + "</div>"
    return (f"<div class='s' style='background:#fff;border-top:24px solid {c}'><div class='count' style='color:#5a6168'>{n}/{total}</div>"
            f"<h2 style='font-size:92px;max-width:15ch'>{title}</h2>{b}<div class='list'>{r}</div>{t}"
            f"<img class='mark' src='{A}/wordmark-black.svg'></div>")

def end(p, n, total, title, text, cta):
    return (f"<div class='s end' style='background:{COL[p]}'><div class='count'>{n}/{total}</div>"
            f"<div><h2>{title}</h2><p style='margin-top:36px'>{text}</p><span class='pill'>{cta}</span></div>"
            f"<div style='display:flex;justify-content:space-between;align-items:flex-end'>"
            f"<span class='tag'>Skills | Drills | Thrills</span><img style='height:46px' src='{A}/wordmark-white.svg'></div></div>")


def diagram(kind, pillar):
    c = COL[pillar]
    if kind == 'hands':
        return board(c, hand(42, 560, c) + hand(318, 560, c) + lbl(180, 470, 'ribs') +
            f"<line x1='120' y1='560' x2='240' y2='560' stroke='{INK}' stroke-width='3' stroke-dasharray='4 8'/>", 'Top view: hands')
    if kind == 'front-foot':
        return board(c, hand(42, 560, c, .35) + hand(318, 560, c, .35) + foot(180, 600, c) +
            f"<path d='M180,820 C120,760 130,690 172,660' fill='none' stroke='{c}' stroke-width='6' marker-end='url(#ah)'/>" +
            lbl(180, 860, 'from here'), 'Top view: front foot')
    if kind == 'stance':
        return board(c, foot(180, 520, c, 30) + foot(180, 790, c, 75) +
            f"<line x1='330' y1='520' x2='330' y2='790' stroke='{INK}' stroke-width='3' marker-start='url(#ah)' marker-end='url(#ah)'/>", 'Top view: wide stance')
    if kind and kind.startswith('<svg'):
        return f"<div>{kind}</div>"   # custom SVG
    return None

def build(slide, n, total, pillar):
    t = slide['type']
    if t == 'cover':
        return cover(pillar, slide['photo'], slide['title'], slide['sub'], total, slide.get('pos', 'center'))
    if t == 'step':
        return step(pillar, n, total, slide['num'], slide['title'], slide['body'], diagram(slide.get('diagram'), pillar), slide.get('tip'))
    if t == 'photo':
        return photo_line(pillar, n, total, slide['photo'], slide['big'], slide['small'], slide.get('pos', 'center'))
    if t == 'table':
        return table(pillar, n, total, slide['title'], [tuple(r) for r in slide['rows']], slide.get('bar'), slide.get('tip'))
    if t == 'end':
        return end(pillar, n, total, slide['title'], slide['text'], slide['cta'])
    raise ValueError(t)

def render(spec_path, out_dir):
    """spec: {"posts":[{"name":"...","pillar":"Skills|Drills|Thrills|Gear & trips","slides":[{...}]}]}"""
    spec = json.loads(pathlib.Path(spec_path).read_text())
    out = pathlib.Path(out_dir); out.mkdir(parents=True, exist_ok=True)
    tmp = out / '_tmp.html'
    with sync_playwright() as pw:
        b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1080, 'height': 1350})
        for post in spec['posts']:
            slides = post['slides']; total = len(slides)
            for i, s in enumerate(slides, 1):
                tmp.write_text(page(build(s, i, total, post['pillar'])))
                pg.goto(tmp.as_uri()); pg.wait_for_timeout(400)
                pg.screenshot(path=str(out / f"{post['name']}-{i}.jpg"), type='jpeg', quality=90)
        b.close()
    tmp.unlink(missing_ok=True)

if __name__ == '__main__':
    render(sys.argv[1], sys.argv[2])
