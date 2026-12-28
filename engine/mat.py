import json,os,numpy as np,cv2,onnxruntime as o
D='/tmp/claude-0/s/163793560444/scratchpad/bg/';P=D+'x/package/dist/'
def model(k='small'):
    f=D+k+'.onnx'
    if not os.path.exists(f):
        r=json.load(open(P+'resources.json'))['/models/'+k];open(f,'wb').write(b''.join(open(P+c['hash'],'rb').read() for c in r['chunks']))
    s=o.SessionOptions();s.intra_op_num_threads=2;return o.InferenceSession(f,s,providers=['CPUExecutionProvider'])
def alfa(m,x):
    h,w=x.shape[:2];y=cv2.cvtColor(cv2.resize(x,(1024,1024),interpolation=3),4).astype(np.float32);y=((y-128)/256).transpose(2,0,1)[None]
    i=m.get_inputs()[0];a=m.run(None,{i.name:y})[0].squeeze();return cv2.resize(np.clip(a,0,1),(w,h),interpolation=2)
