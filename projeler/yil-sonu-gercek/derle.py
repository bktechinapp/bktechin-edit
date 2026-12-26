"""Stok görüntü + yazı katmanı → 4K 60 fps. python3 derle.py kare t1,t2,.. out.png | parca A B out.mp4 [genişlik=2160]
Çekimler: yuva → (klip, giriş sn, yatay odak 0-1, ton: n nötr / b bordo). Klip klasörü: KLIP ortam değişkeni."""
import sys,os,json,cv2,numpy as np,subprocess,glob
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__)); KD=os.environ.get('KLIP',H+'/klip'); FPS=60; SURE=85.
KL=json.load(open(H+'/klipler.json')); K=json.load(open(H+'/kurgu.json')); cv2.setNumThreads(1)
Y=dict(sehir_gunbatimi=(106,2,.55,'n'),klinik_ekip=(82,1,.34,'n'),dis_hekimi_portre=(83,2,.45,'n'),para=(18,2,.42,'n'),gokdelen=(105,4,.8,'n'),ofis_pencere=(17,2,.5,'n'),drone_sehir=(61,1,.5,'b'),laptop_reklam=(3,3,.45,'n'),grafik_ekran=(36,1,.58,'n'),klavye=(32,3,.68,'n'),dusunen=(15,8,.42,'n'),para2=(100,9,.55,'n'),gulus=(50,6,.5,'n'),dis_tedavi=(112,15.5,.38,'n'),telefon_kaydir=(66,1,.45,'n'),borsa=(25,2,.7,'b'),hasta_mutlu=(30,2,.6,'n'),gece_trafik=(57,8,.5,'n'),toplanti=(14,5,.42,'n'),gece_sehir=(104,2,.65,'b'),klinik_ic=(106,8,.62,'n'),tokalasma=(118,2,.35,'n'),billboard=(43,10,.55,'n'),ofis_ekip=(70,2,.7,'n'),tasarim=(91,2,.5,'n'),kamera_cekim=(97,2,.42,'n'),web_kod=(67,3,.35,'n'),telefon_mesaj=(2,8,.5,'n'),sunucu=(37,1,.42,'n'),ameliyathane=(83,7,.5,'n'),karanlik_doku=(48,2,.6,'b'),klinik_koridor=(82,9,.36,'n'),hekim_yuruyus=(14,1,.74,'n'),ofis_gece=(27,9,.48,'n'),tokalasma2=(59,2,.35,'n'),hasta_hekim=(50,15,.5,'n'),dag=(120,2,.55,'n'),kosucu=(60,2,.45,'n'),gun_dogumu=(41,5,.52,'n'),gokdelen2=(62,1,.58,'b'),hasta_gulus=(13,.6,.48,'n'),grafik2=(1,6,.78,'n'),drone_sehir2=(105,10,.6,'n'),dis_klinik=(89,3,.5,'n'),hekim_portre2=(83,.3,.42,'n'),insaat=(74,2,.4,'n'),toplanti2=(118,8,.42,'n'),kapi_isik=(52,1,.38,'n'),son_bordo=(48,5,.55,'b'))
kp=json.loads('['+open(H+'/index.html').read().split('class="kagit" data-p="')[1].split('"')[0]+']')
class Klip:
    def __init__(s,i): s.c=cv2.VideoCapture(f'{KD}/{KL[str(i)]}.mp4'); s.f=s.c.get(5); s.n=int(s.c.get(7)); s.i=-1; s.b={}; s.fl=None
    def al(s,j):
        j=min(max(j,0),s.n-2)
        if j in s.b: return s.b[j]
        if j<s.i or j>s.i+40: s.c.set(1,j); s.i=j-1
        while s.i<j: ok,x=s.c.read(); s.i+=1
        s.b={k:v for k,v in s.b.items() if k>=j-2}; s.b[j]=x; return x
    def at(s,t,cx):
        p=t*s.f; j=int(p); a=p-j; h,w=s.al(j).shape[:2]; cw=min(w,int(h*9/16*1.12)); x0=int(np.clip(cx*w-cw/2,0,w-cw)); I=s.al(j)[:,x0:x0+cw]; Jx=s.al(j+1)[:,x0:x0+cw]
        if a<.04: return I
        if s.fl is None or s.fl[0]!=(j,x0):
            g=[cv2.resize(cv2.cvtColor(q,6),None,fx=.5,fy=.5) for q in(I,Jx)]; d=cv2.DISOpticalFlow_create(1); u=lambda f:cv2.resize(cv2.GaussianBlur(f,(0,0),2),(cw,h))*2; s.fl=((j,x0),u(d.calc(g[0],g[1],None)),u(d.calc(g[1],g[0],None)))
        F,G=s.fl[1:]; X,Yy=np.meshgrid(np.arange(cw,dtype=np.float32),np.arange(h,dtype=np.float32)); wr=lambda im,f:cv2.remap(im,X+f[...,0],Yy+f[...,1],1,borderMode=2)
        return cv2.addWeighted(wr(I,-a*F),1-a,wr(Jx,-(1-a)*G),a,0)
def kazan(kl,t0,cx):   # çekimin ortalama parlaklığını hedefe çeker
    x=cv2.cvtColor(kl.at(t0+.4,cx),6)/255.; m=max(.02,(x**2.2).mean()); return float(np.clip((.125/m)**.55,.42,2.6))
def renk(x,ton,k,fl):
    f=(x.astype(np.float32)/255.)**2.2*k; f=f/(1+f*.55); L=f@np.array([.09,.62,.29],np.float32); ds=.32 if ton=='n' else .0; f=f*ds+L[...,None]*(1-ds); f=np.clip(f,0,1)**(1/2.2)
    f=f*f*(3-2*f)*.55+f*.45; L=f.mean(2,keepdims=True)
    if ton=='b': A=np.array([.055,.02,.10],np.float32);B=np.array([.20,.09,.62],np.float32);C=np.array([.90,.90,1.],np.float32); f=np.where(L<.5,A+(B-A)*L*2,B+(C-B)*(L*2-1))
    else: f=f*np.array([.93,.95,1.02],np.float32)+np.array([.030,.012,.050],np.float32)*(1-L)
    h,w=f.shape[:2]; yy,xx=np.mgrid[0:h,0:w]; r=((xx/w-.5)/.62)**2+((yy/h-.5)/.66)**2; orta=np.exp(-(((yy/h-.5)/.20)**2)); f=f*(1-.55*np.clip(r,0,1))[...,None].astype(np.float32)*(1-.20*orta)[...,None].astype(np.float32)*.97
    f=f+fl*np.array([.30,.26,.42],np.float32); f=cv2.addWeighted(f,1.5,cv2.GaussianBlur(f,(0,0),1.3),-.5,0); return np.clip(f,0,1)
class Film:
    def __init__(s,W=2160):
        s.W=W; s.Hh=W*16//9; s.pw=sync_playwright().start(); s.b=s.pw.chromium.launch(); s.pg=s.b.new_page(viewport={'width':1080,'height':1920},device_scale_factor=W/1080); s.pg.goto('file://'+H+'/index.html'); s.pg.evaluate('window.hazir'); s.pg.wait_for_timeout(300)
        r=np.random.default_rng(1); s.gr=[cv2.GaussianBlur(r.normal(0,1,(s.Hh+64,W+64)).astype(np.float32),(0,0),W/2160*1.1) for _ in range(3)]; s.gr=[np.clip(g/g.std()*4.2,-14,14).astype(np.int8) for g in s.gr]; s.r=r; s.kl=None
    def kare(s,t):
        W,Hh=s.W,s.Hh; s.pg.evaluate(f'render({t})'); kag=kp[0]<=t<kp[1]
        if kag: x=cv2.imdecode(np.frombuffer(s.pg.screenshot(type='jpeg',quality=96),np.uint8),1)
        else:
            i=max(k for k,(a,_) in enumerate(K) if a<=t+1e-6); a,ad=K[i]; no,g,cx,ton=Y[ad]
            if s.kl is None or s.kl[0]!=i: k=Klip(no); s.kl=(i,k,kazan(k,g,cx))
            u=t-a; D=(K[i+1][0] if i+1<len(K) else SURE)-a; im=s.kl[1].at(g+u*.92,cx); fl=.55*np.exp(-u*22) if i else 0; f=renk(im,ton,s.kl[2],fl)
            if ad=='son_bordo': f=f*.42   # logo okunurluğu
            if t>84.2: f=f*max(0,1-(t-84.2)/.8)
            h,w=f.shape[:2]; z=(1.0+.055*min(u,4)/2+.085*np.exp(-u*13)) if i%2==0 else (1.075-.035*min(u,2)+.085*np.exp(-u*13)); sc=max(Hh/h,W/w)*max(1.0,z); M=np.float32([[sc,0,W/2-sc*w/2+np.sin(t*1.7)*W*.0022],[0,sc,Hh/2-sc*h/2+np.cos(t*1.3)*W*.0018]])
            x=cv2.warpAffine((f*255).astype(np.uint8),M,(W,Hh),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
        ox,oy=s.r.integers(0,64,2); G=s.gr[s.r.integers(3)][oy:oy+Hh,ox:ox+W]
        if kag: G=G//3
        x=cv2.add(x,cv2.merge([G]*3),dtype=cv2.CV_8U)
        if not kag:
            y0,y1=440,1620; p=cv2.imdecode(np.frombuffer(s.pg.screenshot(type='png',omit_background=True,clip=dict(x=0,y=y0,width=1080,height=y1-y0)),np.uint8),-1); q=W//1080 if W>=1080 else W/1080; Y0=int(y0*W/1080); S=x[Y0:Y0+p.shape[0]]; al=p[...,3]
            ys=np.where(al.any(1))[0]
            if len(ys):
                a0,a1=ys[0],ys[-1]+1; A=cv2.merge([255-al[a0:a1]]*3); S[a0:a1]=cv2.add(cv2.multiply(S[a0:a1],A,scale=1/255),cv2.multiply(p[a0:a1,:,:3],cv2.merge([al[a0:a1]]*3),scale=1/255))
        return x
    def kapat(s): s.b.close(); s.pw.stop()
if __name__=='__main__':
    if sys.argv[1]=='kare':
        F=Film(360); T=[F.kare(float(t)) for t in sys.argv[2].split(',')]; F.kapat(); n=9
        while len(T)%n: T.append(T[0]*0)
        cv2.imwrite(sys.argv[3],np.vstack([np.hstack(T[i:i+n]) for i in range(0,len(T),n)]))
    else:
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; W=int(sys.argv[5]) if len(sys.argv)>5 else 2160; F=Film(W)
        p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{W*16//9}','-r','60','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-threads','2','-crf','20','-maxrate','34M','-bufsize','60M','-g','120','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','60000',o],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(F.kare(n/60).tobytes())
        p.stdin.close(); p.wait(); F.kapat(); print('tamam',a,b)
