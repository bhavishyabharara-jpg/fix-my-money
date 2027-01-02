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
END=60.1;N=int(END*FPS)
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
def srcf(n):return srcr(n)
def srcr(n):
    c=_cap
    if n==c[1]:return c[2]
    if c[0] is None or n<c[1] or n>c[1]+12:c[0]=cv2.VideoCapture(SRC);c[0].set(1,n);c[1]=n-1
    while c[1]<n:
        ok,f=c[0].read()
        if not ok:break
        c[2]=f;c[1]+=1
    return c[2]
sys.path.insert(0,'/tmp/j1')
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
IM={k:img(v) for k,v in dict(lab='g_lab.jpg',dev='g_dev.jpg').items() if os.path.exists(v)}
def photo(fr,k,u,cx=.5,cy=.5,z0=1.,z1=1.08,top=.62,bot=.75):
    i=IM[k];h,wd=i.shape[:2];z=z0+(z1-z0)*min(1,u/4);cw,ch=W*1.08/z,H*1.08/z;cw=min(cw,wd);ch=min(ch,h);x=(wd-cw)*cx;y=(h-ch)*cy
    M=np.float32([[W/cw,0,-x*W/cw],[0,H/ch,-y*H/ch]]);fr[:]=cv2.warpAffine(i,M,(W,H),flags=cv2.INTER_LINEAR)
    fr[:]=(fr*SHADE(top,bot)).astype(np.uint8)
@lru_cache(None)
def SHADE(top,bot):
    y=np.linspace(0,1,H);g=1-top*np.clip(1-y/.5,0,1)**.8-bot*np.clip((y-.62)/.38,0,1);return np.repeat(np.clip(g,.12,1)[:,None,None],1,1).astype(np.float32)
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
