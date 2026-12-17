// GESPREK – Sofia speaks, words light up as she says them. spec: scenes q1..qn with say; living.sofia
export default c=>{const{S,sc,el,show,p,io,out,mix,cl,corner,endCard,living,hit}=c;
 const ph=living('sofia');el('','inset:0;background:linear-gradient(#0000 48%,rgba(52,30,12,.30) 60%,rgba(52,30,12,.82) 84%)');const lb=el('Sofia asks','left:0;width:1080px;text-align:center;top:1068px;color:#F3E3CC','lab');const lo=c.corner();lo.style.left='64px';
 const qs=S.scenes.filter(s=>s.id[0]=='q').map(s=>({s,d:el((s.text||s.say).split(' ').map(w=>`<span>${w}</span>`).join(' '),`left:80px;width:920px;text-align:center;top:1140px;color:var(--cream);font:400 ${s.size||96}px/1.16 PF`,'bal')}));
 const e=endCard(S.end),end=sc.end.t;hit(end,'whoosh',.8);hit(end+.45,'chord');
 return{async seek(t){show(ph.d,t<end+.6);if(t<end+.6)await ph.seek(t/(end+.6));lb.style.opacity=1;
  qs.forEach(({s,d},i)=>{const z=i<qs.length-1?qs[i+1].s.t:1e9,o=Math.min(i?p(t,s.t-.05,.25):1,1-p(t,z-.25,.2));show(d,o>0);d.style.opacity=o;[...d.children].forEach((w,j)=>{const a=(s.words||[])[j]??s.t;const k=i==0?1:p(t,a-.06,.16);w.style.opacity=mix(.38,1,k);w.style.fontStyle=(s.em||[]).includes(j)?'italic':'normal';w.style.color=(s.em||[]).includes(j)&&k>.5?'#F6D6AC':''})});e.seek(t,end)}}}
