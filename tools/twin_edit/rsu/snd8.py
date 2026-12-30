import numpy as np,wave,subprocess,json
import e8 as e2
SR=48000;T=e2.T
subprocess.run('ffmpeg -v error -y -i /tmp/u8/vo.wav -af "highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2:attack=10:release=140:makeup=2" -ac 1 -ar 48000 v.wav',shell=True,check=True)
w=wave.open('v.wav');v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768
K=1.;N=int(e2.END*SR/K);vo=np.zeros(N);n=min(N,len(v));vo[:n]=v[:n];vo*=.8/np.abs(vo).max()
fx=np.zeros(N);rng=np.random.default_rng(4)
def add(s,t,g):
    i=max(0,int(t/K*SR));s=s[:max(0,N-i)];fx[i:i+len(s)]+=s*g
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def whoosh(d=.3):n=int(d*SR);x=rng.normal(0,1,n);x=lp(x,10)-lp(x,80);return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,n))**2
def pop(f=620,d=.09):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*45)
def thud(d=.55):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(46*t-9*np.exp(-t*30)))*np.exp(-t*8)+.3*lp(rng.normal(0,1,n),6)*np.exp(-t*60)*2
def click():n=int(.02*SR);t=np.arange(n)/SR;return rng.normal(0,1,n)*np.exp(-t*380)
def paper():n=int(.16*SR);x=rng.normal(0,1,n);x=x-lp(x,12);t=np.arange(n)/SR;return x/np.abs(x).max()*np.exp(-t*24)*np.minimum(1,t*300)
def soft(f=300,d=.35):n=int(d*SR);t=np.arange(n)/SR;return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*13)*np.minimum(1,t*200)
# five soft moments, nothing in the first second, nothing on screen changes
add(paper(),T(8,'schedule')-.05,.09)
for l in (11,13,14,15):add(soft(262,.22),T(l)-.03,.045)
add(soft(330),T(27,'no')-.04,.11)
add(soft(196),T(32,'one')-.03,.13)
add(paper(),T(35)+.35,.08)
add(soft(262,.6),T(37,'half')-.02,.11)
x=np.tanh((vo+fx*.7)*1.05);x*=.89/np.abs(x).max()
o=wave.open('mix0.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype(np.int16).tobytes());o.close()
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 -ac 2 mix.wav',shell=True,check=True)
