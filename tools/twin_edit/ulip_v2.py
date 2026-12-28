import cv2,numpy as np,math,sys,subprocess,json
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
W,H,FPS=1080,1920,30;SEAM=880
INK=(15,17,22);ACC=(255,184,28);RED=(222,52,44);GRN=(22,140,84);WH=(255,255,255);LG=(196,199,206);GY=(112,114,120)
@lru_cache(None)
def F(w,s):return ImageFont.truetype(f'/usr/share/fonts/opentype/inter/InterDisplay-{w}.otf',s)
CUT=.06;OFF=.80+CUT
WD=[(a,b-CUT,c-CUT) for a,b,c in json.load(open('words.json'))]
END=39.436-CUT;SPD=1.2;N=int(END*FPS/SPD)
def T(word,k=0):return [b for a,b,c in WD if a==word][k]
def bgra(im):return cv2.cvtColor(np.array(im),cv2.COLOR_RGBA2BGRA)
def ease(x):x=min(max(x,0),1);return 1-(1-x)**3
def back(x):
    x=min(max(x,0),1);return 1+2.2*(x-1)**3+1.2*(x-1)**2
def put(fr,sp,x,y,al=1.,s=1.):
    if al<=.01 or s<=.02:return
    if abs(s-1)>.004:sp=cv2.resize(sp,None,fx=s,fy=s,interpolation=cv2.INTER_AREA if s<1 else cv2.INTER_LINEAR)
    h,w=sp.shape[:2];x=int(round(x));y=int(round(y));X0,Y0=max(0,x),max(0,y);X1,Y1=min(W,x+w),min(H,y+h)
    if X1<=X0 or Y1<=Y0:return
    o=sp[Y0-y:Y1-y,X0-x:X1-x];a=o[...,3]
    if al<1:a=cv2.convertScaleAbs(a,alpha=al)
    A=cv2.merge([a]*3);r=fr[Y0:Y1,X0:X1];r[:]=cv2.add(cv2.multiply(o[...,:3],A,scale=1/255),cv2.multiply(r,255-A,scale=1/255))
def cput(fr,sp,cx,cy,al=1.,s=1.):h,w=sp.shape[:2];put(fr,sp,cx-w*s/2,cy-h*s/2,al,s)
@lru_cache(600)
def text(t,w,s,c,shadow=0):
    f=F(w,s);p=26;im=Image.new('RGBA',(int(f.getlength(t))+2*p,int(s*1.3)+2*p),c+(0,));ImageDraw.Draw(im).text((p,p),t,font=f,fill=c+(255,));a=bgra(im)
    if shadow:
        sh=cv2.GaussianBlur(a[...,3],(0,0),shadow);sh=cv2.convertScaleAbs(sh,alpha=1.5);al=a[...,3].astype(float)/255;o=np.zeros_like(a);o[...,:3]=(a[...,:3]*al[...,None]).astype(np.uint8);o[...,3]=np.maximum(a[...,3],sh);a=o
    return a
@lru_cache(300)
def box(w,h,c,r=0,line=None,lw=0,al=255):
    im=Image.new('RGBA',(w*2,h*2),c+(0,));ImageDraw.Draw(im).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=c+(al,),outline=line and line+(255,),width=lw*2);return bgra(im.resize((w,h),Image.LANCZOS))
@lru_cache(300)
def rich(lines,bg=WH,pad=(38,20),r=16,al=255,lead=1.14):
    """card: lines=((  (txt,weight,size,colour),... ),...)"""
    ws=[sum(F(w,s).getlength(t) for t,w,s,c in l) for l in lines];hs=[max(s for _,_,s,_ in l)*lead for l in lines]
    w=int(max(ws)+2*pad[0]);h=int(sum(hs)+2*pad[1]);im=Image.new('RGBA',(w,h),bg+(0,));d=ImageDraw.Draw(im)
    big=Image.new('L',(w*2,h*2),0);ImageDraw.Draw(big).rounded_rectangle((0,0,w*2-1,h*2-1),r*2,fill=al);im.putalpha(big.resize((w,h),Image.LANCZOS))
    y=pad[1]
    for l,lw,lh in zip(lines,ws,hs):
        x=(w-lw)/2;ms=max(s for _,_,s,_ in l)
        for t,wt,s,c in l:
            d.text((x,y+lh*.88),t,font=F(wt,s),fill=c+(255,),anchor='ls');x+=F(wt,s).getlength(t)
        y+=lh
    return bgra(im)
# --- video sources
class V:
    def __init__(s,f):s.c=cv2.VideoCapture(f);s.f=s.c.get(5);s.n=int(s.c.get(7));s.i=-9;s.im=None;s.p=None
    def at(s,t):
        x=t*s.f;k=int(min(max(round(x),0),s.n-1))
        if k==s.i:return s.im
        if k<s.i or k>s.i+15:s.c.set(1,k);s.i=k-1
        while s.i<k:
            ok,f=s.c.read()
            if not ok:break
            s.im=f;s.i+=1
        return s.im
tw,desk,dad=V('tw.mp4'),V('desk.mp4'),V('dad.mp4')
trade=cv2.imread('/home/claude/heygen_test/desk_trade.jpg')
def fit(src,w,h,cx=.5,cy=.5,z=1.):
    sh,sw=src.shape[:2];k=max(w/sw,h/sh)*z;x=min(max(cx*sw-w/k/2,0),sw-w/k);y=min(max(cy*sh-h/k/2,0),sh-h/k)
    return cv2.warpAffine(src,np.float32([[k,0,-x*k],[0,k,-y*k]]),(w,h),flags=cv2.INTER_LINEAR if k>=1 else cv2.INTER_AREA)
def grade(f):return cv2.convertScaleAbs(f,alpha=1.05,beta=3)
def face_half(fr,t,z=1.,top=None):
    s=grade(tw.at(t+OFF));hh=H-SEAM;k=z;w=1080/k;h=hh/k;cx=545;x=min(max(cx-w/2,0),1080-w);y0=132+(hh-h)*.35 if top is None else top
    fr[SEAM:]=cv2.warpAffine(s,np.float32([[k,0,-x*k],[0,k,-y0*k]]),(W,hh),flags=cv2.INTER_LINEAR)
def face_full(fr,t,z):
    s=grade(tw.at(t+OFF));w=1080/z;h=1920/z;x=min(max(545-w/2,0),1080-w);y=max(0,(1920-h)*.22)
    fr[:]=cv2.warpAffine(s,np.float32([[z,0,-x*z],[0,z,-y*z]]),(W,H),flags=cv2.INTER_LINEAR)
_g=np.clip(np.linspace(1,0,330),0,1)
def scrim_top(fr,h=330,a=.72):
    g=(255*(1-a*np.linspace(1,0,h)**1.3)).astype(np.uint8);m=np.repeat(np.repeat(g[:,None],W,1)[...,None],3,2);fr[:h]=cv2.multiply(fr[:h],m,scale=1/255)
def dim(fr,y0,y1,a):fr[y0:y1]=cv2.convertScaleAbs(fr[y0:y1],alpha=a)
def seam(fr):fr[SEAM-4:SEAM+4]=WH
def pop(t,t0,d=.28):return back((t-t0)/d) if t>t0 else 0
def inr(v):
    s=str(int(v))
    if len(s)<=3:return '₹'+s
    h,l=s[:-3],s[-3:]
    while len(h)>2:l=h[-2:]+','+l;h=h[:-2]
    return '₹'+h+','+l
# captions: phrases with one key word
CAP=[]
def cap(words,k,key,t0,t1,y):CAP.append((words,key,t0,t1,y))
i2=T('give');i3=T('its');i4=T('in',1);i5=T('to');i6=T('but');i7=T('simple')-.05;i8=T('so');i9=T('your',0)
i10=T('or')
CP=[ # (start,text,key)
 (i2,'Give me 30 seconds','30 seconds','f'),(T('and',1),'and check yours','yours','f'),
 (i3,'Its owner manages','','h'),(T('hundred',1),'₹100 crore for a client','₹100 crore','h'),(T('he'),'He told me it was earning','','h'),(T('double'),'double digits','double digits','h'),
 (i4,'In Excel,','Excel','h'),(T('put'),'put every premium','every premium','h'),(T('with'),'with its date','date','h'),(T('as'),'as a minus','minus','h'),(T("today's"),"Today's value","",'h'),(T('as',1),'as a plus','plus','h'),(T('then'),'Then type XIRR','XIRR','h'),
 (i5,'To be fair,','fair','f'),(T('charges'),'charges are heaviest','heaviest','f'),(T('early'),'early on','early on','f'),
 (i6,'But his came to…','','h'),(T('zero'),'0.7% a year','0.7%','h'),
 (i7,'A simple RD pays','RD','h'),(T('around'),'around 6.5%','6.5%','h'),
 (i8,'So whose will you','','f'),(T('check',1),'check first?','first?','f'),(T('yours',1),'Yours?','Yours?','f'),(i10,"Or your father's?","father's?",'h')]
STOP=[T('its')-.1,i4-.2,T('to')-.2,T('but')-.2,i7-.45,i8-.25,END]
@lru_cache(100)
def capim(txt,key,size):
    f=F('Bold',size);p=30;w=int(f.getlength(txt))+2*p;h=int(size*1.3)+2*p;im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.text((p,p),txt,font=f,fill=(0,0,0,255),stroke_width=9,stroke_fill=(0,0,0,255))
    im=Image.fromarray(np.array(im));sh=np.array(im);a=cv2.GaussianBlur(sh[...,3],(0,0),2);sh[...,3]=a;im=Image.fromarray(sh);d=ImageDraw.Draw(im);x=p
    k=txt.find(key) if key else -1;parts=[(txt,WH)] if k<0 else [(txt[:k],WH),(key,ACC),(txt[k+len(key):],WH)]
    for s,c in parts:d.text((x,p),s,font=f,fill=c+(255,));x+=f.getlength(s)
    return bgra(im)
def captions(fr,t):
    for j,(a,tx,key,m) in enumerate(CP):
        b=CP[j+1][0] if j+1<len(CP) else END
        b=min([b]+[s for s in STOP if s>a+.05])
        if a-.03<=t<b:
            big=tx in('Yours?',"Or your father's?",'double digits');sz=92 if big else 78
            y=1290 if m=='f' else SEAM-38
            cput(fr,capim(tx,key,sz),540,y,1,.86+.14*ease((t-a+.03)/.12));return
# --- scenes
def tag(fr,t):
    s=rich((((('Have a ULIP?','Bold',104,RED)),),(('₹1,00,000 in.  ','Bold',62,INK),('₹600 profit.','Bold',62,RED))),WH,(40,18),18)
    cput(fr,s,540,SEAM-90)
def s1(fr,t):
    fr[:SEAM]=fit(desk.at(.62+t*1.08),W,SEAM,.53,.5,1.0+.012*t);scrim_top(fr);face_half(fr,t,1.0+.006*t)
    n=min(20,1+int(max(0,t-.05)/.145));v=n*5000
    if t<T('six')-.02:
        cput(fr,rich(((('₹5,000 × ','Medium',46,LG),(f'{n}','Bold',46,WH)),((inr(v),'Bold',104,WH),)),INK,(36,16),18,225),540,470,1,1+.035*max(0,1-((t-.05)%.145)/.145 if n<20 else 0))
    else:
        a=T('six');s=pop(t,a-.02,.3)
        cput(fr,rich(((('Paid in  ','Medium',42,LG),('₹1,00,000','Bold',42,WH)),(('+₹600','Bold',150,(255,96,84)),)),INK,(44,16),18,232),540,465,1,s)
        if t>T('twenty')-.03:cput(fr,rich(((('after 20 months','Bold',54,INK),),),ACC,(28,12),12),540,642,1,pop(t,T('twenty')-.03))
    seam(fr);tag(fr,t)
def s2(fr,t):
    u=(t-SC[1][0]);face_full(fr,t,1.10+.012*u)
    a=T('thirty')
    if t>a-.05:
        s=pop(t,a-.05);left=30;im=Image.new('RGBA',(300,300),(0,0,0,0));d=ImageDraw.Draw(im);d.ellipse((6,6,294,294),fill=(15,17,22,215));d.arc((22,22,278,278),-90,-90+360*min(1,(t-a+.05)/2.2),fill=ACC+(255,),width=16);d.text((150,150),'30s',font=F('Bold',92),fill=WH+(255,),anchor='mm');cput(fr,bgra(im),880,470,1,s*.86)
def qbox(fr,cx,cy,t,s=1.,val=None):
    p=1+.02*math.sin(t*7)
    if val is None:c=rich(((('Real return','Medium',44,GY),),(('?','Bold',150,RED),)),WH,(60,14),20)
    else:c=rich(((('Real return','Medium',44,GY),),((val,'Bold',150,RED),)),WH,(44,14),20)
    cput(fr,c,cx,cy,1,s*p)
def s3(fr,t):
    a=SC[2][0];b=T('he')-.1
    if t<b:
        fr[:SEAM]=fit(trade,W,SEAM,.42+.03*(t-a),.42,1.10+.05*(t-a));dim(fr,0,SEAM,.8);scrim_top(fr)
        h=T('hundred',1)
        if t>h-.05:
            v=int(100*ease((t-h+.05)/.7));cput(fr,rich((((f'₹{v} crore','Bold',136,WH),),(('managed for a client','Medium',52,LG),)),INK,(40,18),20,225),540,520,1,pop(t,h-.05))
    else:
        fr[:SEAM]=fit(desk.at(7.6+(t-b)*.15),W,SEAM,.55,.45,1.12+.03*(t-b));dim(fr,0,SEAM,.62);scrim_top(fr)
        d=T('double')
        cput(fr,rich(((('He thought','Medium',44,GY),),(('10%+' if t>d-.03 else '…','Bold',150,GRN),)),WH,(56,14),20),300,500,1,pop(t,b+.1))
        if t>d+.35:qbox(fr,780,500,t,pop(t,d+.35))
    face_half(fr,t,1.05);seam(fr)
ROWS=[('5 Apr 2025','5,000'),('5 May 2025','5,000'),('5 Jun 2025','5,000'),('5 Jul 2025','5,000'),('… all 20 premiums','5,000'),('Today','1,00,600')]
def s4(fr,t):
    fr[:SEAM]=(236,240,238)
    g=(33,115,70);x0,y0,rw,rh=60,214,960,74
    put(fr,box(960,560,WH,16,(200,206,202),2),x0,y0);put(fr,box(960,66,g,12),x0,y0)
    put(fr,text('Date','SemiBold',42,WH),x0+8,y0-18);put(fr,text('Amount','SemiBold',42,WH),x0+560,y0-18)
    p=T('excel')+.12;mi=T('minus');td=T("today's");pl=T('plus');dt=T('date')
    for i,(a,b) in enumerate(ROWS):
        y=y0+78+i*78;ta=(p+i*.27) if i<5 else td
        cv2.line(fr,(x0,y+72),(x0+rw,y+72),(228,232,230),2)
        if t<ta:continue
        u=ease((t-ta)/.18)
        if i<5 and mi-.05<t<td-.1:put(fr,box(420,70,(255,226,222),8),x0+530,y+2)
        if i<5 and dt-.05<t<mi-.35:put(fr,box(440,70,(255,241,204),8),x0+12,y+2)
        if i==5:put(fr,box(rw-4,72,(220,243,230),8),x0+2,y+1,u)
        put(fr,text(a,'Bold' if i==5 else 'Medium',44,INK),x0+8+(1-u)*-30,y-18,u)
        sg='−' if i<5 else '+';show=t>(mi-.05 if i<5 else pl-.05)
        put(fr,text(sg if show else ' ','Bold',48,RED if i<5 else GRN),x0+548,y-21,1,1)
        put(fr,text(b,'Bold' if i==5 else 'Medium',44,INK),x0+592,y-18,u)
    ty=T('type')
    if t>ty-.1:
        dim(fr,0,SEAM-0,1-.62*ease((t-ty+.1)/.2));f='=XIRR(amounts, dates)';n=int(len(f)*min(1,(t-ty+.1)/1.0));cur='|' if int(t*3)%2 else ''
        cput(fr,rich(((((f[:max(1,n)]+cur).ljust(1),'Bold',74,ACC),),),INK,(40,20),16),540,650,1,pop(t,ty-.1,.22))
        if t>T('x')+.75:qbox(fr,540,400,t,pop(t,T('x')+.75)*1.1)
    k=1+.012*(t-SC[3][0]);fr[:SEAM]=cv2.warpAffine(fr[:SEAM].copy(),np.float32([[k,0,540*(1-k)],[0,k,470*(1-k)]]),(W,SEAM),borderMode=cv2.BORDER_REPLICATE);face_half(fr,t,1.0+.012*(t-SC[3][0]) if t<td-.1 else (1.17+.008*(t-td) if t<ty-.1 else 1.0));seam(fr)
    put(fr,text('Sample sheet','Medium',28,GY),36,142)
def s5(fr,t):
    u=t-SC[4][0];face_full(fr,t,1.16+.012*u)
    h=T('heaviest')
    if t>h-.05:
        v=[1,.72,.5,.34,.24];im=box(560,290,INK,20,None,0,225);s=pop(t,h-.05);cput(fr,im,540,1525,1,s)
        if s>.9:
            for i,k in enumerate(v):
                q=ease((t-h-i*.09)/.3);hh=int(165*k*q);
                if hh>3:cv2.rectangle(fr,(310+i*96,1640-hh),(376+i*96,1640),(RED if i==0 else (150,154,164))[::-1],-1)
            cput(fr,text('Charges by year (illustration)','Medium',34,WH),540,1420)
def s6(fr,t):
    fr[:SEAM]=fit(desk.at(7.9),W,SEAM,.55,.45,1.14+.02*(t-SC[5][0]));dim(fr,0,SEAM,.45);scrim_top(fr)
    z=T('zero');x=540
    if t<z:qbox(fr,x,500,t,1.25+.1*(t-SC[5][0]))
    else:
        s=1.25*pop(t,z,.3);sh=int(12*math.exp(-(t-z)*9)*math.sin((t-z)*70));qbox(fr,x+sh,480,0,s*(1+.012*(t-z)),'0.7%')
        if t>T('percent')+.1:cput(fr,rich(((('a year','Bold',56,INK),),),ACC,(28,10),12),540,662,1,pop(t,T('percent')+.1))
        put(fr,text("On fund value. Doesn't count the life cover.",'Medium',30,LG,3),180,718,ease((t-z-.6)/.3))
    face_half(fr,t,1.17+.006*(t-SC[5][0]),146);seam(fr)
def s7(fr,t):
    fr[:SEAM]=INK[::-1];b=700;u=ease((t-SC[6][0])/.3);a=T('six',1);q=ease((t-T('pays'))/1.0);h=int(400*q)
    cv2.rectangle(fr,(190,b-int(43*u)),(450,b),RED[::-1],-1);cv2.rectangle(fr,(630,b-h),(890,b),GRN[::-1],-1);cv2.line(fr,(120,b+2),(960,b+2),(130,134,142),4)
    cput(fr,text('0.7%','Bold',100,WH),320,b-120);cput(fr,text('His ULIP','Medium',44,LG),320,b-215)
    if q>.05:
        v=6.5*q;cput(fr,text(f'{v:.1f}%','Bold',116,WH),760,b-h-72)
    cput(fr,text('Bank RD','Medium',44,WH),760,b-60 if h>110 else b-60,1 if h>110 else 0)
    cput(fr,text('RD rate is before tax','Medium',30,LG),540,b+38);face_half(fr,t,1.19,152);seam(fr)
def s8(fr,t):face_full(fr,t,1.12+.02*(t-SC[7][0]))
def s9(fr,t):
    a=SC[8][0];fr[:SEAM]=fit(dad.at(min(8.0,8.02-(END-t)*1.0)),W,SEAM,.55,.4,1.06+.02*(t-a));face_half(fr,t,1.08);seam(fr)
SC=[(0,s1),(T('give')-.12,s2),(T('its')-.12,s3),(T('in',1)-.18,s4),(T('to')-.2,s5),(T('but')-.15,s6),(i7-.3,s7),(i8-.2,s8),(i10-.12,s9)]
def scene(i,t):fr=np.empty((H,W,3),np.uint8);SC[i][1](fr,t);return fr
def frame(n):
    t=n/FPS*SPD;i=max(k for k in range(len(SC)) if t>=SC[k][0]-1e-6);fr=scene(i,t);u=(t-SC[i][0])/.17
    if i and u<1:   # quick push: new scene slides up from 6% with zoom
        z=1+.10*(1-ease(u));fr=cv2.warpAffine(fr,np.float32([[z,0,540*(1-z)],[0,z,960*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
    captions(fr,t)
    if t<5.5:
        a=min(1,(5.5-t)/.3);cput(fr,box(900,96,INK,14,None,0,190),540,255,a);cput(fr,text('Bhavishay Bharara','SemiBold',34,WH,3),540,232,a);cput(fr,text('AMFI-registered Mutual Fund Distributor  |  ARN-369741','Medium',31,WH,3),540,276,a)
    return fr
if __name__=='__main__':
    if sys.argv[1]=='t':print([(round(a,2),f.__name__) for a,f in SC],END)
    if sys.argv[1]=='s':
        L=sys.argv[3:];im=[cv2.resize(frame(int(float(x)*30/SPD)),(360,640),interpolation=cv2.INTER_AREA) for x in L]
        while len(im)%6:im.append(np.zeros_like(im[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(im[i:i+6]) for i in range(0,len(im),6)]))
    if sys.argv[1]=='r':
        a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset medium -b:v 4200k -maxrate 7M -bufsize 8M -g 60 -pix_fmt yuv420p {o}'.split(),stdin=subprocess.PIPE)
        for n in range(a,min(b,N)):p.stdin.write(frame(n).tobytes())
        p.stdin.close();print(o,p.wait())
