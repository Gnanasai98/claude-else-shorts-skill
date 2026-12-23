 function overlay(id,l,t){const st=SHOTS.find(s=>s[0]===id)[1],W_=i=>wt(i)-st;
  const hookT=(a,p)=>{pill(X.hook_1,540,206,60,{bg:'#fff',c:'#0a0b12',w:900,a});txt(X.hook_2,540,352,fit(X.hook_2,230,930),{a,c:C.gold,sc:p(6),track:-.03});txt(X.hook_3,540,500,120,{a,sc:p(8)})};
  if(id==='hook')hookT(1-seg(l,2.98,3.1),w=>1+.10*hit(t,words[w][0],.35));
  if(id==='signs'){hookT(seg(l,1.45,1.75),()=>1)}
  if(id==='empty'){const a=W_(13)-.05;pill(X.empty,540,1262,112,{bg:C.declined,w:900,sc:l<a?0:l<a+.14?lerp(1.6,.95,out(seg(l,a,a+.14))):lerp(.95,1,back(seg(l,a+.14,a+.3))),rot:-.05});txt(X.floors,540,300,150,{sc:pop(l,.06)})}
  if(id==='roof'){txt(X.nye,540,262,88,{w:800,sc:pop(l,W_(18))});txt(X.drop,540,384,fit(X.drop,150,900),{c:C.gold,sc:pop(l,W_(21))})}
  if(id==='tenants'){txt(X.year96,540,310,250,{sc:pop(l,.12),track:-.05});const a=W_(32);pill(X.gone,540,484,62,{bg:C.ink,w:800,sc:pop(l,a)})}
  if(id==='idea'){txt(X.idea,540,300,150,{c:C.gold,sc:pop(l,W_(38))})}
  if(id==='rent'){const a=W_(43)+.02,b=W_(46)+.02;if(l<W_(44))pill(X.inside,540,300,118,{bg:C.declined,w:900,sc:pop(l,W_(41)),icon:l>a?'no':undefined});else pill(X.outside,540,300,118,{bg:C.approved,c:'#04281a',w:900,sc:pop(l,W_(44)),icon:l>b?'ok':undefined})}
  if(id==='wrap'){txt(X.wrap,540,300,fit(X.wrap,150,900),{sc:pop(l,W_(49))})}
  const rent=(n,a0,name,a1)=>{txt(name,540,236,fit(name,96,900),{w:800,sc:pop(l,a1)});const k=out(seg(l,a0-.1,a0+.75));if(l>a0-.12)roll(0,n,k,386,190,{sc:(1+.10*hit(l,a0+.7,.35))*pop(l,a0-.12,.2),max:930});txt(X.per,540,512,62,{w:700,a:seg(l,a0+.3,a0+.5)})};
  if(id==='sony'){if(l<W_(58)-.1)txt('2012',540,310,250,{sc:pop(l,.12),track:-.05});else rent(X.sony_n,W_(61),X.sony,W_(58)-.1)}
  if(id==='dunkin')rent(X.dunkin_n,W_(66),X.dunkin,W_(64)-.05);
  if(id==='share'){const [px,py]=proj(V(0,-.2,.3));const k=85*(1-Math.pow(1-seg(l,W_(67)+.05,W_(71)),2.2));txt(Math.round(k)+'%',px,py,190,{sc:1+.14*hit(l,W_(71),.35),track:-.04});txt(X.share_1,540,250,92,{w:800,sc:pop(l,.12)});txt(X.share_2,540,372,118,{c:C.approved,sc:pop(l,.3)})}
  if(id==='ask')txt(X.why,540,300,150,{sc:pop(l,.05)});
  if(id==='crowd'){const a=W_(80);roll(0,X.people,out(seg(l,a-.1,a+.75)),330,230,{pre:'',sc:pop(l,a-.15,.2)*(1+.10*hit(l,a+.7,.35)),max:930});txt(X.people_l,540,486,72,{w:800,a:seg(l,a+.4,a+.6)})}
  if(id==='billion'){txt(X.billion,540,300,fit(X.billion,200,930),{c:C.gold,sc:pop(l,W_(92))*(1+.10*hit(l,W_(94)+.05,.35))});txt(X.billion_l,540,440,72,{w:800,a:seg(l,W_(95),W_(95)+.2)})}
  if(id==='twist'){const e=1-seg(l,W_(105)-.25,W_(105)-.12);pill(X.twist,540,320,128,{bg:C.declined,w:900,a:e,sc:l<.1?0:pop(l,.1,.28),rot:-.04});const a=W_(106);roll(0,X.cost,out(seg(l,W_(105)-.05,a+.7)),320,200,{sc:pop(l,W_(105)-.1,.22)*(1+.10*hit(l,a+.65,.35)),max:950});txt(X.cost_l,540,460,76,{w:800,a:seg(l,a,a+.2)})}
  if(id==='in')pill(X.open,540,300,118,{bg:C.approved,c:'#04281a',w:900,sc:pop(l,.16)});
  if(id==='ticket'){const a=W_(116);txt(X.from,540,236,84,{w:800,sc:pop(l,W_(114))});txt('$30',540,400,270,{c:C.gold,sc:pop(l,a-.05)*(1+.10*hit(l,a+.2,.3)),track:-.04})}
  if(id==='past'){const e=1-seg(l,W_(127)-.12,W_(127));txt(X.dec,540,320,210,{a:e,sc:pop(l,W_(126)),track:-.03});txt(X.past,540,310,fit(X.past,130,930),{sc:pop(l,W_(128))})}
  if(id==='signs'){const e=1-seg(l,1.05,1.25);txt(X.signs,540,310,fit(X.signs,150,930),{c:C.gold,a:e,sc:pop(l,W_(131))})}}
 // captions: groups of up to three words, active word highlighted; words covered by the hook title or a stamp stay silent
 const skip=new Set([0,1,2,3,4,5,6,7,8,12,13,115,116]);const ends=[8,11,13,16,21,25,26,29,32,35,39,43,46,49,52,56,57,60,63,66,70,74,78,80,83,84,86,91,94,98,100,104,106,111,114,116,120,123,125,126,130,134];
