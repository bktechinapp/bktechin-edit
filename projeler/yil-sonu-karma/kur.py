"""45 sn karma film: stok video (saydam sahne) + kesme PNG kolaj + motion grafik. python3 kur.py → index.html, kurgu.json, muzik.json"""
import json,os,glob,math; H=os.path.dirname(os.path.abspath(__file__)); C=json.load(open(H+'/zaman.json'))['cumle']; D=45.; o=[]; cue=[]; K=[]; OP=[]; WP=.22
S={'0_0':'Bir yıl','0_1':'On farklı marka ve hekim','0_2':'Milyonlarca liralık yatırım','0_3':'Ve hepsinin arkasında tek bir vizyon büyüme','1_0':'iki bin yirmi altıda yaklaşık kırk sekiz buçuk milyon liralık reklam bütçesi yönettik','2_1':'Her bir lira ortalama yirmi liralık tedavi satışına dönüştü','3_0':'Bu da tahmini dokuz yüz yetmiş milyon liralık tedavi satış hacmi demek','4_0':'Sağlık sektörünün değerli markaları bize güvendi','5_0':'Çünkü biz yalnızca bir reklam ajansı olmadık','6_0':'Bugün sekiz aktif klinik ile büyümeye devam ediyoruz','7_1':'İki bin yirmi yedide ise sınırları yeniden belirliyoruz','8_0c':'Şimdi tanışma zamanı','8_2':'sağlık sektöründe yeni nesil büyüme ortağınız'}
def w(k,f=None):
    a,b=C[k]
    if not f: return a
    assert f in S[k],(k,f); return a+(b-a)*S[k].index(f)/len(S[k])
ks=lambda k,*fr:[w(k,f) for f in fr]
def L(st,tx,sz,t,x=''):
    n=len(tx.split()); ts=t if isinstance(t,list) else [t+j*.08 for j in range(n)]
    return f'<div class="l {dict(s="ser",b="kal",i="inc")[st[0]]}" style="font-size:{sz}px;{x}" data-w="{" ".join("%.3f"%q for q in ts)}"{" data-hit" if "!" in st else " data-sessiz"}>{tx}</div>'
def blk(y,*l,out=99,x=''): return f'<div class="blk" style="top:{y}px;{x}" data-in="-1" data-out="{out:.3f}">{"".join(l)}</div>'
def k(ic,t,x=0,y=0,r=0,s=1,d=.7,dx=0,dy=0,dr=0,ds=0,wob=0,css='',cls=''): return f'<div class="k {cls}" style="{css}" data-k="{t:.3f},{x},{y},{r},{s},{d},{dx},{dy},{dr},{ds},{wob}">{ic}</div>'
def dek(ad,t,W,l,tp,x=0,y=900,r=0,s=1,dy=-14,dr=0,ds=.02,flip=0,wob=.5,cls='',d=.6,son=0):   # hareketli kesme fotoğraf
    n=len(glob.glob(f'{H}/media/dek/{ad}/*.webp')); assert n,ad
    cue.append([t+.06,'kagit']); return k(f'<img data-dek="{ad},{son or n},{t:.3f},{int(son>0)}" style="width:{W}px;display:block{";transform:scaleX(-1)" if flip else ""}">',t,x,y,r,s,d,0,dy,dr,ds,wob,f'left:{l}px;top:{tp}px;transform-origin:50% 60%',cls)
def ciz(p,t,d,c='#fff',sw=8,x=''): return f'<path d="{p}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" pathLength="1" data-ciz="{t:.3f},{d}" {x}/>'
svg=lambda ic,x='': f'<svg class="tam" viewBox="0 0 1080 1920" style="{x}">{ic}</svg>'
def sah(cls,t0,t1,*ic,wipe=1):
    o.append(f'<div class="sah {cls}" data-p="{t0:.3f},{t1+(WP if t1<D-.1 else 0):.3f}" data-wipe="{wipe}"><div class="ic">{"".join(ic)}</div></div>'); OP.append([t0+(WP if wipe else 0)+.02,t1]); cue.append([t0+.05,'whoosh' if wipe else 'kesme'])
def vid(t0,t1,yuva,*ic):   # stok video üstüne saydam katman
    if o and OP and abs(OP[-1][1]-t0)<1e-6: o[-1]=o[-1].replace(f',{t0+WP:.3f}"',f',{t0:.3f}"',1)   # videoya geçiş: sert kesme
    K.append([t0,yuva]); o.append(f'<div class="sah vd" data-p="{t0:.3f},{t1:.3f}">{"".join(ic)}</div>'); cue.append([t0,'kesme'])
NOK='<div class="nok" style="%s"></div>'; B='#7a0c26'
DIS="M0,-150 C-60,-205 -165,-190 -175,-85 C-182,-10 -135,40 -122,110 C-108,190 -100,262 -62,262 C-22,262 -40,120 0,120 C40,120 22,262 62,262 C100,262 108,190 122,110 C135,40 182,-10 175,-85 C165,-190 60,-205 0,-150 Z"
def para(t,x,y,b,d,rx,ry,h=0): return f'<div class="sikke" style="left:{x}px;top:{y}px;width:{b}px;height:{b}px;font-size:{b*.6:.0f}px" data-sikke="{t:.3f},{rx},{ry},{d},{h}"><b>₺</b></div>'
# 1 — Bir yıl: video + 365 günlük halka
t1=w('0_1')-.08; t2=w('0_2')-.07; t3=w('0_3')-.06; t4=w('0_3','büyüme')-.06; t5=C['1_0'][0]-.12
tik=''.join(f'<path d="M{540+470*math.sin(a):.1f},{930-470*math.cos(a):.1f} L{540+(500 if j%5 else 525)*math.sin(a):.1f},{930-(500 if j%5 else 525)*math.cos(a):.1f}" stroke="#fff" stroke-width="{3 if j%5 else 6}" data-tik="{.05+j*.0085:.3f}"/>' for j in range(73) for a in [j/73*2*math.pi])
vid(0,t1,'sehir_gunbatimi',svg(tik),blk(790,L('s!','Bir yıl.',250,[.1,.3]),L('i','365 gün',70,.45)))
# 2 — 10: kâğıt kolaj
sah('kagit',t1,t2,NOK%'left:-180px;top:1080px;width:900px;height:900px',k('10',t1,0,-500,0,1.2,.5,ds=.03,cls='dev',css='top:150px;font-size:900px;color:'+B),dek('el',t1+.08,1960,60,900,-300,1100,-12,dr=1.5),
    svg(ciz('M90,1405 C240,1370 420,1365 560,1385 C420,1388 300,1402 220,1425',w('0_1','hekim')-.1,.3,B,12)),blk(1040,L('s!','Marka',170,w('0_1','marka')),L('s!','ve Hekim',150,ks('0_1','ve','hekim'),'margin-top:-30px'),x='left:90px;right:auto;text-align:left;color:#16090c'))
# 3 — milyonlarca liralık yatırım
sah('bordo',t2,t3,NOK%'left:420px;top:900px;width:1000px;height:1000px;opacity:.16',dek('para',t2,1700,-330,-30,0,-1000,8,dy=22,dr=-2,ds=.03),
    *[para(t2+.15+j*.07,[120,820,470,250,700,60,900,560][j],[1540,1500,1720,1640,1600,1700,1500,1780][j],[170,210,150,120,130,110,150,100][j],.55,0,-1500,j) for j in range(8)],
    blk(1010,L('i','Milyonlarca liralık',104,ks('0_2','Milyon','liralık')),L('s!','yatırım.',250,w('0_2','yatırım'))))
# 4 — tek bir vizyon: video → bordo şehir + çizilen büyüme eğrisi
vid(t3,t4,'ofis_pencere',blk(800,L('s','Hepsinin arkasında',140,ks('0_3','hepsinin','arkas')),L('i','tek bir vizyon:',120,ks('0_3','tek','bir','vizyon'))))
EG='M-20,1560 C160,1540 250,1430 380,1440 C520,1450 560,1240 700,1180 C840,1120 900,840 1110,420'
vid(t4,t5,'drone_sehir',svg(f'<path d="{EG} L1110,1960 L-20,1960 Z" fill="url(#gg)" data-ac="{t4+.05:.3f},.8"/>'+ciz(EG,t4,.75,'#fff',14)),blk(720,L('s!','Büyüme',300,t4+.03)))
# 5 — 48,5 milyon: video → sayaç, sütunlar, arkası dönük adam
a=w('1_0','yaklaşık')-.05; t6=C['2_1'][0]-.1
vid(t5,a,'laptop_reklam',k('<i></i><p><b>Reklam yayında</b><small>Meta Ads · Google Ads</small></p>',t5+.12,700,0,6,1,.6,cls='bild',css='left:90px;top:560px'),blk(860,L('b!','2026',330,t5+.1)))
sut=''.join(f'<div class="sut" style="left:{40+j*102}px" data-sut="{a+.05+j*.07:.3f},{int(200+h*880)}"></div>' for j,h in enumerate([.1,.16,.14,.27,.34,.31,.48,.6,.74,1]))
sah('bordo',a,t6,sut,dek('sirt',a+.1,1900,-560,905,0,1100,0,dy=-10,ds=.02,wob=.2),blk(330,L('i','Toplam Yönetilen',84,a+.1),f'<div class="l kal say" style="font-size:158px" data-say="48500000,{a+.1:.3f},{w("1_0","liralık")+.25:.3f}">48.500.000 ₺</div>',L('s','Reklam Bütçesi',150,ks('1_0','reklam','bütçesi')))); cue.append([w('1_0','liralık')+.25,'hit'])
# 6 — 1 ₺ → 20 ₺
b=w('2_1','ortalama')+.12; c=w('2_1','tedavi')+.12; t7=C['3_0'][0]-.12
sah('kagit',t6,b,NOK%'left:380px;top:120px;width:900px;height:900px',para(t6+.05,340,300,400,.6,0,-1100,0),dek('telefon',t6+.1,2050,-620,1010,1100,300,8,dy=-10,dr=-1),blk(770,L('b!','1 ₺',300,w('2_1','bir')),L('s','reklam yatırımı',112,w('2_1','lira')),x='color:'+B))
sah('bordo',b,t7,*[para(b+.02+j*.012,540-55-10*(j%3),1000-60,110+20*(j%3),.75,round(math.cos(j*2.4)*(330+j*22)),round(math.sin(j*2.4)*(420+j*38)),1) for j in range(20)],
    k('20x',b,0,0,0,.3,.55,ds=.03,cls='dev',css='top:230px;font-size:545px'),dek('gulus',b+.06,1750,-790,985,0,1100,3,dy=-12,ds=.03),
    blk(770,L('b','Ortalama ROAS',110,b+.3),out=c-.08),k('<b>1 ₺</b><i>→</i><b>20 ₺</b><small>tedavi satışı</small>',c-.02,0,300,-3,.8,.5,cls='etk',css='left:90px;top:1560px')); cue.append([b,'hit'])
# 7 — 970 milyon: video + alan grafiği
d=w('3_0','dokuz')-.1; t8=C['4_0'][0]-.12
vid(t7,d,'gece_trafik',blk(830,L('i','2026 yılında',90,t7+.08),L('s!','tahmini',230,w('3_0','tahmini'))))
E2='M-20,1700 C120,1690 200,1600 330,1610 C470,1620 520,1430 640,1400 C780,1370 860,1150 1110,820'
vid(d,t8,'gece_sehir',svg(f'<path d="{E2} L1110,1960 L-20,1960 Z" fill="url(#gg)" data-ac="{d+.1:.3f},1.6"/>'+ciz(E2,d,1.6,'#fff',12)+''.join(f'<path d="M60,{y} H1020" stroke="#fff" stroke-opacity=".16" stroke-width="2"/>' for y in range(1100,1800,140))),
    blk(520,L('s','Tahmini Tedavi Satış Hacmi',84,d),f'<div class="l kal say" style="font-size:150px" data-say="970000000,{d:.3f},{w("3_0","tedavi"):.3f}">970.000.000 ₺</div>',L('i',"1 Milyar TL'ye yaklaşan hacim",76,w('3_0','tedavi')))); cue+=[[w('3_0','tedavi'),'hit'],[d-.02,'low']]
# 8 — logolar
M=['hosfinder','dentadent','cellavia','clvhair','melsadent','toprak','sengel','koray']; t9=C['5_0'][0]-.12
sah('kagit',t8,t9,NOK%'left:-260px;top:-200px;width:1000px;height:1000px;opacity:.5',blk(190,L('b','Bize güvenen',112,ks('4_0','Sağlık','sektör'),'color:#16090c'),L('s!','markalar',170,w('4_0','markalar')-.5,'color:'+B+';margin-top:-20px')),
    *[k(f'<img src="media/logo/{f}.png">',t8+.18+j*.17,(-1)**(j+1)*700,-120,(-1)**j*14,1.15,.6,cls='kart',wob=.15,css=f'left:{70+j%2*480}px;top:{590+j//2*236}px;rotate:{[-2,1.5,1,-1.5,-1,2,1.5,-1][j]}deg') for j,f in enumerate(M)],dek('tokalas',C['4_0'][1]-.25,1500,-190,1330,0,700,0,dy=-6,son=7)); cue+=[[t8+.24+j*.17,'shutter'] for j in range(8)]
# 9 — yalnızca reklam ajansı olmadık
ta=[C[q][0]-.07 for q in('5_1','5_2','5_3','5_4','5_5')]
vid(t9,ta[0],'billboard',blk(790,L('i','Yalnızca bir',104,ks('5_0','yalnızca','bir')),f'<div style="display:inline-block;position:relative" data-strike="{w("5_0","olmadık"):.3f}">'+L('s','reklam ajansı',196,ks('5_0','reklam','ajans'))+'</div>',L('b!','olmadık.',150,w('5_0','olmadık'))))
# 10 — markalar: kalem diş logosu çiziyor
P=lambda st,y,x,z,t,svs,col='': blk(y,L('s!',x,st,t),L('i',z,100,t+.35),*[L('i',q,50,t+.2+j*.1,'font-weight:500;'+('margin-top:30px' if j==0 else '')) for j,q in enumerate(svs)],x=col)
sah('kagit',ta[0],ta[1],f'<div class="izg"></div>',svg(f'<g transform="translate(540 850) scale(1.3)">{ciz(DIS,ta[0]+.08,.8,B,13)}{ciz("M-95,-95 C-90,-130 -50,-140 -25,-120",ta[0]+.7,.2,B,11)}</g>'),dek('kalem',ta[0],2100,-560,-120,300,-700,0,dy=0,ds=0,wob=0,cls='kalem'),P(250,1240,'Markalar','inşa ettik.',C['5_1'][0],['Sosyal Medya · İçerik Stratejisi'],'color:'+B))
# 11 — içerikler
sah('bordo',ta[1],ta[2],dek('foto',ta[1],2000,-1010,250,900,200,6,dy=-8,ds=.03),dek('kamera',ta[1]+.42,1300,-60,60,-900,-200,-10,dy=8),
    '<div class="tul tb"></div><div class="rec"><u></u><u></u><u></u><u></u><b>REC</b><span data-sure>00:00</span></div>',f'<div class="flas" data-flas="{ta[1]+.3:.3f},{ta[1]+.72:.3f}"></div>',P(250,1290,'İçerikler','ürettik.',C['5_2'][0],['Video ve Fotoğraf Prodüksiyonu · Grafik Tasarım'])); cue+=[[ta[1]+.3,'shutter'],[ta[1]+.72,'shutter']]
# 12 — dijital deneyimler: telefon
q=ta[2]; ek=f'''<div class="phone"><div class="scr"><div class="site" data-kay="{q+.55:.3f}"><div class="hero"><img data-dek="mutlu,{len(glob.glob(H+"/media/dek/mutlu/*"))},{q:.3f}"><em>Gülüşünüz<br>değişsin.</em></div><div class="dg">Randevu al</div><div class="sr"><i></i><i></i><i></i></div><div class="sr2"><s></s><s></s><s></s></div><div class="sr"><i></i><i></i><i></i></div></div><div class="isl"></div></div></div>'''
sah('kagit',q,ta[3],NOK%'left:300px;top:200px;width:1000px;height:1000px',k(ek,q+.02,0,1300,-16,1,.75,dr=2.5,dy=-14,css='left:230px;top:130px;rotate:5deg'),
    k('SEO',q+.5,-400,0,-10,1,.5,cls='rz',css='left:60px;top:420px'),k('Web Sitesi',q+.62,500,0,8,1,.5,cls='rz ko',css='left:700px;top:660px'),k('Landing Page',q+.74,-500,0,-6,1,.5,cls='rz ko',css='left:40px;top:930px'),
    '<div class="tul"></div>',blk(1400,L('s!','Dijital deneyimler',150,C['5_3'][0]),L('i','tasarladık.',104,C['5_3'][0]+.75),x='color:'+B)); cue+=[[q+.5,'pop'],[q+.62,'pop'],[q+.74,'pop']]
# 13 — satış altyapıları: video + mesaj akışı
q=ta[3]; MS=[('WhatsApp','Randevu almak istiyorum'),('CRM','Yeni hasta adayı eklendi'),('Google Ads','Yeni dönüşüm')]
vid(q,ta[4],'telefon_mesaj',*[k(f'<i></i><p><b>{x}</b><small>{y}</small></p>',q+.15+j*.28,(900 if j%2==0 else -900),0,(-1)**j*6,1,.6,dy=-8,cls='bild',css=f'left:{[60,150,90][j]}px;top:{330+j*200}px') for j,(x,y) in enumerate(MS)],P(160,1130,'Satış altyapıları','geliştirdik.',C['5_4'][0],['Meta Ads · Google Ads','CRM ve WhatsApp Satış Sistemleri'])); cue+=[[q+.2+j*.28,'pop'] for j in range(3)]
# 14 — yapay zekâ → 360° sistem
q=ta[4]; e=C['5_5'][1]-.75; tb=C['6_0'][0]-.12
HZ=['Sosyal Medya Yönetimi','İçerik Stratejisi','Video ve Fotoğraf','Grafik Tasarım','Meta Ads','Google Ads','SEO','Web ve Landing Page','CRM Sistemleri','WhatsApp Satış','Yapay Zekâ Otomasyonu','Analiz ve Raporlama']
sah('koyu',q,tb,f'<div class="ag" data-ag="{q:.3f},{e:.3f}"><svg class="tam" viewBox="0 0 1080 1920"></svg>'+''.join(f'<span class="hzm">{h}</span>' for h in HZ)+'</div>',blk(790,L('s!','Yapay zekâ',200,q+.07),L('i','sürece dahil.',96,q+.75),out=e-.1),blk(745,L('b!','360°',300,e),L('s','Growth System',112,e+.12)))
# 15 — 8 aktif klinik
f=w('6_0','aktif')+.22; tc=C['7_1'][0]-.12
vid(tb,f,'klinik_ekip',blk(560,L('b!','8',760,tb+.12)))
sah('kagit',f,tc,NOK%'left:200px;top:500px;width:1000px;height:1000px',svg(''.join(f'<g transform="translate({195+j%4*230} {300+j//4*250}) scale(.42)"><path d="{DIS}" fill="{B}" data-pop="{f+.1+j*.07:.3f}"/></g>' for j in range(8))),dek('hasta',f+.1,1900,-530,1010,0,1000,-3,dy=-12,ds=.03),
    blk(735,L('b!','8 Aktif Klinik',150,f+.05),L('s','İş Birliği',170,f+.25),x='color:'+B)); cue+=[[f+.1+j*.07,'tick'] for j in range(8)]
# 16 — 2026 → 2027
g=w('7_1','sınır')-.05; td=C['8_0c'][0]-.14
rol=f'<div class="rol">202<span><em data-rol="{w("7_1","yedi"):.3f}">6<br>7</em></span></div>'
vid(tc,g,'dag',k(rol,tc,0,0,0,1.25,.5,ds=.03,css='left:0;right:0;top:700px')); cue.append([w('7_1','yedi')+.12,'hit'])
vid(g,td,'gun_dogumu',svg(''.join(ciz(p,g+.02,.55,'#fff',10) for p in('M540,560 H110 V960','M540,560 H970 V960','M540,1360 H110 V960','M540,1360 H970 V960')),x=f'transform-origin:50% 50%'),blk(790,L('i','Sınırları',130,g+.05),L('s!','yeniden',240,w('7_1','yeniden')),L('i','belirliyoruz.',130,w('7_1','belir'))))
# 17 — tanışma, kapanış
te=C['8_1'][0]-.08
sah('bordo',td,te,NOK%'left:40px;top:360px;width:1000px;height:1000px;opacity:.2',dek('tokalas',td-.15,2100,-560,300,0,0,0,.7,dy=0,ds=.08,son=7),blk(1130,L('i','Şimdi',120,w('8_0c')),L('s!','tanışma zamanı.',176,ks('8_0c','tanışma','zamanı'))))
vid(te,D,'son_bordo',svg(''.join(f'<circle cx="540" cy="860" r="{r}" fill="none" stroke="#fff" stroke-opacity="{.5-j*.12}" stroke-width="3" pathLength="1" data-ciz="{te+j*.12:.3f},1.6"/>' for j,r in enumerate((470,560,650)))),
    k('<img src="media/logo/bktechin.svg" style="width:760px;display:block;margin:0 auto">',te,0,0,0,.6,.6,ds=.012,css='left:0;right:0;top:690px'),blk(1010,L('s','Sağlık sektöründe yeni nesil büyüme ortağınız.',54,ks('8_2','sağlık','sektör','yeni','nesil','büyüme','ortağ'))),k('<span class="url">bktechin.com</span>',C['8_2'][1]-.15,0,140,0,.8,.6,css='left:0;right:0;top:1190px;text-align:center')); cue+=[[te,'snap'],[te-1.35,'yukselis'],[C['8_2'][1]-.1,'pop']]
json.dump(dict(k=[[round(x,3),y] for x,y in K],op=[[round(x,3),round(y,3)] for x,y in OP]),open(H+'/kurgu.json','w'))
json.dump(dict(agir=1,drop=b,sakin=[[0,.9],[t6,b-.03],[g-.05,te-.02]]),open(H+'/muzik.json','w'))
css=open(H+'/stil.css').read(); js=open(H+'/hareket.js').read()
open(H+'/index.html','w').write(f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>BKTECHIN 2026 — 45 sn</title><link rel="stylesheet" href="../../engine/film.css"><style>{css}</style></head><body><svg width="0" height="0" style="position:absolute"><linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".42"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient></svg><section class="s" data-d="{D}" data-tr="cut"><div class="mv"><div class="cam" id="cm">{"".join(o)}</div></div></section><script>window.SUREKLI=1;window.EK_CUES={json.dumps([[round(max(0,x),3),y] for x,y in cue])};{js}</script><script src="../../engine/film.js"></script></body></html>')
op=sum(y-x for x,y in OP); print('sahne',len(o),'· kolaj/motion %.0f sn · video %.0f sn'%(op,D-op)); print(' '.join('%.2f'%x for x in(t1,t2,t3,t4,t5,a,t6,b,c,t7,d,t8,t9,*ta,e,tb,f,tc,g,td,te)))
