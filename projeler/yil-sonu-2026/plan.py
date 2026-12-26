"""Hangi kareler gerçekten render edilecek: hızlı hareket → her kare, yavaş hareket → 5 karede bir (arası optik akışla doldurulur)."""
import numpy as np,json,sahne
T=int(sahne.SURE*30); P=None; v=[]
for f in range(T):
    d=sahne.durum(f/30); on=d['s'].max(1)>.02; cam=np.array(d['cam'][0])/6
    if P is not None:
        m=on&P[2]; q=(np.abs(d['p']-P[0]).max(1)+.5*np.abs(d['r']-P[1]).max(1)*d['s'].max(1)+np.abs(d['s']-P[3]).max(1))[m]; v.append(max(q.max() if len(q) else 0,np.abs(cam-P[4]).max(),(on!=P[2]).any()*1.,np.abs(d['fon']-P[5]).max()*3))
    P=(d['p'],d['r'],on,d['s'],cam,d['fon'])
v=np.array([v[0]]+v); hizli=v>.05; hizli=np.convolve(hizli,np.ones(3),'same')>0
K=[f for f in range(T) if hizli[f] or f%5==0 or f==T-1]; json.dump(K,open('plan.json','w')); print(T,'kareden',len(K),'render; hızlı',hizli.sum())
