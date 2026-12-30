from kit import *
import kit
AM=(255,196,60);AMD=(200,120,0);FNT=lambda t,w,s:F(w,s).getlength(t)
def at(fr,txt,wt_,sz,c,cx,cy,al=1.,s=1.):cput(fr,word(txt,wt_,sz,c),cx,cy,al,s)
def lt(fr,txt,wt_,sz,c,x,cy,al=1.):sp=word(txt,wt_,sz,c);put(fr,sp,x-24,cy-sp.shape[0]/2,al)
def a_(t,t0,d=.3):return ease((t-t0)/d)
def tick(fr,cx,cy,r,al,c=GRN):
    if al<=0:return
    cput(fr,disc(r,c),cx,cy,al,.6+.4*al);k=r/36
    if al>.6:cv2.polylines(fr,[np.int32([[cx-15*k,cy+1*k],[cx-4*k,cy+12*k],[cx+16*k,cy-11*k]])],False,(255,255,255),max(3,int(7*k)),cv2.LINE_AA)
def bighim(fr,t,c=ACC,K=.74,DY=0):cput(fr,disc(R,c),540,CY);him(fr,t,0,-1,K=K,DY=DY)
def s0(fr,t):
    bighim(fr,t);at(fr,'Got RSUs from your company?','Light',66,D,540,370)
    at(fr,'₹10 lakh fine','Bold',140,RED,540,478);at(fr,'for each year missed','Light',48,(90,90,88),540,568,a_(t,T(1,'lakh')))
    u=a_(t,T(2,'paid'));tick(fr,340,640,28,u);lt(fr,'even with all tax paid','SemiBold',44,D,386,640,u)
def s1(fr,t):
    photo(fr,'off',t-T(3),cy=.5,z1=1.1,top=.72,bot=.55);lines(fr,t,[[('Living in India?','Light',78,WH,T(4))],[('Report everything','Bold',110,WH,T(5,'report'))],[('you own abroad','Bold',110,AM,T(5,'own'))]],290)
    u=a_(t,T(6));
    if u>0:pill(fr,'Every year',540,800,WH,D,56,u)
    v=a_(t,T(7))
    if v>0:pill(fr,'Even if you sold nothing',540,925,ACC,D,56,v)
    ins(fr,t)
def s2(fr,t):
    lines(fr,t,[[('Where do you report it?','Light',72,D,T(8)+.1)],[('Schedule FA','Bold',138,D,T(8,'schedule'))]],290)
    u=a_(t,T(8)+.1,.4);y=int(575+(1-u)*260);put(fr,box(824,664,(0,0,0,50),22),130,y+6,u);put(fr,box(820,660,WH,20),130,y,u);lt(fr,'Your tax return','Medium',44,GREY,185,y+66,u)
    for i,x in enumerate(['Salary','House property','Capital gains','Schedule FA','Tax paid']):
        yy=y+158+i*104;h=i==3;v=a_(t,T(8,'schedule'))
        if h and v>0:put(fr,box(int(760*v)+2,98,(255,224,140),16),160,yy-49)
        rect(fr,185,yy+54,895,yy+56,(228,226,220));lt(fr,x,'Bold' if h and v>0 else 'Medium',52,D if h and v>0 else (150,150,146),190,yy,u)
    w=a_(t,T(9))
    if w>0:pill(fr,'FA = Foreign Assets',540,1312,INK,WH,54,w)
    ins(fr,t)
RW=[('Foreign shares','vested RSUs, US stocks',11),('Broker account','that holds them, like Fidelity or E*TRADE',13),('Foreign bank accounts','even old or small ones',14),('Property abroad','house, flat or land',15)]
def s3(fr,t):
    lines(fr,t,[[('4 things go in','Bold',84,D,T(10)-1),('Schedule FA','Light',72,D,T(10)-1)]],300)
    for i,(a,b,l) in enumerate(RW):
        u=a_(t,T(l)-.05,.35);y=470+i*216+(1-u)*50
        if u<=0:continue
        put(fr,box(924,196,(0,0,0,36),24),80,y+5,u);put(fr,box(920,190,WH,22),80,y,u);cput(fr,disc(44,ACC),160,y+95,u);at(fr,str(i+1),'Bold',54,D,160,y+96,u)
        lt(fr,a,'Bold',58,D,236,y+68,u);lt(fr,b,'Medium',36,(105,105,102),238,y+132,a_(t,T(12) if l==11 else T(l)+.5))
    ins(fr,t)
def s4(fr,t):
    lines(fr,t,[[('For each one,','Light',76,D,T(16)+.1),('fill in','Bold',100,D,T(17,'fill'))]],300)
    put(fr,box(924,724,(0,0,0,40),24),80,476);put(fr,box(920,720,WH,22),80,470);rect(fr,82,480,998,580,(24,33,54))
    at(fr,'Worth','Bold',50,WH,640,530,a_(t,T(17,'worth')));at(fr,'Earned','Bold',50,WH,870,530,a_(t,T(18,'earned')))
    ex=[('Foreign shares','₹18,40,000','₹22,000'),('Broker account','₹35,000','₹0'),('Foreign bank','₹1,60,000','₹900'),('Property abroad','₹62,00,000','₹0')]
    for i,(a,b,c) in enumerate(ex):
        y=660+i*150;lt(fr,a,'Bold',44,D,120,y);rect(fr,110,y+74,970,y+76,(228,226,220))
        at(fr,b,'SemiBold',44,D,640,y,a_(t,T(17,'worth')+i*.1));at(fr,c,'SemiBold',44,GRN,870,y,a_(t,T(18,'earned')+i*.1))
    note(fr,'Example figures. In rupees, January to December 2025.',y=1290);ins(fr,t)
def phone(fr,title,t,t0):
    u=a_(t,t0,.4);y=int(505+(1-u)*300);put(fr,box(780,770,(24,26,32),56),150,y,u);put(fr,box(744,734,WH,40),168,y+18,u);put(fr,box(744,96,(24,33,74),0),168,y+58,u);lt(fr,title,'SemiBold',40,WH,200,y+106,u);return y+18,u
def rows(fr,y,L,t,al=1.):
    for i,(txt,t0) in enumerate(L):
        yy=y+226+i*132;u=a_(t,t0-.35);h=a_(t,t0)
        if u>0:
            put(fr,box(680,112,(246,245,240),18),200,yy-56,u)
            if h>0:put(fr,box(680,112,(255,224,140),18),200,yy-56,h)
            lt(fr,txt,'SemiBold',44,D,232,yy,u);cput(fr,word('>','Medium',44,GREY),842,yy,u)
def s5(fr,t):
    c=T(20,'schedule')
    lines(fr,t,[[('Open your','Light',68,D,T(19)+.1),('last tax return','Bold',86,D,T(19,'last'))]],320);y,u=phone(fr,'incometax.gov.in',t,T(19)-.05)
    if t<c-.05:rows(fr,y,[('e-File',T(19)+.5),('Income Tax Returns',T(19)+1.0),('View Filed Returns',T(19)+1.5)],t)
    else:
        v=a_(t,c-.05);lt(fr,'Schedule FA','Bold',60,D,210,y+198,v)
        for i,(a,l) in enumerate([('Foreign shares',1),('Broker account',1),('Foreign bank accounts',0),('Property abroad',1)]):
            yy=y+306+i*110;lt(fr,a,'SemiBold',46,D,212,yy,v);rect(fr,212,yy+53,868,yy+55,(228,226,220));w=a_(t,T(21,'all')+i*.14)
            if w>0:
                if l:tick(fr,826,yy,30,w)
                else:cput(fr,disc(30,RED),826,yy,w);at(fr,'?','Bold',46,WH,826,yy+1,w)
    ins(fr,t)
def s6(fr,t):
    if t<T(23,'open'):lines(fr,t,[[('Not sure','Light',72,WH,T(22)+.05)],[('what you have?','Bold',104,AM,T(22,'what'))]],250)
    else:lines(fr,t,[[('Open','Light',84,LG,T(23)),('AIS','Bold',140,AM,T(23,'a'))]],310)
    y,u=phone(fr,'incometax.gov.in',t,T(22)+.1);s=T(23,'a');rows(fr,y,[('AIS',s+.05),('Reports',s+.75),('Foreign Assets Information',s+1.4),('Download PDF',T(24,'foreign'))],t)
    w=a_(t,T(24,'government'))
    if w>0:pill(fr,'What the government already knows',540,1330,ACC,D,42,w)
    ins(fr,t)
def s7(fr,t):
    bighim(fr,t,(70,77,94));c=T(26)
    if t<c-.02:lines(fr,t,[[('Something','Light',90,LG,T(25)+.02)],[('missing?','Bold',180,AM,T(25,'missing'))]],320)
    else:lines(fr,t,[[('All your','Light',66,LG,c),('shares + accounts','Bold',66,WH,T(26,'shares'))],[('add up to','Light',66,LG,T(26,'add'))],[('₹20 lakh or less?','Bold',114,AM,T(26,'twenty'))]],290)
def s8(fr,t):
    u=a_(t,T(27)+.05);tick(fr,190,330,40,u);lt(fr,'No ₹10 lakh fine now','Bold',74,GRN,250,330,u);lines(fr,t,[[('But still report it','Light',66,D,T(27,'now')+.1)]],385)
    y,u=phone(fr,'incometax.gov.in',t,T(27)+.2);s=T(27)+.75;rows(fr,y,[('File Income Tax Return',s),('Revised return, 139(5)',s+.55),('Fill Schedule FA',s+1.1),('Submit and e-verify',s+1.65)],t)
    note(fr,'Property abroad is not covered by the ₹20 lakh limit',y=1335);ins(fr,t)
Q1=cv2.imread('q1.png');Q3=cv2.imread('q3.png')
def snip(fr,im,crop,y,wd,t,t0,H=()):
    u=a_(t,t0,.4);i=im[crop[1]:crop[3],crop[0]:crop[2]];k=wd/i.shape[1];o=cv2.resize(i,(wd,int(i.shape[0]*k)),interpolation=cv2.INTER_CUBIC);h=o.shape[0];x=(W-wd)//2;yy=int(y+(1-u)*220)
    put(fr,box(wd+60,h+60,(255,255,255),16),x-30,yy-30,u);put(fr,cv2.merge([*cv2.split(o),np.full(o.shape[:2],255,np.uint8)]),x,yy,u)
    for r,th in H:hl(fr,(x,yy,k),r,crop,(t-th)/.5)
    return yy+h
def s9(fr,t):
    lines(fr,t,[[('More than','Light',78,LG,T(29)+.05),('₹20 lakh?','Bold',112,WH,T(29,'more'))],[('Fix your past years','Light',78,LG,T(30))]],270)
    snip(fr,Q1,(10,240,424,268),620,900,t,T(30)+.3,[((52,241,422,267),T(30,'government'))])
    if t>T(30)+.6:note(fr,'Income Tax Department, official FAQ, Q1',True,760)
    v=a_(t,T(30,'fast')-.05)
    if v>0:pill(fr,'FAST-DS',540,980,ACC,D,130,v)
    w=a_(t,T(30,'s',-1)+.1)
    if w>0:at(fr,'Foreign Assets of Small Taxpayers','Medium',44,WH,540,1160,w);at(fr,'Disclosure Scheme, 2026','Medium',44,WH,540,1220,w)
    ins(fr,t)
def s10(fr,t):
    c=T(32)
    lines(fr,t,[[('FAST-DS:','Light',76,D,T(31)),('one form','Bold',110,D,T(31,'one'))]],300)
    for i,(a,t0) in enumerate([('incometax.gov.in',T(31)),('Income Tax Forms',T(31,'form')),('FAST-DS, Form 1',T(31,'same'))]):
        u=a_(t,t0);yy=530+i*122
        if u>0:put(fr,box(760,104,WH,20,(214,210,200)),160,yy-52,u);cput(fr,disc(30,ACC),216,yy,u);at(fr,str(i+1),'Bold',38,D,216,yy+1,u);lt(fr,a,'SemiBold',46,D,274,yy,u)
    if t>c:at(fr,'₹1 lakh','Bold',190,D,540,985,a_(t,T(32,'one')));u=a_(t,T(33));u>0 and pill(fr,'just once',540,1125,ACC,D,54,u);at(fr,'if the tax was already paid','Medium',50,(80,80,78),540,1222,a_(t,T(34)))
    if t>T(34):at(fr,'Missed only this year? Just correct this year’s return, by 31 March.','Medium',32,(105,105,102),540,1325,a_(t,T(34,'tax')))
    ins(fr,t)
def s11(fr,t):
    photo(fr,'home',t-T(35),cy=.5,z1=1.1,top=.78,bot=.55);lines(fr,t,[[('FAST-DS closes on','Light',72,WH,T(35)+.05)],[('31 December','Bold',160,AM,T(35,'thirty'))]],270)
    snip(fr,Q3,(8,4,494,68),610,920,t,T(35)+.35,[((56,34,490,60),T(35,'december')-.1)]);at(fr,'Income Tax Department, official FAQ, Q3','Medium',32,(235,235,235),540,808,a_(t,T(35)+.5))
    u=a_(t,T(36,'check'))
    if u>0:pill(fr,'So check today',540,930,ACC,D,72,u)
    ins(fr,t)
def s12(fr,t):
    bighim(fr,t,K=.8,DY=10);u=a_(t,T(37,'paying'));tick(fr,330,400,40,u);lt(fr,'Tax paid','Light',92,D,396,400,u)
    v=a_(t,T(37,'half'))
    if v>0:cput(fr,box(80,80,WH,18,INK,7),330,560,v)
    lt(fr,'Reported','Bold',120,D,396,560,v);w=FNT('Reported','Bold',120);lt(fr,'?','Bold',130,RED,396+w+8,556,a_(t,T(37,'job')))
SC=[(0,'p',s0),(T(3)-.2,'k',s1),(T(8)-.2,'p',s2),(T(10)-.2,'p',s3),(T(16)-.2,'p',s4),(T(19)-.2,'p',s5),(T(22)-.2,'k',s6),(T(25)-.2,'k',s7),(T(27)-.22,'p',s8),(T(29)-.2,'k',s9),(T(31)-.2,'p',s10),(T(35)-.2,'k',s11),(T(37)-.25,'p',s12)]
def scene(i,t):fr=G[SC[i][1]].copy();SC[i][2](fr,t);return fr
TD=.26
def frame(n):
    t=n/FPS;i=max(k for k in range(len(SC)) if t>=SC[k][0]-1e-6);u=(t-SC[i][0])/TD
    fr=scene(i,t)
    if i and u<1:e=.5-.5*math.cos(math.pi*u);fr=cv2.addWeighted(scene(i-1,SC[i][0]-.02),1-e,fr,e,0)
    if t<4.8:
        c=(95,95,92);a=min(1,(4.8-t)/.3);cput(fr,word('Bhavishay Bharara','SemiBold',31,c),540,236,a);cput(fr,word('AMFI-registered Mutual Fund Distributor  |  ARN-369741','Medium',31,c),540,276,a)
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
