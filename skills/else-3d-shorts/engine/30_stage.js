 // ---------- worlds
 const worlds={},add=(id,build)=>{const g=new T.Group();g.visible=false;scene.add(g);worlds[id]={g,...build(g)}};
 // POV framing: lift the picture centre so the subject sits above the captions
 let lift=.16;const look=(p,q,fov=40,roll=0,l=.16)=>{cam.position.copy(p);cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.lookAt(q);cam.fov=fov;lift=l};
 const post={focus:5,range:4,blur:1,whip:0,whipDir:[1,0],flash:0,flashCol:[1,1,1],tint:[1,1,1],vig:.55,bloom:.55,expo:1};
