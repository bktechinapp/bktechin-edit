const CL=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),eo=x=>1-(1-x)**4,io=x=>x<.5?4*x**3:1-(-2*x+2)**3/2,F=n=>Math.round(n).toLocaleString('de-DE')+' ₺',$=(s,r=document)=>[...r.querySelectorAll(s)],N=s=>s.split(',').map(Number),yay=p=>p<=0?0:p>=1?1:1-Math.exp(-6.2*p)*Math.cos(8.5*p)*(1-p);
const PP=$('.sah').map(e=>[e,...N(e.dataset.p)]);
window.hazir=(async()=>{document.querySelector('.s').style.display='block';await Promise.all(['500 90px PF','300 90px ID','500 90px ID','800 90px ID'].map(f=>document.fonts.load(f,'Bğışö₺İ')));await document.fonts.ready;
 $('.blk .l').forEach(e=>{const r=document.createRange();r.selectNodeContents(e);const g=Math.max(e.scrollWidth>1081?e.scrollWidth:0,r.getBoundingClientRect().width);if(g>930)e.style.fontSize=(parseFloat(e.style.fontSize)*930/g).toFixed(2)+'px'})})();
window.onFrame=(i,u,s,t)=>{const W=[];for(const l of cm.children){l.style.scale='';l.style.translate=''}
 PP.forEach(([e,a,b])=>{const v=t>=a-1e-6&&t<b-1e-6;e.style.display=v?'':'none';if(!v)return;const p=CL((t-a)/.22);
  if(e.dataset.wipe=='1'&&p<1){const y=2350*(1-io(p));e.style.clipPath=`polygon(0 ${y}px,1080px ${y-430}px,1080px 1920px,0 1920px)`}else e.style.clipPath='';
  $('.k',e).forEach(k=>{const[t0,x,y,r,sc,d,dx,dy,dr,ds,wb]=N(k.dataset.k),q=yay((t-t0)/d),m=1-q,h=Math.max(0,t-t0),st=Math.floor(h*8),w=wb*[0,1,-.6,.8,-1,.3][st%6];k.style.visibility=t<t0?'hidden':'';k.style.transform=`translate(${(x*m+dx*h).toFixed(2)}px,${(y*m+dy*h).toFixed(2)}px) rotate(${(r*m+dr*h+w).toFixed(3)}deg) scale(${(sc+(1-sc)*q+ds*h).toFixed(5)})`;
   if(k.classList.contains('kalem')){const z=CL(h/.85);k.style.transform+=` translate(${(Math.sin(z*11)*150*(1-z*.3)).toFixed(1)}px,${(Math.sin(z*7+1)*-40+z*30).toFixed(1)}px)`}});
  $('[data-dek]',e).forEach(g=>{const[ad,n,t0,sn]=g.dataset.dek.split(',');let j=Math.max(0,Math.floor((t-t0)*12+1e-6));if(+sn)j=Math.min(j,n-1);else{j%=2*n-2||1;if(j>=n)j=2*n-2-j}const q=`media/dek/${ad}/${String(j).padStart(4,'0')}.webp`;if(g.getAttribute('src')!==q){g.src=q;W.push(g.decode().catch(()=>{}))}});
  $('[data-ciz]',e).forEach(c=>{const[a,d]=N(c.dataset.ciz),q=io(CL((t-a)/d));c.style.strokeDasharray='1 1.1';c.style.strokeDashoffset=1-q;c.style.visibility=q>0?'':'hidden'});
  $('[data-ac]',e).forEach(c=>{const[a,d]=N(c.dataset.ac);c.style.clipPath=`inset(0 ${(100-100*io(CL((t-a)/d))).toFixed(2)}% 0 0)`});
  $('[data-tik]',e).forEach(c=>c.style.opacity=CL((t-c.dataset.tik)/.08));
  $('[data-pop]',e).forEach(c=>c.style.transform=`scale(${yay((t-c.dataset.pop)/.5).toFixed(4)})`);
  $('[data-say]',e).forEach(c=>{const[v,a,b]=N(c.dataset.say);c.textContent=F(v*eo(CL((t-a)/(b-a))))});
  $('[data-sut]',e).forEach(c=>{const[a,h]=N(c.dataset.sut);c.style.height=(h*yay((t-a)/1.1)).toFixed(1)+'px'});
  $('[data-sikke]',e).forEach(c=>{const[a,rx,ry,d,h]=N(c.dataset.sikke),z=t-a,q=eo(CL(z/d)),k=rx||ry>0&&rx!==0;c.style.visibility=z<0?'hidden':'';const sx=Math.cos((1-CL(z/(d*1.6)))**2*9+(k?z*3+h:0))||.01;c.firstElementChild.style.transform=sx<0?'scaleX(-1)':'';const X=k?rx*q+rx*.05*z:0,Y=k?ry*q+60*z*z:ry*(1-yay(z/d));c.style.transform=`translate(${X.toFixed(1)}px,${Y.toFixed(1)}px) rotate(${(12*Math.sin(h+z*2)).toFixed(2)}deg) scaleX(${sx.toFixed(4)})`});
  $('[data-flas]',e).forEach(c=>c.style.opacity=Math.max(...N(c.dataset.flas).map(a=>t<a?0:.85*Math.exp(-(t-a)*16))));
  $('[data-sure]',e).forEach(c=>c.textContent='00:'+String(Math.floor((t-a)*30)%100).padStart(2,'0'));
  $('[data-kay]',e).forEach(c=>c.style.transform=`translateY(${-330*io(CL((t-c.dataset.kay)/.9))}px)`);
  $('[data-rol]',e).forEach(c=>c.style.transform=`translateY(${-50*io(CL((t-c.dataset.rol)/.32))}%)`);
  $('[data-ag]',e).forEach(c=>{const[a,b]=N(c.dataset.ag),q=yay((t-b)/.8),L=$('.hzm',c),n=L.length,P=[],D=[];
   L.forEach((l,j)=>{const y=[270,410,550,1290,1430,1570][j>>1]+Math.sin(t*1.7+j)*9+(j%2?34:0),x=(j%2?800:285)+Math.cos(t*1.3+j*2)*11;l.style.visibility=q>0?'':'hidden';l.style.transform=`translate(${(540+(x-540)*q).toFixed(1)}px,${(900+(y-900)*q).toFixed(1)}px) translate(-50%,-50%) scale(${CL(q,0,1.2).toFixed(3)})`;P.push([540+(x-540)*q,900+(y-900)*q])});
   for(let j=0;j<46;j++){const g=j*2.39996,r=140+j*15.5,k=eo(CL((t-a-j*.008)/.6));D.push([540+Math.cos(g+(t-a)*.13)*r*.78*k,900+Math.sin(g+(t-a)*.13)*r*1.12*k])}
   let h='';for(let x=0;x<D.length;x++)for(let y=x+1;y<D.length;y++){const d=Math.hypot(D[x][0]-D[y][0],D[x][1]-D[y][1]);if(d<205)h+=`<path d="M${D[x].map(v=>v.toFixed(1))}L${D[y].map(v=>v.toFixed(1))}" stroke="#ff9fb2" stroke-width="3.4" stroke-opacity="${(1.1*(1-d/205)*(q>0?.55:1)).toFixed(3)}"/>`}
   D.forEach((p,j)=>h+=`<circle cx="${p[0].toFixed(1)}" cy="${p[1].toFixed(1)}" r="${(5+4*Math.sin(t*6+j)).toFixed(1)}" fill="#fff" fill-opacity="${q>0?.45:.95}"/>`);if(q>0)P.forEach(p=>h+=`<path d="M540,900L${p.map(v=>v.toFixed(1))}" stroke="#fff" stroke-opacity=".22" stroke-width="3"/>`);c.firstElementChild.innerHTML=h})});
 return Promise.all(W)};
