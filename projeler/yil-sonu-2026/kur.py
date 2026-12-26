"""zaman.json + sahne metinleri → index.html"""
import json,os; H=os.path.dirname(os.path.abspath(__file__)); Z=json.load(open(H+'/zaman.json')); C=Z['cumle']; SC=Z['sahne']+[Z['sure']]; o=[]
def at(i,t): return f'{t-SC[i]:.2f}'
def W(i,cls,y,txt,t0,t1=None,size=None,hit=False,out=None,style='',step=None,ses=True):
    n=len(txt.split()); step=step or (min(.28,(t1-t0)/n) if t1 else .11); ts=' '.join(at(i,t0+k*step) for k in range(n)); ys=f'top:{y}px;' + (f'font-size:{size}px;' if size else '')
    kap=f'<div class="kap" data-in="-1" data-out="{at(i,out)}">' if out else '<div class="kap">'
    o.append(f'{kap}<div class="t {cls}" style="{ys}{style}" data-w="{ts}"{" data-hit" if hit else ""}{"" if ses else " data-sessiz"}>{txt}</div></div>')
def sec(i,cls): o.append(('</div></div></section>' if i else '')+f'<section class="s {cls}" data-d="{SC[i+1]-SC[i]:.3f}" data-tr="cut"><div class="mv"><div class="cam">'+('' if i==8 else f'<img class="marka" src="media/logo/bktechin.svg">'))
c=lambda k:C[k][0]; b=lambda k:C[k][1]
# 1
sec(0,'koyu'); W(0,'lg',1500,'365 Gün',c('0_0')+.1,size=170,hit=True,out=c('0_1')-.3)
W(0,'lg',215,'10',c('0_1'),size=280,hit=True,out=c('0_2')-.2); W(0,'sm',480,'Marka ve Hekim',c('0_1')+.35,b('0_1')-.2,size=80,out=c('0_2')-.2)
W(0,'sm',800,'Milyonlarca liralık',c('0_2')+.05,c('0_2')+.8,size=92,out=c('0_3')-.15); W(0,'lg',900,'yatırım.',c('0_2')+.85,size=240,hit=True,out=c('0_3')-.15)
W(0,'sm',290,'Tek Bir Vizyon:',c('0_3')+.9,b('0_3')-.65,size=92); W(0,'lg',395,'Büyüme',b('0_3')-.55,size=250,hit=True)
# 2
sec(1,'acik'); W(1,'sm',1235,'2026',c('1_0')+.1,size=70); o.append(f'<div class="t lg say" style="top:1315px;font-size:152px" data-in="{at(1,c("1_0")+.5)}" data-a="word" id="s1">0 ₺</div>')
W(1,'sm',1490,'Toplam Yönetilen Reklam Bütçesi',b('1_0')-1.7,b('1_0')-.3,size=58); W(1,'sm',1590,'1 küp = 1 milyon ₺',c('1_0')+1.2,size=36,style='opacity:.6;',ses=False)
# 3
sec(2,'koyu'); sp=c('2_1')+.42*(b('2_1')-c('2_1')); W(2,'lg',300,'1 ₺',c('2_0')+.5,size=300,hit=True,out=sp-.35); W(2,'sm',590,'Reklam Yatırımı',c('2_0')+1.4,size=80,out=sp-.35)
l=b('2_0')-c('2_0'); W(2,'sm',1440,'Önemli olan ne kadar bütçe değil,',c('2_0')+.28*l,c('2_0')+.58*l,size=60,out=sp-.35); W(2,'lg',1520,'ne kadar değer.',c('2_0')+.72*l,c('2_0')+.95*l,size=112,hit=True,out=sp-.35)
L='text-align:left;left:80px;'; W(2,'lg',300,'20x',sp+.35,size=370,hit=True,style=L); W(2,'lg',640,'ROAS',sp+.7,size=150,style=L); W(2,'sm',800,'Ortalama',sp+1.0,size=56,style=L,ses=False); W(2,'sm',862,'Reklam Getirisi',sp+1.1,size=56,style=L,ses=False)
W(2,'lg',1050,'20 ₺',sp+1.8,size=120,style=L); W(2,'sm',1172,'Tedavi Satışı',sp+2.0,size=56,style=L,ses=False)
W(2,'lg',1430,'1 ₺',sp+.1,size=90,style=L); W(2,'sm',1524,'Reklam Yatırımı',sp+.2,size=44,style=L,ses=False)
# 4
sec(3,'koyu'); W(3,'sm',262,'2026 Tahmini Tedavi Satış Hacmi',c('3_0')+.3,c('3_0')+1.8,size=58); o.append(f'<div class="t lg say" style="top:345px;font-size:142px" data-in="{at(3,c("3_0")+1.0)}" data-a="word" id="s2">0 ₺</div>')
W(3,'sm',520,"1 Milyar TL'ye",b('3_0')-2.2,size=62); W(3,'lg',592,'Yaklaşan Satış Hacmi',b('3_0')-1.8,size=70,ses=False)
# 5
M=[('hosfinder','Hosfinder'),('dentadent','Dentadent Diş Hastanesi'),('cellavia','Cellavia'),('clvhair','Clvhair'),('melsadent','Melsadent'),('toprak','Toprak Diş'),('sengel','Şengel Klinik'),('koray','Koray Diş Kliniği'),(None,'Dentatalar'),(None,'Diş Hekimi Ayşe Gözde Karakaya')]
def ic(k,ad): return f'<img src="media/logo/{k}.png">' if k else (f'<b class="tip">Dentatalar</b>' if ad=='Dentatalar' else '<b class="tip kisi"><i>Diş Hekimi</i>Ayşe Gözde<br>Karakaya</b>')
sec(4,'acik'); g=c('4_1')-.1; t0=c('4_0')+.35; st=(g-.15-t0)/10
W(4,'sm',250,'Bize Güvenen',c('4_0')-.05,size=76); W(4,'lg',330,'Markalar',c('4_0')+.2,size=170,hit=True)
o.append(f'<div class="sah" data-in="{at(4,t0-.4)}" data-a="pop" data-dur=".5" data-out="{at(4,g)}"><div id="kup">'+''.join(f'<div class="yuz" style="transform:rotateY({f*90}deg) translateZ(330px)">'+''.join(f'<div class="ic" data-k="{k}">{ic(*M[k])}</div>' for k in range(10) if k%4==f)+'</div>' for f in range(4))+'</div></div>')
for k,(_,ad) in enumerate(M): o.append(f'<div class="kap" data-in="-1" data-out="{at(4,min(t0+(k+1)*st-.12,g))}"><div class="t sm" style="top:1480px;font-size:{52 if len(ad)<26 else 45}px;font-weight:500" data-in="{at(4,t0+k*st)}" data-a="word" data-dur=".18" data-cue="tick@{at(4,t0+k*st)}">{ad}</div></div>')
for k,(q,ad) in enumerate(M): o.append(f'<div class="kart" style="left:{80+k%2*470}px;top:{560+k//2*212}px" data-in="{at(4,g+.1+k*.07)}" data-a="card" data-cue="pop@{at(4,g+.1+k*.07)}">{ic(q,ad)}</div>')
# 6
sec(5,'koyu'); a0,b0=C['5_0']; ln=b0-a0
o.append(f'<div class="kap" data-in="-1" data-out="{at(5,c("5_1")-.2)}"><div class="t sm" style="top:1000px;font-size:76px" data-w="{at(5,a0+.35*ln)}">Yalnızca bir</div><div class="t lg" style="top:1085px;font-size:118px"><span style="position:relative;display:inline-block" data-strike="{at(5,b0-.45)}"><span class="w" data-in="{at(5,a0+.5*ln)}" data-a="word">reklam ajansı</span></span></div><div class="t sm" style="top:1225px;font-size:76px" data-w="{at(5,b0-.3)}">değil.</div></div>')
nx=[c('5_2'),c('5_3'),c('5_4'),c('5_5'),b('5_5')+.05]
for k,(x,y) in enumerate([('Markalar','inşa ettik.'),('İçerikler','ürettik.'),('Dijital deneyimler','tasarladık.'),('Satış altyapıları','geliştirdik.'),('Yapay zekâ','entegre ettik.')]):
    s=f'5_{k+1}'; e=nx[k]-.16; W(5,'lg',300,x,c(s),size={0:200,1:200,2:122,3:128,4:190}[k],hit=True,out=e); W(5,'sm',520 if k in(0,1,4) else 460,y,c(s)+(.55 if k<4 else 2.0),size=84,out=e)
HZ=['Sosyal Medya Yönetimi','İçerik Stratejisi','Video ve Fotoğraf Prodüksiyonu','Grafik Tasarım','Meta Ads','Google Ads','SEO','Web Sitesi ve Landing Page','CRM Sistemleri','WhatsApp Satış Sistemleri','Yapay Zekâ Otomasyonları','Analiz ve Raporlama']
e=Z['hizmet_t'][-1]-.1
o.append(f'<div class="kap" data-in="-1" data-out="{at(5,e)}">'+''.join(f'<div class="t hz" style="top:{802+k*56}px" data-in="{at(5,Z["hizmet_t"][k])}" data-a="word" data-cue="tick@{at(5,Z["hizmet_t"][k])}">{h}</div>' for k,h in enumerate(HZ))+'</div>')
o.append(f'<img src="media/logo/bktechin.svg" style="left:400px;top:830px;width:280px" data-in="{at(5,e+.2)}" data-a="word">'); W(5,'lg',975,'360°',e+.3,size=270,hit=True); W(5,'sm',1255,'Growth System',e+.6,size=86)
# 7
sec(6,'acik'); q=c('6_1')-.2; W(6,'lg',205,'8',c('6_0')+.35,size=300,hit=True,out=q); W(6,'sm',490,'Aktif Klinik İş Birliği',c('6_0')+.7,size=76,out=q); W(6,'sm',1700,'10 Marka ve Hekim',c('6_0')+2.0,size=56,out=q)
l=b('6_1')-c('6_1'); W(6,'lg',1200,'Güven',c('6_1')+.60*l,size=158,hit=True); W(6,'sm',330,'Uzun Vadeli İş Ortaklıkları',c('6_1')+.76*l,size=80); W(6,'lg',440,'Sürdürülebilir Büyüme',c('6_1')+.9*l,size=92)
# 8
sec(7,'koyu'); W(7,'sm',1530,'Neler yapabileceğimizi gösterdik.',c('7_0')+1.0,b('7_0')-.2,size=58,out=c('7_1')-.2); W(7,'sm',1530,'Sınırlarımızı yeniden belirliyoruz.',c('7_1')+1.0,b('7_1')-.4,size=58,out=c('7_2')-.25)
q=c('7_2'); l=b('7_2')-q; W(7,'lg',236,'2027',q,size=176,hit=True)
for k,(h,f) in enumerate([('Daha Güçlü Markalar',0),('Daha Kaliteli Hasta Kazanımı',.27),('Daha Güçlü Satış Sistemleri',.6),('Sürdürülebilir Büyüme',.85)]): W(7,'lg',[452,745,1034,1306][k],h,q+f*l,size=58,style='text-align:left;left:78px;')
# 9
sec(8,'koyu'); x=c('8_0c'); y=c('8_1'); W(8,'sm',1180,"2027'de Büyüyen Kliniklerden",c('8_0a')+.2,c('8_0a')+1.7,size=66,out=x-.25); W(8,'lg',1262,'Biri Siz Olun.',c('8_0a')+2.0,size=132,hit=True,out=x-.25)
W(8,'sm',1200,'Geleceğin Güçlü Kliniklerini',x-.1,size=66,out=y-.15); W(8,'lg',1282,'Birlikte İnşa Edelim.',x+.4,size=100,out=y-.15)
o.append(f'<img src="media/logo/bktechin-yazi.svg" style="left:265px;top:1090px;width:550px" data-in="{at(8,y)}" data-a="word" data-dur=".5" data-cue="hit@{at(8,y)}">'); W(8,'sm',1375,'Sağlık sektöründe yeni nesil büyüme ortağınız.',c('8_2'),b('8_2')-.3,size=46)
o.append(f'<div class="t" style="top:1480px" data-in="{at(8,b("8_2")-.2)}" data-a="pop" data-cue="pop@{at(8,b("8_2")-.2)}"><span class="url">bktechin.com</span></div></div></div></section>')
import sahne
ek=[]
for i,(t,d,h,s,*_ ) in enumerate(sahne.KF):
    if d+s<.9 and i not in(17,): continue
    n=int(9*(d*.5+s)); ek+=[[round(max(0,t)+d*.45+(s+d*.3)*k/max(1,n),3),'kup'] for k in range(n)]; ek.append([round(max(.1,t+.1),3),'whoosh'])
ek+=[[round(sahne.TK+.42,3),'snap'],[round(sp,3),'open']]
html=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>BKTECHIN 2026</title><link rel="stylesheet" href="../../engine/film.css"><style>
:root{{--vurgu:#8a0f2e;--murekkep:#4a0617}}#fon{{position:absolute;inset:0;width:1080px;height:1920px}}.s{{background:none}}.koyu{{color:#fff}}.acik{{color:var(--murekkep)}}.koyu .t{{text-shadow:0 4px 40px rgba(30,0,8,.45)}}
.kap{{inset:0}}.kap>*{{position:absolute}}.marka{{left:440px;top:112px;width:200px}}.acik .marka{{filter:brightness(0) saturate(1) invert(8%) sepia(80%) saturate(4500%) hue-rotate(335deg) brightness(80%)}}.say{{font-variant-numeric:tabular-nums}}
.hz{{font-weight:500;font-size:38px;letter-spacing:-.03em}}.strike{{background:#ff3d63;box-shadow:0 0 30px rgba(255,40,90,.6)}}.url{{display:inline-block;background:#fff;color:#7a0c26;font-weight:800;font-size:66px;letter-spacing:-.05em;padding:24px 56px 30px;border-radius:70px;text-shadow:none}}
.sah{{left:210px;top:720px;width:660px;height:660px;perspective:1900px}}#kup{{position:absolute;inset:0;transform-style:preserve-3d}}.yuz{{position:absolute;inset:0;background:#fff;border-radius:44px;backface-visibility:hidden;box-shadow:inset 0 0 0 2px #eadfe0,inset 0 -50px 90px rgba(110,8,32,.06)}}.ic{{position:absolute;inset:0;display:flex;align-items:center;justify-content:center}}.ic img{{width:80%;max-height:60%;object-fit:contain}}
.kart{{width:450px;height:192px;background:#fff;border-radius:34px;display:flex;align-items:center;justify-content:center;box-shadow:0 24px 50px rgba(74,6,23,.16),inset 0 0 0 2px #f0e6e7}}.kart img{{max-width:76%;max-height:68%}}.tip{{font-weight:800;font-size:96px;letter-spacing:-.055em;color:#4a0617;text-align:center;line-height:1}}.kisi{{font-size:78px}}.tip i{{display:block;font-style:normal;font-weight:300;font-size:.55em;letter-spacing:-.03em;margin-bottom:.2em}}.kart .tip{{font-size:56px}}.kart .kisi{{font-size:42px}}
.vig{{background:radial-gradient(ellipse 85% 75% at 50% 50%,transparent 60%,rgba(20,0,6,.22))}}</style></head><body><img id="fon">
{"".join(o)}<div class="vig"></div><script>
window.SUREKLI=1;window.EK_CUES={json.dumps(ek)};const C=(x)=>Math.min(1,Math.max(0,x)),F=n=>Math.round(n).toLocaleString('de-DE')+' ₺',io=x=>x<.5?2*x*x:1-(-2*x+2)**2/2;
const fon=document.getElementById('fon'),kup=document.getElementById('kup'),ics=[...document.querySelectorAll('.ic')],T0={t0:.3f},ST={st:.4f};
window.onFrame=(i,u,s,t)=>{{if(i==1)s1.textContent=F(48.5e6*C((t-{c("1_0")+.75:.2f})/3.35));if(i==3)s2.textContent=F(970e6*io(C((t-{c("3_0")+.6:.2f})/3.9)));
 if(i==4){{const x=Math.max(0,(t-T0)/ST),k=Math.min(9,Math.floor(x)),f=Math.min(9,k+1),p=C((x-k-.55)/.45),e=k==9?0:(p<.5?4*p**3:1-(-2*p+2)**3/2),a=k+e;kup.style.transform=`translateZ(-330px) rotateX(${{-7+3*Math.sin(t)}}deg) rotateY(${{-a*90+5*Math.sin(t*1.3)}}deg)`;ics.forEach(q=>q.style.visibility=Math.abs(+q.dataset.k-a)<1.6?'visible':'hidden')}}
 const n=String(Math.min({int(Z['sure']*30)-1},Math.round(t*30))).padStart(4,'0'),src=`${{window.FON||'media/fon'}}/${{n}}.jpg`;if(fon.getAttribute('src')!==src){{fon.src=src;return fon.decode().catch(()=>{{}})}}}}
</script><script src="../../engine/film.js"></script></body></html>'''
open(H+'/index.html','w').write(html); json.dump(dict(drop=c('5_1'),sakin=[[c('2_0')-.3,sp-.1],[c('6_1')-.2,b('6_1')],[c('8_0a')-.3,x-.1]]),open(H+'/muzik.json','w'))
