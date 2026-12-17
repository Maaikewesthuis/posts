// AANBOD – the real (paid) workbook opens and fills itself in. spec: title, cover, spread (mockup files), circles:[[row,score]], notes
export default c=>{const{S,sc,el,title,lines,show,p,io,out,back,mix,cl,corner,endCard,hit}=c;
 el('','', 'leaf');const W=760,H=1075,P='/_assets/photos/';
 const ti=title(S.title,'top:300px;font-size:150px'),wr=el('','left:0;top:0;width:1080px;height:1920px;perspective:2600px'),bk=el('',`position:absolute;left:${540-W/2}px;top:640px;width:${W}px;height:${H}px;transform-style:preserve-3d`,'',wr);
 // crop rectangles as fractions of the square mockups
 const face=(f,r)=>`background:url(${P+f}) ${-r[0]/(r[2]-r[0])*100*0}px 0;`;const pic=(f,r,q,par,css='')=>{const d=el('',`position:absolute;inset:0;overflow:hidden;backface-visibility:hidden;${css}`,'',par);const s=W/((r[2]-r[0])*q);const im=document.createElement('img');im.src=P+f;im.style.cssText=`position:absolute;width:${q*s}px;height:${H/((r[3]-r[1])*q)*q}px;left:${-r[0]*q*s}px;top:${-r[1]*H/(r[3]-r[1])}px;max-width:none`;d.appendChild(im);return[d,im]};
 const sh=el('',`position:absolute;left:10px;top:20px;width:${W}px;height:${H}px;box-shadow:0 50px 90px 20px rgba(80,50,25,.35)`,'',bk);
 for(let i=5;i>0;i--)el('',`position:absolute;inset:0;background:#f4eee5;border-right:1px solid #d9cdbd;transform:translate3d(${i*1.6}px,${i*1.6}px,${-i*2}px)`,'',bk);
 const[right,ri]=pic(S.spread,[.5002,.170,.966,.830],2000,bk),cov=el('',`position:absolute;inset:0;transform-style:preserve-3d;transform-origin:0 50%`,'',bk);
 const[fr,fi]=pic(S.cover,[.1961,.070,.8039,.930],1800,cov),[bl,bi]=pic(S.spread,[.0336,.170,.5002,.830],2000,cov,'transform:rotateY(180deg)');
 const gl=el('','position:absolute;inset:0;background:linear-gradient(90deg,rgba(40,25,10,.35),#0000 18%)','',right);
 // row/score positions on the Career Compass work scan (fractions of the right page)
 const px=n=>(.5771+(n-1)*.01491-.5002)/.4658*W,py=r=>(.3478+(r-1)*.05258-.170)/.66*H;
 const dots=S.circles.map(([r,n],i)=>{const a=sc.scan.t+.35+i*.34;hit(a,'mark',.8);return[el('',`position:absolute;left:${px(n)-14}px;top:${py(r)-14}px;width:28px;height:28px;border-radius:50%;background:rgba(162,115,80,.85);border:2px solid #855832`,'',right),a]});
 const nt=el(S.note,`position:absolute;left:${px(11)+12}px;top:${py(S.noteRow)-32}px;font:44px/1 Hand;color:#855832;white-space:nowrap;transform:rotate(-3deg)`,'',right),na=sc.scan.t+.5+S.circles.length*.34;hit(na,'pen',.8,.5);
 const pill=el(`<span style="background:var(--brown);color:var(--cream);padding:22px 38px;font:500 40px/1 Jost;display:inline-block">${S.pill}</span>`,'left:0;width:1080px;text-align:center;top:1560px;z-index:5');
 const t2=title(S.title2,'top:300px;font-size:104px'),t3=title(S.title3,'top:300px;font-size:104px');const lo=corner(),e=endCard(S.end),o=sc.open.t;hit(o+.15,'page',1);hit(sc.end.t,'whoosh',.8);hit(sc.end.t+.5,'chord');
 return{async seek(t){await Promise.all([ri,fi,bi].map(i=>i.complete?0:i.decode()));lines(ti,t,-1,o-.1);lines(t2,t,o+.5,sc.back.t-.1);lines(t3,t,sc.back.t+.4);const k=io(p(t,o+.1,1.3)),z=io(p(t,sc.scan.t-.35,1.2)),b=io(p(t,sc.back.t,1.0));cov.style.transform=`rotateY(${-178*k}deg)`;cov.style.zIndex=1;
  const sc0=mix(1,.69,k),s1=mix(sc0,1.4,z),s2=mix(s1,.69,b),x=mix(mix(0,W/2*.69,k),8,z),x2=mix(x,W/2*.69,b),y=mix(mix(0,-150,k),250,z),y2=mix(y,-150,b);
  bk.style.transform=`translate3d(${x2}px,${y2}px,0) rotateX(${mix(mix(16,10,k),3,z)}deg) rotateY(${mix(-16+t*3,0,k)}deg) rotateZ(${mix(mix(3,0,k),-1.2,z)*(1-b)}deg) scale(${s2})`;
  dots.forEach(([d,a])=>{d.style.transform=`scale(${Math.max(0,back(p(t,a,.3)))})`});nt.style.clipPath=`inset(-20% ${100-p(t,na,.6)*105}% -20% 0)`;const q=out(p(t,sc.back.t+.3,.5));pill.style.opacity=q;pill.style.transform=`translateY(${(1-q)*50}px)`;e.seek(t,sc.end.t)}}}
