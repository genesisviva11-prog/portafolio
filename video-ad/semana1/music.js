// Genera música + SFX sincronizados (WAV estéreo 44.1k) sin samples externos
const fs=require("fs");const SR=44100,DUR=JSON.parse(fs.readFileSync(process.argv[2])).DUR,N=SR*DUR|0;
const L=new Float32Array(N),R=new Float32Array(N);
let seed=1;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647*2-1};
const add=(i,v,pan=0)=>{if(i>=0&&i<N){L[i]+=v*(1-Math.max(0,pan));R[i]+=v*(1+Math.min(0,pan));}};
function kick(t,g=.9){const s=t*SR|0;let ph=0;for(let i=0;i<SR*.45;i++){const x=i/SR;const f=45+110*Math.exp(-x*28);ph+=2*Math.PI*f/SR;add(s+i,Math.sin(ph)*Math.exp(-x*7)*g)}}
function hat(t,g=.12,pan=.3){const s=t*SR|0;let p=0;for(let i=0;i<SR*.05;i++){const n=rnd();const h=n-p;p=n;add(s+i,h*Math.exp(-i/SR*90)*g,pan)}}
function clap(t,g=.35){const s=t*SR|0;let lp=0;for(let i=0;i<SR*.22;i++){const x=i/SR;const n=rnd();lp+=.5*(n-lp);const env=(Math.exp(-x*25)+.6*Math.exp(-((x-.012)**2)*4e5)+.5*Math.exp(-((x-.024)**2)*4e5));add(s+i,(n-lp)*env*g,(i%2?.15:-.15))}}
function bass(t,f,len,g=.32){const s=t*SR|0;let ph=0;for(let i=0;i<SR*len;i++){const x=i/SR;ph+=2*Math.PI*f/SR;const env=Math.min(1,x*80)*Math.exp(-x*2.2)*Math.min(1,(len-x)*30);add(s+i,(Math.sin(ph)+.3*Math.sin(ph*2))*env*g)}}
function whoosh(tEnd,len=.55,g=.35){const s=(tEnd-len)*SR|0;let lp=0;for(let i=0;i<SR*(len+.25);i++){const x=i/SR;const p=x/len;const env=p<1?Math.pow(p,2.2):Math.exp(-(x-len)*14);const a=.02+.5*Math.min(1,p);const n=rnd();lp+=a*(n-lp);add(s+i,lp*env*g,Math.sin(p*3)*.6)}}
function impact(t,g=.8){kick(t,1);const s=t*SR|0;let lp=0;for(let i=0;i<SR*1.4;i++){const x=i/SR;const n=rnd();lp+=.08*(n-lp);add(s+i,lp*Math.exp(-x*3)*g*1.5);add(s+i,Math.sin(2*Math.PI*36*x)*Math.exp(-x*2.5)*g*.6)}}
function blip(t,f=880,g=.18,pan=0){const s=t*SR|0;for(let i=0;i<SR*.09;i++){const x=i/SR;add(s+i,Math.sin(2*Math.PI*(f+f*.6*Math.exp(-x*60))*x)*Math.exp(-x*40)*g,pan)}}
function riser(t0,t1,g=.25){const s=t0*SR|0,n=(t1-t0)*SR|0;let ph=0,lp=0;for(let i=0;i<n;i++){const p=i/n;ph+=2*Math.PI*(200+1800*p*p)/SR;const nn=rnd();lp+=(.05+.6*p)*(nn-lp);add(s+i,(Math.sin(ph)*.25+lp)*p*p*g)}}
// --- configurable: node music.js cfg.json ---
const C=JSON.parse(fs.readFileSync(process.argv[2]));
const B=.5, notes=[55,55,43.65,49];
const silent=t=>(C.silent||[]).some(([a,b])=>t>a&&t<b)||t>DUR-.7;
for(let t=C.start||1.0;t<DUR-.5;t+=B){ if(silent(t))continue; const beat=Math.round((t-1)/B);
  kick(t,.75); if(beat%2===1)clap(t,.28); hat(t+B/2,.1,.35); hat(t+B*.75,.05,-.35);
  if(beat%2===0) bass(t+B/2, notes[Math.floor(beat/8)%4], .42); }
riser(0,1.0,.18);
(C.whoosh||[]).forEach(t=>whoosh(t,.45,.26));
(C.impact||[]).forEach(t=>impact(t,.75));
(C.risers||[]).forEach(([a,b,g])=>riser(a,b,g||.22));
(C.blips||[]).forEach(([t,f,g,pan])=>blip(t,f||1100,g||.14,pan||0));
let pk=0;for(let i=0;i<N;i++){const t=i/SR;const fo=Math.min(1,t/.05)*Math.min(1,(DUR-t)/.8);L[i]=Math.tanh(L[i]*.9)*fo;R[i]=Math.tanh(R[i]*.9)*fo;pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]))}
const g=.89/pk;const buf=Buffer.alloc(44+N*4);
buf.write('RIFF',0);buf.writeUInt32LE(36+N*4,4);buf.write('WAVEfmt ',8);buf.writeUInt32LE(16,16);buf.writeUInt16LE(1,20);buf.writeUInt16LE(2,22);buf.writeUInt32LE(SR,24);buf.writeUInt32LE(SR*4,28);buf.writeUInt16LE(4,32);buf.writeUInt16LE(16,34);buf.write('data',36);buf.writeUInt32LE(N*4,40);
for(let i=0;i<N;i++){buf.writeInt16LE(Math.round(L[i]*g*32767),44+i*4);buf.writeInt16LE(Math.round(R[i]*g*32767),46+i*4)}
fs.writeFileSync(C.out,buf);console.log('ok',C.out);
