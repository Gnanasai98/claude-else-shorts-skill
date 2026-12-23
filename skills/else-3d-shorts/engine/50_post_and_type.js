 // ---------- post chain
 const q4=[Math.round(W/4),Math.round(H/4)];const RT=(w,h,o={})=>new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,...o});
 const A=RT(W,H,{samples:4,depthTexture:new T.DepthTexture(W,H,T.UnsignedIntType)}),B1=RT(...q4,{depthBuffer:false}),B2=RT(...q4,{depthBuffer:false}),G1=RT(...q4,{depthBuffer:false}),G2=RT(...q4,{depthBuffer:false});
 const vs='varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}';const fs=new T.Mesh(new T.PlaneGeometry(2,2)),fsS=new T.Scene(),fsC=new T.Camera();fs.frustumCulled=false;fsS.add(fs);
 const SM=(f,un)=>new T.ShaderMaterial({vertexShader:vs,fragmentShader:f,uniforms:un,depthTest:false,depthWrite:false,blending:T.NoBlending});const U=v=>({value:v});
 const coc='uniform sampler2D d;uniform float near,far,focus,range,amt;float coc(vec2 p){float z=texture2D(d,p).x;float e=near*far/(far-z*(far-near));return amt*smoothstep(focus+range*.18,focus+range*1.5,e);}';
 const com={d:U(A.depthTexture),near:U(cam.near),far:U(cam.far),focus:U(5),range:U(4),amt:U(1)};
 const mPre=SM('varying vec2 u;uniform sampler2D a;uniform vec2 px;'+coc+'void main(){vec4 s=vec4(0.);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.)*px;float c=coc(u+o)+.0005;vec3 q=min(texture2D(a,u+o).rgb,vec3(12.));s+=vec4(q*c,c);}gl_FragColor=s*.25;}',{a:U(A.texture),px:U(new T.Vector2(1/W,1/H)),...com});
 const mBr=SM('varying vec2 u;uniform sampler2D a;uniform vec2 px;void main(){vec3 s=vec3(0.);for(int i=0;i<4;i++){vec2 o=vec2(i<2?-1.:1.,(i==0||i==2)?-1.:1.)*px;vec3 q=min(texture2D(a,u+o).rgb,vec3(8.));float m=max(q.r,max(q.g,q.b));s+=q*smoothstep(.95,2.2,m);}gl_FragColor=vec4(s*.25,1.);}',{a:U(A.texture),px:U(new T.Vector2(1/W,1/H))});
 const mBl=SM('varying vec2 u;uniform sampler2D a;uniform vec2 dir;void main(){vec4 s=vec4(0.);float w=0.;for(int i=-8;i<=8;i++){float g=exp(-float(i*i)/26.);s+=texture2D(a,u+dir*float(i))*g;w+=g;}gl_FragColor=s/w;}',{a:U(null),dir:U(new T.Vector2())});
 const mFi=SM('varying vec2 u;uniform sampler2D a,b,g;uniform float bloom,vig,expo,whip,flash;uniform vec2 wd;uniform vec3 tint,fc;'+coc+`
  vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
  vec3 at(vec2 p){float c=coc(p);vec4 q=texture2D(b,p);return mix(texture2D(a,p).rgb,q.rgb/max(q.a,1e-4),smoothstep(.02,.45,c));}
  void main(){vec3 c;if(whip>.002){c=vec3(0.);float n=0.;for(int i=0;i<40;i++){float k=(float(i)/39.-.5);vec2 p=clamp(u+wd*whip*k,.002,.998);c+=min(at(p),vec3(6.));n+=1.;}c/=n;}else c=at(u);
  c+=texture2D(g,u).rgb*bloom;c*=tint*expo;vec2 v=(u-vec2(.5,.54))*vec2(.95,.80);c*=1.-vig*smoothstep(.10,.62,dot(v,v)*1.9);c=mix(c,.8+.2*tanh((c-.8)/.2),step(.8,c));float l=dot(c,vec3(.3,.59,.11));c=mix(vec3(l),c,1.04);c=mix(c,fc,flash);c=pow(max(c,0.),vec3(1./2.2));
  float n=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.23)))*43758.5)-.5;gl_FragColor=vec4(c+n/255.,1.);}`,{a:U(A.texture),b:U(B1.texture),g:U(G1.texture),bloom:U(.5),vig:U(.5),expo:U(1),whip:U(0),flash:U(0),wd:U(new T.Vector2(1,0)),tint:U(new T.Vector3(1,1,1)),fc:U(new T.Vector3(1,1,1)),...com});
 const pass=(m,t)=>{fs.material=m;R.setRenderTarget(t);R.render(fsS,fsC)};
 const blur=(x,y,r)=>{for(const k of [r,r*.45]){mBl.uniforms.a.value=x.texture;mBl.uniforms.dir.value.set(k/q4[0],0);pass(mBl,y);mBl.uniforms.a.value=y.texture;mBl.uniforms.dir.value.set(0,k/q4[1]);pass(mBl,x)}};
 // ---------- 2D type layer
 canvas.width=W;canvas.height=H;const x=canvas.getContext('2d',{alpha:false});
 const shadow=(b=26,a=.55,y=6)=>{x.shadowColor=`rgba(0,0,0,${a})`;x.shadowBlur=b*S;x.shadowOffsetY=y*S},noSh=()=>{x.shadowColor='transparent';x.shadowBlur=0;x.shadowOffsetY=0};
 function txt(s,px,py,size,{w=900,c=C.text,a=1,sc=1,align='center',rot=0,track=-.02,sh=1}={}){if(a<=0||sc<=0)return;x.save();x.globalAlpha=a;x.translate(px*S,py*S);x.rotate(rot);x.scale(sc,sc);x.font=F(size*S,w);x.letterSpacing=(track*size*S)+'px';x.textAlign=align;x.textBaseline='middle';x.fillStyle=c;if(sh){shadow(34,.6,8);x.lineJoin='round';x.strokeStyle='rgba(7,8,16,.88)';x.lineWidth=Math.max(5,size*.085)*S;x.strokeText(s,0,0);noSh()}x.fillText(s,0,0);x.restore()}
 const meas=(s,size,w=900,track=-.02)=>{x.save();x.font=F(size,w);x.letterSpacing=track*size+'px';const r=x.measureText(s).width;x.restore();return r};
 const fit=(s,size,max,w=900)=>Math.min(size,size*max/meas(s,size,w));
 function pill(s,px,py,size,{bg=C.ink,c='#fff',a=1,sc=1,rot=0,w=800,padx=.62,pady=.40,icon}={}){if(a<=0||sc<=0)return;const tw=meas(s,size,w,-.01),iw=icon?size*1.25:0,pw=tw+iw+size*padx*2,ph=size*(1+pady*2);x.save();x.globalAlpha=a;x.translate(px*S,py*S);x.rotate(rot);x.scale(sc*S,sc*S);x.shadowColor='rgba(0,0,0,.45)';x.shadowBlur=30*S;x.shadowOffsetY=10*S;x.fillStyle=bg;x.beginPath();x.roundRect(-pw/2,-ph/2,pw,ph,ph/2);x.fill();noSh();
  if(icon){const cx=-pw/2+size*padx+size*.42;x.fillStyle=c;x.beginPath();x.arc(cx,0,size*.50,0,7);x.fill();x.strokeStyle=bg;x.lineWidth=size*.14;x.lineCap=x.lineJoin='round';x.beginPath();if(icon==='ok'){x.moveTo(cx-size*.22,size*.02);x.lineTo(cx-size*.05,size*.19);x.lineTo(cx+size*.24,-size*.17)}else{const r=size*.17;x.moveTo(cx-r,-r);x.lineTo(cx+r,r);x.moveTo(cx+r,-r);x.lineTo(cx-r,r)}x.stroke()}
  x.font=F(size,w);x.letterSpacing=-.01*size+'px';x.textAlign='left';x.textBaseline='middle';x.fillStyle=c;x.fillText(s,-pw/2+size*padx+iw,size*.04);x.restore()}
 const stamp=(t,t0,ok,y=1262)=>{const q=t-t0;if(q<0)return;const s=q<.16?lerp(1.7,.94,out(q/.16)):lerp(.94,1,back(seg(q,.16,.34)));pill(ok?X.approved:X.declined,540,y,92,{bg:ok?C.approved:C.declined,c:ok?'#04281a':'#fff',w:900,a:cl(q/.06),sc:s,rot:ok?-.035:.03,icon:ok?'ok':'no'})};
 // rolling odometer number
 function roll(n0,n1,k,py,size,{c=C.gold,pre='$',a=1,sc=1,max=960}={}){const v=k>=1?n1:n0+(n1-n0)*k;txt(pre+Math.round(v).toLocaleString('en-US'),540,py,fit(pre+Math.round(Math.max(n1,v)).toLocaleString('en-US'),size,max),{c,a,sc,track:-.035})}
 const proj=v=>{const p=v.clone().project(cam);return [(p.x*.5+.5)*1080,(-p.y*.5+.5)*1920]};
 const pop=(t,a,d=.32)=>back(seg(t,a,a+d));
