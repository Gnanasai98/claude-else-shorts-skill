// Look: toon material, ink and cream outlines, lights, textures. Everything below runs inside createFilm().
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,k)=>a+(b-a)*k,seg=(t,a,b)=>cl((t-a)/(b-a));
const io=x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,out=x=>1-Math.pow(1-x,4),inn=x=>x*x*x,back=x=>x<=0?0:x>=1?1:1+2.4*Math.pow(x-1,3)+1.4*Math.pow(x-1,2);
const spring=(t,f=3,d=7)=>t<=0?0:1-Math.exp(-d*t)*Math.cos(f*6.283*t);
const hit=(t,t0,d=.35)=>t<t0?0:Math.exp(-(t-t0)/d*3);
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const V=(x,y,z)=>new T.Vector3(x,y,z);
const money=n=>'$'+Math.round(n).toLocaleString('en-US');
export function createFilm(canvas,{W,H,cfg,words,meshes}){
 const C=cfg.colors,X=cfg.text,S=W/1080;
 const gl=document.createElement('canvas');
 const R=new T.WebGLRenderer({canvas:gl,antialias:false,preserveDrawingBuffer:true});
 R.setPixelRatio(1);R.setSize(W,H,false);R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;R.toneMapping=T.NoToneMapping;R.outputColorSpace=T.LinearSRGBColorSpace;
 const scene=new T.Scene(),cam=new T.PerspectiveCamera(40,W/H,.05,120);scene.add(cam);
 const hemi=new T.HemisphereLight('#dfe6ff','#6a4a52',1.5);scene.add(hemi);
 // ---------- helpers
 const ramp=(()=>{const n=128,d=new Uint8Array(n*4),sm=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};for(let i=0;i<n;i++){const k=i/(n-1),v=.34+.36*sm(.47,.50,k)+.30*sm(.72,.75,k);d.fill(Math.round(v*255),i*4,i*4+3);d[i*4+3]=255}const t=new T.DataTexture(d,n,1);t.minFilter=t.magFilter=T.LinearFilter;t.needsUpdate=true;return t})();
 const keep=['map','vertexColors','transparent','opacity','side','emissive','emissiveMap','emissiveIntensity'];
 // cartoon material: three light steps, gloss drawn as hard reflection bands, thin rim light
 const M=(color,rough=.6,metal=0,o={})=>{const p={color,gradientMap:ramp};for(const k of keep)if(o[k]!==undefined)p[k]=o[k];const m=new T.MeshToonMaterial(p);const gl_=o.gloss??(metal>.6?.85:o.clearcoat?.55:rough<.35?.4:0),rim=o.rim??((rough>=.75||o.map)?0:.16);
  m.onBeforeCompile=q=>{q.uniforms.uG={value:gl_};q.uniforms.uR={value:rim};q.fragmentShader=q.fragmentShader.replace('#include <common>','#include <common>\nuniform float uG,uR;').replace('#include <opaque_fragment>',`vec3 vv=normalize(vViewPosition),nn=normalize(normal);vec3 wr=inverseTransformDirection(reflect(-vv,nn),viewMatrix);
   float band=smoothstep(.60,.63,wr.y)*(1.-smoothstep(.90,.93,wr.y))+.55*smoothstep(.40,.42,wr.y)*(1.-smoothstep(.50,.52,wr.y));outgoingLight=mix(outgoingLight,outgoingLight*1.25+vec3(.34,.33,.30),band*uG);float dk=smoothstep(-.10,-.14,wr.y)*uG;outgoingLight*=1.-.38*dk;
   outgoingLight+=uR*smoothstep(.70,.74,1.-abs(dot(nn,vv)))*(.35+diffuseColor.rgb);
   #include <opaque_fragment>`)};return m};
 const MP=({color='#fff',roughness=.6,metalness=0,...o})=>M(color,roughness,metalness,o);
 // paper-cutout edges: an ink line hugging the object and a cream rim behind the whole object
 const hullM=(col,w,bias)=>new T.ShaderMaterial({side:T.BackSide,uniforms:{c:{value:new T.Color(col)},w:{value:w*S},b:{value:bias},r:{value:new T.Vector2(W,H)}},vertexShader:'attribute vec3 sn;uniform float w,b;uniform vec2 r;void main(){vec4 m=modelViewMatrix*vec4(position,1.);vec3 n=normalize(normalMatrix*sn);vec4 p=projectionMatrix*m;vec2 d=n.xy;float L=length(d);d=L>1e-4?d/L:vec2(0.);p.xy+=d*w*2./r*p.w;vec4 q=projectionMatrix*vec4(m.xyz*(1.+b/max(.01,-m.z)),1.);p.z=q.z/q.w*p.w;gl_Position=p;}',fragmentShader:'uniform vec3 c;void main(){gl_FragColor=vec4(c,1.);}'});
 const hc_={};const hullOf=(c,w,b)=>hc_[c+w+'/'+b]||(hc_[c+w+'/'+b]=hullM(c,w,b));
 const smoothN=g=>{if(g.attributes.sn)return;const p=g.attributes.position,n=g.attributes.normal,m=new Map(),o=new Float32Array(p.count*3),K=[];for(let i=0;i<p.count;i++){const k=Math.round(p.getX(i)*2e3)+','+Math.round(p.getY(i)*2e3)+','+Math.round(p.getZ(i)*2e3);K.push(k);const a=m.get(k)||[0,0,0];a[0]+=n.getX(i);a[1]+=n.getY(i);a[2]+=n.getZ(i);m.set(k,a)}for(let i=0;i<p.count;i++){const a=m.get(K[i]),l=Math.hypot(...a)||1;o[i*3]=a[0]/l;o[i*3+1]=a[1]/l;o[i*3+2]=a[2]/l}g.setAttribute('sn',new T.BufferAttribute(o,3))};
 function cut(root,{ink=3,rim=11,bias=.6}={}){const L=[];root.traverse(o=>{if(o.isMesh&&!o.userData.hull&&!o.userData.noCut&&o.castShadow)L.push(o)});for(const o of L){smoothN(o.geometry);for(const [c,w,b] of [[C.ink,ink,0],[C.rim,ink+rim,bias]]){if(!w||(c===C.rim&&!rim))continue;const h=new T.Mesh(o.geometry,hullOf(c,w,b));h.userData.hull=1;h.castShadow=h.receiveShadow=false;o.add(h)}o.userData.noCut=1}return root}
 const glow=(c,i=2)=>new T.MeshBasicMaterial({color:new T.Color(c).multiplyScalar(i)});
 const mesh=(g,m,x=0,y=0,z=0,p)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.castShadow=o.receiveShadow=true;if(p)p.add(o);return o};
 const RB=(w,h,d,r=.05)=>new RoundedBoxGeometry(w,h,d,5,Math.min(r,w/2.01,h/2.01,d/2.01)),BX=(w,h,d)=>new T.BoxGeometry(w,h,d),CY=(a,b,h,n=48)=>new T.CylinderGeometry(a,b,h,n);
 const F=(s,w=800)=>`${w} ${s}px "Inter Display"`;
 function dyn(w,h,draw){const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;tx.anisotropy=8;let key;
  return {tex:tx,set(k,...a){if(k===key)return;key=k;x.clearRect(0,0,w,h);x.save();draw(x,...a);x.restore();tx.needsUpdate=true}}}
 const still=(w,h,draw)=>{const d=dyn(w,h,draw);d.set(1);return d.tex};
 function geo(m,white){const u=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;const p=new Uint16Array(u(m.p)),n=new Int8Array(u(m.n)),c=new Uint8Array(u(m.c)),P=new Float32Array(p.length);
  for(let i=0;i<p.length;i++)P[i]=p[i]/65535*m.sc[i%3]+m.lo[i%3];const g=new T.BufferGeometry();g.setAttribute('position',new T.BufferAttribute(P,3));g.setAttribute('normal',new T.BufferAttribute(n,3,true));for(let i=0;i<c.length;i++)c[i]=Math.round(255*Math.pow(c[i]/255,2.2));g.setAttribute('color',new T.BufferAttribute(c,3,true));g.setIndex(new T.BufferAttribute(new Uint32Array(u(m.i)),1));return g}
 const G={hand:geo(meshes.hand),car:geo(meshes.car),cabin:geo(meshes.cabin)};
 const soft=still(128,128,(x)=>{const g=x.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.35,'rgba(255,255,255,.45)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.fillRect(0,0,128,128)});
 const disc=still(128,128,(x)=>{const g=x.createRadialGradient(64,64,0,64,64,60);g.addColorStop(0,'rgba(255,255,255,.55)');g.addColorStop(.86,'rgba(255,255,255,.75)');g.addColorStop(.95,'rgba(255,255,255,1)');g.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=g;x.beginPath();x.arc(64,64,61,0,7);x.fill()});
 const sprite=(tx,c,i,s,x,y,z,p,op=1)=>{const o=new T.Sprite(new T.SpriteMaterial({map:tx,color:new T.Color(c).multiplyScalar(i),transparent:true,depthWrite:false,blending:T.AdditiveBlending,opacity:op}));o.scale.setScalar(s);o.position.set(x,y,z);p&&p.add(o);return o};
 const dome=(top,bot,p,r=45)=>{const g=new T.SphereGeometry(r,32,24),a=new T.Color(top),b=new T.Color(bot),c=[];for(let i=0;i<g.attributes.position.count;i++){const k=cl(g.attributes.position.getY(i)/r*1.3+.35);const q=b.clone().lerp(a,k);c.push(q.r,q.g,q.b)}g.setAttribute('color',new T.Float32BufferAttribute(c,3));const m=new T.Mesh(g,new T.MeshBasicMaterial({vertexColors:true,side:T.BackSide}));p.add(m);return m};
 const spot=(p,c,i,x,y,z,tx,ty,tz,ang=.6,sh=true,pen=.7)=>{const l=new T.SpotLight(c,i*.5,0,ang,pen,1.6);l.position.set(x,y,z);l.target.position.set(tx,ty,tz);p.add(l,l.target);if(sh){l.castShadow=true;l.shadow.mapSize.set(2048,2048);l.shadow.bias=-.0012;l.shadow.normalBias=.05;l.shadow.radius=5;l.shadow.camera.near=1.5;l.shadow.camera.far=30}return l};
 const point=(p,c,i,x,y,z)=>{const l=new T.PointLight(c,i*.6,0,1.8);l.position.set(x,y,z);p.add(l);return l};
 const grad=(a,b)=>still(8,256,x=>{const g=x.createLinearGradient(0,0,0,256);g.addColorStop(0,a);g.addColorStop(1,b);x.fillStyle=g;x.fillRect(0,0,8,256)});
 const wood=(a,b,seed=1)=>{const t=still(1024,1024,x=>{x.fillStyle=a;x.fillRect(0,0,1024,1024);for(let i=0;i<420;i++){const y=rnd(i+seed)*1024;x.strokeStyle=b;x.globalAlpha=.05+rnd(i*3+seed)*.16;x.lineWidth=1+rnd(i*7)*4;x.beginPath();x.moveTo(0,y);for(let k=0;k<=8;k++)x.lineTo(k*128,y+Math.sin(k*.9+i*.3)*10*rnd(i*5));x.stroke()}x.globalAlpha=.5;x.fillStyle='#000';for(let k=1;k<4;k++)x.fillRect(0,k*256,1024,3)});t.wrapS=t.wrapT=T.RepeatWrapping;return t};
