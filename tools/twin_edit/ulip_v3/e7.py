import cv2,numpy as np,math,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
W,H,FPS=1080,1920,30
PAPER=(243,240,232);INK=(15,17,22);ACC=(244,170,28);RED=(214,64,48);GRN=(38,140,92);GREY=(128,128,124);WH=(255,255,255);LG=(176,178,184)
FD='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
@lru_cache(None)
def F(w,s):return ImageFont.truetype(FD%w,s)
# ---- script and timing
import json
WW=json.load(open('w.json'))
def T(i,w=None,n=0):
    l=WW[i]
    if w is None:return l[0][1]-.06
    return [z for q,z in l if q==w][n]-.06
END=60.2;N=int(END*FPS)
# ---- helpers
def bgra(im):return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
def ease(x):x=min(max(x,0),1);return 1-(1-x)**3
def put(fr,sp,x,y,al=1.,s=1.):
    if al<=.01:return
    if s!=1:sp=cv2.resize(sp,None,fx=s,fy=s,interpolation=cv2.INTER_LINEAR);
    h,w=sp.shape[:2];x=int(round(x));y=int(round(y));X0,Y0=max(0,x),max(0,y);X1,Y1=min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0:return
    o=sp[Y0-y:Y1-y,X0-x:X1-x];a=o[...,3]
    if al<1:a=cv2.convertScaleAbs(a,alpha=al)
    A=cv2.merge([a]*3);r=fr[Y0:Y1,X0:X1];r[:]=cv2.add(cv2.multiply(o[...,:3],A,scale=1/255),cv2.multiply(r,255-A,scale=1/255))
def cput(fr,sp,cx,cy,al=1.,s=1.):h,w=sp.shape[:2];put(fr,sp,cx-w*s/2,cy-h*s/2,al,s)
@lru_cache(None)
def word(t,w,s,c,blur=0):
    f=F(w,s);p=24;b=f.getbbox(t);im=Image.new('RGBA',(int(f.getlength(t))+2*p,int(s*1.3)+2*p),c+(0,));ImageDraw.Draw(im).text((p,p),t,font=f,fill=c+(255,));a=bgra(im)
    if blur:a[...,3]=cv2.GaussianBlur(a[...,3],(0,0),blur)
    return a
def lines(fr,t,L,y,x=None,gap=.22):
    # L: list of lines; token=(text,weight,size,color,time)
    for ln in L:
        ms=max(k[2] for k in ln);ws=[F(k[1],k[2]).getlength(k[0]) for k in ln];sp=ms*gap;tot=sum(ws)+sp*(len(ln)-1);cx=(W-tot)/2 if x is None else x
        for k,wd in zip(ln,ws):
            u=(t-k[4])/.2
            if u>0:
                b=0 if u>=.7 else 9;asc=F(k[1],ms).getmetrics()[0]-F(k[1],k[2]).getmetrics()[0]
                put(fr,word(k[0],k[1],k[2],k[3],b),cx-24,y-24+asc+(1-ease(u))*18,min(1,u*1.4))
            cx+=wd+sp
        y+=ms*1.12
def ghost(fr,t,txt,y,c,al,t0,sz=430):
    sp=word(txt,'Bold',sz,c,5);cput(fr,sp,540-(t-t0)*22+20,y,al)
def solid(c):f=np.empty((H,W,3),np.uint8);f[:]=c[::-1];return f
G={'p':solid(PAPER),'k':solid(INK),'a':solid(ACC)}
@lru_cache(None)
def disc(r,c):
    im=Image.new('RGBA',(r*4,r*4),c+(0,));ImageDraw.Draw(im).ellipse((0,0,r*4-1,r*4-1),fill=c+(255,));return bgra(im.resize((r*2,r*2),Image.LANCZOS))
@lru_cache(None)
def box(w,h,c,r=0,line=None,lw=3):
    im=Image.new('RGBA',(w*2,h*2),c[:3]+(0,));ImageDraw.Draw(im).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=c[:3]+((c[3] if len(c)>3 else 255),),outline=line,width=lw*2);return bgra(im.resize((w,h),Image.LANCZOS))
def rect(fr,x0,y0,x1,y1,c):
    if x1>x0 and y1>y0:fr[int(y0):int(y1),int(x0):int(x1)]=c[::-1]
# ---- him: the talking twin (HeyGen take), cut out, body clipped to the circle, head popping out of it
SRC='twraw.mp4';OFF=.80;FW=25;_cap=[None,-9,None]
def srcn(t):return int(round((t+OFF)*FW))
def srcf(n):
    c=_cap
    if n==c[1]:return c[2]
    if c[0] is None or n<c[1] or n>c[1]+12:c[0]=cv2.VideoCapture(SRC);c[0].set(1,n);c[1]=n-1
    while c[1]<n:
        ok,f=c[0].read()
        if not ok:break
        c[2]=f;c[1]+=1
    return c[2]
sys.path.insert(0,'/tmp/u7')
from defringe import defringe
K,HT,CY,R=.74,190,1445,402
_yy,_xx=np.mgrid[0:H-600,0:W]
_cl=np.where(_yy+600<CY,255,np.clip((R-np.hypot(_xx-540,_yy+600-CY))*255+127,0,255)).astype(np.uint8)
def him(fr,t,p,t0,dim=1.,K=K,DY=0):
    n=srcn(t);f=srcf(n)[120:1920];m=cv2.imread(f'tm/{n}.png',0);u=t-t0
    if m is None:m=np.zeros(f.shape[:2],np.uint8)
    f,m=defringe(f,m)
    M=np.float32([[K,0,540-540*K],[0,K,(705-600)-(HT-120)*K+DY+70*(1-ease((u-.05)/.4))]])
    o=cv2.warpAffine(cv2.merge([*cv2.split(f),m]),M,(W,H-600),flags=cv2.INTER_AREA)
    o[...,3]=cv2.min(o[...,3],_cl);o[...,:3]=cv2.convertScaleAbs(o[...,:3],alpha=1.08,beta=4);put(fr,o,0,600)
def inset(fr,t,cx=850,cy=1430,r=150,ring=ACC):
    cy+=38;r=int(r*1.12);c=cv2.resize(cv2.copyMakeBorder(srcf(srcn(t))[70:1510],0,0,180,180,cv2.BORDER_REPLICATE),(2*r,2*r),interpolation=cv2.INTER_AREA);c=cv2.convertScaleAbs(c,alpha=1.06,beta=3)
    cput(fr,disc(r+9,ring),cx,cy);cput(fr,cv2.merge([*cv2.split(c),disc(r,WH)[...,3]]),cx,cy)
def note(fr,txt,dark=False,y=1560):cput(fr,word(txt,'Medium',34,LG if dark else (105,105,102)),540,y)
def strike(fr,t,t0,x0,x1,y):
    u=ease((t-t0)/.25)
    if t>t0:cv2.line(fr,(int(x0),int(y)),(int(x0+(x1-x0)*u),int(y)),RED[::-1],16,cv2.LINE_AA)
def L_(c):return (150,150,146) if c=='p' else (165,168,176)

D=(15,17,22);w=None
def img(p,wd=1240):
    i=cv2.imread(p);s=max(1200/i.shape[1],2134/i.shape[0]);return cv2.resize(i,None,fx=s,fy=s,interpolation=cv2.INTER_CUBIC)
IM={k:img(v) for k,v in dict(desk='/home/claude/heygen_test/desk_trade.jpg',fd='g_fd.jpg',br='g_broch.jpg',ex='g_exit.jpg').items()}
def photo(fr,k,u,cx=.5,cy=.5,z0=1.,z1=1.08,top=.62,bot=.75):
    i=IM[k];h,wd=i.shape[:2];z=z0+(z1-z0)*min(1,u/4);cw,ch=W*1.08/z,H*1.08/z;cw=min(cw,wd);ch=min(ch,h);x=(wd-cw)*cx;y=(h-ch)*cy
    M=np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]);fr[:]=cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_LINEAR)
    fr[:]=(fr*SHADE(top,bot)).astype(np.uint8)
@lru_cache(None)
def SHADE(top,bot):
    y=np.linspace(0,1,H);g=1-top*np.clip(1-y/.5,0,1)**.8-bot*np.clip((y-.62)/.38,0,1);return np.repeat(np.clip(g,.12,1)[:,None,None],1,1).astype(np.float32)
_dk=[None,-9,None]
def clip(fr,u,dur):
    n=min(188,int(12+u*24*1.15));c=_dk
    if c[0] is None or n<c[1] or n>c[1]+20:c[0]=cv2.VideoCapture('/tmp/u2/desk.mp4');c[0].set(1,n);c[1]=n-1
    while c[1]<n:
        ok,f=c[0].read()
        if not ok:break
        c[2]=f;c[1]+=1
    f=c[2];h,wd=f.shape[:2];s=1.02+.06*u/dur;cw,ch=wd/s,h/s;o=cv2.warpAffine(f,np.float32([[1000/cw,0,-(wd-cw)/2*1000/cw],[0,571/ch,-(h-ch)/2*571/ch]]),(1000,571),flags=cv2.INTER_LINEAR)
    put(fr,cv2.merge([*cv2.split(o),box(1000,571,WH,26)[...,3]]),40,790)
def face(fr,t,t0,z=1.0,y0=0.):
    f=srcf(srcn(t));u=min(1,(t-t0)/2.5);s=z+.05*u;cw=W/s;ch=H/s;x=(1080-cw)/2;y=(1920-ch)*.9
    fr[:]=cv2.warpAffine(f,np.float32([[s,0,-x*s],[0,s,-y*s]]),(W,H),flags=cv2.INTER_LINEAR);fr[:]=(cv2.convertScaleAbs(fr,alpha=1.05,beta=2)*SHADE(.0,.75)).astype(np.uint8)
INS=(540,1512,136)
def ins(fr,t):inset(fr,t,*INS)
def pill(fr,txt,x,y,c=ACC,tc=D,sz=44,al=1.):
    wd=int(F('Bold',sz).getlength(txt))+56;h=int(sz*1.75);cput(fr,box(wd,h,c,h//2),x,y,al);cput(fr,word(txt,'Bold',sz,tc),x,y+2,al)
def paper(fr,key,t,t0,crop,y,wd=1000,rot=-1.2):
    u=ease((t-t0)/.4);i=PG[key][crop[1]:crop[3],crop[0]:crop[2]];k=wd/i.shape[1];o=cv2.resize(i,(wd,int(i.shape[0]*k)),interpolation=cv2.INTER_AREA);h=o.shape[0]
    x=(W-wd)//2;yy=int(y+(1-u)*260);put(fr,box(wd+24,h+24,(0,0,0,70),10),x-6,yy+2,u);put(fr,cv2.merge([*cv2.split(o),np.full(o.shape[:2],255,np.uint8)]),x,yy,u);return x,yy,k
def hl(fr,o,r,crop,u,c=(255,206,64)):
    if u<=0:return
    x,y,k=o;x0=x+int((r[0]-crop[0])*k);x1=x+int((r[2]-crop[0])*k);y0=y+int((r[1]-crop[1])*k);y1=y+int((r[3]-crop[1])*k);x1=x0+int((x1-x0)*ease(u));q=fr[y0:y1,x0:x1];q[:]=cv2.multiply(q,np.full_like(q,c[::-1]),scale=1/255)
PG={k:cv2.imread(v) for k,v in dict(t='t23.jpg',p='p20.jpg',b='p51.jpg').items()}
def s0(fr,t):
    cput(fr,disc(R,ACC),540,CY);him(fr,t,0,-1);lines(fr,t+1,[[('A trader manages','Light',84,D,0)],[('₹100 crore','Bold',178,D,0)]],330)
def s0b(fr,t):
    photo(fr,'desk',t-T(0,'crore'),cy=.45);lines(fr,t,[[('₹100 crore','Bold',178,WH,T(0,'crore')-.3)],[('for one client','Light',88,(225,226,230),T(0,'for'))]],380);ins(fr,t)
def s1(fr,t):
    t0=T(1);clip(fr,t-t0,3);lines(fr,t,[[('His own ULIP','Light',90,WH,t0),('made him','Light',90,LG,T(1,'made'))]],330)
    lines(fr,t,[[('₹600','Bold',290,(255,196,60),T(1,'six'))]],430)
    if t>T(1,'rupees')+.1:pill(fr,'on ₹1 lakh, in 20 months',540,1290,WH,D,50,ease((t-T(1,'rupees')-.1)/.25))
    ins(fr,t)
def s2(fr,t):
    photo(fr,'fd',t-T(2),cy=.5,bot=.6);lines(fr,t,[[('The same money','Light',84,WH,T(2))],[('in bank FDs','Bold',140,WH,T(2,'in'))]],340);ins(fr,t)
def s2b(fr,t):
    b=1270;t0=T(2,'about')-.25;u=ease((t-T(2,'five'))/1.0);rect(fr,200,b-72,460,b,RED);h=int(684*u);rect(fr,620,b-h,880,b,GRN);rect(fr,120,b,960,b+4,(190,186,176))
    lines(fr,t,[[('His ULIP','Light',58,D,t0-1)],[('₹600','Bold',92,RED,t0-1)]],b-280,212)
    if h>4:put(fr,word('Bank FDs','Light',58,D),596,b-h-215);v=int(5700*u);put(fr,word(f'₹{v//1000},{v%1000:03d}' if v>999 else f'₹{v}','Bold',92,GRN),596,b-h-150)
    note(fr,'₹5,000 into an FD every month, 20 months, 6.5% a year, before tax',y=1330);ins(fr,t)
def s3(fr,t):
    cput(fr,disc(R,(70,77,94)),540,CY);him(fr,t,0,T(3));lines(fr,t,[[('But he thought it was earning','Light',70,LG,T(3))],[('“double digits”','Bold',136,WH,T(3,'double'))]],330)
def s4(fr,t):
    face(fr,t,T(4));lines(fr,t,[[('So how did he','Light',80,WH,T(4))],[('miss it?','Bold',170,(255,196,60),T(4,'miss'))]],1370)
def s5(fr,t):
    lines(fr,t,[[('Policies are often sold on','Light',72,D,T(5,'policies'))]],400);u=ease((t-T(5,'policies'))/2.0);v=int(10**(7*u)) if t>T(5,'policies') else 0
    if v:
        v=10**7 if u>.995 else v;a=str(v);a=a if len(a)<4 else (a[:-3]+','+a[-3:] if len(a)<6 else (a[:-5]+','+a[-5:-3]+','+a[-3:] if len(a)<8 else a[:-7]+','+a[-7:-5]+','+a[-5:-3]+','+a[-3:]))
        cput(fr,word('₹'+a,'Bold',80+int(74*u)//2*2,D),540,740)
    if t>T(5,'future'):cput(fr,word('...one day','Medium',56,GREY),540,880,ease((t-T(5,'future'))/.3))
    lines(fr,t,[[('a big','Light',84,D,T(5,'a')),('future','Bold',112,(200,120,0),T(5,'future')),('number','Light',84,D,T(5,'number'))]],1010);ins(fr,t)
def s6(fr,t):
    photo(fr,'br',t-T(6),cy=.4,z1=1.12,top=.72);lines(fr,t,[[('Like','Light',84,WH,T(6))],[('payout plans','Bold',146,WH,T(6,'payout'))]],330);ins(fr,t)
def s7(fr,t):
    lines(fr,t,[[('“Pay for','Light',80,LG,T(7)),('10 years','Bold',112,WH,T(7,'ten'))]],360)
    for i in range(10):
        a=ease((t-T(7,'for')-i*.06)/.15)
        if a>0:cput(fr,box(76,76,ACC,12),128+i*92,600,a)
    lines(fr,t,[[('then get','Light',80,LG,T(8))],[('₹1 lakh','Bold',210,WH,T(8,'one'))],[('a month”','Light',88,LG,T(8,'a'))]],710)
    if t>T(8,'month')+.2:pill(fr,'worth about ₹56,000 in today’s money',540,1240,ACC,D,42,ease((t-T(8,'month')-.2)/.25))
    note(fr,'Example of a payout plan, not a ULIP. Prices up 6% a year.',True,1340);ins(fr,t)
def s8(fr,t):
    cput(fr,disc(R,ACC),540,CY);him(fr,t,0,T(9));lines(fr,t,[[('Not on what you have','Light',78,D,T(9))],[('earned so far','Bold',148,D,T(9,'earned'))]],330)
def s9(fr,t):
    face(fr,t,T(10),1.02);lines(fr,t,[[('Why?','Bold',210,(255,196,60),T(10))]] if t<T(11)-.02 else [[('Follow the','Light',80,WH,T(11))],[('incentive','Bold',170,(255,196,60),T(11,'incentive'))]],1370)
C1=(170,340,1615,860)
def s10(fr,t):
    t0=T(12);lines(fr,t,[[('First-year commission','Light',76,LG,t0)],[('on ULIPs','Bold',128,WH,T(12,'ulips'))]],290);o=paper(fr,'t',t,t0+.1,C1,620);u=(t-T(12,'fourteen'))/.3
    hl(fr,o,(216,717,1568,776),C1,(t-T(12,'ulips'))/.4)
    if t>T(12,'fourteen') and t<T(13,'thirty'):cput(fr,word('14%','Bold',210,ACC),540,1150,ease(u));cput(fr,word('on average','Medium',50,LG),540,1282,ease(u))
    if t>=T(13,'thirty'):v=ease((t-T(13,'thirty'))/.3);cput(fr,word('33%','Bold',210,(255,120,96)),540,1150,v);cput(fr,word('at the highest, not typical','Medium',50,LG),540,1282,v)
    note(fr,'IRDAI consultation paper, Sept 2026, Part 2, Annexure 3',True,1350);ins(fr,t)
def s11(fr,t):
    b=1200;t0=T(14);lines(fr,t,[[('Biggest payout:','Light',84,D,T(14,'biggest'))],[('year one','Bold',160,D,T(14,'year'))]],330)
    for i,v in enumerate((14,2,2,2,2)):
        u=ease((t-t0-.35-i*.12)/.4);h=int(v*31*u);x=150+i*160;rect(fr,x,b-h,x+130,b,RED if not i else (150,152,150));cput(fr,word(f'{v}%','Bold',54,RED if not i else (105,105,102)),x+65,b-h-45,u);cput(fr,word(f'Year {i+1}','Medium',36,D),x+65,b+36)
    note(fr,'Average commission on ULIPs, IRDAI paper, Sept 2026',y=1330);ins(fr,t)
C2=(190,2150,1600,2340)
def s12(fr,t):
    lines(fr,t,[[('More than half','Bold',142,WH,T(15,'more'))],[('of life policies stop','Light',80,LG,T(15,'of'))],[('before year five','Bold',100,ACC,T(15,'before'))]],300);o=paper(fr,'p',t,T(15)+.05,C2,760,1020)
    hl(fr,o,(822,2214,1575,2262),C2,(t-T(15,'more'))/.7);hl(fr,o,(205,2262,860,2308),C2,(t-T(15,'before'))/.5)
    n=52;t0=T(15,'half')
    for i in range(100):
        a=ease((t-T(15)-.3-i*.004)/.2);dead=i>=48 and t>t0+(i-48)*.018
        if a>0:cput(fr,disc(17,(92,98,112) if dead else ACC),161+(i%20)*40,1010+(i//20)*48,a)
    note(fr,'48 of 100 last 61 months. All life policies. IRDAI paper, page 20',True,1330);ins(fr,t)
def s13(fr,t):
    photo(fr,'ex',t-T(16),cx=.3,cy=0.,z1=1.05,top=.8,bot=.6);b=690
    for i,h in enumerate((190,160,132,106,82,34,28)):
        u=ease((t-T(16)-.1-i*.1)/.3);hh=int(h*u);x=110+i*125
        if u>0:rect(fr,x,b-hh,x+95,b,RED if i<5 else (70,190,125));cput(fr,word(f'Yr {i+1}','SemiBold',32,WH),x+47,b+28,u)
    lines(fr,t,[[('Just when charges','Light',76,WH,T(16))],[('usually come down','Bold',104,WH,T(16,'coming')-.5)]],268);cput(fr,word('Usual ULIP pattern, not to scale','Medium',34,(235,235,235)),540,1355);ins(fr,t)
C3=(230,215,1640,1345)
def s14(fr,t):
    lines(fr,t,[[('The regulator proposes','Light',78,LG,T(17,'regulator'))],[('a limit on year one' if t<T(18) else 'more later, if it lasts','Bold',100,WH,T(17,'limit') if t<T(18) else T(18,'higher'))]],270)
    o=paper(fr,'b',t,T(17)+.05,C3,530,930);hl(fr,o,(745,1022,955,1126),C3,(t-T(17,'first'))/.4);hl(fr,o,(1180,1022,1388,1126),C3,(t-T(17,'year'))/.4)
    hl(fr,o,(255,1150,1615,1230),C3,(t-T(18,'higher'))/.9)
    pill(fr,'PROPOSAL, not a rule yet',540,1335,ACC,D,42);ins(fr,t)
def s15(fr,t):
    cput(fr,disc(R,ACC),540,CY);him(fr,t,0,T(20));lines(fr,t,[[('So, how do you check','Light',84,D,T(20))],[('yours?','Bold',210,(200,120,0),T(21,'yours'))]],320)
def s16(fr,t):
    put(fr,box(900,672,(255,255,255),14,(205,205,200)),90,440);rect(fr,92,454,988,526,(33,115,70));put(fr,word('Date','SemiBold',42,WH),110,432);put(fr,word('Amount','SemiBold',42,WH),560,432)
    Rr=[('5 Apr 2025','−5,000'),('5 May 2025','−5,000'),('5 Jun 2025','−5,000'),('… every premium','…'),('5 Nov 2026','−5,000'),('Today','+1,00,600')]
    for i,(a,b) in enumerate(Rr):
        t0=T(22,'every')+i*.3 if i<5 else T(24,'as');u=ease((t-t0)/.2);y=550+i*92
        if i==5 and u>0:put(fr,box(894,88,(253,243,216)),93,y-10)
        if u>0:put(fr,word(a,'Medium',46,D),110,y-24,u);put(fr,word(b,'Bold',46,GRN if i==5 else RED if i!=3 else D),560,y-24,u)
        rect(fr,92,y+80,988,y+82,(226,226,222))
    if t<T(23):lines(fr,t,[[('Every premium:','Light',76,D,T(22,'every')),('minus','Bold',104,RED,T(22,'minus'))]],290)
    elif t<T(25):lines(fr,t,[[("Today’s fund value:",'Light',70,D,T(23)),('plus','Bold',104,GRN,T(24,'plus'))]],290)
    else:lines(fr,t,[[('Then use','Light',80,D,T(25)),('XIRR','Bold',130,D,T(25,'x'))]],280)
    a=ease((t-T(23,"fund")+.15)/.35)-ease((t-T(24,'as')+.12)/.3)
    if a>0:
        y=int(560+(1-a)*900);put(fr,box(470,800,(24,26,32),58),305,y);put(fr,box(430,760,(255,255,255),42),325,y+20);cput(fr,word("Insurer’s app",'SemiBold',38,GREY),540,y+90);cput(fr,word('Fund value today','Medium',44,D),540,y+240);cput(fr,box(380,120,(255,224,140),20),540,y+345);cput(fr,word('₹1,00,600','Bold',72,D),540,y+345);cput(fr,word('units × today’s NAV','Medium',34,GREY),540,y+450);cput(fr,word('Example screen','Medium',30,LG),540,y+700)
    if t>T(25,'x'):
        f='=XIRR(amounts, dates)';n=int(len(f)*min(1,(t-T(25,'x'))/.8));put(fr,box(900,112,INK,16),90,1140);put(fr,word(f[:max(1,n)],'SemiBold',58,ACC),110,1128)
    if a<=0:note(fr,'Sample dates. Add a date to every row.',y=1320);ins(fr,t)
def s17(fr,t):
    cput(fr,disc(R,ACC),540,CY);him(fr,t,0,T(26),K=.86,DY=20);lines(fr,t,[[('That is what you have','Light',80,D,T(26))],[('really','Bold',150,(200,120,0),T(26,'really')),('earned','Bold',150,D,T(26,'earned'))]],310)

def fadet(t,a,b):return ease((t-a)/.3)*(1-ease((t-b)/.25))
def at(fr,txt,wt_,sz,c,cx,cy,al=1.,s=1.):cput(fr,word(txt,wt_,sz,c),cx,cy,al,s)
def h0(fr,t):
    cput(fr,disc(R,ACC),540,CY);him(fr,t,0,-1);u=ease((t-T(1)+.05)/.55);q=1-u
    if q>.02:at(fr,'A trader manages','Light',84,D,540,385,q);at(fr,'for one client','Light',70,(90,90,88),540,640,q*ease((t-T(0,'for'))/.3))
    at(fr,'₹100 crore','Bold',178,D,540-255*u,520-60*u,1,1-.55*u)
    if u>.05:
        at(fr,'client’s money','Light',46,(90,90,88),285,535,u);rect(fr,538,400,541,int(400+190*u),(205,200,188))
        at(fr,'His own ULIP','Light',58,D,812,400,ease((t-T(1,'own'))/.3))
        v=ease((t-T(1,'six'))/.3)
        if v>0:at(fr,'₹600','Bold',180,RED,812,515,v)
        w_=ease((t-T(1,'rupees')-.05)/.35)
        if w_>0:at(fr,'on ₹1 lakh, in 20 months','SemiBold',46,D,540,655,w_)
def h1(fr,t):
    photo(fr,'fd',t-T(2),cy=.5,bot=.6,z1=1.1);p=ease((t-T(2,'would'))/.5)
    if p>0:fr[:]=cv2.convertScaleAbs(fr,alpha=1-.55*p)
    lines(fr,t,[[('The same money','Light',80,WH,T(2)+.1)],[('in bank FDs','Bold',130,WH,T(2,'in'))]],300)
    if p>0:
        b=1290;rect(fr,200,int(b-70*p),460,b,RED);u=ease((t-T(2,'five'))/1.0);h=int(560*u);rect(fr,620,b-h,880,b,(52,170,112));rect(fr,120,b,960,b+4,LG)
        at(fr,'His ULIP','Light',54,WH,330,b-190,p);at(fr,'₹600','Bold',92,(255,130,108),330,b-115,p)
        if h>4:v=int(5700*u);at(fr,'₹'+(f'{v//1000},{v%1000:03d}' if v>999 else str(v)),'Bold',100,(110,226,160),750,b-h-62)
        cput(fr,word('₹5,000 into an FD every month, 6.5% a year, before tax','Medium',33,WH),540,1345,p)
    ins(fr,t)
def h2(fr,t):
    cput(fr,disc(R,(70,77,94)),540,CY);him(fr,t,0,-1);c=T(4)
    if t<c:lines(fr,t,[[('But he thought it was earning','Light',70,LG,T(3)+.1)],[('“double digits”','Bold',136,WH,T(3,'double'))]],330)
    else:lines(fr,t,[[('So how did he','Light',80,LG,c)],[('miss it?','Bold',180,(255,196,60),T(4,'miss'))]],320)
def h3(fr,t):
    photo(fr,'br',t-T(6),cy=.4,z1=1.1,top=.72);p=ease((t-T(7)+.1)/.5)
    if p<1:at(fr,'Like','Light',84,WH,540,385,(1-p)*ease((t-T(6)-.1)/.3));at(fr,'payout plans','Bold',146,WH,540,515,(1-p)*ease((t-T(6,'payout'))/.3))
    if p>0:
        fr[:]=cv2.convertScaleAbs(fr,alpha=1-.62*p);lines(fr,t,[[('“Pay for','Light',80,WH,T(7)),('10 years','Bold',112,WH,T(7,'ten'))]],340)
        for i in range(10):
            a=ease((t-T(7,'for')-i*.06)/.15)
            if a>0:cput(fr,box(76,76,ACC,12),128+i*92,580,a)
        lines(fr,t,[[('then get','Light',80,WH,T(8))],[('₹1 lakh','Bold',210,WH,T(8,'one'))],[('a month”','Light',88,WH,T(8,'a'))]],690)
        if t>T(8,'month')+.2:pill(fr,'worth about ₹56,000 in today’s money',540,1225,ACC,D,42,ease((t-T(8,'month')-.2)/.25))
        cput(fr,word('Example of a payout plan, not a ULIP. Prices up 6% a year.','Medium',33,WH),540,1330,p)
    ins(fr,t)
def h4(fr,t):
    cput(fr,disc(R,ACC),540,CY);him(fr,t,0,-1);c=T(10)-.05
    if t<c:lines(fr,t,[[('Not on what you have','Light',78,D,T(9)+.1)],[('earned so far','Bold',148,D,T(9,'earned'))]],330)
    elif t<T(11)-.02:lines(fr,t,[[('Why?','Bold',250,(200,120,0),c)]],370)
    else:lines(fr,t,[[('Follow the','Light',84,D,T(11))],[('incentive','Bold',180,(200,120,0),T(11,'incentive'))]],320)
_s16=s16
def h5(fr,t):
    if t>=T(22)-.02:return _s16(fr,t)
    a=ease((t-T(20)-.1)/.3);put(fr,box(900,672,(255,255,255),14,(205,205,200)),90,440);rect(fr,92,454,988,526,(33,115,70));put(fr,word('Date','SemiBold',42,WH),110,432);put(fr,word('Amount','SemiBold',42,WH),560,432)
    for i in range(6):rect(fr,92,630+i*92,988,632+i*92,(226,226,222))
    lines(fr,t,[[('How do you check','Light',74,D,T(20)+.1),('yours?','Bold',104,(200,120,0),T(21,'yours'))]],290);ins(fr,t)
def h6(fr,t):
    cput(fr,disc(R,ACC),540,CY);him(fr,t,0,-1,K=.86,DY=20);lines(fr,t,[[('That is what you have','Light',80,D,T(26)+.1)],[('really','Bold',150,(200,120,0),T(26,'really')),('earned','Bold',150,D,T(26,'earned'))]],310)
SC=[(0,'p',h0,0),(T(2)-.2,'k',h1,'f'),(T(3)-.2,'k',h2,'f'),(T(5)-.2,'p',s5,'f'),(T(6)-.2,'k',h3,'f'),(T(9)-.22,'p',h4,'f'),(T(12)-.2,'k',s10,'f'),(T(14)-.22,'p',s11,'f'),(T(15)-.1,'k',s12,'f'),(T(16)-.15,'k',s13,'f'),(T(17)-.2,'k',s14,'f'),(T(20)-.2,'p',h5,'f'),(T(26)-.25,'p',h6,'f')]
def scene(i,t):fr=G[SC[i][1]].copy();SC[i][2](fr,t);return fr
TD=.26;tag=bgra(Image.new('RGBA',(10,10)))
def frame(n):
    t=n/FPS;i=max(k for k in range(len(SC)) if t>=SC[k][0]-1e-6);u=(t-SC[i][0])/TD
    if i==0 or u>=1:fr=scene(i,t)
    else:
        m=SC[i][3];e=.5-.5*math.cos(math.pi*u)
        A=scene(i-1,SC[i][0]-.02);
        if m=='f':fr=cv2.addWeighted(A,1-e,scene(i,t),e,0)
        elif m=='c':
            fr=A;cput(fr,disc(max(2,int(1250*u*u)),ACC),540,900)
            if u>.75:fr=cv2.addWeighted(fr,(1-u)*4,scene(i,t),1-(1-u)*4,0)
        else:
            B=scene(i,t);e=.5-.5*math.cos(math.pi*u);v=math.sin(math.pi*u);fr=np.empty_like(A)
            if m=='l':x=int(W*e);fr[:,:W-x]=A[:,x:];fr[:,W-x:]=B[:,:x];k=(int(150*v)|1,1)
            elif m=='u':y=int(H*e);fr[:H-y]=A[y:];fr[H-y:]=B[:y];k=(1,int(190*v)|1)
            else:y=int(H*e);fr[y:]=A[:H-y];fr[:y]=B[H-y:];k=(1,int(190*v)|1)
            if max(k)>2:fr=cv2.blur(fr,k)
    if t<4.4:
        c=LG if fr[250,30].sum()<200 else (95,95,92);a=min(1,(4.4-t)/.3)
        cput(fr,word('Bhavishay Bharara','SemiBold',31,c),540,236,a);cput(fr,word('AMFI-registered Mutual Fund Distributor  |  ARN-369741','Medium',31,c),540,276,a)
    return fr
if __name__=='__main__':
    c=sys.argv[1]
    if c=='t':print([round(x[0],2) for x in SC])
    if c=='s':
        im=[cv2.resize(frame(int(float(x)*30)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];cv2.imwrite('st.jpg',np.vstack([np.hstack(im[i:i+7]) for i in range(0,len(im),7)]))
    if c=='r':
        p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -movflags +faststart '.split()+[sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(int(sys.argv[2]),min(N,int(sys.argv[3]))):p.stdin.write(frame(n).tobytes())
        p.stdin.close();print(p.wait())
