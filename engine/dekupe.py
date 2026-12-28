"""python3 dekupe.py ad... → png dizisi: media/dek/<ad>/0000.webp (12 kare/sn, S/B, beyaz kesim kenarı)"""
import mat,cv2,numpy as np,sys,os,json,glob
K=open('../stok/sira.txt').read().split('\n');OUT='/home/user/bktechin-edit/projeler/yil-sonu-karma/media/dek/'
A=dict(el=(112,17.0,1.7),para=(18,8.5,1.6),sirt=(17,2.0,3.6),telefon=(66,.8,1.8),gulus=(50,5.5,2.2),mutlu=(13,.3,2.2),hasta=(30,1.5,2.2),kamera=(97,1.6,1.6),foto=(111,3.5,1.6),kalem=(91,1.5,1.5),tokalas=(88,3.9,1.6),saat=(16,8,1.6))
def don(x,a):
    a=np.clip((a-.22)/.62,0,1);g=cv2.cvtColor(x,6).astype(np.float32)/255
    m=a>.6
    if m.sum()>500: lo,hi=np.percentile(g[m],[1.5,98.5]);g=np.clip((g-lo)/max(.12,hi-lo),0,1)
    g=g**.86;g=.45*g+.55*g*g*(3-2*g);g=cv2.addWeighted(g,1.5,cv2.GaussianBlur(g,(0,0),1.6),-.5,0)
    c=cv2.merge([g*.985,g*.985,g])*.97+.02
    P=16;c=cv2.copyMakeBorder(c,P,0,0,0,cv2.BORDER_REPLICATE);a=cv2.copyMakeBorder(a,P,0,0,0,cv2.BORDER_CONSTANT)
    b=(cv2.GaussianBlur(a,(0,0),2)>.45).astype(np.float32);k=cv2.getStructuringElement(2,(17,17));o=cv2.GaussianBlur(cv2.dilate(b,k),(0,0),1.1)   # kesim kenarı
    rgb=c*a[...,None]+np.array([.93,.96,.98])*(1-a[...,None]);return np.dstack([np.clip(rgb,0,1)*255,np.maximum(o,a)*255]).astype('uint8')
if __name__=='__main__':
    m=mat.model('medium')
    for ad in sys.argv[1:]:
        i,t,s=A[ad];d=OUT+ad;os.makedirs(d,exist_ok=True);c=cv2.VideoCapture(f'../stok/k/{K[i]}.mp4');N=int(s*12)
        for n in range(N):
            c.set(0,(t+n/12)*1000);ok,x=c.read()
            if not ok:break
            cv2.imwrite(f'{d}/{n:04d}.webp',don(x,mat.alfa(m,x)),[64,88])
        print(ad,n+1,flush=True)
