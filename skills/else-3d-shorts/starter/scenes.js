 // add(name, g => { build once; return {upd(id,l,t){ move things and set the camera for this frame }} }).  l = seconds into the shot, t = film time.
 add('street',g=>{dome('#141636','#7a2f7e',g,60);const gr=mesh(new T.PlaneGeometry(90,90),M('#3b3f7d',.9),0,0,0,g);gr.rotation.x=-Math.PI/2;
  [[-6,-6,5,13,5],[6,-7,5,16,5],[0,-13,6,19,5]].forEach((b,i)=>bld(g,...b,i));const sign=board('cola',4.4,2.8);sign.position.set(0,4.4,0);g.add(sign);
  const crowd=[];for(let i=0;i<14;i++){const p=person(i+1,{arms:i%4?undefined:'up'});p.position.set((i%7-3)*1.0,0,3.4+Math.floor(i/7)*1.1);p.rotation.y=Math.PI;g.add(p);crowd.push(p)}
  const host=newBall();host.position.set(1.7,2.3,1.6);host.scale.setScalar(.75);g.add(host);spot(g,'#fff0dc',150,4,12,14,0,3,0,.6);point(g,'#ff5dc0',26,-4,4,6);
  return {upd(id,l,t){const D=SHOTS.find(s=>s[0]===id),tt=id==='hook'?l:l-(D[2]-D[1]); // the last shot runs up to 0, so its end equals the first frame
   crowd.forEach((p,i)=>p.position.y=.1*Math.abs(Math.sin(tt*6+i*1.7)));host.position.y=2.3+.06*Math.sin(tt*3);face('happy',.3);
   const k=id==='hook'?io(seg(l,0,D[2])):0;look(V(lerp(1.6,-.6,k)+(id==='loop'?.6*Math.min(0,tt):0),2.6,lerp(13,11.8,k)),V(0,3.2,0),43,lerp(.03,0,k),-.12);post.focus=12;post.range=9;post.blur=.5;post.bloom=.26}}});
 add('desk',g=>{dome('#1B1F3B','#3a2350',g);mesh(BX(16,.4,6),M('#fff',.42,0,{map:wood('#c9753f','#7a3a1c',4)}),0,-.2,1,g);const br=[];for(let i=0;i<24;i++)br.push(brick(g));const hand=signHand(noteT,'hoodie');g.add(hand);spot(g,'#fff0dc',110,2.6,8,8,0,1.6,0,.6);point(g,'#6fa0ff',14,3.8,2.6,3);
  return {upd(id,l,t){br.forEach((b,i)=>{const a=.15+i*.03,u=out(cl((l-a)/.28));b.visible=l>a;b.position.set((i%6-2.5)*.68,.13+Math.floor(i/6)*.27+(1-u)*3,-.4)});look(V(lerp(-1,.5,io(seg(l,0,2))),2.5,7.4),V(0,1.6,0),43,0,0);cam.updateMatrixWorld();const r=out(seg(l,.05,.45));
   hand.position.copy(cam.localToWorld(V(lerp(1.4,.05,r),lerp(-2.1,-.75,r),-2.5)));hand.quaternion.copy(cam.quaternion);hand.rotateZ(.1);post.focus=7;post.range=6;post.blur=.5;post.bloom=.24}}});
