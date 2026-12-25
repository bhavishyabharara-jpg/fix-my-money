import numpy as np,wave,subprocess
from mk2 import S,T,at as a,END
SR=44100;w=wave.open('full.wav');v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
N=int(END*SR);vo=np.zeros(N)
def rms(x):
    f=2205;e=np.array([np.sqrt((x[i:i+f]**2).mean()) for i in range(0,max(1,len(x)-f),f)]);return np.sort(e)[-max(1,len(e)//3):].mean()
clip={'h1':(20.8,23.7),'k1':(12.8,15.6),'k1b':(16.9,18.9),'h1b':(25.6,26.2),'h2':(29.8,33.1),'h5':(65.1,66.5),'k2':(39.3,42.7),'h3':(45,51.9),'k3':(55.6,56.5),'h4':(57.3,62)}
def ref(n):
    for k in sorted(clip,key=len,reverse=True):
        if n.startswith(k):return clip[k]
for s,t in zip(S,T):
    A,B=[int(x*SR) for x in s[1:3]];x=v[max(0,A-300):B+300].copy();r=ref(s[0]);x*=min(4,.13/rms(v[int(r[0]*SR):int(r[1]*SR)]));f=600;x[:f]*=np.linspace(0,1,f);x[-f:]*=np.linspace(1,0,f);i=max(0,int(t*SR)-300);x=x[:N-i];vo[i:i+len(x)]+=x
# room tone under the final held look
tone=vo[int((a['h4c']+2.9)*SR):int((a['h4c']+3.55)*SR)];i=int(T[-1]*SR);k=np.resize(np.concatenate([tone,tone[::-1]]),N-i);vo[i:]+=k*np.linspace(1,0,N-i)
rng=np.random.default_rng(4);fx=np.zeros(N)
def add(b,s,t,g):i=max(0,int(t*SR));s=s[:max(0,N-i)];b[i:i+len(s)]+=s*g
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def whoosh(d=.3):n=int(d*SR);x=rng.normal(0,1,n);x=lp(x,9)-lp(x,70);return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,n))**2
def pop(f=620,d=.09):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*45)
def thud(d=.5):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t-9*np.exp(-t*30)))*np.exp(-t*9)+.7*lp(rng.normal(0,1,n),6)*np.exp(-t*60)
def click():n=int(.02*SR);t=np.arange(n)/SR;return rng.normal(0,1,n)*np.exp(-t*380)
def ding(d=.6):n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1976*t))*np.exp(-t*9)
add(fx,thud(),0,.30)
for k in('k1','h1b','h2','h5','k2','k3','h4'):add(fx,whoosh(),a[k]-.15,.13)
add(fx,pop(),.9,.16);add(fx,pop(700),a['k1']+.2,.16);add(fx,pop(880),a['k1']+1.0,.22);add(fx,ding(.4),a['k1']+1.05,.04);add(fx,pop(500),a['k1b']+.45,.2)
add(fx,whoosh(.25),a['h2']+.25,.12);add(fx,ding(),a['h2']+2.35,.07);add(fx,pop(),a['h5']+.15,.18)
for j in range(4):add(fx,click(),a['h5b']+.05+j*.09,.10)
add(fx,thud(),a['h5b']+.34,.45);add(fx,pop(760),a['k2b']+.2,.2);add(fx,thud(),a['h3'],.6)
for j,k in enumerate(('h3b','h3c','h3d')):add(fx,pop(560+j*90),a[k]+.12,.2)
add(fx,whoosh(.25),a['h4c']+.35,.12);add(fx,pop(420),a['h4c']+1.05,.24);add(fx,thud(),a['h4c']+1.95,.45);add(fx,pop(700),a['h4c']+2.45,.2)
# original playful plucked bed, drops out for the deadpan ending
m=np.zeros(N);beat=60/104;ch=[(196,246.9,293.7),(174.6,220,261.6),(164.8,196,246.9),(146.8,185,220)]
def pl(f,d=.32):n=int(d*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*h*t)/h**1.8 for h in(1,2,3))*np.exp(-t*11)*np.minimum(1,t*500)
t=0;k=0
while t<END:
    c=ch[(k//8)%4]
    if k%2==0:add(m,pl(c[0]/2,.4),t,.16)
    else:add(m,pl(c[1]*2),t,.07);add(m,pl(c[2]*2),t,.07)
    if k%8==7:add(m,pl(c[0]*2),t+beat/4,.07)
    t+=beat/2;k+=1
g=np.ones(N);p=int(a['h4']*SR);q=int((a['h4c']+2.45)*SR);g[p:q]=0;g[p-4000:p]=np.linspace(1,0,4000);m*=g
env=lp(np.abs(vo)[::10],441).repeat(10)[:N];env=np.pad(env,(0,N-len(env)));m*=1-.5*np.clip(env/.05,0,1);f=int(.35*SR);m[-f:]*=np.linspace(1,0,f)
x=vo+fx*.7+m*.42;x/=max(1,np.abs(x).max()/.95)
o=wave.open('mix0.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype(np.int16).tobytes());o.close()
subprocess.run('ffmpeg -v error -y -i mix0.wav -af highpass=f=60,loudnorm=I=-14:TP=-1.2 -ar 44100 -ac 2 mix.wav',shell=True,check=True)
