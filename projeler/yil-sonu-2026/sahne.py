"""Yıl sonu filmi: 1000 küpün 89 saniyelik koreografisi. python3 sahne.py <çıktı> <W> <spp> <kare,kare | a:b:adım>"""
import sys,os,json,math,numpy as np
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../../3d')
Z=json.load(open(H+'/zaman.json')); w=lambda i,j,k=0:Z['cumle'][f'{i}_{j}'][0]+k*(Z['cumle'][f'{i}_{j}'][1]-Z['cumle'][f'{i}_{j}'][0]); SC=Z['sahne']; SURE=Z['sure']
TK=Z['cumle']['8_0c'][0]; N=1000; R=np.random.default_rng(26)
lin=lambda h:np.array([((c/12.92) if c<=.04045 else ((c+.055)/1.055)**2.4) for c in (int(h[i:i+2],16)/255 for i in(0,2,4))])
BORDO,KOYU,BEYAZ,KAGIT,GRI,PARLAK=map(lin,('6e0820','1c0208','ebe7e5','f4f1ee','cfc8c5','a80c32'))
G=dict(  # 7x11, kalın rakamlar
 r0=".#####.|#######|##...##|##...##|##...##|##...##|##...##|##...##|##...##|#######|.#####.",
 r2=".#####.|#######|##...##|.....##|....###|...###.|..###..|.###...|###....|#######|#######",
 r6=".#####.|#######|##...##|##.....|######.|#######|##...##|##...##|##...##|#######|.#####.",
 r7="#######|#######|##...##|.....##|....###|....##.|...###.|...##..|..###..|..##...|..##...")
def form(p,s,c,r=None):
    """eksik küpleri görünmez yapıp 1000'e tamamlar"""
    p=np.asarray(p,float); n=len(p); P=np.zeros((N,3)); P[:n]=p; P[n:]=p[R.integers(0,n,N-n)] if n else 0
    S=np.zeros((N,3)); S[:n]=np.broadcast_to(np.asarray(s,float).reshape(-1,1) if np.ndim(s)==1 and len(np.atleast_1d(s))==n else np.asarray(s,float),(n,3))
    C=np.ones((N,4)); C[:n,:3]=c; C[n:,:3]=np.asarray(c).reshape(-1,3)[0]; Q=np.zeros((N,3)); 
    if r is not None: Q[:n]=r
    return dict(p=P,s=S,c=C,r=Q,n=n)
def rakam(ks,cell=.47,cols=2,cz=.9,n=365,gap=.75,c=BEYAZ):
    p=[]; W=7*cell+gap; Hh=11*cell+gap
    for i,k in enumerate(ks):
        x0=(i%cols-(cols-1)/2)*W; z0=cz+((len(ks)//cols-1)/2-i//cols)*Hh
        for a,row in enumerate(G['r'+k].split('|')):
            for b,ch in enumerate(row):
                if ch=='#': p.append((x0+(b-3)*cell,0,z0+(5-a)*cell))
    m=len(p); 
    while len(p)<n: q=p[(len(p)*7)%m]; p.append((q[0],q[1]+cell*(1+(len(p)-m)//m),q[2]))   # kalan günler ikinci kat
    return form(p[:n],cell*.95,c)
def bloklar(n,cell=.5,cols=2,cz=-2.3,dx=2.9,dz=2.35,renk=None):
    p=[];c=[]
    for i in range(n):
        x0=(i%cols-(cols-1)/2)*dx; z0=cz+((n//cols-1)/2-i//cols)*dz
        for a in range(36): p.append((x0+(a%4-1.5)*cell,(a//12-1)*cell,z0+(a//4%3-1)*cell)); c.append(BEYAZ if renk is None else renk[i])
    return form(p,cell*.97,np.array(c))
def basamak(n=360,cell=.42,cz=-7.0,c=BEYAZ):
    # 6 sütun, yükselen; kesit 3x2
    h=[3,5,7,10,14,21]; p=[]
    for i,k in enumerate(h):
        for z in range(k):
            for a in range(6): p.append(((i-2.5)*1.52+(a%3-1)*cell,(a//3)*cell,cz+z*cell))
    return form(p,cell*.97,c)
def blok(nx,ny,nz,cell,cz,c,adet=None,oran=.97):
    p=[((x-(nx-1)/2)*cell,(y-(ny-1)/2)*cell,cz+(z-(nz-1)/2)*cell) for z in range(nz) for y in range(ny-1,-1,-1) for x in range(nx)]
    return form(p[:adet],cell*oran,c)
def halka(n=360,r=4.35,cz=-1.6,s=.20,c=BEYAZ):
    p=[];q=[]
    for i in range(n):
        a=math.pi/2-2*math.pi*(i//3)/(n//3); k=i%3-1; rr=r+k*.225; p.append((rr*math.cos(a),0,cz+rr*math.sin(a))); q.append((0,-a,0))
    return form(p,s,c,q)
def kemer(c=BORDO,cz=-6.6):
    p=[];q=[];col=[]; T=27
    for i in range(T):
        a=math.pi*(1-(i+.5)/T); key=i==T//2
        for k in range(3):
            for d in range(3): r=3.15+k*.40; p.append((r*math.cos(a),(d-1)*.42,cz+2.42+r*math.sin(a))); q.append((0,-(a-math.pi/2),0)); col.append(PARLAK if key else c)
    for sx in(-1,1):
        for z in range(6):
            for k in range(3):
                for d in range(3): p.append((sx*(3.15+k*.40),(d-1)*.42,cz+z*.42)); q.append((0,0,0)); col.append(c)
    return form(p,.395,np.array(col),q)
def satir(c=BEYAZ):
    p=[]
    for i,n in enumerate((10,13,17,21)):
        for x in range(n):
            for a in range(4): p.append((-4.2+x*.42,(a%2)*.42,3.1-i*2.75+(a//2)*.42))
    return form(p,.405,c)
LG=[[(74,157),(74,205),(184,266),(184,219)],[(74,15),(74,63),(184,124),(184,77)],[(256.5,33.3),(202.5,1),(157,26.5),(210,59.2),(210,160),(1.4,38.2),(1.4,244),(57,276.5),(100,250.5),(46,218.2),(46,117.8),(256.5,237.8)]]
def icinde(x,y,P):
    r=False; j=len(P)-1
    for i in range(len(P)):
        (a,b),(c,d)=P[i],P[j]
        if (b>y)!=(d>y) and x<(c-a)*(y-b)/(d-b)+a: r=not r
        j=i
    return r
def logo(gen=6.4,cz=1.6,st=7.3,c=BEYAZ):
    p=[];k=gen/258
    for i in range(int(258/st)+1):
        for j in range(-20,int(290/st)+20):
            x=1.4+st*(i+.5); y=38.2+(x-1.4)*.585+j*st+st*.5
            if any(icinde(x,y,q) for q in LG): p.append(((x-129)*k,0,cz-(y-139)*k))
    f=form(p,st*k*.965,c); f['s'][:f['n'],1]*=3.2; return f
def dagit(f,yaric=16,n=None,c=None,don=3):
    g={k:(v.copy() if hasattr(v,'copy') else v) for k,v in f.items()}; u=R.normal(size=(N,3)); u/=np.linalg.norm(u,axis=1)[:,None]; g['p']=u*yaric*R.uniform(.7,1.3,(N,1)); g['p'][:,1]=g['p'][:,1]*.4-3; g['r']=R.uniform(-don,don,(N,3)); 
    if c is not None: g['c'][:,:3]=c
    return g
def bulut(n=70,c=BORDO,s=(.25,.8)):
    """logolar sahnesi: kenarlarda süzülen küpler"""
    x=R.uniform(4.2,6.4,n)*R.choice([-1,1],n); f=form(np.stack([x,R.uniform(0,4.5,n),R.uniform(-9,9,n)],1),R.uniform(*s,n),c,R.uniform(-1.5,1.5,(n,3))); return f
# ---- zaman çizelgesi: (başlangıç, süre, hedef, kademelenme, yay yüksekliği, dönüş turu, sıralama)
D26=rakam('2026'); D27=rakam('2027'); D27['p'][:365]=rakam('2027')['p'][:365]
renk10=[BORDO]*8+[GRI]*2
B48=blok(4,4,3,1.02,.9,BORDO); B48['p'][48]=(-1.5*1.02,1.5*1.02,0.9+1.02*1.75); B48['s'][48]=(.99,.99,.495); B48['n']=49
TEK=form([(0,0,-1.9)],3.1,PARLAK,[(0,0,.6)])
YIRMI=form([(-2.9,0,-6.6)]+[(2.4,0,-6.6+i*.69) for i in range(20)],.67,np.array([BEYAZ]+[PARLAK]*20))
MEGA=blok(10,10,10,.60,-3.0,BEYAZ,970)
LOGO=logo(); nl=LOGO['n']; son=int(np.argmin(np.abs(LOGO['p'][:nl]-np.array([0,0,1.6])).sum(1))); 
LB=logo(); LB['p'][son]=(0,-6,-5.2); LB['s'][son]=(1.15,1.15,1.15); LB['c'][son,:3]=BEYAZ; LB['r'][son]=(.5,0,.7)
LK=logo(5.4,2.3)
_d=np.linalg.norm(LOGO['p'][:nl]-LOGO['p'][son],axis=1)/LOGO['s'][son,0]; _k=np.where((_d<2.05)&(_d>0))[0]   # eksik parça: büyük kilit küp
for _f in (LOGO,LB,LK): _f['s'][_k]=0
for _f in (LOGO,LK): _f['s'][son]*=3.3; _f['s'][son,1]*=.45
KF=[(-1.05,1.15,D26,.45,3,.5,'x'),
 (w(0,1)-.35,.8,bloklar(10),.45,2.5,.5,'r'),
 (w(0,2)-.25,1.0,'yagmur',.5,0,1,'r'),
 (w(0,3)-.15,.95,basamak(),.9,2,.5,'x'),
 (SC[1]-.35,.7,'bos',.25,3,1,'r'),
 (w(1,0)+.55,.55,B48,3.1,0,0,'i'),
 (SC[2]-.35,.8,TEK,.3,1,.5,'i'),
 (w(2,1,.42),.7,YIRMI,1.25,2.5,1,'i'),
 (SC[3]-.3,.9,MEGA,3.4,4,1,'z'),
 (SC[4]-.45,.9,bulut(),.5,3,1,'r'),
 (SC[5]-.45,1.0,'halkagel',.5,3,1,'i'),
 (SC[6]-.45,.9,bloklar(10,.44,2,-1.9,3.6,2.05,renk10),.5,2.5,.5,'i'),
 (w(6,1)-.2,1.0,kemer(),1.0,2.5,.5,'x'),
 (SC[7]-.45,1.0,D26,.6,3,.5,'x'),
 (w(7,1)-.25,.75,D27,.5,2.2,1,'x'),
 (w(7,2)-.3,.8,satir(),1.3,2,.5,'x'),
 (SC[8]-.45,1.6,LB,1.6,3,1,'r'),
 (TK,.55,LOGO,0,0,1,'i'),
 (w(8,1)-.45,.7,LK,0,0,0,'i')]
HALKA=halka(); YAG=dagit(basamak(),9); YAG['s'][:]=.42; YAG['c'][:,:3]=PARLAK*.8; YAG['p'][:,0]=R.uniform(-5.5,5.5,N); YAG['p'][:,2]=R.uniform(-10,10,N); YAG['p'][:,1]=R.uniform(-2,5,N); YAG['s'][420:]=0
BOS=dagit(B48,17); BOS['s'][:]=0; BOS['c'][:,:3]=BORDO
def hedef(f): return {'yagmur':YAG,'bos':BOS,'halkagel':HALKA}.get(f,f) if isinstance(f,str) else f
SIRA={}; eio=lambda x:np.where(x<.5,8*x**4,1-(-2*x+2)**4/2); eo=lambda x:1-(1-x)**3
for i,k in enumerate(KF):
    f=hedef(k[2]); q=f['p']; o={'x':q[:,0]*.7+q[:,2]*.3,'z':q[:,2]+q[:,1]*-.02,'r':R.random(N),'i':np.arange(N)*1.}[k[6]]+R.random(N)*.01
    n=f['n']; rk=np.zeros(N); rk[:n]=np.argsort(np.argsort(o[:n]))/max(1,n-1); rk[n:]=R.random(N-n)*.6; SIRA[i]=(rk,R.uniform(-1,1,(N,3)),R.integers(-1,2,(N,3)))
def kupler(t):
    f=hedef(KF[0][2]); a=dagit(f,15) if not hasattr(kupler,'a') else kupler.a; kupler.a=a
    cur={k:a[k].copy() for k in 'psrc'}
    for i,(t0,d,h,st,yay,tur,_) in enumerate(KF):
        if t<t0: break
        g=hedef(h); rk,u,m=SIRA[i]; p=np.clip((t-t0-rk*st)/d,0,1); e=eio(p)[:,None]; arc=np.sin(np.pi*np.clip(e,0,1))
        for k in 'ps': cur[k]=cur[k]*(1-e)+g[k]*e
        cur['p']+=arc*u*yay*np.array([.45,-.8,.35]); 
        q=np.round(cur['r']/(math.pi/2))*0; cur['r']=cur['r']*(1-e)+g['r']*e+m*2*math.pi*tur*(e-(e>=1))*(tur>0)
        ec=np.clip(e*1.6-.3,0,1); cur['c']=cur['c']*(1-ec)+g['c']*ec
        if i==5:  # yukarıdan düşen bütçe küpleri
            fall=(1-np.clip((t-t0-rk*st)/d,0,1)**2)[:,None]; n=g['n']; z=np.clip((t-t0-rk*st)/d,0,1)
            cur['p'][:n]=g['p'][:n]; cur['p'][:n,2:3]+=fall[:n]*16; cur['s'][:n]=g['s'][:n]*(z[:n,None]>0); cur['r'][:n]=0
    return cur
def yum(t,ks):
    """[(t,değer)] yumuşak geçiş"""
    v=np.array(ks[0][1],float)
    for t0,x,d in ks[1:]:
        e=min(1,max(0,(t-t0)/d)); e=e*e*e*(e*(6*e-15)+10); v=v*(1-e)+np.array(x,float)*e
    return v
FON=[(0,BORDO*.75),(SC[1]-.3,KAGIT,.5),(SC[2]-.3,KOYU,.5),(SC[3]-.3,BORDO*.75,.5),(SC[4]-.4,KAGIT,.5),(SC[5]-.4,KOYU,.5),(SC[6]-.4,KAGIT,.5),(SC[7]-.4,BORDO*.75,.5),(SC[8]-.4,KOYU,.8),(w(8,1)-.45,BORDO*.62,.5)]
IK=[(0,(1450,260,800))]+[(SC[i]-.35,v,.5) for i,v in {1:(900,200,300),2:(1500,220,1500),3:(1000,300,380),4:(900,200,300),5:(1500,200,1500),6:(900,200,300),7:(1450,260,800),8:(1400,160,1500)}.items()]
AM=[(0,.22)]+[(SC[i]-.35,v,.5) for i,v in {1:.68,2:.16,3:.22,4:.68,5:.16,6:.68,7:.22,8:.12}.items()]
# kamera: (konum, bakış, kadraj genişliği)
o3=lambda x,z:(x,-24,z)
CAM=[(0,(*o3(-3.5,2.5),0,0,0,9.2)),(.3,(*o3(1.5,.6),0,0,0,10),2.2),(w(0,1)-.4,(*o3(4.5,3.5),0,0,0,10.2),1.2),(w(0,3)-.3,(*o3(-6,1.5),0,0,0,10.4),2.6),
 (SC[1]-.35,(-13,-20,12,0,0,0,10.6),.7),(SC[1]+.6,(9,-22,11,0,0,.2,10),SC[2]-SC[1]-.8),
 (SC[2]-.35,(*o3(0,2),0,0,0,10),.7),(w(2,1),(*o3(0,1),0,0,0,10.2),2.),
 (SC[3]-.4,(-15,-19,10,0,0,-.2,13.2),1.2),(SC[3]+.8,(14,-20,11,0,0,-.2,11.6),SC[4]-SC[3]-1.2),
 (SC[4]-.45,(*o3(0,0),0,0,0,10),.8),(SC[5]-.45,(*o3(-9,5),0,0,0,10.6),.8),(SC[5]+.5,(*o3(0,0),0,0,0,10),2.6),
 (SC[6]-.45,(*o3(-6,4),0,0,0,10.2),.8),(SC[6]+.3,(*o3(3,2),0,0,0,10),3.2),(w(6,1)-.2,(*o3(-5,1.5),0,0,0,10),1.6),(w(6,1)+1.4,(*o3(4,2),0,0,0,9.8),3.6),
 (SC[7]-.45,(*o3(-3,2),0,0,0,10),.9),(w(7,1)-.3,(*o3(3,1),0,0,0,10),1.6),(w(7,2)-.3,(*o3(-4,2),0,0,0,10),1.6),
 (SC[8]-.45,(*o3(5,2),0,0,0,10.6),1.2),(SC[8]+.8,(*o3(-3,1.5),0,0,0,9.8),6.8),(TK-.4,(*o3(0,0),0,0,0,10),1.)]
def durum(t):
    f=kupler(t); r=f['r']; a=float(yum(t,AM)); 
    for q,(s0,s1,k) in enumerate([(SC[2]-.1,w(2,1,.42)+.3,1)]):   # tek küp döner
        if s0<t<s1: r[0,2]+=(t-s0)*.55
    if SC[5]-.3<t<SC[6]:  # 360 küplük halka: söylenen hizmet kadar dolar
        k=np.interp(t,Z['hizmet_t'],np.arange(len(Z['hizmet_t'])))/12*369; i=np.arange(360); on=np.clip((k-i)/8,0,1)[:,None]
        e=min(1,(t-SC[5]+.3)/.8); base=BORDO*.55; f['c'][:360,:3]=f['c'][:360,:3]*(1-e)+(base*(1-on)+BEYAZ*on)*e
        bump=np.exp(-((k-i)/7)**2)*(k<359.5); f['s'][:360]*=(1+.55*bump)[:,None]
        z=max(0,t-Z['hizmet_t'][-1]); e2=min(1,z/1.2); e2=e2*e2*(3-2*e2); an=2*math.pi*e2; x,zc=f['p'][:360,0].copy(),f['p'][:360,2]+1.6; f['p'][:360,1]+=np.sin(an)*x*.0; f['p'][:360,0]=x*np.cos(an)+zc*np.sin(an); f['p'][:360,2]=-x*np.sin(an)+zc*np.cos(an)-1.6; f['r'][:360,1]+=an
    if SC[4]-.2<t<SC[5]: f['r']+=np.linspace(-1,1,N)[:,None]*(t-SC[4])*.5; f['p'][:,2]+=np.sin(t*.8+np.arange(N))*.25
    if SC[6]<t<w(6,1): 
        z=.10*np.sin(t*3+np.repeat(np.arange(10),36)*.9)*np.repeat([1]*8+[0]*2,36); f['p'][:360,1]-=z*2
    if SC[8]<t<TK+.6:  # eksik parça: bekleyen küp
        e=1-min(1,max(0,(t-TK)/.55)); f['r'][son]+=np.array([0,0,(t-SC[8])*.9])*e; f['p'][son,2]+=math.sin(t*1.7)*.2*e
    c=yum(t,CAM); d=dict(p=f['p'],r=f['r'],s=f['s'],c=np.clip(f['c'],0,1),fon=np.clip(yum(t,FON),0,1),isik=yum(t,IK),amb=a,cam=(tuple(c[:3]),tuple(c[3:6]),float(c[6])))
    return d
if __name__=='__main__':
    import kup; out,W,spp,sel=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; os.makedirs(out,exist_ok=True)
    if sel.startswith('plan'):  # plan:k/n → plan.json karelerinin k. parçası, önce anahtar kareler
        k,n=map(int,sel[5:].split('/')); P=json.load(open(H+'/plan.json')); fs=([f for f in P if f%5==0]+[f for f in P if f%5])[k::n]
    else: fs=range(*[int(x) for x in sel.split(':')]) if ':' in sel else [round(float(x)*30) for x in sel.split(',')]
    print('küp sayıları: 2026',D26['n'],'mega',MEGA['n'],'logo',nl); B=kup.build(W,W*16//9,spp); B['s'].render.threads_mode='FIXED'; B['s'].render.threads=int(os.environ.get('IS',os.cpu_count()))
    for f in fs:
        p=f'{out}/{f:04d}.jpg'
        if os.path.exists(p): continue
        kup.frame(B,durum(f/30),p)
