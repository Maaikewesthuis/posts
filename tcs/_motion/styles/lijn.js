// VERDIEPING – one line: a tangle that unravels into a clear structure. spec: title, nodes:[{label,text}], source
export default c=>{const{S,sc,stage,el,title,lines,show,p,io,out,back,mix,cl,rnd,corner,endCard,hit}=c;
 stage.style.background='var(--sand)';const N=520,X=170,n=S.nodes.length,y0=640,gap=262,y1=y0+(n-1)*gap+120;
 const tan=k=>{const a=k*Math.PI*2;return[540+330*Math.sin(a*7.1+.6)*Math.cos(a*1.3)+60*Math.sin(a*23),1085+300*Math.cos(a*5.3)*Math.cos(a*1.9+.5)+70*Math.cos(a*19+1)]};
 const sv=el('<svg width="1080" height="1920" fill="none" stroke="#855832" stroke-width="8" stroke-linejoin="round" stroke-linecap="round"><path/></svg>','inset:0'),pa=sv.querySelector('path');
 const ti=title(S.title,'top:330px;font-size:122px'),h2=title(S.title2,'top:318px;font-size:92px');
 const nd=S.nodes.map((x,i)=>{const s=sc['n'+(i+1)],y=y0+i*gap;hit(s.t,'pop',1,i);const d=el('',`left:${X-26}px;top:${y-26}px;width:52px;height:52px;border-radius:50%;background:${i==n-1?'var(--sand)':'var(--cognac)'};border:8px solid ${i==n-1?'var(--brown)':'var(--cognac)'}`);
  const w=el(`<div class="lab" style="color:var(--brown);font-size:34px;margin-bottom:16px">${x.label}</div><div style="font:400 68px/1.12 PF">${c.it(x.text)}</div>`,`left:${X+76}px;top:${y-22}px;width:800px`);return{s,d,w}});
 const so=el(S.source,`left:246px;width:780px;top:${y1+50}px;font:400 32px/1.3 Jost;color:var(--muted)`),lo=corner(),e=endCard(S.end),u=sc.n1.t-1.15;hit(0,'scribble',.6,sc.hook.d-.4);hit(u,'whoosh',.9);hit(sc.end.t,'whoosh',.8);hit(sc.end.t+.5,'chord');
 return{seek(t){lines(ti,t,-1,u-.1);lines(h2,t,u+.45);const far=S.nodes.map((_,i)=>nd[i].s.t);let d='';
  for(let i=0;i<=N;i++){const k=i/N,a=tan(k),w=Math.max(0,1-p(t,u,.8)),jx=Math.sin(t*5+i*.35)*5*w,jy=Math.cos(t*4.3+i*.31)*5*w,q=io(p(t,u+k*.75,1.15)),L=y0+k*(y1-y0);d+=(i?'L':'M')+mix(a[0]+jx,X,q).toFixed(1)+' '+mix(a[1]+jy,L,q).toFixed(1)}pa.setAttribute('d',d);
  nd.forEach(({s,d,w},i)=>{const b=back(p(t,s.t,.45));show(d,t>s.t);d.style.transform=`scale(${Math.max(0,b)})`;const o=out(p(t,s.t+.1,.5));w.style.opacity=o;w.style.transform=`translateX(${(1-o)*50}px)`});so.style.opacity=p(t,nd[n-1].s.t+.7,.5);e.seek(t,sc.end.t)}}}
