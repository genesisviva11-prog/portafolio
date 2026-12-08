// Motor de animación compartido (semana 1). Cada video define window.V antes de cargar este archivo.
if(/naranja/.test(location.search)) document.body.classList.add('naranja');
const V=window.V; const DUR=V.DUR; window.DUR=DUR;
const clamp=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const lerp=(a,b,p)=>a+(b-a)*p;
const E={lin:x=>x,out3:x=>1-Math.pow(1-x,3),outExpo:x=>x===1?1:1-Math.pow(2,-10*x),
  inOutExpo:x=>x===0?0:x===1?1:x<.5?Math.pow(2,20*x-10)/2:(2-Math.pow(2,-20*x+10))/2,
  inOut3:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2,
  outBack:x=>{const c1=1.9,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}};
const K=496/430;
const phoneWorld=(ph,x,y)=>[ph[0]+ph[2]+12+x*K, ph[1]+ph[3]+12+y*K];
const $=id=>document.getElementById(id);
const CAM=V.CAM;
function cam(t){let i=0; while(i<CAM.length-1&&t>CAM[i+1][0]) i++;
  const a=CAM[i], b=CAM[Math.min(i+1,CAM.length-1)];
  if(t<=a[0]||a===b) return a.slice(1,6);
  const p=E[b[6]](clamp((t-a[0])/(b[0]-a[0]))); return [1,2,3,4,5].map(k=>a[k]+(b[k]-a[k])*p);}
function shake(t){let x=0,y=0,r=0; for(const [t0,a] of (V.SHAKE||[])){const d=t-t0; if(d<0||d>.5) continue; const k=a*Math.exp(-d*9);
  x+=Math.sin(d*90)*k; y+=Math.cos(d*77)*k; r+=Math.sin(d*60)*k*.04;} return [x,y,r];}
const els=[...document.querySelectorAll('[data-a]')];
const world=$('world'), bg=$('bg');
const prog=(el,t,dd)=>clamp((t-(+el.dataset.t))/(+(el.dataset.d||dd)));
(V.CLONES||[]).forEach(([src,id])=>{const a=$(src);const b=a.cloneNode(true);b.id=id;a.after(b);});
function seek(t){
  const c=cam(t), c2=cam(Math.max(0,t-1/30)), s=shake(t);
  const vel=Math.hypot(c[0]-c2[0],c[1]-c2[1])+Math.abs((c[2]-c2[2])*900);
  const blur=clamp(vel/22,0,14);
  world.style.transform=`translate(${540+s[0]}px,${960+s[1]}px) rotateX(${c[4]}deg) rotateZ(${c[3]+s[2]}deg) scale(${c[2]}) translate(${-c[0]}px,${-c[1]}px)`;
  world.style.filter=blur>.3?`blur(${blur.toFixed(2)}px)`:'none';
  bg.style.transform=`translate(${(-c[0]*.35)%90}px,${(-c[1]*.35)%90}px) rotate(${c[3]*.5}deg)`;
  bg.style.filter=blur>.3?`blur(${(blur*.5).toFixed(2)}px)`:'none';
  for(const el of els){const a=el.dataset.a;
    if(a==='up'){const p=E.outExpo(prog(el,t,.75)); el.style.transform=`translateY(${(1-p)*115}%) skewY(${(1-p)*6}deg)`;}
    else if(a==='wipe'){const p=prog(el,t,.7); const wt=el.querySelector('.wt'), wb=el.querySelector('.wb');
      if(p<.5){const q=E.inOut3(p*2); wb.style.left='0'; wb.style.width=(q*100)+'%'; wt.style.visibility='hidden';}
      else{const q=E.inOut3((p-.5)*2); wb.style.left=(q*100)+'%'; wb.style.width=((1-q)*100)+'%'; wt.style.visibility='visible';}
      if(p===0) wb.style.width='0';}
    else if(a==='hl'){const p=E.inOut3(prog(el,t,.8)); const wb=el.querySelector('.wb'), wt=el.querySelector('.wt'); wb.style.width=`calc(${p*100}% + ${26*p}px)`; wt.style.clipPath=`inset(-20% ${(1-p)*100}% -20% 0)`;}
    else if(a==='pop'){const p=prog(el,t,.45); const q=E.outBack(p); let sc=Math.max(0,q);
      if(el.dataset.out){const po=clamp((t-(+el.dataset.out))/.3); sc*=1-E.out3(po); }
      el.style.transform=`scale(${sc})`; el.style.visibility=sc>0.001?'visible':'hidden';}
    else if(a==='fade'){const p=E.out3(prog(el,t,.5)); let o=p; if(el.dataset.out) o*=1-clamp((t-(+el.dataset.out))/.3); el.style.opacity=o; el.style.transform=`translateY(${(1-p)*60}px)`;}
    else if(a==='grow'){const p=E.outExpo(prog(el,t,.6)); el.style.transform=`scaleX(${p})`; el.style.transformOrigin='0 50%';}
    else if(a==='count'){const p=E.out3(prog(el,t,1)); const f=+(el.dataset.from||0), to=+el.dataset.to; el.textContent=(el.dataset.pre||'')+Math.round(f+(to-f)*p)+(el.dataset.suf||'');}
    else if(a==='type'){const p=prog(el,t,1); const s=el.dataset.text; el.textContent=s.slice(0,Math.round(s.length*p));}
    else if(a==='spin'){el.style.transform=`rotate(${t*14}deg) scale(${1+.04*Math.sin(t*2)})`;}
    else if(a==='strike'){const p=E.inOut3(prog(el,t,.4)); el.style.backgroundSize=`${p*100}% 8px`;}
  }
  for(const [id,a,b] of (V.LAYERS||[])){const el=$(id); const pin=clamp((t-a)/.3), pout=clamp((t-b)/.3);
    el.style.opacity=pin*(1-pout); el.style.transform=`translateX(${(1-E.out3(pin))*60}px)`;}
  for(const [id,x,y,w,h,a,b] of (V.RINGS||[])){const el=$(id); const pin=E.outBack(clamp((t-a)/.35)), pout=clamp((t-b)/.25);
    el.style.left=(x*K)+'px'; el.style.top=(y*K)+'px'; el.style.width=(w*K)+'px'; el.style.height=(h*K)+'px';
    el.style.opacity=t>=a?(1-pout):0; el.style.transform=`scale(${t>=a?1.25-.25*pin:1})`;}
  for(const id in (V.TAPS||{})){const el=$(id); let vis=0,x=0,y=0,sc=1;
    for(const [tt,tx,ty] of V.TAPS[id]){ if(t>tt-.6&&t<tt+.5){vis=1; const p=E.out3(clamp((t-(tt-.6))/.5)); x=lerp(tx+120,tx,p); y=lerp(ty+160,ty,p); if(t>tt&&t<tt+.15) sc=.8;} }
    el.style.opacity=vis; el.style.left=(x*K-14)+'px'; el.style.top=(y*K-6)+'px'; el.style.transform=`scale(${sc})`;}
  for(const id in (V.STEPS||{})){const el=$(id); const sp=el.firstElementChild; const [list,end]=V.STEPS[id]; let cur=null;
    for(const st of list) if(t>=st[0]) cur=st;
    if(cur&&t<end){const p=E.outBack(clamp((t-cur[0])/.4)); sp.innerHTML=(cur[1]?`<b>${cur[1]}</b>`:'')+cur[2]; el.style.opacity=1; el.style.transform=`translateY(${(1-p)*40}px) scale(${.85+.15*p})`;}
    else el.style.opacity=0;}
  for(const [id,a,b] of (V.NOTIF||[])){const el=$(id); const np=E.outBack(clamp((t-a)/.5)); el.style.opacity=(t>a&&t<b)?1:0; el.style.transform=`translateY(${(1-np)*-260}px) scale(${.9+.1*np})`;}
  if(V.ORB){const [id,a,b]=V.ORB; const ob=$(id); const p=E.inOutExpo(clamp((t-a)/.6)); ob.style.width=ob.style.height=(p*2600)+'px'; ob.style.opacity=1-clamp((t-b)/.4);}
  for(const [id,a,b] of (V.GLITCH||[])){const g=$(id);
    if(t>a&&t<b&&((t*30|0)%5<2)){const j=((t*997)%1-.5)*18; g.style.transform=`translateX(${j}px)`; g.style.textShadow=`${j}px 0 rgba(var(--glow),.8),${-j}px 0 rgba(227,154,168,.6)`;}
    else{g.style.transform='';g.style.textShadow='';}}
  for(const [id,a] of (V.CARETS||[])) $(id).style.opacity=(t>a&&((t*2)|0)%2===0)?1:0;
  for(const [id,a] of (V.PULSE||[])){const el=$(id); const pl=t>a?(Math.sin((t-a)*6)*.5+.5):0;
    el.style.boxShadow=`0 0 0 ${pl*22}px rgba(var(--glow),${.45*(1-pl)}),0 20px 70px rgba(var(--glow),.35)`;}
  if(window.toonTick) toonTick(t);
  if(V.extra) V.extra(t,{E,clamp,lerp,K,$});
  let f=0; for(const [t0,a] of (V.FLASH||[])){const d=t-t0; if(d>=0&&d<.35) f=Math.max(f,a*(1-d/.35));}
  $('flash').style.opacity=f;
  const fr=Math.round(t*30), ss=Math.floor(fr/30), ff=fr%30;
  $('tc').textContent=`TC 00:00:${String(ss).padStart(2,'0')}:${String(ff).padStart(2,'0')}`;
  $('prog').style.width=(t/DUR*100)+'%';
  $('rec').style.opacity=((t*2)|0)%2?0.25:1;
  let lab=V.SCN[0][1]; for(const [a,l] of V.SCN) if(t>=a) lab=l; $('scn').textContent=lab;
  grain(t);
}
function fit(){document.querySelectorAll('.fit').forEach(el=>{
  const max=+(el.dataset.maxw||(1080-el.offsetLeft-60));
  const prevW=el.style.width; el.style.width='max-content'; const w=el.offsetWidth; el.style.width=prevW;
  if(w>max){const fs=parseFloat(getComputedStyle(el).fontSize); el.style.fontSize=(fs*max/w)+'px';}});}
window.fit=fit;
const gctx=$('grain').getContext('2d'); const noise=[];
(function(){let seed=7;const rnd=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
  for(let n=0;n<6;n++){const id=gctx.createImageData(540,960);for(let i=0;i<id.data.length;i+=4){const v=rnd()*255;id.data[i]=id.data[i+1]=id.data[i+2]=v;id.data[i+3]=255}noise.push(id)}})();
function grain(t){gctx.putImageData(noise[Math.round(t*30)%6],0,0)}
window.seek=seek; seek(0);
if(!navigator.webdriver){document.fonts.ready.then(()=>{fit();let st=performance.now();(function loop(){seek(((performance.now()-st)/1000)%DUR);requestAnimationFrame(loop)})();});}
// muñequitos: V.TOONS = {id:{ph, talk:[[a,b],...], sleep:[a,b], gone:t, look:[px,py]}}
window.toonTick=function(t){const V=window.V; if(!V.TOONS) return;
  for(const id in V.TOONS){const c=V.TOONS[id]; const el=document.getElementById(id); if(!el) continue;
    const tb=el.querySelector('.tb'), mo=el.querySelector('.mouth'), eyes=el.querySelectorAll('.eye');
    const ph=c.ph||0; const talking=(c.talk||[]).some(([a,b])=>t>a&&t<b);
    const bob=Math.sin(t*(talking?9:4)+ph);
    let sx=1+bob*.03, sy=1-bob*.03, ty=Math.abs(bob)*-(talking?14:8);
    if(c.gone!=null&&t>c.gone){const p=Math.min(1,(t-c.gone)/.3); sx*=1-p; sy*=1-p+.4*p*(1-p);}
    tb.style.transform=`translateY(${ty}px) scale(${sx},${sy})`;
    el.querySelectorAll('.leg').forEach(l=>l.style.opacity=(c.gone!=null&&t>c.gone)?0:1);
    const mh=talking?16+30*Math.abs(Math.sin(t*17+ph)):(c.smile?34:22); mo.style.height=mh+'px';
    mo.style.borderRadius=talking?'40px':'6px 6px 40px 40px';
    const asleep=c.sleep&&t>c.sleep[0]&&t<c.sleep[1];
    const bl=((t+ph)%3.2)<.13; eyes.forEach(e=>{e.style.transform=`scaleY(${asleep?.08:bl?.1:1})`; if(c.look){e.style.setProperty('--px',c.look[0]+'px');e.style.setProperty('--py',c.look[1]+'px');}});
  }};
