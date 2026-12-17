// node render.js BUILD stills t t t | node render.js BUILD film   (BUILD holds spec.json, made by make.py)
const {chromium}=require('playwright');const http=require('http'),fs=require('fs'),path=require('path'),{spawn}=require('child_process');
const mt={'.js':'text/javascript','.html':'text/html','.svg':'image/svg+xml','.jpg':'image/jpeg','.ttf':'font/ttf','.woff2':'font/woff2','.json':'application/json'};
const [,,B,mode,...ts]=process.argv,root=path.join(__dirname,'..'),FPS=30;
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]);const f=u.startsWith('/build/')?path.join(B,u.slice(7)):path.join(root,u);fs.readFile(f,(e,b)=>{if(e){console.error('404',u);r.writeHead(404);r.end();return}r.writeHead(200,{'content-type':mt[path.extname(f)]||'text/plain'});r.end(b)})}).listen(0);
(async()=>{const br=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const open=async()=>{const pg=await br.newPage({viewport:{width:1080,height:1920}});pg.on('pageerror',e=>{console.error('ERR',e.message);process.exit(1)});await pg.goto(`http://localhost:${srv.address().port}/_motion/film.html`);await pg.waitForFunction('window.ready',{timeout:60000});return pg};
if(mode=='stills'){const pg=await open();for(const t of ts){await pg.evaluate(t=>seek(t),+t);await pg.screenshot({path:`${B}/st_${t}.jpg`,type:'jpeg',quality:92})}}
else{const part=async(a,b,o)=>{const pg=await open();if(a==0)fs.writeFileSync(B+'/sfx.json',JSON.stringify(await pg.evaluate('sfx')));
 const ff=spawn('ffmpeg',['-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-framerate',''+FPS,'-i','-','-vf','scale=in_range=pc:out_range=tv,format=yuv420p','-c:v','libx264','-crf','17','-preset','medium','-g','30',o+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
 for(let f=a;f<b;f++){await pg.evaluate(t=>seek(t),f/FPS);const s=await pg.screenshot({type:'jpeg',quality:94});if(!ff.stdin.write(s))await new Promise(r=>ff.stdin.once('drain',r))}
 ff.stdin.end();await new Promise((r,j)=>ff.on('close',c=>{if(c)return j(new Error('ffmpeg '+c));fs.renameSync(o+'.tmp.mp4',o);r()}))};
 const n=Math.round(JSON.parse(fs.readFileSync(B+'/spec.json')).dur*FPS),h=n>>1;await Promise.all([part(0,h,B+'/p0.mp4'),part(h,n,B+'/p1.mp4')])}
await br.close();srv.close()})().catch(e=>{console.error(e);process.exit(1)});
