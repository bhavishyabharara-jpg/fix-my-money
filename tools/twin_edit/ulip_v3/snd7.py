import numpy as np,wave,subprocess,json
import e7 as e2
SR=48000;T=e2.T
subprocess.run('ffmpeg -v error -y -i /tmp/u5/vo3.wav -af "highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2:attack=10:release=140:makeup=2" -ac 1 -ar 48000 v.wav',shell=True,check=True)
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
for q in e2.SC[1:]:add(whoosh(),q[0]-.12,.13)
add(thud(),.02,.35);add(pop(),T(0,'crore')-.3,.2);add(thud(),T(1,'six')-.03,.5);add(paper(),T(1)+.6,.1);add(paper(),T(1)+1.8,.1);add(pop(560),T(1,'rupees')+.1,.18)
for i in range(24):add(click(),T(2,'five')+i*.04,.06)
add(pop(760),T(2,'hundred'),.2);add(pop(),T(3,'double')-.03,.2);add(thud(),T(4,'miss')-.02,.35)
for i in range(26):add(click(),T(5,'policies')+i*.06,.05)
add(pop(),T(6,'payout')-.03,.16)
for i in range(10):add(click(),T(7,'for')+i*.06,.09)
add(pop(700),T(8,'one')-.03,.22);add(pop(520),T(8,'month')+.2,.18);add(thud(),T(10)-.02,.4);add(pop(),T(11,'incentive')-.03,.18)
add(paper(),T(12)+.05,.2);add(pop(620),T(12,'fourteen')-.03,.2);add(pop(720),T(13,'thirty')-.03,.2)
for i in range(5):add(click(),T(14)+.35+i*.12,.09)
add(paper(),T(15),.2);add(pop(),T(15,'more')-.03,.16)
for i in range(7):add(click(),T(16)+.1+i*.1,.09)
add(paper(),T(17),.2);add(pop(560),T(17,'first')-.03,.15);add(pop(700),T(18,'higher')-.03,.15);add(pop(),T(21,'yours')-.03,.2)
for i in range(5):add(click(),T(22,'every')+i*.3,.1)
add(pop(520),T(22,'minus')-.03,.16);add(whoosh(.25),T(23,'fund')-.25,.12);add(pop(760),T(24,'plus')-.03,.18)
for i in range(18):add(click(),T(25,'x')+i*.044,.07)
add(thud(),T(26,'really')-.02,.4)
x=np.tanh((vo+fx*.7)*1.05);x*=.89/np.abs(x).max()
o=wave.open('mix0.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype(np.int16).tobytes());o.close()
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 -ac 2 mix.wav',shell=True,check=True)
