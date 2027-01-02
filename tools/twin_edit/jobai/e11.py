from kit import *
import kit
from functools import lru_cache
AM=(255,196,60);DG=(95,95,92);BL=(176,186,208)
def a_(t,t0,d=.3):return ease((t-t0)/d)
def io(x):x=min(max(x,0),1);return x*x*(3-2*x)
def at(fr,txt,wt_,sz,c,cx,cy,al=1.,s=1.):cput(fr,word(txt,wt_,sz,c),cx,cy,al,s)
def lt(fr,txt,wt_,sz,c,x,cy,al=1.):sp=word(txt,wt_,sz,c);put(fr,sp,x-24,cy-sp.shape[0]/2,al)
def bx(fr,cx,cy,w,h,c,r=24,al=1.,s=1.,line=None,lw=3):cput(fr,box(int(w),int(h),c,r,line,lw),cx,cy,al,s)
def card(fr,cx,cy,w,h,r=26,al=1.):bx(fr,cx+2,cy+7,w+6,h+4,(0,0,0,34),r,al);bx(fr,cx,cy,w,h,WH,r,al)
def ln(fr,p,q,c,w):cv2.line(fr,(int(p[0]*8),int(p[1]*8)),(int(q[0]*8),int(q[1]*8)),c[::-1],w,cv2.LINE_AA,3)
def cross(fr,t,t0,cx,cy,r,w=18):
    u=a_(t,t0,.2)
    if t>t0:ln(fr,(cx-r,cy+r*.72),(cx-r+2*r*u,cy+r*.72-1.44*r*u),RED,w)
# him: small round window as before, head to shoulders
def ins(fr,t,cx=540,cy=1550,r=152,ring=ACC):
    f=srcf(srcn(t));c=cv2.resize(f[215:1055,120:960],(2*r,2*r),interpolation=cv2.INTER_AREA)
    cput(fr,disc(r+9,ring),cx,cy);cput(fr,cv2.merge([*cv2.split(c),disc(r,WH)[...,3]]),cx,cy)
SEAM=880
@lru_cache(None)
def PM(top,rad):
    m=Image.new('L',(W,H),0);ImageDraw.Draw(m).rounded_rectangle((0,top,W,H+200),rad,fill=255);return (np.array(m).astype(np.float32)/255)[...,None]
def split(fr,t,t0,top=SEAM,y0=290):
    f=srcf(srcn(t));s=1+.03*min(1,(t-t0)/5);cw=W/s;x=(1080-cw)/2
    p=cv2.warpAffine(f,np.float32([[s,0,-x*s],[0,s,top-y0*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);p=(p*SHADE(.0,.4)).astype(np.uint8);m=PM(top,80)
    l=PM(top-9,88);fr[:]=(fr*(1-l)+np.array(ACC[::-1],np.float32)*l).astype(np.uint8);fr[:]=(fr*(1-m)+p*m).astype(np.uint8)
TW={k:cv2.imread(k+'.png') for k in('post','home','typed','dev','fin','nur','task','note','ch','para')}
@lru_cache(None)
def rnd(w,h,r):return box(w,h,WH,r)[...,3]
def tweet(fr,key,t,t0,y,wd=960,crop=None,H_=(),rise=220):
    i=TW[key];crop=crop or (0,0,i.shape[1],i.shape[0]);i=i[crop[1]:crop[3],crop[0]:crop[2]];k=wd/i.shape[1];o=cv2.resize(i,(wd,int(i.shape[0]*k)),interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);h=o.shape[0]
    for r,th in H_:
        u=ease((t-th)/.5)
        if u>0:
            x0,y0,x1,y1=[int(v*k) for v in(r[0]-crop[0],r[1]-crop[1],r[2]-crop[0],r[3]-crop[1])];x1=x0+int((x1-x0)*u);q=o[y0:y1,x0:x1]
            if q.size:q[:]=cv2.multiply(q,np.full_like(q,(70,212,255)),scale=1/255)
    u=a_(t,t0,.4);x=(W-wd)//2;yy=int(y+(1-u)*rise);put(fr,box(wd+14,h+16,(0,0,0,50),32),x-7,yy+2,u);put(fr,cv2.merge([*cv2.split(o),rnd(wd,h,28)]),x,yy,u);return x,yy,k,h
# ---------------- scenes
CW=(8,40,1076,430)
def s0(fr,t):
    at(fr,'Can AI replace','Light',92,D,540,222);at(fr,'your job?','Bold',150,D,540,352)
    tweet(fr,'home',t,-1,455,820,(8,50,1076,560))
    if t>T(1,'independent'):tweet(fr,'post',t,T(1,'independent'),672,880,None,(),160)
    split(fr,t,0)
def s1(fr,t):
    lines(fr,t,[[('Checks over','Light',76,D,T(1,'analyses')-.15)],[('1,000 jobs','Bold',170,D,T(1,'one')-.1)]],250)
    tweet(fr,'home',t,T(1,'analyses')-.1,600,980,(8,8,1076,590),[((150,338,364,374),T(1,'one')+.1)])
    u=a_(t,T(1,"anthropic's")-.05)
    if u>0:pill(fr,'Built on Anthropic’s research',540,1240,INK,WH,54,u)
    ins(fr,t)
def s2(fr,t):
    lines(fr,t,[[('AI exposure score','Bold',100,D,T(2))],[('How much AI is used in each job','Light',52,DG,T(2)+.3)]],178)
    for k,l,y in(('dev',T(2),415),('fin',T(3),745),('nur',T(4),1075)):
        if t>l-.1:tweet(fr,k,t,l-.1,y,860,(8,44,1076,430),(),60)
    ins(fr,t,540,1560,140)
def s3(fr,t):
    lines(fr,t,[[('The score isn’t the','Light',86,LG,T(6,'most'))],[('interesting part','Bold',138,AM,T(6,'interesting'))]],400);split(fr,t,T(6)-.2)
def s4(fr,t):
    b=T(7,'breaks')-.1
    lines(fr,t,[[('Search','Light',76,D,T(7)),('software developer','Bold',76,D,T(7,'software'))]],180)
    if t<b+.4:
        q=T(7,'software')
        if t<q+.35:tweet(fr,'home',t,T(7)-.15,400,980,(8,8,1076,590))
        else:tweet(fr,'typed',t,-1,400,980,(8,8,1076,645))
    if t>b:
        fr[330:1400]=(fr[330:1400]*(1-.0)).astype(np.uint8);u=a_(t,b);g=G['p'][330:1400];fr[330:1400]=cv2.addWeighted(fr[330:1400],1-u,g,u,0)
        tweet(fr,'task',t,b,400,880,(0,0,783,863))
        v=a_(t,T(7,'individual'))
        if v>0:pill(fr,'Every part of the job, listed',540,322,ACC,D,48,v)
    ins(fr,t)
def s5(fr,t):
    F_,W_,R_=T(8,'fixing')-.05,T(8,'writing')-.05,T(8,'analysing')-.05
    lines(fr,t,[[('AI is already used for','Light',76,WH,T(8))]],230)
    for w_,a,b,c in(('fixing bugs',F_,W_,0),('writing tests',W_,R_,0),('analysing requirements',R_,99,0)):
        if a<=t<b:at(fr,w_,'Bold',86 if len(w_)>15 else 112,AM,540,392,a_(t,a,.2))
    tweet(fr,'task',t,T(8)-.1,500,960,(0,0,783,572),[((62,232,690,330),F_),((62,133,735,212),W_),((62,452,690,562),R_)])
    ins(fr,t)
def s6(fr,t):
    lines(fr,t,[[('And it’s showing up in','Light',80,D,T(9))],[('hiring decisions','Bold',132,D,T(9,'hiring'))]],400);split(fr,t,T(9)-.2)
def s7(fr,t):
    a,b,c=T(10,'twenty'),T(11,'nine'),T(12)
    lines(fr,t,[[('Junior share of Anthropic’s','Light',66,D,T(10))],[('technical hiring','Bold',88,D,T(10,'junior'))]],205)
    at(fr,'27%','Bold',190,D,262,545,a_(t,a),1-.0);u=a_(t,T(11)-.05)
    if u>0:ln(fr,(500,548),(500+110*u,548),D,16);u>.9 and cv2.fillPoly(fr,[np.int32([[605,512],[660,548],[605,584]])],D[::-1],cv2.LINE_AA)
    at(fr,'9%','Bold',230,RED,850,540,a_(t,b-.05),1+.12*math.sin(math.pi*min(1,max(0,(t-b)/.4))))
    tweet(fr,'para',t,T(10)+.1,720,960,(440,288,1092,525),[((757,408,1008,442),a),((455,446,1005,480),a+.25)])
    v=a_(t,c-.05)
    if v>0:
        y=1230+(1-v)*60;card(fr,540,y,960,180,28,v)
        for i in range(5):bx(fr,150+i*46,y+52-(18+i*20)/2,32,max(4,(18+i*20)*a_(t,c+.1+i*.08)),GRN,8,v)
        lt(fr,'Total technical hiring','Medium',46,DG,400,y-34,v);lt(fr,'still grew','Bold',66,GRN,400,y+34,a_(t,T(12,'hiring')))
    ins(fr,t)
def s8(fr,t):
    lines(fr,t,[[('Hiring managers','Light',80,WH,T(13))],[('now look for','Light',80,WH,T(13,'increasingly'))]],250)
    for i,(h,s,l) in enumerate([('Judgment','Knowing what’s right to do',T(13,'judgment')),('Working with AI','Getting better work out of it',T(13,'work'))]):
        u=a_(t,l-.08,.35);y=680+i*330+(1-u)*60
        if u<=0:continue
        bx(fr,540,y,940,280,ACC if i else WH,40,u);cx=200
        if i==0:
            cput(fr,disc(74,INK),cx,y,u);cv2.polylines(fr,[np.int32([[cx-34,y+2],[cx-8,y+28],[cx+36,y-26]])],False,AM[::-1],15,cv2.LINE_AA)
        else:
            bx(fr,cx,y,120,120,INK,26,u);at(fr,'AI','Bold',66,WH,cx,y,u)
            for q in(-34,0,34):
                for sg in(-1,1):ln(fr,(cx+q,y+sg*64),(cx+q,y+sg*84),INK,9);ln(fr,(cx+sg*64,y+q),(cx+sg*84,y+q),INK,9)
        lt(fr,h,'Bold',80,D,320,y-34,u);lt(fr,s,'Medium',44,(70,62,40) if i else DG,322,y+52,a_(t,l+.25))
    ins(fr,t)
def s9(fr,t):
    lines(fr,t,[[('It’s based on','Light',76,D,T(14)),('US jobs','Bold',104,D,T(14,'american'))]],215)
    tweet(fr,'home',t,T(14)-.1,385,960,(8,50,1076,376),[((150,338,364,374),T(14,'american'))])
    n=T(14,'cannot')-.1;u=a_(t,n)
    if u>0:
        lines(fr,t,[[('It can’t predict','Light',76,D,n)],[('your job in India','Bold',110,D,T(14,'lose'))]],790)
        q=a_(t,T(14,'whether')-.1,.35);y=1210+(1-q)*60
        if q>0:bx(fr,540,y,960,230,(255,240,170),28,q,1.,(30,30,40,255),5);at(fr,'“It doesn’t tell you the odds','Bold',56,D,540,y-52,q);at(fr,'of losing your job.”','Bold',56,D,540,y+14,q);at(fr,'From the calculator’s own page','Medium',34,DG,540,y+76,q)
    ins(fr,t)
TK=[('Writing reports',1),('Checking data',1),('Meeting clients',0)]
def s10(fr,t):
    c=T(16)
    if t<c:lines(fr,t,[[('Use it to find','Light',80,D,T(15,'use'))],[('which of your tasks','Bold',100,D,T(15,'which'))],[('AI is already used for','Bold',96,D,T(15,'a'))]],215)
    else:lines(fr,t,[[('Then learn to do them','Light',80,D,c)],[('better with AI','Bold',140,GRN,T(16,'better'))]],250)
    card(fr,540,920,960,680,34,a_(t,T(15)-.1))
    at(fr,'Your work, for example','SemiBold',46,DG,540,640,a_(t,T(15)))
    for i,(x,k) in enumerate(TK):
        y=760+i*160;u=a_(t,T(15)+i*.18);v=a_(t,T(15,'already')+i*.18) if k else 0;g=a_(t,T(16,'perform')+i*.15) if k else 0
        if u<=0:continue
        bx(fr,540,y,880,132,(246,244,238),26,u)
        if v>0:bx(fr,540,y,880,132,(255,226,150),26,v)
        if g>0:bx(fr,540,y,880,132,(196,232,210),26,g)
        lt(fr,x,'Bold',58,D,140,y,u)
        if v>0 and g<.5:at(fr,'AI used','Bold',46,(150,92,0),845,y,v)
        if g>=.5:at(fr,'You + AI','Bold',46,(20,104,64),845,y,g)
    ins(fr,t)
def s11(fr,t):
    c=T(17,'job');d=T(17,'d')
    at(fr,'Comment','Light',110,D,540,270,a_(t,T(17)-.05))
    u=a_(t,c-.05)
    if u>0:bx(fr,540,500,620,300,INK,60,u,.94+.06*u);at(fr,'JOB','Bold',240,AM,540,502,u)
    v=a_(t,d-.1)
    lines(fr,t,[[('and I’ll DM you','Light',76,D,d)],[('the calculator','Bold',120,D,T(17,'the'))]],730)
    if v>0:tweet(fr,'home',t,d,1030,900,(8,50,1076,560),(),90)
SC=[(0,'p',s0),(T(1,'that')-.05,'p',s1),(T(2)-.2,'p',s2),(T(6)-.2,'k',s3),(T(7)-.2,'p',s4),(T(8)-.2,'k',s5),(T(9)-.2,'p',s6),(T(10)-.2,'p',s7),(T(13)-.2,'k',s8),(T(14)-.2,'p',s9),(T(15)-.2,'p',s10),(T(17)-.2,'p',s11)]
def scene(i,t):fr=G[SC[i][1]].copy();SC[i][2](fr,t);return fr
TD=.26
def frame(n):
    t=n/FPS;i=max(k for k in range(len(SC)) if t>=SC[k][0]-1e-6);u=(t-SC[i][0])/TD;fr=scene(i,t)
    if i and u<1:e=.5-.5*math.cos(math.pi*u);fr=cv2.addWeighted(scene(i-1,SC[i][0]-.02),1-e,fr,e,0)
    return fr
if __name__=='__main__':
    c=sys.argv[1]
    if c=='t':b=[round(x[0],2) for x in SC]+[END];print(b,[round(q-p,1) for p,q in zip(b,b[1:])])
    if c=='s':
        im=[cv2.resize(frame(int(float(x)*30)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];cv2.imwrite('st.jpg',np.vstack([np.hstack(im[i:i+7]+[np.zeros((640,360,3),np.uint8)]*(7-len(im[i:i+7]))) for i in range(0,len(im),7)]))
    if c=='r':
        p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -movflags +faststart '.split()+[sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(int(sys.argv[2]),min(N,int(sys.argv[3]))):p.stdin.write(frame(n).tobytes())
        p.stdin.close();print(p.wait())
