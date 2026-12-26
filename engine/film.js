/* BKTECHIN FILM motoru: render(t) her kareyi matematikle üretir (kare atlamaz).
 <section class="s paper|ink|color" data-d="süre" data-tr="up|down|left|right|cut">  .mv > .bg + .cam > katmanlar
 Katman: data-in(sahne sn) data-a(anim) data-dur data-out data-z(derinlik; 1=normal, >1 kameraya yakın)
 Metin:  <div class="t" data-w="0.1 0.3">iki kelime</div>  → kelime başına zaman (seslendirmeyle eşlenir). data-hit = vurgu sesi
 Dizi:   <img data-seq="media/implant" data-n="140" data-in="0">   Üstü çizme: data-strike="sn"  Yazma: data-type="sn hız" */
(()=>{const Q=(s,r=document)=>[...r.querySelectorAll(s)],C=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
const out=x=>1-(1-x)**4,inn=x=>x**3,io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2,spring=x=>x>=1?1:1-Math.exp(-7*x)*Math.cos(9*x);
document.body.insertAdjacentHTML('beforeend','<svg width="0" height="0" style="position:absolute"><filter id="smear" x="0" y="-10%" width="100%" height="120%"><feGaussianBlur id="sg" stdDeviation="0 0" edgeMode="duplicate"/></filter><filter id="smear2" x="0" y="-10%" width="100%" height="120%"><feGaussianBlur id="sg2" stdDeviation="0 0" edgeMode="duplicate"/></filter></svg>');
const V=[],cues=[];let T=0;const OUT=.17,IN=.42;
Q('.s').forEach(s=>{const d=+s.dataset.d,o={s,a:T,b:T+=d,tr:s.dataset.tr||'up',mv:s.querySelector('.mv'),cam:s.querySelector('.cam')};
 Q('[data-w]',s).forEach(e=>{const ws=e.dataset.w.split(' ').map(Number);let i=0;const x=e.innerHTML;e.innerHTML=x.split(/(\s+)/).map(p=>p.trim()?`<span class="w" data-in="${ws[Math.min(i,ws.length-1)]+Math.max(0,i++-ws.length+1)*.1}" data-a="word">${p}</span>`:' ').join('');
  if(e.dataset.sessiz===undefined)cues.push([o.a+ws[0],e.dataset.hit!==undefined?'hit':'tick'])});
 Q('[data-cue]',s).forEach(e=>e.dataset.cue.split(',').forEach(c=>{const[k,t]=c.split('@');cues.push([o.a+ +t,k])}));
 Q('[data-strike]',s).forEach(e=>{e.insertAdjacentHTML('beforeend','<b class="strike"></b>');cues.push([o.a+ +e.dataset.strike,'strike'])});
 Q('[data-type]',s).forEach(e=>{e.dataset.txt=e.textContent;const[a,v]=e.dataset.type.split(' ').map(Number);[...e.textContent].forEach((c,i)=>c!==' '&&cues.push([o.a+a+i/v,'key']))});
 o.els=Q('[data-in]:not([data-seq])',s).map(e=>({e,bf:(f=>f==='none'?'':f)(getComputedStyle(e).filter),bt:e.dataset.t||'',cam:e.parentElement===o.cam}));
 o.lay=[...o.cam.children].map(e=>({e,z:+(e.dataset.z||1)}));V.push(o)});
if(!window.SUREKLI)V.slice(1).forEach(o=>cues.push([o.a,o.tr==='cut'?'cut':'whoosh']));
window.DURATION=T;window.CUES=cues.concat(window.EK_CUES||[]).sort((a,b)=>a[0]-b[0]);
const H={up:[0,-1920],down:[0,1920],left:[-1080,0],right:[1080,0]};
window.render=async t=>{const wait=[];V.forEach((o,i)=>{const nx=V[i+1],vis=t>=o.a-1e-6&&(t<o.b-1e-6||!nx);o.s.style.display=vis?'block':'none';if(!vis)return;
 const u=t-o.a,D=o.b-o.a;let m=[0,0],v=0,ax=1;
 if(i&&o.tr!=='cut'&&u<IN){const p=u/IN,k=(1-p)**4;m=H[o.tr].map(x=>-x*.62*k);v=4*(1-p)**3*.62;ax=H[o.tr][1]?1:0}
 if(nx&&nx.tr!=='cut'&&t>o.b-OUT){const p=(t-o.b+OUT)/OUT;m=H[nx.tr].map(x=>x*.6*inn(p));v=3*p*p*.6*1.6;ax=H[nx.tr][1]?1:0}
 const sd=v*62;o.mv.style.transform=`translate(${m[0]}px,${m[1]}px)`;o.mv.style.filter=sd>.8?'url(#smear)':'';
 document.getElementById('sg').setAttribute('stdDeviation',ax?`0 ${sd.toFixed(1)}`:`${sd.toFixed(1)} 0`);
 // kamera: yavaş yaklaşma + derinliğe göre paralaks
 const c=o.s.dataset.cam||'in',g=c==='out'?1-u/D:u/D,px=Math.sin(u*.9)*7;
 o.lay.forEach(l=>{const s=1+g*.045*l.z;l.e.style.scale=s.toFixed(5);l.e.style.translate=`${(px*(l.z-1)).toFixed(2)}px ${(-(g*26)*(l.z-1)).toFixed(2)}px`});
 o.els.forEach(({e,bf,bt})=>{const d=e.dataset,a=d.a||'fade',p=C((u-+d.in)/+(d.dur||({word:.26,rise:.9,sun:.8,pop:.7,drift:.5})[a]||.5)),q=out(p);let op=C(p*2.2),tr='',f=0;
  if(a==='word'){op=C(p*1.4);f=(1-q)*16;tr=`translateY(${(1-q)*18}px) scale(${1.05-.05*q})`}
  if(a==='rise'){f=(1-q)*14;tr=`translateY(${(1-q)*420}px)`;op=C(p*5)}
  if(a==='sun'){tr=`scale(${.2+.8*q})`;op=C(p*8)}
  if(a==='pop'){tr=`scale(${.7+.3*spring(p)})`;op=C(p*5)}
  if(a==='line'){tr=`scaleX(${io(p)})`;op=1}
  if(a==='drift'){tr=`translateX(${-u*+(d.v||40)}px)`;op=p}
  if(a==='card'){tr=`translateY(${(1-q)*90}px) scale(${.94+.06*q})`;op=C(p*2)}
  if(d.out){const r=C((u-+d.out)/.3);op*=1-r;f+=r*12}
  e.style.opacity=(op*+(d.o||1)).toFixed(3);e.style.transform=(bt+' '+tr).trim();e.style.filter=(bf+(f>.1?` blur(${f.toFixed(2)}px)`:'')).trim()});
 Q('[data-strike]',o.s).forEach(e=>e.lastElementChild.style.width=104*io(C((u-+e.dataset.strike)/.28))+'%');
 Q('[data-type]',o.s).forEach(e=>{const[a,sp]=e.dataset.type.split(' ').map(Number);e.textContent=e.dataset.txt.slice(0,Math.max(0,Math.floor((u-a)*sp)+1))});
 Q('[data-seq]',o.s).forEach(e=>{const n=C(Math.floor((u-+e.dataset.in)*30+1e-6),0,e.dataset.n-1),src=`${e.dataset.seq}/${String(n).padStart(4,'0')}.webp`;if(e.getAttribute('src')!==src){e.src=src;wait.push(e.decode().catch(()=>{}))}});
 if(window.onFrame)wait.push(onFrame(i,u,o.s,t))});await Promise.all(wait)};
})();
