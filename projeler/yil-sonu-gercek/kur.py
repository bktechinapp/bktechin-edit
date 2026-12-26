"""Yazı katmanı (saydam) + çekim listesi. python3 kur.py → index.html, kurgu.json, muzik.json"""
import json,os; H=os.path.dirname(os.path.abspath(__file__)); Z=json.load(open(H+'/zaman.json')); C=Z['cumle']; o=[]; cue=[]
S={'0_0':'Bir yıl','0_1':'On farklı marka ve hekim','0_2':'Milyonlarca liralık yatırım','0_3':'Ve hepsinin arkasında tek bir vizyon büyüme','1_0':'iki bin yirmi altı yılında sağlık sektöründe yaklaşık kırk sekiz buçuk milyon Türk lirası reklam bütçesi yönettik','2_0':'Ancak bizim için asıl önemli olan ne kadar bütçe yönettiğimiz değil o bütçe ile ne kadar değer oluşturduğumuzdu','2_1':'Birlikte çalıştığımız kliniklerde reklam yatırımlarının ortalama yirmi katı değerinde tedavi satışı gerçekleştirilmesine katkı sağladık','3_0':'Yıl boyunca oluşturduğumuz büyüme sistemleriyle yaklaşık dokuz yüz yetmiş milyon Türk lirası değerinde tedavi satışına katkı sağladık','4_0':'Bu yolculukta sağlık sektörünün değerli markaları hastaneleri klinikleri ve hekimleriyle aynı vizyon etrafında buluştuk','4_1':'Her marka için farklı stratejiler her klinik için özel büyüme sistemleri geliştirdik','5_0':'Çünkü biz yalnızca reklam yayınlayan bir ajans olmadık','5_1':'Markalar inşa ettik','5_2':'İçerikler ürettik','5_3':'Dijital deneyimler tasarladık','5_4':'Satış altyapıları geliştirdik','5_5':'Yapay zekâyı sağlık sektörünün büyüme süreçlerine entegre ettik','6_0':'Bugün sekiz kliniğimizle aktif olarak büyüme yolculuğumuza devam ediyoruz','6_1':'Çünkü bizim için gerçek başarı yalnızca rakamlar değil kurduğumuz güven ve uzun vadeli iş ortaklıklarıdır','7_0':'iki bin yirmi altı neler yapabileceğimizi gösterdiğimiz yıldı','7_1':'iki bin yirmi yedi ise sınırlarımızı yeniden belirleyeceğimiz yıl olacak','7_2':'Daha güçlü markalar daha nitelikli hasta kazanımı ve çok daha kapsamlı büyüme sistemleri','8_0a':'iki bin yirmi yedi yılında kliniğiniz için yalnızca bir reklam ajansı değil','8_0b':'markanızın geleceğini birlikte inşa edeceğiniz bir büyüme ortağı arıyorsanız','8_0c':'şimdi tanışma zamanı','8_1':'Be Ka Tekin','8_2':'Sağlık sektöründe yeni nesil büyüme ortağınız'}
def w(k,f=None):
    a,b=C[k]; 
    if not f: return a
    assert f in S[k],(k,f); return a+(b-a)*S[k].index(f)/len(S[k])
e=lambda k:C[k][1]
def blok(t0,t1,y,*L,sol=False,cls=''):
    """L: (stil, metin, boyut, t | [t..]); stil: s=serif italik, b=kalın, i=ince; '!' ağır vuruş"""
    h=''
    for st,tx,sz,t in L:
        n=len(tx.split()); ts=t if isinstance(t,list) else [t+j*.09 for j in range(n)]
        h+=f'<div class="l {dict(s="ser",b="kal",i="inc")[st[0]]}" style="font-size:{sz}px" data-w="{" ".join("%.3f"%x for x in ts)}"{" data-hit" if "!" in st else " data-sessiz"}>{tx}</div>'
    o.append(f'<div class="blk {cls}{" sol" if sol else ""}" data-b="{t0:.3f}" style="top:{y}px" data-in="-1" data-out="{t1:.3f}">{h}</div>')
def ks(k,*fr): return [w(k,f) for f in fr]
# 1
blok(0,w('0_1')-.12,760,('s!','Bir yıl.',250,[.12,.42]),('i','2026  ·  365 Gün',64,.7))
blok(0,w('0_2')-.1,690,('b!','10',430,w('0_1')),('s','Marka ve Hekim',118,ks('0_1','marka','ve','hekim')))
blok(0,w('0_3')-.05,800,('i','Milyonlarca liralık',96,ks('0_2','Milyon','liralık')),('s!','yatırım.',230,w('0_2','yatırım')))
blok(0,6.05,780,('i','Tek Bir Vizyon:',104,ks('0_3','tek','bir','vizyon')),('s!','Büyüme',290,w('0_3','büyüme')-.05))
# 2
o.append(f'<div class="blk" data-b="{w("1_0","yaklaşık")}" style="top:800px" data-in="-1" data-out="{C["2_0"][0]-.3:.3f}"><div class="l inc" style="font-size:76px" data-w="{w("1_0"):.3f}" data-sessiz>2026</div><div class="l kal say" style="font-size:158px" data-in="{w("1_0","yaklaşık"):.3f}" data-a="word" id="s1">0 ₺</div><div class="l ser" style="font-size:74px" data-w="{" ".join("%.3f"%(w("1_0","reklam")-.35+j*.14) for j in range(4))}" data-sessiz>Toplam Yönetilen Reklam Bütçesi</div></div>')
# 3
blok(0,w('2_0','o bütçe')-.05,820,('i','Ne kadar',110,ks('2_0','ne','kadar')),('s','bütçe değil,',200,ks('2_0','bütçe','değil')))
blok(0,w('2_1')-.1,820,('i','ne kadar',110,ks('2_0','ile ne','kadar değer')),('s!','değer.',290,w('2_0','değer')))
q=w('2_1','yirmi'); blok(0,q-.12,800,('b','1 ₺',330,w('2_1','reklam')),('s','Reklam Yatırımı',108,w('2_1','reklam')+.35))
blok(0,w('2_1','tedavi')-.1,640,('b!','20x',520,q),('b','ROAS',150,q+.3),('s','Ortalama Reklam Getirisi',80,q+.55))
blok(0,C['3_0'][0]-.25,800,('b!','20 ₺',330,w('2_1','tedavi')),('s','Tedavi Satışı',130,w('2_1','tedavi')+.3))
# 4
a4=w('3_0','yaklaşık'); o.append(f'<div class="blk" data-b="{a4}" style="top:770px" data-in="-1" data-out="{C["4_0"][0]-.35:.3f}"><div class="l ser" style="font-size:70px" data-w="{w("3_0","oluş"):.3f}" data-sessiz>2026 Tahmini Tedavi Satış Hacmi</div><div class="l kal say" style="font-size:146px" data-in="{a4-.35:.3f}" data-a="word" id="s2">0 ₺</div><div class="l inc" style="font-size:66px" data-w="{w("3_0","tedavi"):.3f}" data-sessiz>1 Milyar TL\'ye Yaklaşan Satış Hacmi</div></div>')
# 5 — kâğıt üstünde logolar
M=[('hosfinder','Hosfinder'),('dentadent','Dentadent Diş Hastanesi'),('cellavia','Cellavia'),('clvhair','Clvhair'),('melsadent','Melsadent'),('toprak','Toprak Diş'),('sengel','Şengel Klinik'),('koray','Koray Diş Kliniği')]
k0=w('4_0','değerli')-.1; g=C['4_1'][0]-.05; st=(g-k0)/8; k1=C['5_0'][0]-.2
blok(0,k0-.05,860,('i','Aynı vizyon,',110,w('4_0')),('s','etrafında.',200,w('4_0','sağlık')))
o.append(f'<div class="kagit" data-p="{k0:.3f},{k1:.3f}"></div>')
for i,(f,ad) in enumerate(M): o.append(f'<div class="tek" data-p="{k0+i*st:.3f},{k0+(i+1)*st:.3f}"><img src="media/logo/{f}.png"><p>{ad}</p></div>'); cue.append([k0+i*st,'shutter'])
o.append(f'<div class="izgara" data-p="{g:.3f},{k1:.3f}"><h2>Bize güvenen <i>markalar</i></h2>'+''.join(f'<div class="kart" data-in="{g+i*.06:.3f}" data-a="card" data-dur=".45"><img src="media/logo/{f}.png"></div>' for i,(f,_) in enumerate(M))+'</div>'); cue.append([g,'hit'])
# 6
blok(0,C['5_1'][0]-.1,800,('i','Yalnızca bir',100,ks('5_0','yalnızca','bir')),('s','reklam ajansı',190,ks('5_0','reklam','ajans')),('i','olmadık.',100,w('5_0','olmadık')))
P=[('5_1','Markalar','inşa ettik.',['Sosyal Medya Yönetimi','İçerik Stratejisi']),('5_2','İçerikler','ürettik.',['Video ve Fotoğraf Prodüksiyonu','Grafik Tasarım']),('5_3','Dijital deneyimler','tasarladık.',['Web Sitesi ve Landing Page','SEO']),('5_4','Satış altyapıları','geliştirdik.',['Meta Ads · Google Ads','CRM ve WhatsApp Satış Sistemleri']),('5_5','Yapay zekâ','entegre ettik.',['Yapay Zekâ Otomasyonları','Analiz ve Raporlama'])]
END=C['5_5'][1]-.55
for i,(k,x,y,sv) in enumerate(P):
    t1=(C[P[i+1][0]][0] if i<4 else END)-.08; t=C[k][0]
    blok(0,t1,760,('s!',x,{0:240,1:240,2:140,3:152,4:210}[i],t),('i',y,104,t+.4 if i<4 else w(k,'entegre')-.6),*[('i',q,54,t+.22+j*.12) for j,q in enumerate(sv)],cls='hiz ')
HZ=['Sosyal Medya Yönetimi','İçerik Stratejisi','Video ve Fotoğraf Prodüksiyonu','Grafik Tasarım','Meta Ads','Google Ads','SEO','Web Sitesi ve Landing Page','CRM Sistemleri','WhatsApp Satış Sistemleri','Yapay Zekâ Otomasyonları','Analiz ve Raporlama']
blok(0,C['6_0'][0]-.12,560,('b!','360°',400,END),('s','Growth System',130,END+.15)); o.append(f'<div class="blk" data-b="{END}" style="top:1150px" data-in="-1" data-out="{C["6_0"][0]-.12:.3f}"><div class="hz">'+''.join(f'<span data-in="{END+.2+j*.03:.3f}" data-a="word">{h}</span>' for j,h in enumerate(HZ))+'</div></div>')
# 7
blok(0,w('6_1','gerçek')-.15,640,('b!','8',460,w('6_0','sekiz')),('s','Aktif Klinik İş Birliği',112,w('6_0','klini')),('i','10 Marka ve Hekim',68,w('6_0','büyüme')))
blok(0,w('6_1','kurdu')-.05,860,('i','Yalnızca',100,w('6_1','yalnızca')),('s','rakamlar değil.',170,ks('6_1','rakamlar','değil')))
blok(0,w('6_1','uzun')-.05,820,('s!','Güven.',300,w('6_1','güven')))
blok(0,C['7_0'][0]-.15,800,('i','Uzun Vadeli',120,ks('6_1','uzun','vadeli')),('s!','İş Ortaklıkları',170,w('6_1','iş')),('i','Sürdürülebilir Büyüme',72,w('6_1','ortak')+.3))
# 8
blok(0,C['7_1'][0]-.12,760,('b!','2026',330,C['7_0'][0]),('s','neler yapabileceğimizi gösterdik.',66,ks('7_0','neler','yapab','göster')))
blok(0,C['7_2'][0]-.12,760,('b!','2027',330,C['7_1'][0]),('s','sınırlarımızı yeniden belirliyoruz.',66,ks('7_1','sınır','yeniden','belir')))
v=[w('7_2'),w('7_2','daha nit'),w('7_2','çok')-.1,w('7_2','büyüme')]; V8=v
for i,(p1,p2) in enumerate([('Daha Güçlü','Markalar'),('Daha Kaliteli','Hasta Kazanımı'),('Daha Güçlü','Satış Sistemleri'),('Sürdürülebilir','Büyüme')]): blok(0,(v+[C['8_0a'][0]-.05])[i+1]-.06,810,('i',p1,112,v[i]),('s!',p2,[240,180,168,250][i],v[i]+.18))
# 9
blok(0,C['8_0b'][0]-.02,790,('i',"2027'de Büyüyen Kliniklerden",72,w('8_0a')+.2),('s!','Biri Siz Olun.',190,w('8_0a','yalnızca')))
blok(0,C['8_0c'][0]-.05,790,('i','Geleceğin Güçlü Kliniklerini',72,w('8_0b')),('s','Birlikte İnşa Edelim.',140,ks('8_0b','birlikte','inşa','edece')))
blok(0,C['8_1'][0]-.15,840,('i','Şimdi',110,C['8_0c'][0]),('s!','tanışma zamanı.',165,ks('8_0c','tanışma','zamanı')))
L=C['8_1'][0]; cue+=[[L,'snap'],[L-1.4,'yukselis']]
o.append(f'<div class="blk" data-b="{L}" style="top:640px" data-in="-1"><img src="media/logo/bktechin.svg" style="width:760px;display:block;margin:0 auto" data-in="{L}" data-a="word" data-dur=".5"><div class="l ser" style="font-size:54px;margin-top:90px" data-w="{" ".join("%.3f"%x for x in ks("8_2","Sağlık","sektöründe","yeni","nesil","büyüme","ortağınız"))}" data-sessiz>Sağlık sektöründe yeni nesil büyüme ortağınız.</div><div class="l kal" style="font-size:76px;margin-top:80px" data-in="{C["8_2"][1]-.1:.3f}" data-a="word"><span class="url">bktechin.com</span></div></div>')
# çekim listesi: (başlangıç, yuva)
K=[(0,'sehir_gunbatimi'),(w('0_1'),'klinik_ekip'),(w('0_1','hekim'),'dis_hekimi_portre'),(w('0_2'),'para'),(w('0_2','yatırım'),'gokdelen'),(w('0_3'),'ofis_pencere'),(w('0_3','büyüme')-.05,'drone_sehir'),
(C['1_0'][0]-.15,'laptop_reklam'),(w('1_0','yaklaşık'),'grafik_ekran'),(w('1_0','reklam'),'klavye'),(C['2_0'][0]-.15,'dusunen'),(w('2_0','ne kadar'),'para2'),(w('2_0','o bütçe'),'gulus'),(C['2_1'][0]-.1,'dis_tedavi'),(w('2_1','reklam'),'telefon_kaydir'),(q,'borsa'),(w('2_1','tedavi'),'hasta_mutlu'),
(C['3_0'][0]-.15,'gece_trafik'),(w('3_0','oluş'),'toplanti'),(a4-.35,'gece_sehir'),(w('3_0','değer'),'klinik_ic'),(C['4_0'][0]-.2,'tokalasma'),(k1,'billboard'),(w('5_0','olmadık')-.1,'ofis_ekip'),(C['5_1'][0]-.08,'tasarim'),(C['5_2'][0]-.08,'kamera_cekim'),(C['5_3'][0]-.08,'web_kod'),(C['5_4'][0]-.08,'telefon_mesaj'),(C['5_5'][0]-.08,'sunucu'),(w('5_5','sektör'),'ameliyathane'),(END,'karanlik_doku'),
(C['6_0'][0]-.12,'klinik_koridor'),(w('6_0','büyüme'),'hekim_yuruyus'),(C['6_1'][0]-.1,'ofis_gece'),(w('6_1','kurdu'),'tokalasma2'),(w('6_1','uzun'),'hasta_hekim'),(C['7_0'][0]-.15,'dag'),(C['7_1'][0]-.12,'kosucu'),(w('7_1','belir'),'gun_dogumu'),(v[0],'gokdelen2'),(v[1],'hasta_gulus'),(v[2],'grafik2'),(v[3],'drone_sehir2'),
(C['8_0a'][0]-.1,'dis_klinik'),(w('8_0a','reklam'),'hekim_portre2'),(C['8_0b'][0],'insaat'),(w('8_0b','bir büyüme'),'toplanti2'),(C['8_0c'][0]-.05,'kapi_isik'),(L,'son_bordo')]
json.dump([[round(a,3),n] for a,n in K],open(H+'/kurgu.json','w'),indent=0); cue+=[[a,'kesme'] for a,_ in K[1:]]+[[.1,'whoosh'],[k0,'whoosh']]
f3=C['1_0']; html=f'''<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>BKTECHIN 2026</title><link rel="stylesheet" href="../../engine/film.css"><style>
@font-face{{font-family:PF;font-weight:500;src:url(../../engine/fonts/playfair-display-latin-ext-500-italic.woff2);unicode-range:U+0100-02FF,U+20A0-20CF}}@font-face{{font-family:PF;font-weight:500;src:url(../../engine/fonts/playfair-display-latin-500-italic.woff2);unicode-range:U+0000-00FF,U+0131,U+2000-206F}}
html,body,.s{{background:none!important}}.blk{{position:absolute;left:0;right:0;text-align:center;color:#fff;text-shadow:0 0 60px rgba(0,0,0,.55),0 4px 18px rgba(0,0,0,.45)}}.l{{white-space:nowrap;line-height:1.08}}
.ser{{font-family:PF,serif;font-weight:500;letter-spacing:-.035em;line-height:1.16}}.kal{{font-weight:800;letter-spacing:-.06em;line-height:.98}}.inc{{font-weight:300;letter-spacing:-.045em}}.say{{font-variant-numeric:tabular-nums}}.hiz .l:nth-child(3){{margin-top:56px}}
.hz{{display:flex;flex-wrap:wrap;justify-content:center;gap:16px 14px;padding:0 70px}}.hz span{{font-size:31px;font-weight:500;letter-spacing:-.02em;border:1.5px solid rgba(255,255,255,.38);border-radius:50px;padding:13px 24px 15px;background:rgba(20,2,8,.35)}}
.kagit,.tek,.izgara{{inset:0}}.kagit{{background:radial-gradient(ellipse 900px 1100px at 50% 45%,#fff,#f6f3ef 60%,#e4ded8)}}.tek{{display:flex;flex-direction:column;align-items:center;justify-content:center}}.tek img,.kart img{{mix-blend-mode:multiply}}.tek img{{width:780px;max-height:520px;object-fit:contain}}.tek p{{position:absolute;top:1330px;font-family:PF;font-weight:500;font-size:62px;letter-spacing:-.02em;color:#6e0820}}
.izgara h2{{position:absolute;top:300px;left:0;right:0;text-align:center;font-weight:800;font-size:92px;letter-spacing:-.055em;color:#16090c}}.izgara h2 i{{font-family:PF;font-weight:500;color:#7a0c26;letter-spacing:-.03em}}.izgara{{display:grid;grid-template-columns:1fr 1fr;gap:26px;padding:500px 80px 330px}}.kart{{background:#fff;border-radius:26px;box-shadow:0 20px 44px rgba(60,10,20,.10),inset 0 0 0 1.5px #eee5e1;display:flex;align-items:center;justify-content:center}}.kart img{{max-width:78%;max-height:62%;object-fit:contain}}
.url{{display:inline-block;background:#fff;color:#7a0c26;padding:22px 58px 30px;border-radius:80px;text-shadow:none}}</style></head><body><section class="s" data-d="{Z['sure']}" data-tr="cut"><div class="mv"><div class="cam" id="cm">{"".join(o)}</div></div></section><script>
window.SUREKLI=1;window.EK_CUES={json.dumps([[round(max(0,a),3),b] for a,b in cue])};const F=n=>Math.round(n).toLocaleString('de-DE')+' ₺',CL=x=>Math.min(1,Math.max(0,x)),eo=x=>1-(1-x)**3;
const bl=[...document.querySelectorAll('.blk')].map(e=>[e,e.dataset.b*1||Math.min(...[...e.querySelectorAll('[data-w]')].map(q=>parseFloat(q.dataset.w)))]),pp=[...document.querySelectorAll('[data-p]')].map(e=>[e,...e.dataset.p.split(',').map(Number)]);
window.hazir=(async()=>{{document.querySelector('.s').style.display='block';await Promise.all(['500 90px PF','300 90px ID','500 90px ID','800 90px ID'].map(f=>document.fonts.load(f,'Bğışö₺İ')));await document.fonts.ready;
 document.querySelectorAll('.l').forEach(e=>{{const p=e.closest('.blk'),q=p.style.scale;p.style.scale='1';const r=document.createRange();r.selectNodeContents(e);if(e.classList.contains('say'))e.textContent=e.id=='s1'?'48.500.000 ₺':'970.000.000 ₺';const g=Math.max(e.scrollWidth>1081?e.scrollWidth:0,r.getBoundingClientRect().width);p.style.scale=q;if(g>900)e.style.fontSize=(parseFloat(e.style.fontSize)*900/g).toFixed(2)+'px'}})}})();
window.onFrame=(i,u,s,t)=>{{s1.textContent=F(48.5e6*eo(CL((t-{w('1_0','yaklaşık'):.3f})/{w('1_0','reklam')-w('1_0','yaklaşık'):.3f})));s2.textContent=F(970e6*eo(CL((t-{a4-.35:.3f})/{w('3_0','değer')-a4+.35:.3f})));
 for(const l of cm.children){{l.style.scale='';l.style.translate=''}}
 bl.forEach(([e,a])=>{{e.style.scale=(1+.022*Math.max(0,t-a)).toFixed(5)}});pp.forEach(([e,a,b])=>{{const v=t>=a-1e-6&&t<b-1e-6;e.style.display=v?'':'none';const im=e.classList.contains('tek')&&e.firstChild;if(v&&im)im.style.transform=`scale(${{(1.08-.05*eo(CL((t-a)/.3))+.03*(t-a)).toFixed(5)}})`}})}}
</script><script src="../../engine/film.js"></script></body></html>'''
open(H+'/index.html','w').write(html); json.dump(dict(agir=1,drop=q,sakin=[[0,1.2],[C['2_0'][0]-.2,q-.05],[C['6_1'][0]-.1,w('6_1','güven')],[C['8_0a'][0]-.2,L-.05]]),open(H+'/muzik.json','w')); print(len(K),'çekim, ortalama %.2f sn'%(Z['sure']/len(K)))
