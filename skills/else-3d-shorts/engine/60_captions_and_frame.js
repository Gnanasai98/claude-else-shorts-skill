 const groups=[];{let g=[];words.forEach((w,i)=>{if(skip.has(i)){if(g.length)groups.push(g);g=[];return}g.push(i);const next=words[i+1],s=cfg.captionWords[i]??w[2];const len=g.reduce((a,j)=>a+(cfg.captionWords[j]??words[j][2]).length+1,0);const brk=ends.includes(i);const nl=next?(cfg.captionWords[i+1]??next[2]).length:0;if(brk||g.length>=3||len+nl>17||!next){groups.push(g);g=[]}});if(g.length)groups.push(g)}
 function captions(t){for(let k=0;k<groups.length;k++){const g=groups[k],a=words[g[0]][0]-.04,last=g[g.length-1];const nx=groups[k+1]?words[groups[k+1][0]][0]-.04:DUR;const b=Math.min(nx,words[last][1]+.28);if(t<a||t>=b)continue;const z=cfg.caption.size,sp=z*.26,ss=g.map(i=>(cfg.captionWords[i]??words[i][2]).toUpperCase());const num=ss.map(s=>/\d/.test(s));const sz=ss.map((s,i)=>num[i]?z*1.18:z);const ws=ss.map((s,i)=>meas(s,sz[i],800));let tot=ws.reduce((q,w)=>q+w,0)+sp*(ws.length-1);const f=Math.min(1,850/tot);const pp=.90+.10*back(seg(t,a,a+.14));let px=540-tot*f*pp/2;{const bw=(tot*f+z*.95)*pp,bh=z*1.72*pp;x.save();x.shadowColor='rgba(0,0,0,.4)';x.shadowBlur=26*S;x.shadowOffsetY=8*S;x.fillStyle='rgba(20,23,46,.93)';x.beginPath();x.roundRect((540-bw/2)*S,(cfg.caption.y-bh/2)*S,bw*S,bh*S,bh*.36*S);x.fill();x.restore()}
   g.forEach((i,j)=>{const on=t>=words[i][0]-.03&&(j===g.length-1||t<words[g[j+1]][0]-.03);const past=t>=words[i][0]-.03;const cx=px+ws[j]*f*pp/2;txt(ss[j],cx,cfg.caption.y,sz[j]*f*pp,{w:800,c:(num[j]||on)?C.gold:C.text,a:past?1:.55,sc:on?1.05:1,sh:0});px+=(ws[j]+sp)*f*pp});return}}
 // ---------- frame
 const cuts=SHOTS.slice(1).map(s=>s[1]);const dirs=WHIPS;
 function render(t,o={}){t=cl(t,0,DUR-1e-4);let s=SHOTS[0];for(const q of SHOTS)if(t>=q[1])s=q;const id=s[0],l=t-s[1];
  Object.values(worlds).forEach(w=>w.g.visible=false);const w=worlds[shotWorld[id]];w.g.visible=true;Object.assign(post,{blur:1,flash:0,whip:0,vig:.55,expo:1});w.upd(id,l,t);
  const sk=cfg.camera.shake*(STILL.includes(id)?0:1);cam.rotateX(sk*.0035*(Math.sin(t*2.1)+.6*Math.sin(t*4.7+1)));cam.rotateY(sk*.0035*(Math.sin(t*1.7+2)+.6*Math.sin(t*5.3)));
  // whip pan across cuts: camera swings out, picture smears, next shot swings in
  cuts.forEach((c,i)=>{const d=t-c,L=.13;if(d>-L&&d<L){const k=d<0?inn(1+d/L):-inn(1-d/L);const [dx,dy]=dirs[i];cam.rotateY(-dx*k*.42*cfg.camera.whip);cam.rotateX(dy*k*.42*cfg.camera.whip);post.whip=.62*Math.pow(1-Math.abs(d)/L,1.1)*cfg.camera.whip;post.whipDir=[dx,dy*.6]}});
  cam.updateProjectionMatrix();cam.projectionMatrix.elements[9]=-lift;cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();cam.updateMatrixWorld();
  R.setRenderTarget(A);R.render(scene,cam);com.focus.value=post.focus;com.range.value=post.range;com.amt.value=post.blur;pass(mPre,B1);blur(B1,B2,1.15);pass(mBr,G1);blur(G1,G2,2.6);
  const u=mFi.uniforms;u.bloom.value=post.bloom;u.vig.value=post.vig;u.expo.value=post.expo;u.whip.value=post.whip;u.wd.value.set(...post.whipDir);u.tint.value.set(...post.tint);u.flash.value=post.flash;pass(mFi,null);
  noSh();x.globalAlpha=1;x.drawImage(gl,0,0);
  const g=x.createLinearGradient(0,0,0,H*.36);g.addColorStop(0,'rgba(4,5,12,.62)');g.addColorStop(1,'rgba(4,5,12,0)');x.fillStyle=g;x.fillRect(0,0,W,H*.36);
  if(!o.clean){overlay(id,l,t);captions(t)}return id}
 return {render,DUR,SHOTS,canvas,worlds,groups,dispose(){R.dispose();R.forceContextLoss()}}}
