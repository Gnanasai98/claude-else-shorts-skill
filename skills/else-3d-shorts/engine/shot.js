// node shot.js <project> stills <width> <out-prefix> t1 t2 ...      quick looks (width 540)
// node shot.js <project> range  <width> <dir> <first> <last>        frames at 30 fps; a stopped range picks up where it left off
// node shot.js <project> cover  <out-dir>                           covers described in config.json "cover"
const http=require('http'),fs=require('fs'),path=require('path');
let chromium;try{({chromium}=require('playwright'))}catch(e){({chromium}=require(path.join(require('child_process').execSync('npm root -g').toString().trim(),'playwright')))}
const FONTS=process.env.INTER_DIR||'/usr/share/fonts/opentype/inter';
const [,,proj,mode,...r]=process.argv,P=path.resolve(proj);
const find=u=>{const n=path.basename(u.split('?')[0]);if(u.startsWith('/fonts/'))return path.join(FONTS,n);const a=path.join(P,n);return fs.existsSync(a)?a:path.join(__dirname,n)};
const sv=http.createServer((q,s)=>{const p=find(q.url);s.setHeader('content-type',{'.js':'text/javascript','.html':'text/html','.json':'application/json'}[path.extname(p)]||'application/octet-stream');try{s.end(fs.readFileSync(p))}catch(e){s.statusCode=404;s.end()}}).listen(0,'127.0.0.1',async()=>{
 const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});let bad=0;
 const open=async(W,H)=>{const p=await b.newPage();p.on('console',m=>{if(!/GPU stall|no longer repeat|404/.test(m.text()))console.log(m.text().slice(0,1500))});p.on('pageerror',e=>{bad=1;console.log('ERR',e.message,e.stack)});await p.goto(`http://127.0.0.1:${sv.address().port}/page.html`);await p.evaluate(`boot(${W},${H})`);return p};
 const save=(d,f)=>{fs.mkdirSync(path.dirname(path.resolve(f)),{recursive:true});fs.writeFileSync(f,Buffer.from(d.slice(23),'base64'))};
 try{if(mode==='cover'){const cfg=JSON.parse(fs.readFileSync(path.join(P,'config.json'))).cover;for(const [name,c] of Object.entries(cfg)){const p=await open(...c.size);
   save(await p.evaluate(c=>{const [W,H]=c.size;film.render(c.t,{clean:true});const x=film.canvas.getContext('2d'),V=H>W;const g=V?x.createLinearGradient(0,0,0,H*.4):x.createLinearGradient(W,0,W*.45,0);g.addColorStop(0,'rgba(10,11,28,.82)');g.addColorStop(1,'rgba(10,11,28,0)');x.fillStyle=g;x.fillRect(0,0,W,V?H*.4:H);
    for(const [s,cx,y,size,col,max] of c.lines){const f=k=>x.font=`900 ${k}px "Inter Display"`;f(size);x.letterSpacing='0px';f(size*Math.min(1,max/x.measureText(s).width));x.textAlign='center';x.textBaseline='alphabetic';x.lineJoin='round';x.strokeStyle='#0b0d1f';x.lineWidth=V?30:24;x.strokeText(s,cx,y);x.fillStyle=col;x.fillText(s,cx,y)}return film.canvas.toDataURL('image/jpeg',.94)},c),path.join(r[0],name+'.jpg'));await p.close()}}
  else{const W=+r[0],p=await open(W,W*16/9),T0=Date.now();let n=0;const cap=async(t,f)=>{save(await p.evaluate(t=>{film.render(t);return film.canvas.toDataURL('image/jpeg',.96)},t),f);n++};
   if(mode==='stills')for(const t of r.slice(2))await cap(+t,`${r[1]}${(+t).toFixed(2)}.jpg`);
   else{const [,dir,a,z]=r;for(let i=+a;i<+z;i++){const f=`${dir}/f${String(i).padStart(5,'0')}.jpg`;if(fs.existsSync(f)&&fs.statSync(f).size>1000)continue;await cap(i/30,f)}}
   console.log(n,'frames',((Date.now()-T0)/Math.max(1,n)).toFixed(0),'ms each')}}catch(e){bad=1;console.log('ERR',e.message)}
 await b.close();sv.close();process.exitCode=bad});
