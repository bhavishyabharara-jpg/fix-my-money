import os,sys,shutil,json,subprocess,re,numpy as np,soundfile as sf
k,tempo,src=sys.argv[1],float(sys.argv[2]),sys.argv[3];L=json.loads(sys.argv[4]);d=f'/tmp/{k}';os.makedirs(d,exist_ok=True);os.chdir(d)
for f in os.listdir('/tmp/j1'):
    if f.endswith('.png') or f in('kit.py','e11.py','defringe.py','al.py','asm.py'):shutil.copy('/tmp/j1/'+f,d)
if not os.path.exists('twraw.mp4'):os.symlink('/tmp/j1/twraw.mp4','twraw.mp4')
subprocess.run(f'ffmpeg -v error -y -i {src} -af "rubberband=tempo={tempo}:pitchq=quality" -ar 48000 -ac 1 vo.wav',shell=True,check=True)
json.dump([[a/tempo-.03,b/tempo+.05] for a,b in L],open('segs.json','w'))
a=open('asm.py').read().replace('over one thousand','over a thousand').replace("i've shared the calculator in the comments","comment job and i'll d m you the calculator");open('asm.py','w').write(a)
subprocess.run('python3 al.py',shell=True,check=True)
W=json.load(open('w.json'));O=json.load(open('/tmp/j1/w.json'));oe=json.load(open('/tmp/j1/segs.json'))
end=L[-1][1]/tempo
# same words: word starts and line ends in the new voice -> same moments in the existing take
X=[0];Y=[0]
for i in range(17):
    for (q,n),(p,o) in zip(W[i],O[i]):X.append(n);Y.append(o)
    X.append(L[i][1]/tempo);Y.append(oe[i][1]-.05)
X.append(end+1);Y.append(oe[16][1]+.6)
X=np.maximum.accumulate(np.array(X)+np.arange(len(X))*1e-4);Y=np.maximum.accumulate(Y)
# soften the speed changes a little so the head never jerks
t=np.arange(0,end+1,.01);g=np.interp(t,X,Y);w=np.hanning(13);g=np.convolve(np.pad(g,6,'edge'),w/w.sum(),'valid');np.save('g.npy',g)
v=np.diff(g)/.01;print(k,'end',round(end,2),'speed p5/p95',np.percentile(v,[5,50,95]).round(2))
s=open('kit.py').read().replace('/tmp/j1',d);s=re.sub(r'END=60\.1',f'END={end+.95:.2f}',s)
i=s.index('def srcn(t)');j=s.index('def srcr(n):')
s=s[:i]+'''_g=np.load('g.npy')
def srcn(t):return (float(np.interp(t,np.arange(len(_g))*.01,_g))+OFF)*FW
_fl={}
def srcf(n):
    a=int(n);u=n-a
    if u<.06 or u>.94:return srcr(int(round(n)))
    if a not in _fl:
        A=srcr(a).copy();B=srcr(a+1).copy();z=lambda q:cv2.cvtColor(cv2.resize(q,(540,960),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2GRAY);D=cv2.DISOpticalFlow_create(1);_fl.clear()
        up=lambda f:cv2.resize(cv2.GaussianBlur(f,(0,0),2),(1080,1920))*2
        _fl[a]=(A,B,up(D.calc(z(A),z(B),None)),up(D.calc(z(B),z(A),None)))
    A,B,f,r=_fl[a];y,x=np.mgrid[0:1920,0:1080].astype(np.float32)
    P_=cv2.remap(A,x-f[...,0]*u,y-f[...,1]*u,1,borderMode=1);Q_=cv2.remap(B,x-r[...,0]*(1-u),y-r[...,1]*(1-u),1,borderMode=1);return cv2.addWeighted(P_,1-u,Q_,u,0)
'''+s[j:];open('kit.py','w').write(s)
e=open('/tmp/f1/e11_new.py').read().replace("T(1,'one')","T(1,'thousand')");open('e11.py','w').write(e)
# sound: voice, one tap on "six", typing on "software developer"
T=lambda i,w:[z for q,z in W[i] if q==w][0]
subprocess.run('ffmpeg -v error -y -i vo.wav -af "highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=1.6:attack=10:release=140:makeup=2" -ac 1 -ar 48000 v.wav',shell=True,check=True)
v=sf.read('v.wav')[0];N=int((end+.95)*48000);o=np.zeros(N);n=min(N,len(v));o[:n]=v[:n];o*=.85/abs(o).max()
def add(s,t,g):i=int(t*48000);o[i:i+len(s)]+=s/abs(s).max()*g
tp=sf.read('/tmp/m2/sfx-tap.wav')[0]
for i,w in((5,'six'),(11,'nine'),(17,'job')):add(tp,T(i,w)-.02,.16)
sf.write('mix0.wav',o,48000);subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 -ac 2 mix.wav',shell=True,check=True)
open('rr.py','w').write(f'''import subprocess
from concurrent.futures import ThreadPoolExecutor as P
N=int({end+.95}*30);k=6;b=[N*i//k for i in range(k+1)]
def g(i):return subprocess.run(['python3','e11.py','r',str(b[i]),str(b[i+1]),f'p{{i}}.mp4'],stdout=subprocess.DEVNULL).returncode
with P(3) as e:print(list(e.map(g,range(k))))
open('l.txt','w').write(''.join(f"file 'p{{i}}.mp4'\\n" for i in range(k)))
print(subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','l.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','out.mp4']).returncode)
''')
