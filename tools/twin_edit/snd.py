import numpy as np,subprocess,wave
SR=44100
subprocess.run('ffmpeg -v error -y -i src.mp4 -af "highpass=f=70,acompressor=threshold=-20dB:ratio=2.5:makeup=2" -ac 1 -ar 44100 v.wav',shell=True,check=True)
w=wave.open('v.wav');v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
SEG=[(0.55,1.50),(1.75,3.30),(3.55,5.90),(6.55,9.10),(9.75,11.0)];T=[0]
for a,b in SEG:T.append(T[-1]+b-a)
END=T[-1]+3.3;N=int(END*SR);vo=np.zeros(N)
for (a,b),t in zip(SEG,T):
    s=v[int(a*SR):int(b*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f);i=int(t*SR);vo[i:i+len(s)]+=s
vo*=.8/np.abs(vo).max()
fx=np.zeros(N);rng=np.random.default_rng(4)
def add(b,s,t,g):
    i=max(0,int(t*SR));s=s[:N-i];b[i:i+len(s)]+=s*g
def lp(x,k): return np.convolve(x,np.ones(k)/k,'same')
def whoosh(d=.32):
    n=int(d*SR);x=rng.normal(0,1,n);x=lp(x,9)-lp(x,70);return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,n))**2
def pop(f=620,d=.09): n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*45)
def thud(d=.5):
    n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(48*t+ -9*np.exp(-t*30)))*np.exp(-t*9)+.35*lp(rng.normal(0,1,n),6)*np.exp(-t*60)*2
def click(): n=int(.02*SR);t=np.arange(n)/SR;return rng.normal(0,1,n)*np.exp(-t*380)
def ding(d=.6): n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*1318*t)+.5*np.sin(2*np.pi*1976*t))*np.exp(-t*9)
for c in T[1:6]: add(fx,whoosh(),c-.17,.20)
add(fx,thud(),0,.32);add(fx,pop(),.32,.2);add(fx,pop(760),T[1]+.5,.22)
for j in range(12): add(fx,click(),T[2]+.8+j*.0625,.07)
add(fx,whoosh(.25),T[2]+1.52,.1);add(fx,ding(),T[3]+.08,.05);add(fx,thud(),T[3]+1.62,.62)
for a in(.36,.72): add(fx,thud(.3),T[4]+a,.28)
for j in range(4): add(fx,pop(560+j*70),T[5]+.25+j*.3,.17);add(fx,ding(.35),T[5]+.57+j*.3,.035)
add(fx,pop(900),T[5]+1.7,.22)
# original light plucked bed, 100 bpm, quiet
m=np.zeros(N);beat=60/100;ch=[(220,261.6,329.6),(174.6,220,261.6),(261.6,329.6,392),(196,246.9,293.7)]
def pl(f,d=.5): n=int(d*SR);t=np.arange(n)/SR;return sum(np.sin(2*np.pi*f*h*t)/h**1.6 for h in(1,2,3))*np.exp(-t*7)*np.minimum(1,t*400)
t=0;k=0
while t<END:
    c=ch[(k//8)%4];add(m,pl(c[[0,1,2,1,0,2,1,2][k%8]]*(2 if k%4==3 else 1)),t,.10)
    if k%2==0:add(m,pl(c[0]/2,.7),t,.13)
    if k%4==0:add(m,thud(.25),t,.10)
    t+=beat/2;k+=1
env=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');m*=1-.55*np.clip(env/.06,0,1);f=int(.4*SR);m[-f:]*=np.linspace(1,0,f)
x=vo+fx*.75+m*.55;x=np.tanh(x*1.05);x*=.89/np.abs(x).max()
o=wave.open('mix0.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype(np.int16).tobytes());o.close()
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2 -ar 44100 -ac 2 mix.wav',shell=True,check=True);print(END,T)
