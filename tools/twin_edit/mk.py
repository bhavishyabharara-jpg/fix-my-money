import cv2,numpy as np,math,subprocess,sys
from PIL import Image
from spr import *
FPS=30; Wd,Ht=1080,1920
SEG=[(0.55,1.50),(1.75,3.30),(3.55,5.90),(6.55,9.10),(9.75,11.0)]
T=[0]; 
for a,b in SEG: T.append(T[-1]+b-a)
END=T[-1]+3.3; T.append(END); N=int(round(END*FPS))
def bgra(im): return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def back(x): x=min(max(x,0),1); s=1.9; x-=1; return x*x*((s+1)*x+s)+1
def put(fr,sp,cx,cy,s=1,rot=0,al=1.0):
    if al<=0 or s<=.02: return
    h,w=sp.shape[:2]; R=math.hypot(w,h)*s/2+2; x0,x1=int(max(0,cx-R)),int(min(Wd,cx+R)); y0,y1=int(max(0,cy-R)),int(min(Ht,cy+R))
    if x1<=x0 or y1<=y0: return
    M=cv2.getRotationMatrix2D((w/2,h/2),rot,s); M[0,2]+=cx-w/2-x0; M[1,2]+=cy-h/2-y0
    o=cv2.warpAffine(sp,M,(x1-x0,y1-y0),flags=cv2.INTER_AREA if s<.7 else cv2.INTER_LINEAR)
    a=cv2.merge([cv2.convertScaleAbs(o[...,3],alpha=al)]*3); r=fr[y0:y1,x0:x1]
    r[:]=cv2.add(cv2.multiply(o[...,:3],a,scale=1/255),cv2.multiply(r,255-a,scale=1/255))
# source
cap=cv2.VideoCapture('src.mp4'); SRC=[]
while True:
    ok,f=cap.read()
    if not ok: break
    SRC.append(f)
MT=np.load('matte.npy',mmap_mode='r'); K=np.ones((3,3),np.uint8)
def person(i):
    a=np.array(MT[i]); sol=(a>128).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats(1-sol)
    for k in range(1,n):
        if st[k,4]<9000 and st[k,1]>900: a[cv2.dilate((lab==k).astype(np.uint8),np.ones((15,15),np.uint8))>0]=255   # keep Google's sparkle, it is part of the picture
    a=np.clip((a.astype(np.int16)-120)*255//110,0,255).astype(np.uint8); n,lab,st,_=cv2.connectedComponentsWithStats((a>0).astype(np.uint8)); a[lab!=1+int(np.argmax(st[1:,4]))]=0
    a=cv2.GaussianBlur(cv2.erode(a,K,iterations=2),(0,0),1.2); return np.dstack([SRC[i],a])
def natural(i,z=1,cx=540,cy=640):
    M=np.float32([[z,0,cx-z*cx],[0,z,cy-z*cy]]); return cv2.warpAffine(SRC[i],M,(Wd,Ht))
def grad(c0,c1,rad=True):
    y,x=np.mgrid[0:Ht//4,0:Wd//4].astype(np.float32); d=np.clip(np.hypot((x-135)/210,(y-150)/330),0,1)[...,None]
    g=(np.array(c0[::-1])*(1-d)+np.array(c1[::-1])*d); g+=np.random.default_rng(1).normal(0,1.1,g.shape); return cv2.resize(np.clip(g,0,255).astype(np.uint8),(Wd,Ht))
BA=grad((150,24,40),(48,4,16)); BD=grad((44,52,74),(9,11,18)); BP=grad((255,250,240),(236,226,208))
G=[bgra(garland(L,i)) for i,L in enumerate((900,640,430,430,640,900))]; GX=(50,190,330,750,890,1030)
SH=bgra(text([('SHAADI',W)],'A',330)); HG=bgra(text([('HO GAYI?',MG)],'A',250))
CH=bgra(pill('PF nominee','Bold',92,MG,INK,44,26,30)); C1=bgra(text([('Toh apna',W)],'Bold',74)); C2=bgra(text([('check kar lo',W)],'Bold',74))
FM=bgra(shadow(form(0),30,.35,18,60)); FM2=bgra(shadow(form(1),30,.35,18,60)); RG=bgra(shadow(rings(),24,.5,14,60)); ST=bgra(stamp())
f52=F('Bold',52)
def tx(s,c=INK,sz=52,n='Bold'): return bgra(text([(s,c)],n,sz,sh=False))
NM=['Mummy','Mummy / Papa']; 
HL=lambda w,h,c:np.dstack([np.full((h,w,3),c[::-1],np.uint8),np.full((h,w),255,np.uint8)])
def CP(parts):
    a=text(parts,'Bold',62,sh=False); w,h=a.width+36,104; im=Image.new('RGBA',(w,h),(0,0,0,0)); ImageDraw.Draw(im).rounded_rectangle((0,0,w-1,h-1),26,fill=INK+(255,)); im.alpha_composite(a,(18,2)); return bgra(shadow(im,14,.4,6,40))
capC=[(T[2],T[2]+.82,CP([('Pehli naukri mein',W)])),(T[2]+.82,T[2]+1.62,CP([('Mummy ya Papa',MG),(' ka naam',W)])),(T[2]+1.62,T[3],CP([('daala tha na?',W)]))]
capD=[(T[3],T[3]+.75,CP([('Shaadi hote hi',MG)])),(T[3]+.75,T[3]+1.55,CP([('purana nomination',W)])),(T[3]+1.55,T[4],CP([('valid nahi rehta',(255,96,84))]))]
E1=bgra(text([('Aur ye koi',W)],'Bold',84)); E2=bgra(text([('BATATA',W)],'A',230)); E3=bgra(text([('BHI NAHI',MG)],'A',230))
FT=bgra(text([('Naya nominee',INK)],'Bold',72,sh=False)); FT2=bgra(pill('free, 4 steps','Bold',46,GRN,W,28,16,20))
def step(n,t,s):
    im=Image.new('RGBA',(940,146),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,939,145),30,fill=W); d.ellipse((26,33,106,113),fill=INK); f=F('Bold',44); d.text((66-f.getlength(n)/2,41),n,font=f,fill=W)
    d.text((136,20),t,font=F('Bold',44),fill=INK); d.text((136,82),s,font=F('Regular',32),fill=(96,98,108)); return bgra(shadow(im,18,.22,8,40))
SP=[step('1','EPFO member portal kholo','UAN aur password se login'),step('2','Manage > E-Nomination','online hi ho jaata hai'),step('3','Family details bharo','total share 100% rakho'),step('4','Aadhaar OTP se e-sign','ho gaya')]
def tick():
    im=Image.new('RGBA',(200,200),(0,0,0,0)); d=ImageDraw.Draw(im); d.ellipse((4,4,195,195),fill=GRN); d.line((52,104,88,140,150,66),fill=W,width=24,joint='curve'); return bgra(im)
TK=tick(); SV=bgra(pill('Newly married dost ko bhejo','Bold',52,MG,INK,36,20,26))
mask=np.zeros((960,Wd),np.uint8); cv2.rectangle(mask,(0,60),(Wd,960),255,-1); cv2.rectangle(mask,(60,0),(Wd-60,60),255,-1); cv2.circle(mask,(60,60),60,255,-1,cv2.LINE_AA); cv2.circle(mask,(Wd-61,60),60,255,-1,cv2.LINE_AA); M3=cv2.merge([mask]*3)
def lower(fr,i,top,z=1.0):
    h=Ht-top; s=SRC[i]; hh=int(h/z); ww=int(Wd/z); y0=215; x0=(Wd-ww)//2; c=cv2.resize(s[y0:y0+hh,x0:x0+ww],(Wd,h)); m=M3[:h]; r=fr[top:]; r[:]=cv2.add(cv2.multiply(c,m,scale=1/255),cv2.multiply(r,255-m,scale=1/255))
def caps(fr,L,t,y):
    for a,b,s in L:
        if a<=t<b: put(fr,s,540,y,.8+.2*back((t-a)/.16))
def flare(fr,p):
    q=np.zeros((Ht//8,Wd//8),np.float32); y,x=np.mgrid[0:Ht//8,0:Wd//8].astype(np.float32); c=-40+p*230; q=np.exp(-((x+.25*y-c-30)/38)**2)*math.sin(math.pi*p)
    fr[:]=cv2.add(fr,cv2.resize(np.dstack([q*38,q*105,q*185]).clip(0,255).astype(np.uint8),(Wd,Ht)))
def frame(n):
    t=n/FPS; k=max(j for j in range(6) if t>=T[j]-1e-6); u=t-T[k]
    if k<5: i=min(int(round((SEG[k][0]+u)*FPS)),len(SRC)-1)
    else:   # mouth-closed pause, played slowly back and forth under the steps card
        q=(u*.28)%1.0; q=q if q<.5 else 1-q; i=int(round((5.95+q*1.0)*FPS))
    if k==0:
        fr=BA.copy()
        for g,x,j in zip(G,GX,range(6)): put(fr,g,x+math.sin(t*3+j)*10,g.shape[0]/2-60+(1-ease(u/.35))*-260,1,math.sin(t*2.6+j)*2.2)
        s=back(min(1,.35+u/.22)); put(fr,SH,540,300,s*(1+.05*u))
        z=1.06-.04*ease(u/.4); p=person(i); M=np.float32([[z,0,540-z*540],[0,z,95]]); o=cv2.warpAffine(p,M,(Wd,Ht)); 
        g=cv2.resize(cv2.GaussianBlur(cv2.resize(o[...,3],(270,480)),(0,0),12),(Wd,Ht)); fr=cv2.multiply(fr,255-cv2.merge([cv2.convertScaleAbs(g,alpha=.45)]*3),scale=1/255); a=cv2.merge([o[...,3]]*3); fr=cv2.add(cv2.multiply(o[...,:3],a,scale=1/255),cv2.multiply(fr,255-a,scale=1/255))
        if u>.3: put(fr,HG,540,1370,back((u-.3)/.2)*(1+.04*u),-3)
    elif k==1:
        fr=natural(i,1.0+.10*ease(u/1.4)+(.06 if u>.52 else 0))
        put(fr,C1,540,1270,back(u/.18)); 
        if u>.5: put(fr,CH,540,1405,back((u-.5)/.22),-2)
        if u>1.02: put(fr,C2,540,1545,back((u-1.02)/.18))
    elif k==2:
        fr=BP.copy(); put(fr,FM,540,465+(1-ease(u/.3))*500,.92+.02*u,-1.5*(1-ease(u/.5)))
        s=.92+.02*u
        def on(sp,x,y,al=1): put(fr,sp,540+(x-450)*s+sp.shape[1]*s/2-20*s,465+(y-320)*s+sp.shape[0]*s/2,s,0,al)
        full='Mummy / Papa'; c=int(np.clip((u-.8)/.75,0,1)*len(full))
        if u>.8:
            w=int(f52.getlength(full[:c]))+24
            if u>1.55: hw=int(w*ease((u-1.55)/.3)); hw>4 and on(HL(hw,74,(255,214,70)),54,346)
            if c: on(tx(full[:c]+('|' if int(u*8)%2 and u<1.6 else '')),44,352)
        lower(fr,i,960,1.0+.03*u); caps(fr,capC,t,872)
    elif k==3:
        fr=BD.copy(); sh=0
        if u<.8: put(fr,RG,540,450,back(u/.3)*(1+.06*u),8*(1-ease(u/.5)))
        else:
            v=u-.8; hit=u-1.62
            if 0<=hit<.28: sh=(1-hit/.28)*22
            dx,dy=sh*math.sin(n*2.3),sh*math.cos(n*3.1); s=.88+.02*v; put(fr,FM2,540+dx,440+dy+(1-back(v/.3))*-420,s,-1.2)
            if hit>-.12: q=np.clip((hit+.12)/.12,0,1); put(fr,ST,690+dx,500+dy,2.4-1.5*q**2,0,float(q))
        p=person(i); z=1.0+.05*u; M=np.float32([[z,0,540-z*540+0],[0,z,640-60*(z-1)]]); o=cv2.warpAffine(p,M,(Wd,Ht)); a=cv2.merge([o[...,3]]*3); fr=cv2.add(cv2.multiply(o[...,:3],a,scale=1/255),cv2.multiply(fr,255-a,scale=1/255))
        if sh>12: fr=cv2.add(fr,np.full_like(fr,0)+np.array([10,10,60],np.uint8))
        caps(fr,capD,t,800)
    elif k==4:
        fr=natural(i,1.14+.10*ease(u/1.2)); fr=cv2.convertScaleAbs(fr,alpha=.86)
        put(fr,E1,540,1130,back(u/.16)); 
        if u>.36: put(fr,E2,540,1300,back((u-.36)/.2))
        if u>.72: put(fr,E3,540,1540,back((u-.72)/.2),-2)
    else:
        fr=BP.copy(); put(fr,FT,345,185,back(u/.2)); u>.15 and put(fr,FT2,835,185,back((u-.15)/.2),2)
        for j,sp in enumerate(SP):
            b=.25+j*.3
            if u>b: e=ease((u-b)/.28); put(fr,sp,540+(1-e)*500,325+j*160,1,0,e); u>b+.3 and put(fr,TK,950,325+j*160,.42*back((u-b-.3)/.2))
        lower(fr,i,1060); 
        if u>1.7: put(fr,SV,540,1003,back((u-1.7)/.22)*(1+.015*math.sin(u*9)))
    # punchy transition: short zoom blur + warm light leak around each cut
    for c in T[1:6]:
        if -.10<t-c<.2 and c!=T[5]: flare(fr,(t-c+.10)/.30)
        if 0<=t-c<.10:
            z=1+.16*(1-(t-c)/.10); M=np.float32([[z,0,540-z*540],[0,z,960-z*960]]); fr=cv2.addWeighted(cv2.warpAffine(fr,M,(Wd,Ht)),.55,fr,.45,0)
    return fr
if __name__=='__main__':
    if len(sys.argv)>1:
        o=[cv2.resize(frame(int(float(x)*FPS)),(270,480),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]]; c=7
        while len(o)%c: o.append(o[-1]*0)
        cv2.imwrite(sys.argv[1],np.vstack([np.hstack(o[r:r+c]) for r in range(0,len(o),c)]))
    else:
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {Wd}x{Ht} -r {FPS} -i - -i mix.wav -c:v libx264 -crf 17 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out.mp4',shell=True,stdin=subprocess.PIPE)
        for n in range(N): p.stdin.write(cv2.cvtColor(frame(n),cv2.COLOR_BGR2RGB).tobytes())
        p.stdin.close(); p.wait(); print(N/FPS,T)
