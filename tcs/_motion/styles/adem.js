// SFEER EN RUST – a quiet count-down over living photos. spec: title, steps:[{n,text}], photos
export default c=>{const{S,sc,el,title,lines,show,p,io,out,mix,cl,corner,endCard,living,hit}=c;
 const keys=Object.keys(S.living),ph=keys.map(k=>living(k));el('','inset:0;background:linear-gradient(rgba(48,28,12,.50),rgba(48,28,12,.34) 45%,rgba(48,28,12,.62))');
 const ti=title(S.title,'top:560px;color:var(--cream);font-size:132px');
 const R=300,C=2*Math.PI*R,g=el(`<svg width="1080" height="900" style="overflow:visible"><g fill="none" stroke="#F6F0E7"><circle cx="540" cy="400" r="${R}" stroke-width="2" opacity=".35"/><circle id="rg" cx="540" cy="400" r="${R}" stroke-width="7" stroke-linecap="round" stroke-dasharray="${C}" transform="rotate(-90 540 400)"/></g></svg>`,'left:0;top:400px;transform-origin:540px 400px');
 const st=S.steps.map((x,i)=>{const s=sc['s'+(i+1)];hit(s.t+.05,'bell',1-.1*i,i);return{s,n:el(x.n,'left:0;width:1080px;text-align:center;top:565px;font:italic 400 400px/1 PF;color:var(--cream)'),w:el(x.text,'left:60px;width:960px;text-align:center;top:1180px;font:400 84px/1.15 PF;color:var(--cream)')}});
 const rg=g.querySelector('#rg'),lo=corner('var(--cream)'),e=endCard(S.end),a0=st[0].s.t,a1=sc.end.t;hit(a1+.4,'chord',.7);
 return{async seek(t){for(const[i,q]of ph.entries()){const n=ph.length,sp=a1/n,a=i*sp;const v=i==0?1:p(t,a-.5,1);show(q.d,t<a1+.8&&v>0&&t<a+sp+.8);q.d.style.opacity=v;if(t<a+sp+.8&&t>a-.6)await q.seek((t-a+.5)/(sp+1.2))}
  lines(ti,t,-1,a0-.45);show(g,t>a0-.3);const cur=[...st].reverse().find(x=>t>=x.s.t-.25)||st[0];g.style.opacity=p(t,a0-.3,.5);const q=p(t,cur.s.t,cur.s.d);rg.style.strokeDashoffset=-C*io(q)*.999;g.style.transform=`scale(${1+.045*Math.sin((t-a0)*1.5)})`;
  st.forEach((x,i)=>{const z=i<st.length-1?st[i+1].s.t:a1,o=Math.min(p(t,x.s.t-.1,.45),1-p(t,z-.35,.3));for(const[f,d]of[[x.n,30],[x.w,18]]){show(f,o>0);f.style.opacity=o;f.style.transform=`translateY(${(1-p(t,x.s.t-.1,.6))*d}px)`}});e.seek(t,a1)}}}
