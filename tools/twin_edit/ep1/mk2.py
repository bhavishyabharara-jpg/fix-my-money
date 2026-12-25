import cv2,numpy as np,math,subprocess,sys
from spr2 import *
FPS=30;Wd,Ht=1080,1920
# name,in,out,zoom0,zoom1,cx,cy
S=[('h1',20.75,22.30,1.0,1.03,540,700),('h1x',22.30,23.80,1.12,1.15,540,700),('k1',12.70,15.65,1.02,1.05,560,700),('k1b',16.80,19.00,1.13,1.15,560,640),('h1b',24.85,26.45,1.04,1.04,540,800),
('h2',29.70,33.20,1.0,1.03,540,600),('h2b',34.30,35.10,1.10,1.10,540,600),('h5',65.00,66.65,1.0,1.02,600,600),('h5b',67.15,68.30,1.10,1.12,600,600),
('k2',39.20,40.70,1.0,1.03,540,640),('k2b',40.90,42.80,1.10,1.12,540,640),('h3',44.95,45.62,1.12,1.12,540,640),('h3b',45.70,47.70,1.0,1.02,540,640),('h3c',48.20,49.98,1.05,1.06,540,640),('h3d',50.38,52.10,1.0,1.02,540,640),
('k3',55.50,56.95,1.20,1.22,1080,1080),('h4',57.28,58.20,1.0,1.0,540,700),('h4b',59.10,59.95,1.06,1.06,540,700),('h4c',60.55,64.15,1.0,1.05,540,700)]
HOLD=1.1
T=[0]
for s in S:T.append(T[-1]+s[2]-s[1])
at={s[0]:T[i] for i,s in enumerate(S)};END=T[-1]+HOLD;N=int(round(END*FPS))
def bgra(im):return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
def back(x):x=min(max(x,0),1);s=1.9;x-=1;return x*x*((s+1)*x+s)+1
def ease(x):x=min(max(x,0),1);return 1-(1-x)**3
def put(fr,sp,cx,cy,s=1,rot=0,al=1.0):
    if al<=0 or s<=.02:return
    h,w=sp.shape[:2];R=math.hypot(w,h)*s/2+2;x0,x1=int(max(0,cx-R)),int(min(Wd,cx+R));y0,y1=int(max(0,cy-R)),int(min(Ht,cy+R))
    if x1<=x0 or y1<=y0:return
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,s);M[0,2]+=cx-w/2-x0;M[1,2]+=cy-h/2-y0
    o=cv2.warpAffine(sp,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR);a=cv2.merge([cv2.convertScaleAbs(o[...,3],alpha=al)]*3);r=fr[y0:y1,x0:x1]
    r[:]=cv2.add(cv2.multiply(o[...,:3],a,scale=1/255),cv2.multiply(r,255-a,scale=1/255))
W_=W
HOOK=bgra(tagbox([('₹15,000','Black',150,MG),('showroom mein chhod aaya?','Bold',52,W)],INK+(242,)))
NH=bgra(tagbox([('HISAAB','Black',62,W),('har rupaya likhta hai','Medium',34,(226,234,206))],OL+(245,),36,20));NK=bgra(tagbox([('KHARCHA','Black',62,W),('sab kuch khareedta hai','Medium',34,(255,232,212))],OR+(245,),36,20))
PF=bgra(perfume(False));PF2=bgra(perfume(True));SIRF=bgra(tagbox([('"sirf"','H',64,INK),('₹15,00,000','Black',104,RED)],PAPER+(250,)));B0=bgra(bill(0));B1=bgra(bill(1));TO=bgra(toast());RK=bgra(tagbox([('RUK!','Black',170,W)],RED+(250,),60,34))
SUM0=bgra(tagbox([('₹15,00,000 × 1%','Bold',70,INK)],PAPER+(250,)));SUMS=[bgra(tagbox([(f'= ₹{v:,}','Black',120,RED)],PAPER+(250,))) for v in (3000,7500,12000,15000)]
ST=[bgra(step('1','Pehle tax mein','adjust',OR)),bgra(step('2','Jo bacha, woh','wapas',GRN)),bgra(step('3','ITR mein','TCS claim karo',INK))]
LG=bgra(ledger());CTA=bgra(tagbox([('Jisne nayi gaadi li hai,','Bold',50,W),('usko bhej do','Black',76,MG)],INK+(244,)))
C=lambda *p:bgra(line(list(p),'ExtraBold',74))
a=at
# captions: (start,end,sprite)
CAP=[(a['k1']+.05,a['k1']+.62,C(('Kya?!',MG))),(a['k1']+.62,a['k1']+3.0,C(('Main toh ',W),('free',MG),(' perfume',W)),C(('bhi le aaya!',W))),
(a['k1b'],a['k1b']+1.5,C(('Gaadi sirf ',W),('15 lakh',MG))),(a['k1b']+1.5,a['h1b'],C(('Sirf!',MG))),(a['h1b']+.75,a['h2'],C(('Bill dikha.',W))),
(a['h2']+.1,a['h2']+1.75,C(('10 lakh',MG),(' se upar ki gaadi',W))),(a['h2']+1.75,a['h2b'],C(('dealer leta hai ',W),('1% tax',MG))),(a['h2b'],a['h5'],C(('T.C.S.',MG))),
(a['h5']+.1,a['h5b'],C(('15 lakh ka 1%?',W))),(a['h5b']+.05,a['k2'],C(('15,000 rupaye.',MG))),(a['k2']+.05,a['k2b'],C(('Matlab paisa ',W),('wapas?!',MG))),(a['k2b']+.05,a['h3'],C(('Naya speaker ',W),('order!',MG))),
(a['k3']+.1,a['h4'],C(('Aur main ',W),('bhool gaya',MG),(' toh?',W))),(a['h4']+.05,a['h4b'],C(('Toh likh raha hoon.',W))),(a['h4b']+.1,a['h4c'],C(('Kharcha...',MG))),(a['h4c']+.15,a['h4c']+1.55,C(('15,000 ka ',MG),('perfume.',W)))]
def pop(t,t0,d=.22):return back((t-t0)/d) if t>=t0 else 0
def draw(fr,t):
    if t<a['k1']:
        put(fr,HOOK,540,1270,1 if t<.03 else .97+.03*back(t/.25))
        if t>1.0:pass
    if .9<t<a['k1']:put(fr,NH,205,300,pop(t,.9)*.74)
    if a['k1']+.2<t<a['k1b']:put(fr,NK,215,300,pop(t,a['k1']+.2)*.70)
    if a['k1']+1.0<t<a['k1b']:put(fr,PF,850,1130,pop(t,a['k1']+1.0)*.92,4*math.sin(t*5))
    if a['k1b']+.45<t<a['h1b']:put(fr,SIRF,540,1180,pop(t,a['k1b']+.45)*.95,-3)
    if a['h2']+.25<t<a['h5']:
        y=1165+500*(1-ease((t-a['h2']-.25)/.3));on=t>=a['h2']+2.35;s=1+(.05*math.exp(-(t-a['h2']-2.35)*9) if on else 0);put(fr,B1 if on else B0,540,y,s)
    if a['h5']+.15<t<a['k2']:
        put(fr,SUM0,540,1120,pop(t,a['h5']+.15))
        if t>a['h5b']+.05:k=min(3,int((t-a['h5b']-.05)/.09));put(fr,SUMS[k],540,1275,1+.12*math.exp(-max(0,t-a['h5b']-.32)*10)*(k==3))
    if a['k2b']+.2<t<a['h3']+.05:put(fr,TO,540,1210+200*(1-ease((t-a['k2b']-.2)/.25)),.98,0,ease((t-a['k2b']-.2)/.15))
    if a['h3']<t<a['h3b']+.12:put(fr,RK,540,1230,1.9-.9*ease((t-a['h3'])/.14),-6)
    for i,k in enumerate(('h3b','h3c','h3d')):
        t0=a[k]+.12
        if t0<t<a['k3']:put(fr,ST[i],540+700*(1-ease((t-t0)/.25)),1040+i*142,1)
    t0=a['h4c']+.35
    if t0<t<a['h4c']+2.35:put(fr,LG,540,1130+500*(1-ease((t-t0)/.3)),1)
    t1=a['h4c']+1.05
    if t1<t<a['h4c']+2.35:put(fr,PF2,860,860,pop(t,t1)*.72,4*math.sin(t*5))
    if t>a['h4c']+2.45:put(fr,CTA,540,1240,pop(t,a['h4c']+2.45))
    for c in CAP:
        if c[0]<=t<c[1]:
            for j,sp in enumerate(c[2:]):put(fr,sp,540,1490+j*92-(46 if len(c)>3 else 0),min(1,1010/sp.shape[1])*(.9+.1*back((t-c[0])/.12)))
def seg(t):
    for i,s in enumerate(S):
        if t<T[i+1] or i==len(S)-1:return i,s
cap=cv2.VideoCapture('all.mp4');cache={}
def src(k):
    if k in cache:return cache[k]
    if cap.get(cv2.CAP_PROP_POS_FRAMES)!=k:cap.set(cv2.CAP_PROP_POS_FRAMES,k)
    ok,f=cap.read();cache.clear();cache[k]=f;return f
def frame(n):
    t=n/FPS;i,s=seg(t+1e-6);u=min(t-T[i],s[2]-s[1]-1/FPS);f=src(int(round((s[1]+u)*30)));p=u/(s[2]-s[1]);z=s[3]+(s[4]-s[3])*p
    if s[0]=='h4c' and t-T[i]>1.75:z+=.10*ease((t-T[i]-1.75)/.2)
    dx=dy=0
    if s[0]=='h3':d=math.exp(-u*12);dx=14*d*math.sin(u*90);dy=10*d*math.cos(u*80)
    M=np.float32([[z,0,s[5]-z*s[5]+dx],[0,z,s[6]-z*s[6]+dy]]);fr=cv2.warpAffine(f,M,(Wd,Ht),borderMode=cv2.BORDER_REPLICATE);draw(fr,t);return fr
if __name__=='__main__' and len(sys.argv)>1:
    print(END,{k:round(v,2) for k,v in a.items()})
    if sys.argv[1]=='sheet':
        ts=[float(x) for x in sys.argv[2:]] or [i*.5 for i in range(int(END*2))];im=[cv2.resize(frame(int(t*30)),(216,384)) for t in ts]
        while len(im)%12:im.append(im[0]*0)
        cv2.imwrite('sheet2.jpg',np.vstack([np.hstack(im[i:i+12]) for i in range(0,len(im),12)]))
    elif sys.argv[1]=='still':
        cv2.imwrite('st.jpg',np.hstack([cv2.resize(frame(int(float(t)*30)),(540,960)) for t in sys.argv[2:]]))
    else:
        p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 17 -pix_fmt yuv420p v.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(N):p.stdin.write(frame(n).tobytes())
        p.stdin.close();print(p.wait())
