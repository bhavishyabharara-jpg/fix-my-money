import sys,json,importlib,os,numpy as np,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__));sys.path[:0]=[H,H+'/../sketch_preview']
import voice
L=importlib.import_module(sys.argv[1]).L;out=sys.argv[2];sp=float(sys.argv[3]);A=voice.make([l[1] for l in L],'/tmp/tts/kokoro-multi-lang-v1_0',33,sp)
R=voice.RATE;t=.25;W=[np.zeros(int(R*t),np.float32)];S=[]
for a,l in zip(A,L):
    S.append(dict(sc=l[0],cap=l[2],pause=l[3],tone=l[4],a=round(t,3),b=round(t+len(a)/R,3)));W+= [a,np.zeros(int(l[3]*R),np.float32)];t+=len(a)/R+l[3]
w=np.concatenate(W);w*=.9/abs(w).max();sf.write(out+'/v.wav',w,R)
F=15;lv=[float(min(1,np.sqrt((w[int(i*R/F):int((i+1)*R/F)]**2).mean())*5)) for i in range(int(len(w)/R*F))]
json.dump(dict(lines=S,lv=lv,dur=len(w)/R),open(out+'/data.json','w'));print(round(len(w)/R,1));last=0
for s in S:
    if s['sc']!=last:print(s['sc'],s['a']);last=s['sc']
