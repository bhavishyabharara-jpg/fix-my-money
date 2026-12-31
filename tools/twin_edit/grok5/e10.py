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
TW={k:cv2.imread(k+'.png') for k in('tw5','twch','tw20','tws')}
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
def s0(fr,t):
    at(fr,'Elon Musk just skipped','Light',72,D,540,262);at(fr,'2 versions of Grok','Bold',112,D,540,366)
    X=[205,455,820];g=a_(t,T(3,'straight'),.4)
    for i,(v,l) in enumerate([('4.8',1),('4.9',2)]):
        d=a_(t,T(l,'four'));card(fr,X[i],620,216,216,32);at(fr,v,'Bold',104,D,X[i],620,1-.45*d);cross(fr,t,T(l,'eight' if i==0 else 'nine')-.12,X[i],620,100)
    s=1+.09*math.sin(math.pi*min(1,max(0,(t-T(3,'five'))/.4)));card(fr,X[2],620,300,300,44);bx(fr,X[2],620,300,300,ACC,44,g,s);at(fr,'5','Bold',230,(190,188,182) if g<.5 else D,X[2],624,1.,s)
    split(fr,t,0)
def s1(fr,t):
    lines(fr,t,[[('Two weeks ago, xAI had','Light',70,D,T(5))],[('2 models ready','Bold',124,D,T(5,'x'))]],290)
    for i,(a,b,l) in enumerate([('Planned as 4.8','1.7 trillion',T(5)+.45),('Planned as 4.9','1.8 trillion',T(5)+1.0)]):
        u=a_(t,l,.35);cx=295+i*490;y=880+(1-u)*60
        if u<=0:continue
        card(fr,cx,y,446,620,30,u);at(fr,a,'SemiBold',46,D,cx,y-250,u);n=12+i
        for k in range(n):bx(fr,cx,y+158-k*27,300,19,ACC if i else BL,9,a_(t,l+.1+k*.05,.2)*u)
        at(fr,b,'Bold',50,D,cx,y+212,u);at(fr,'parameters','Medium',34,DG,cx,y+262,u)
    w=a_(t,T(5,'same'))
    if w>0:pill(fr,'Almost the same size',540,1280,INK,WH,52,w)
    ins(fr,t)
def mini(fr,cx,cy,t,t0,loop):
    for i in range(5):bx(fr,cx,cy+(i-2)*72,250,46,AM if loop and 0<i<4 else (74,82,102),23,a_(t,t0+i*.05))
    p=((t-t0)%1.6)/1.6
    if t<t0+.3:return
    if not loop:cput(fr,disc(17,WH),cx,cy-190+380*p)
    else:
        pts=np.array([(cx+125+66*math.sin(math.pi*k/30),cy+100-200*k/30) for k in range(31)]);cv2.polylines(fr,[np.int32(pts*8)],False,WH,7,cv2.LINE_AA,3);cv2.fillPoly(fr,[np.int32([[cx+112,cy-104],[cx+156,cy-116],[cx+148,cy-72]])],WH,cv2.LINE_AA)
        if p<.6:cput(fr,disc(17,WH),cx,cy-100+200*p/.6)
        else:g=(p-.6)/.4;cput(fr,disc(17,WH),cx+125+66*math.sin(math.pi*g),cy+100-200*g)
def s2(fr,t):
    lines(fr,t,[[('But the second one was','Light',72,WH,T(6))],[('built differently','Bold',124,AM,T(6,'different'))]],290)
    mini(fr,290,850,t,T(6)+.15,0);mini(fr,760,850,t,T(6,'different')-.1,1);at(fr,'First','SemiBold',46,LG,290,1090,a_(t,T(6)+.3));at(fr,'Second','SemiBold',46,AM,760,1090,a_(t,T(6,'different')))
    u=a_(t,T(6,'looped'))
    if u>0:pill(fr,'Looped architecture',540,1255,ACC,D,60,u)
    ins(fr,t)
LY=[600+i*108 for i in range(6)]
def layers(fr,al,lit):
    for i,y in enumerate(LY):bx(fr,540+2,y+5,646,78,(0,0,0,26),38,al);bx(fr,540,y,640,74,WH,37,al);lit[i]>0 and bx(fr,540,y,640,74,(255,206,92),37,al*min(1,lit[i]))
def s3(fr,t):
    c=T(8)-.1;OR=(214,96,20)
    if t<c:
        lines(fr,t,[[('A','Light',76,D,T(7)),('normal','Bold',104,D,T(7,'conventional')),('AI model','Light',76,D,T(7,'model'))],[('uses each layer once','Light',58,DG,T(7,'passes'))]],310)
        p=(t-T(7,'information'))/2.6;y=min(480+max(0,p)*790,1262);lit=[max(0,1-abs(y-q)/80)+(.3 if y>q else 0) for q in LY];layers(fr,a_(t,T(7)+.1),lit)
        if p>0:cput(fr,disc(28,OR),540,y)
    else:
        lines(fr,t,[[('A','Light',76,D,c),('looped','Bold',104,D,T(8,'looped')),('AI model','Light',76,D,T(8,'model'))],[('uses the same layers again','Light',58,DG,T(8,'through'))]],310)
        q=max(0,t-T(8,'process'));top,bot=LY[1]+46,LY[4]+46;x=540;n=0
        if q<.42:y=480+(top-480)*q/.42
        else:
            r=(q-.42)/.85;n=min(int(r),2);f=r-int(r)
            if r>=3:y=min(1262,bot+(r-3)*380)
            elif f<.6:y=top+(bot-top)*f/.6
            else:g=(f-.6)/.4;x=540+396*math.sin(math.pi*g);y=bot+(top-bot)*io(g)
        lit=[(max(0,1-abs(y-k)/80) if abs(x-540)<330 else 0)+(.16+.17*n if 1<i<5 else 0) for i,k in enumerate(LY)];layers(fr,1.,lit)
        pts=np.array([(858+78*math.sin(math.pi*k/40),bot+(top-bot)*k/40) for k in range(41)]);u=a_(t,c+.1,.5);cv2.polylines(fr,[np.int32(pts[:int(2+39*u)]*8)],False,OR[::-1],9,cv2.LINE_AA,3)
        if u>.95:cv2.fillPoly(fr,[np.int32([[836,top-2],[888,top-26],[884,top+30]])],OR[::-1],cv2.LINE_AA)
        cput(fr,disc(28,OR),x,y)
        if q>.42:pill(fr,'Pass %d'%(n+1),160,LY[3]-54,INK,WH,42,a_(t,T(8,'process')+.42))
    ins(fr,t)
def s4(fr,t):
    lines(fr,t,[[('Solves','Light',72,D,T(9)),('harder problems','Bold',86,D,T(9,'complex'))]],205)
    for i,(nm,l,h0,h1,c,v) in enumerate([('Problem solving','complex',90,290,ACC,'more'),('Model size','making',138,152,BL,'almost same')]):
        cx=300+i*480;h=h0+(h1-h0)*a_(t,T(9,l),.9);by=725;bx(fr,cx,by-h/2,250,h,c,26,a_(t,T(9)+.05+i*.1));at(fr,nm,'SemiBold',46,D,cx,778,a_(t,T(9)+.1));at(fr,v,'Bold',48,D,cx,by-h-38,a_(t,T(9,l)+.3))
    split(fr,t,T(9)-.2)
def s5(fr,t):
    lines(fr,t,[[('In internal testing, it did','Light',70,LG,T(10))],[('so much better','Bold',126,AM,T(10,'so'))]],280)
    x,y,k,h=tweet(fr,'tws',t,T(10,'performed')+.1,545,960,(0,0,1205,384),[((196,218,912,266),T(10,'better')-.1)])
    if t>T(10,'better'):at(fr,'Elon Musk on X, 25 December','Medium',34,LG,540,900,a_(t,T(10,'better')))
    c=T(10,'musk');u=a_(t,c,.35)
    if u>0:
        for i,(n,yy) in enumerate([('Grok 4.8',1030),('Grok 4.9',1215)]):
            at(fr,n,'Bold',50,WH,230,yy,u);bx(fr,640,yy,600,150,(28,32,43),28,u,1.,(96,104,126,255),3)
        o=io((t-T(10,'original'))/.5);v=io((t-T(10,'model')+.1)/.8)
        if o<1:bx(fr,640+o*700,1030,556,108,(96,108,140),22,u*(1-o*.5));at(fr,'First model','SemiBold',46,WH,640+o*700,1030,u*(1-o))
        yy=1215-185*v;bx(fr,640,yy,556,108,ACC,22,u);at(fr,'Looped model','Bold',50,D,640,yy,u)
    ins(fr,t)
def ring(fr,x0,y0,x1,y1,u):
    if u<=0:return
    p=int((1-u)*40);cv2.rectangle(fr,(int(x0)-p,int(y0)-p),(int(x1)+p,int(y1)+p),RED[::-1],8,cv2.LINE_AA)
def s6(fr,t):
    a,b=T(11,'twenty'),T(11,'sixth',1)
    lines(fr,t,[[('Grok’s rank went from','Light',70,D,T(11,'musk'))]],250)
    at(fr,'26th','Bold',130,RED,240,424,a_(t,a));u=a_(t,T(11,'to'))
    if u>0:ln(fr,(420,424),(420+130*u,424),D,14);u>.9 and cv2.fillPoly(fr,[np.int32([[545,392],[593,424],[545,456]])],D[::-1],cv2.LINE_AA)
    at(fr,'6th','Bold',190,GRN,800,415,a_(t,b-.05),1+.12*math.sin(math.pi*min(1,max(0,(t-b)/.4))))
    x,y,k,h=tweet(fr,'twch',t,T(11)-.1,550,960)
    ring(fr,x+712*k,y+448*k,x+746*k,y+580*k,a_(t,a));ring(fr,x+172*k,y+376*k,x+208*k,y+580*k,a_(t,b))
    ins(fr,t)
def s7(fr,t):
    photo(fr,'lab',t-T(12),cy=.5,z1=1.07,top=.8,bot=.6);lines(fr,t,[[('Today,','Light',80,WH,T(12)),('Musk claimed','Bold',104,AM,T(12,'he'))]],215)
    e=T(12,'every');f=T(12,'frontier');c=T(12,'certain');n=T(12,'engineering')
    tweet(fr,'tw5',t,T(12)+.35,375,980,(0,0,1205,330),[((580,166,1000,212),e),((36,218,508,266),f),((516,218,1158,266),c),((36,270,512,318),n)])
    u=a_(t,T(12,'tests'))
    if u>0:pill(fr,'His own tests, on some tasks',540,745,ACC,D,48,u)
    ins(fr,t)
def s8(fr,t):
    lines(fr,t,[[('So he’s calling it','Light',76,D,T(13))],[('Grok 5','Bold',190,D,T(13,'grok'))]],270)
    tweet(fr,'tw5',t,T(13,'grok')+.1,600,900,(20,366,640,434),[((36,374,600,426),T(13,'grok')+.45)],120)
    for i,(a,b,l,c) in enumerate([('Limited beta','Only select users for now','limited',GRN),('Independent tests','Still awaited','independent',(170,166,156))]):
        u=a_(t,T(14,l)-.05,.35);y=870+i*240+(1-u)*50
        if u<=0:continue
        card(fr,540,y,900,204,26,u);cput(fr,disc(46,c),180,y,u)
        if i==0:cv2.polylines(fr,[np.int32([[160,y+2],[175,y+17],[203,y-15]])],False,WH,10,cv2.LINE_AA)
        else:an=t*2.2;ln(fr,(180,y),(180,y-26),WH,8);ln(fr,(180,y),(180+19*math.sin(an),y-19*math.cos(an)),WH,8)
        lt(fr,a,'Bold',60,D,262,y-32,u);lt(fr,b,'Medium',42,DG,264,y+40,a_(t,T(14,'still') if i else T(14,'limited')+.35))
    ins(fr,t)
def s9(fr,t):
    lines(fr,t,[[('But here’s the','Light',92,LG,T(15))],[('interesting part','Bold',138,AM,T(15,'interesting'))]],380);split(fr,t,T(15)-.2)
def s10(fr,t):
    photo(fr,'dev',t-T(16,'rebuilt'),cy=.5,z1=1.09,top=.75,bot=.6);lines(fr,t,[[('His team’s AI training software','Light',66,WH,T(16,'rebuilt')-.25)],[('rebuilt from scratch','Bold',106,AM,T(16,'rebuilt'))]],270)
    for i,(x,l) in enumerate([('C','c'),('C++','plus')]):
        u=a_(t,T(16,l)-.04,.25)
        if u>0:bx(fr,400+i*290,650,230,170,ACC if i else WH,36,u,.9+.1*u);at(fr,x,'Bold',104,D,400+i*290,650,u)
    ins(fr,t)
def s11(fr,t):
    now=T(18);n=int(182*min(1,max(0,(t-T(17)-.2))/2.6))
    lines(fr,t,[[('Training their next model','Light',70,D,T(17)-.15)]],255)
    if t<now:at(fr,'over 6 months','Bold',132,D,540,410,a_(t,T(17,'over')))
    else:at(fr,'just 20 days','Bold',150,GRN,540,410,a_(t,T(18,'twenty')-.3))
    card(fr,540,690,960,360,28)
    for i in range(182):
        if i>=n and t<now:break
        x=115+(i%26)*34;y=564+(i//26)*42;g=io((t-now-(181-i)*.0045)/.25) if t>now and i>=20 else 0
        cput(fr,box(26,32,ACC if i<20 and t>now else BL,7),x,y,1-.82*g)
    at(fr,'Each block is one day. Musk’s estimate.','Medium',34,DG,540,908,a_(t,T(17,'training')))
    tweet(fr,'tw20',t,T(17,'training')+.3,960,960,(0,150,1205,430),[((806,218,1130,266),T(18,'twenty')-.1),((36,270,280,318),T(18,'twenty')+.35)],140)
    at(fr,'Elon Musk on X, 25 December','Medium',34,DG,540,1225,a_(t,T(17,'training')+.6))
    ins(fr,t)
def s12(fr,t):
    lines(fr,t,[[('The next model:','Light',72,D,T(19,'that')),('2x the size','Bold',92,D,T(19,'twice'))]],205)
    for i,(nm,h1,c,l) in enumerate([('Grok 5',150,BL,T(19)),('Next model',300,ACC,T(19,'twice'))]):
        u=a_(t,l,.6);h=h1*u;cx=300+i*480;by=700
        if u>0:bx(fr,cx,by-h/2,260,max(30,h),c,24);at(fr,'1.8T' if i==0 else '3.6T','Bold',62,D,cx,by-h/2,u)
        at(fr,nm,'SemiBold',46,D,cx,750,u)
    v=a_(t,T(19,'already'));split(fr,t,T(19)-.2)
    if v>0:pill(fr,'Already being trained',540,880,INK,WH,50,v)
SC=[(0,'p',s0),(T(5)-.2,'p',s1),(T(6)-.2,'k',s2),(T(7)-.2,'p',s3),(T(9)-.2,'p',s4),(T(10)-.2,'k',s5),(T(11)-.2,'p',s6),(T(12)-.2,'k',s7),(T(13)-.2,'p',s8),(T(15)-.2,'k',s9),(T(16,'rebuilt')-.3,'k',s10),(T(17)-.2,'p',s11),(T(19)-.2,'p',s12)]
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
