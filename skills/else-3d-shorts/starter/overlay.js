 // Titles. seg/pop drive the timing; wt(i) is when word i starts. Keep titles between y 200 and 560; captions sit at y 1262.
 function overlay(id,l,t){const W_=i=>wt(i)-SHOTS.find(s=>s[0]===id)[1];
  if(id==='hook'||id==='loop'){const a=id==='hook'?1:seg(l,.5,.8);pill(X.hook_1,540,210,60,{bg:'#fff',c:'#0a0b12',w:900,a});txt(X.hook_2,540,370,fit(X.hook_2,220,930),{a,c:C.gold})}
  if(id==='proof')txt(X.proof,540,300,fit(X.proof,160,930),{sc:pop(l,W_(8))})}
 // skip: words the title already shows. ends: a caption group closes after these words (sentence ends, big numbers).
 const skip=new Set([0,1,2,3,4]);const ends=[10,15];
