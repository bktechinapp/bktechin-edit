#!/usr/bin/env python3
"""Özgün müzik + efekt (tamamı sentez, telifsiz). Efektler film.js'in verdiği CUES zamanlarına oturur. 120 BPM."""
import sys,json,numpy as np
from scipy.signal import butter,sosfilt,fftconvolve
from scipy.io import wavfile
SR=48000; J=json.load(open(sys.argv[1])); D=J['d']; N=int((D+1)*SR); R=np.random.default_rng(4)
mus=np.zeros((N,2)); fx=np.zeros((N,2)); send=np.zeros((N,2)); duck=np.ones(N)
tt=lambda d:np.arange(int(d*SR))/SR
def bp(x,lo,hi): return sosfilt(butter(2,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f): return sosfilt(butter(2,f,'low',fs=SR,output='sos'),x)
def put(b,t,x,g=1,pan=0,s=0):
    i=int(max(0,t)*SR); x=x[:max(0,N-i)]; st=np.stack([x*np.sqrt((1-pan)/2),x*np.sqrt((1+pan)/2)],1)*1.414*g; b[i:i+len(x)]+=st
    if s: send[i:i+len(x)]+=st*s
def kick(): t=tt(.42); return np.sin(2*np.pi*(46*t+ 11*(1-np.exp(-t*26))/2.6))*np.exp(-t*8)+.25*bp(R.normal(size=len(t)),1500,6000)*np.exp(-t*220)
def hat(d=60): t=tt(.09); return bp(R.normal(size=len(t)),7000,15000)*np.exp(-t*d)
def clap(): t=tt(.25); return bp(R.normal(size=len(t)),900,4200)*(np.exp(-t*24)+.7*np.exp(-np.abs(t-.012)*300))
def pluck(f,d=1.6): t=tt(d); return sum(np.sin(2*np.pi*f*k*t*(1+.0004*k*k))*np.exp(-t*(2.2+1.7*k))/k**1.5 for k in range(1,7))*(1-np.exp(-t*900))
def bass(f,d): t=tt(d); return np.tanh(1.6*lp(sum(np.sin(2*np.pi*f*k*t)/k for k in range(1,8)),320))*np.minimum(1,np.minimum(t*200,(d-t)*30))
hz=lambda m:440*2**((m-69)/12)
# Am9 – Fmaj7 – Cmaj9 – Gsus : gerilim → çözülme. Bölümler videodan bağımsız 2 sn'lik ölçü
CH=[(33,[57,60,64,71]),(29,[53,57,60,64]),(36,[55,60,64,67]),(31,[55,60,62,67])]
cues=J['c']; hits=[t for t,k in cues if k=='hit']; cuts=[t for t,k in cues if k in('whoosh','cut')]
drop=J.get('drop') or next((t for t,k in cues if k=='open'),D*.6)-.35; sakin=J.get('sakin') or ([(5.0,7.5)] if D>20 else [])   # sakin: davulun sustuğu aralıklar
b=0.0
while b<D:
    bar=int(b//2); root,ch=CH[bar%4]; beat=int(round(b*2)); quiet=any(p<=b<q for p,q in sakin); last=b>D-1.6
    if beat%4==0:
        for i,m in enumerate(ch): t=tt(2.6); put(mus,b,lp(sum(np.sin(2*np.pi*hz(m)*(1+q)*t+i) for q in(-.003,0,.003)),1400)*np.minimum(t*2,1)*np.exp(-t*.9),.030,(i-1.5)/2,.5)
    if not quiet and not last and J.get('agir'):   # ağır, yarım tempo
        q=beat%8
        if q in(0,5) or (q==3 and b>=drop): put(mus,b,kick(),.72); n_=int(b*SR); duck[n_:n_+12000]=np.minimum(duck[n_:n_+12000],np.linspace(.3,1,len(duck[n_:n_+12000])))
        if q==4 and b>=2.5: put(mus,b,clap(),.26,0,.55)
        if q%4==0: put(mus,b,bass(hz(root),1.7),.24)
        put(mus,b+.25,hat(90),.05,.3)
        if b>=drop: [put(mus,b+z,hat(120),.045,-.4) for z in(.125,.375)]
    elif not quiet and not last:
        put(mus,b,kick(),.62); duck[int(b*SR):int(b*SR)+9600]=np.minimum(duck[int(b*SR):int(b*SR)+9600],np.linspace(.35,1,len(duck[int(b*SR):int(b*SR)+9600])))
        put(mus,b+.25,hat(),.10,.3); put(mus,b+.25,bass(hz(root),.22),.24)
        if b>=2.5 and beat%2==1: put(mus,b,clap(),.17,0,.25)
        if b>=drop: [put(mus,b+q,hat(110),.055,-.4) for q in(.125,.375)]; put(mus,b,bass(hz(root),.2),.15)
    seq=[0,2,1,3,2,1,3,2]; put(mus,b,pluck(hz(ch[seq[beat%8]]+12)),.075,.35*(-1)**beat,.6)
    if b>=drop: put(mus,b+.25,pluck(hz(ch[seq[(beat+3)%8]]+24),1),.035,-.4,.7)
    b+=.5
def whoosh(): t=tt(.62); x=R.normal(size=len(t)); e=np.exp(-((t-.24)/.10)**2); return (bp(x,300,1400)*e+.5*bp(x,1800,6000)*np.exp(-((t-.27)/.07)**2))
def boom(): t=tt(1.3); return np.sin(2*np.pi*(38*t+9*(1-np.exp(-t*12))/1.2))*np.exp(-t*3.4)+.2*lp(R.normal(size=len(t)),500)*np.exp(-t*14)
def metal(f): t=tt(1.1); return sum(np.sin(2*np.pi*f*q*t)*np.exp(-t*(7+3*i)) for i,q in enumerate((1,2.76,5.4,8.93)))/3
for t,k in cues:
    p=float(R.uniform(-.3,.3))
    if k=='whoosh': put(fx,t-.24,whoosh(),.55,p,.2)
    if k=='tick': put(fx,t,bp(R.normal(size=1400),2500,9000)*np.exp(-np.arange(1400)/130),.22,p,.15)
    if k=='hit': put(fx,t,boom(),.50,0,.12); put(fx,t,clap(),.10,0,.6)
    if k=='key': put(fx,t+R.uniform(0,.008),bp(R.normal(size=1500),1600,5200)*np.exp(-np.arange(1500)/150),.20*R.uniform(.7,1),p)
    if k=='kesme': put(fx,t-.03,bp(R.normal(size=int(.16*SR)),400,3800)*np.exp(-tt(.16)*34),.13,p,.18)
    if k=='kagit': u=tt(.26); put(fx,t-.05,bp(R.normal(size=len(u)),1400,9000)*np.sin(np.pi*np.minimum(1,u/.26))**1.5*(.6+.4*np.sin(2*np.pi*23*u)),.20,p,.12)
    if k=='shutter': put(fx,t,bp(R.normal(size=1900),1800,8000)*(np.exp(-np.arange(1900)/90)+.7*np.exp(-np.abs(np.arange(1900)-1100)/120)),.30,p,.12)
    if k=='yukselis': u=tt(1.35); put(fx,t,bp(R.normal(size=len(u)),500,7000)*(u/1.35)**2.6,.22,0,.3)
    if k=='kup': n=int(.12*SR); u=tt(.12)[:n]; q=R.uniform(.8,1.35); put(fx,t+R.uniform(-.015,.015),(np.sin(2*np.pi*760*q*u)*.6+np.sin(2*np.pi*1890*q*u)*.3)*np.exp(-u*75)+bp(R.normal(size=len(u)),900,5000)*np.exp(-u*160)*.5,.13*R.uniform(.6,1),float(R.uniform(-.7,.7)),.12)
    if k=='pop': u=tt(.14); put(fx,t,np.sin(2*np.pi*(520*u+1500*u*u))*np.exp(-u*32),.20,p,.3)
    if k=='low': u=tt(.5); put(fx,t,np.sin(2*np.pi*(190*u-90*u*u))*np.exp(-u*7),.26,0,.4)
    if k=='strike': u=tt(.3); put(fx,t,bp(R.normal(size=len(u)),1200,7000)*np.sin(np.pi*u/.3)**2,.42,-.1,.15)
    if k=='open': put(fx,t,metal(620),.10,.2,.9); u=tt(1.6); put(fx,t-1.6,bp(R.normal(size=len(u)),800,9000)*(u/1.6)**3,.16,0,.3)
    if k=='snap': put(fx,t,metal(1180),.12,.1,.8); put(fx,t,boom(),.42); put(fx,t-.02,clap(),.2)
ir=R.normal(size=(int(2.2*SR),2))*np.exp(-tt(2.2)*3)[:,None]; ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([bp(fftconvolve(send[:,c],ir[:,c])[:N],200,7000) for c in(0,1)],1)
x=mus*(.55+.45*duck)[:,None]+fx+wet*.55; x=x[:int(D*SR)]
if J.get('vo'):   # seslendirme: temizle, sıkıştır, müziği altına indir
    from scipy.signal import resample_poly
    r,v=wavfile.read(J['vo']); v=v.astype(float)/(32768 if v.dtype==np.int16 else 1); v=resample_poly(v,160,147) if r==44100 else v
    v=np.pad(v,(0,max(0,len(x)-len(v))))[:len(x)]; v=sosfilt(butter(2,75,'high',fs=SR,output='sos'),v); v=v+.35*bp(v,2500,6500)
    env=np.sqrt(np.maximum(1e-9,sosfilt(butter(1,9,'low',fs=SR,output='sos'),v**2))); v=v*np.minimum(2.2,(.10/np.maximum(env,.03))**.45)
    ac=(env>.012).astype(float); k=int(.28*SR); ac=np.minimum(1,__import__('scipy.ndimage',fromlist=['x']).uniform_filter1d(ac,k)*2)
    x=x*(.115/np.sqrt((x**2).mean())); m=x*(1-.60*ac)[:,None]; oda=fftconvolve(v,ir[:int(.5*SR),0])[:len(v)]*.05
    v=v*(.17/np.sqrt((v[env>.012]**2).mean())); print('ses/müzik farkı dB %.1f'%(20*np.log10(np.sqrt((v[ac>.9]**2).mean())/np.sqrt((m[ac>.9]**2).mean())))); dy=np.ones(len(x)); [dy.__setitem__(slice(int(p*SR),int(q*SR)),.62) for p,q in sakin]; dy[int(drop*SR):]*=1.12; dy=__import__('scipy.ndimage',fromlist=['x']).uniform_filter1d(dy,int(.5*SR)); x=m*dy[:,None]+(v+oda)[:,None]
f=int(.7*SR); x[-f:]*=np.linspace(1,0,f)[:,None]**1.3
rms=np.sqrt((x**2).mean()); x=np.tanh(x*((.16 if J.get('vo') else .185)/rms)); x*=.89/abs(x).max(); wavfile.write(sys.argv[2],SR,(x*32767).astype(np.int16))
