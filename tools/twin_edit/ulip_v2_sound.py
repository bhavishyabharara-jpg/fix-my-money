import numpy as np,wave,subprocess,json
import e3 as e2
SR=48000;T=e2.T
subprocess.run('ffmpeg -v error -y -i vo.wav -af "highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120:makeup=2" -ac 1 -ar 48000 v0.wav',shell=True,check=True)
flt='rubberband=tempo=1.2:formant=preserved:pitchq=quality' if 'rubberband' in subprocess.run('ffmpeg -hide_banner -filters',shell=True,capture_output=True,text=True).stdout else 'atempo=1.2'
subprocess.run(f'ffmpeg -v error -y -ss {e2.CUT} -i v0.wav -af {flt} -ac 1 -ar 48000 v.wav',shell=True,check=True);print(flt)
w=wave.open('v.wav');v=np.frombuffer(w.readframes(w.getnframes()),np.int16)/32768;v[:240]*=np.linspace(0,1,240)
K=e2.SPD;N=int(e2.END*SR/K);vo=np.zeros(N);n=min(N,len(v));vo[:n]=v[:n];vo*=.8/np.abs(vo).max()
fx=np.zeros(N);rng=np.random.default_rng(4)
def add(s,t,g):
    i=max(0,int(t/K*SR));s=s[:max(0,N-i)];fx[i:i+len(s)]+=s*g
def lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def whoosh(d=.3):n=int(d*SR);x=rng.normal(0,1,n);x=lp(x,10)-lp(x,80);return x/np.abs(x).max()*np.sin(np.linspace(0,np.pi,n))**2
def pop(f=620,d=.09):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(f*t+900*t*t))*np.exp(-t*45)
def thud(d=.55):n=int(d*SR);t=np.arange(n)/SR;return np.sin(2*np.pi*(46*t-9*np.exp(-t*30)))*np.exp(-t*8)+.3*lp(rng.normal(0,1,n),6)*np.exp(-t*60)*2
def click():n=int(.02*SR);t=np.arange(n)/SR;return rng.normal(0,1,n)*np.exp(-t*380)
def paper():n=int(.16*SR);x=rng.normal(0,1,n);x=x-lp(x,12);t=np.arange(n)/SR;return x/np.abs(x).max()*np.exp(-t*24)*np.minimum(1,t*300)
for i in range(19):add(click(),.05+(i+1)*.145,.05)
for c in(.35,1.7,2.95):add(paper(),c,.10)
for a,f in e2.SC[1:]:add(whoosh(),a-.12,.15)
add(thud(),T('six')-.03,.5);add(pop(),T('twenty')-.03,.2);add(pop(700),T('thirty')-.05,.16);add(pop(560),T('hundred',1)-.05,.2);add(pop(700),T('double')-.03,.18);add(pop(500),T('double')+.35,.2)
for i in range(5):add(click(),T('excel')+.12+i*.27,.09)
add(pop(620),T('minus')-.05,.14);add(pop(760),T('plus')-.05,.14)
for i in range(20):add(click(),T('type')-.1+i*.05,.07)
add(pop(520),T('x')+.75,.18);add(thud(),T('zero'),.62);add(pop(820),T('pays')+.9,.15)
x=np.tanh((vo+fx*.7)*1.05);x*=.89/np.abs(x).max()
o=wave.open('mix0.wav','w');o.setnchannels(1);o.setsampwidth(2);o.setframerate(SR);o.writeframes((x*32767).astype(np.int16).tobytes());o.close()
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 -ac 2 mix.wav',shell=True,check=True)
