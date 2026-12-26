"""Render edilen karelerin arasını optik akışla doldurur, 1080x1920'ye büyütür. python3 ara.py <fon> <çıktı> [ilk son]"""
import sys,os,glob,cv2,numpy as np
from concurrent.futures import ProcessPoolExecutor
A,B=sys.argv[1:3]
def yaz(f,im):
    x=cv2.resize(im,(1080,1920),interpolation=cv2.INTER_LANCZOS4); x=cv2.addWeighted(x,1.35,cv2.GaussianBlur(x,(0,0),1.6),-.35,0); cv2.imwrite(f'{B}/{f:04d}.jpg',x,[1,92])
def is_(ab):
    cv2.setNumThreads(1); a,b=ab
    if os.environ.get('DEVAM') and all(os.path.exists(f'{B}/{f:04d}.jpg') for f in range(a,b or a+1)): return
    I=cv2.imread(f'{A}/{a:04d}.jpg'); yaz(a,I)
    if b is None or b-a<2: return
    J=cv2.imread(f'{A}/{b:04d}.jpg'); g=[cv2.createCLAHE(3,(8,8)).apply(cv2.cvtColor(q,6)) for q in(I,J)]; d=cv2.DISOpticalFlow_create(2); d.setFinestScale(0)
    F=d.calc(g[0],g[1],None); G=d.calc(g[1],g[0],None); h,w=g[0].shape; X,Y=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32)); wr=lambda im,f,k:cv2.remap(im,X+f[...,0]*k,Y+f[...,1]*k,1,borderMode=1)
    for f in range(a+1,b):
        t=(f-a)/(b-a); Ft=-(1-t)*t*F+t*t*G; Gt=(1-t)**2*F-t*(1-t)*G; p=wr(I,Ft,1).astype(np.float32); q=wr(J,Gt,1).astype(np.float32); yaz(f,np.clip(p*(1-t)+q*t,0,255).astype('uint8'))
if __name__=='__main__':
    os.makedirs(B,exist_ok=True); K=sorted(int(os.path.basename(p)[:4]) for p in glob.glob(A+'/*.jpg'))
    if len(sys.argv)>4: K=[k for k in K if int(sys.argv[3])<=k<=int(sys.argv[4])]
    with ProcessPoolExecutor(int(os.environ.get('IS',4))) as e: list(e.map(is_,zip(K,K[1:]+[None]),chunksize=4))
