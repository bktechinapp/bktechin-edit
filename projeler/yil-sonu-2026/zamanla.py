"""Cümle seslerini 89 sn'lik çizelgeye dizer → zaman.json + media/ses.wav. python3 zamanla.py <cümle klasörü>"""
import sys,json,subprocess,numpy as np,soundfile as sf,os
V=sys.argv[1]; H=os.path.dirname(os.path.abspath(__file__)); SR=44100; HEDEF=89.
S=[['0_0','0_1','0_2','0_3'],['1_0'],['2_0','2_1'],['3_0'],['4_0','4_1'],['5_0','5_1','5_2','5_3','5_4','5_5'],['6_0','6_1'],['7_0','7_1','7_2'],['8_0a','8_0b','8_0c','8_1','8_2']]
ARA={'8_0a':.10,'8_0b':.16,'8_0c':.55,'8_1':.22,'0_0':.35,'0_1':.2,'0_2':.15}; SON={0:.45,1:.55,3:.6,5:1.75}
BAS=.45; KUYRUK=2.5
bosluk=BAS+KUYRUK+sum(ARA.get(c,.2) for s in S for c in s[:-1])+sum(SON.get(i,.42) for i in range(8))
def kirp(c):
    x,_=sf.read(f'{V}/{c}.wav',dtype='float32'); n=441; e=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')); on=np.where(e>e.max()*.022)[0]; a,b=max(0,on[0]-700),min(len(x),on[-1]+2200); x=x[a:b]; f=600; x[:200]*=np.linspace(0,1,200); x[-f:]*=np.linspace(1,0,f); sf.write(f'{V}/k_{c}.wav',x,SR)
[kirp(c) for s in S for c in s]
ham=sum(sf.info(f'{V}/k_{c}.wav').duration for s in S for c in s); k=ham/(HEDEF-bosluk); print('ham',round(ham,1),'boşluk',round(bosluk,1),'tempo x%.3f'%k)
out=np.zeros(int(HEDEF*SR)); t=BAS; cum={}; sah=[]
for i,s in enumerate(S):
    sah.append(0 if i==0 else round(t-.2,3))
    for j,c in enumerate(s):
        x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{V}/k_{c}.wav','-af',f'atempo={k}','-f','f32le','-ac','1','-ar',str(SR),'-'],capture_output=True).stdout,np.float32)
        a=int(t*SR); x=x*(.09/np.sqrt((x**2).mean())); out[a:a+len(x)]+=x[:len(out)-a]; cum[c]=[round(t,3),round(t+len(x)/SR,3)]; t+=len(x)/SR+(ARA.get(c,.2) if j<len(s)-1 else SON.get(i,.42))
cum['8_0']=[cum['8_0a'][0],cum['8_0c'][1]]; g=[]
for c,n in (('5_1',2),('5_2',2),('5_3',4),('5_4',2),('5_5',2)): a,b=cum[c]; b=min(b,a+2.4); g+=[round(a+(b-a)*q/n,3) for q in range(n)]
g.append(round(cum['5_5'][1]-.25,3)); json.dump(dict(sure=HEDEF,sahne=sah,cumle=cum,hizmet_t=g),open(H+'/zaman.json','w'),indent=1); sf.write(H+'/media/ses.wav',out,SR); print(sah,g)
