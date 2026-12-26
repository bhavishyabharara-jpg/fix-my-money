import cv2,numpy as np,math,sys,subprocess,os
from PIL import Image,ImageDraw,ImageFont
from functools import lru_cache
W,H,FPS=1080,1920,30
PAPER=(243,240,232);INK=(15,17,22);ACC=(244,170,28);RED=(214,64,48);GRN=(38,140,92);GREY=(128,128,124);WH=(255,255,255);LG=(176,178,184)
FD='/usr/share/fonts/opentype/inter/InterDisplay-%s.otf'
@lru_cache(None)
def F(w,s):return ImageFont.truetype(FD%w,s)
# ---- script and timing
S=["An F&O trader manages a hundred crore for his client.","His own ULIP made him six hundred rupees.","He told me it was earning double digits.","So we opened the statement.",
"Five thousand a month, for twenty months.","One lakh in. One lakh, six hundred today.","A bank RD would have made five thousand seven hundred.",
"To be fair, charges and life cover pull ULIPs down early on.","But he had no idea.","Because these plans are sold on a big future number.","Pay for ten years, then get one lakh a month.",
"At six percent inflation, that buys what fifty-six thousand buys today.","And in year one?","On fixed-payout plans, the regulator's paper says commission averages a quarter of your premium.","It can touch sixty percent.",
"So put every premium and its date in Excel, then today's value. Type X-I-R-R.","His real return? Not double digits.","Zero point seven percent.","When did you last check yours?"]
import json
_g=json.load(open('words.json'));CUT=.25;wt=[];_i=0
JOIN={'F&O':3,'RD':2,'fifty-six':2,'fixed-payout':2,'X-I-R-R.':4}
for s_ in S:
    r=[]
    for w_ in s_.split():
        r.append(_g[_i][1]-CUT);_i+=JOIN.get(w_,1)
    wt.append(r)
assert _i==len(_g)
END=52.09-CUT+.86;N=int(END*FPS)
st=[r[0]-.12 for r in wt];st[0]=0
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
# ---- him: real stills cut out like magazine posters (mouth closed, so nothing fights the voice)
@lru_cache(None)
def still(n):
    c=cv2.VideoCapture('real.mp4');c.set(1,n);return c.read()[1]
@lru_cache(None)
def cut_(n,dim):
    f=still(n);c=f[0:592,330:1070];p=f'mt/p{n}.png'
    if not os.path.exists(p):
        sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit');import cut;cv2.imwrite(p,cut.matte(c))
    m=cv2.imread(p,0)[0:574];m=cv2.convertScaleAbs(cv2.subtract(m,70),alpha=255/185);c=c[0:574];g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY);g=cv2.convertScaleAbs(g,alpha=1.12*dim,beta=-14 if dim==1 else -10)
    sp=cv2.resize(cv2.merge([g,g,g,m]),None,fx=1.9,fy=1.9,interpolation=cv2.INTER_CUBIC)
    b=cv2.GaussianBlur(sp[...,:3],(0,0),2);sp[...,:3]=cv2.addWeighted(sp[...,:3],1.5,b,-.5,0);return sp
def him(fr,t,p,t0,dim=1.):
    sp=cut_(p,dim);u=t-t0;k=(1.70+.022*max(u,0))/1.9;h,w=sp.shape[:2]
    M=np.float32([[k,0,540-w*k/2],[0,k,1921-h*k+60*(1-ease((u-.1)/.45))]])
    o=cv2.warpAffine(sp,M,(W,H-600),flags=cv2.INTER_LINEAR) if False else None
    M[1,2]-=700;o=cv2.warpAffine(sp,M,(W,H-700),flags=cv2.INTER_LINEAR);put(fr,o,0,700)
IP=[314,3869,3395,978,1926,3300]
@lru_cache(None)
def ins_(p,r,ring):
    c=cv2.resize(still(p)[30:450,490:910],(2*r,2*r),interpolation=cv2.INTER_AREA);g=cv2.cvtColor(c,cv2.COLOR_BGR2GRAY);return cv2.merge([g,g,g,disc(r,WH)[...,3]])
def inset(fr,t,cx=850,cy=1430,r=150,ring=ACC):
    i=max(k for k in range(len(SC)) if t>=SC[k][0]-.03);cput(fr,disc(r+9,ring),cx,cy);cput(fr,ins_(IP[i%6],r,ring),cx,cy)
def note(fr,txt,dark=False,y=1560):cput(fr,word(txt,'Medium',34,LG if dark else (105,105,102)),540,y)
def strike(fr,t,t0,x0,x1,y):
    u=ease((t-t0)/.25)
    if t>t0:cv2.line(fr,(int(x0),int(y)),(int(x0+(x1-x0)*u),int(y)),RED[::-1],16,cv2.LINE_AA)
def L_(c):return (150,150,146) if c=='p' else (165,168,176)
w=wt
D=(15,17,22)
def s0(fr,t):
    cput(fr,disc(410,ACC),540,1350);him(fr,t,978,st[0]);lines(fr,max(t,.3) if t<.3 else t,[[('An','Light',84,D,0),('F&O trader','Bold',118,D,0)],[('manages','Light',84,D,w[0][3])]],330)
def s0b(fr,t):
    ghost(fr,t,'crore',820,(52,56,66),1,st0b);lines(fr,t,[[('₹100 crore','Bold',178,WH,w[0][5])],[('for his client','Light',88,LG,w[0][7])]],700)
    for i in range(100):
        u=ease((t-w[0][5]-i*.007)/.2);
        if u>0:cput(fr,disc(17,ACC),160+(i%20)*40,1090+(i//20)*46,u)
def s1(fr,t):
    lines(fr,t,[[('His own ULIP','Light',92,D,w[1][0])],[('made him','Light',92,D,w[1][3])]],420)
    u=ease((t-w[1][5])/.3)
    if t>w[1][5]:cput(fr,disc(17,ACC),540,860,u)
    lines(fr,t,[[('₹600','Bold',250,RED,w[1][5])]],960);inset(fr,t,540,1440,130)
def s2(fr,t):
    ghost(fr,t,'double',620,(48,52,62),1,st[2],400);him(fr,t,3395,st[2],dim=.95)
    lines(fr,t,[[('He told me it was','Light',80,LG,w[2][0])],[('“double digits”','Bold',132,WH,w[2][6])]],330)
def sheet(fr,t,y):
    put(fr,box(860,1010,(255,255,255),18,(214,210,200)),110,y);put(fr,word('Policy statement','Bold',58,D),150,y+34);put(fr,word('redrawn','Medium',32,GREY),760,y+56);rect(fr,170,y+158,910,y+161,(214,210,200))
def s3(fr,t):
    u=ease((t-st[3])/.45);y=1500-1140*u;sheet(fr,t,y)
    for i in range(20):
        a=ease((t-w[4][0]-i*.075)/.18)
        if a>0:x=182+(i%5)*146;yy=y+250+(i//5)*108;cput(fr,box(128,84,(250,240,212),12,ACC,2),x+64,yy+30,a);cput(fr,word('₹5,000','SemiBold',32,D),x+64,yy+36,a)
    if t>w[4][0]:lines(fr,t,[[('₹5,000','Bold',92,D,w[4][0]),('a month','Light',72,D,w[4][2]),('× 20','Bold',92,D,w[4][5])]],y+740,170)
    if t<w[4][0]:lines(fr,t,[[('So we opened','Light',84,D,w[3][0])],[('the statement','Bold',104,D,w[3][3])]],1000-0*u)
    inset(fr,t,540,1500,120)
def s5(fr,t):
    b=1330;h1=int(700*ease((t-w[5][0])/.5));h2=int(700*ease((t-w[5][3])/.5));rect(fr,190,b-h1,470,b,(92,98,112))
    if h2>0:rect(fr,610,b-h2,890,b,(92,98,112))
    if t>w[5][5]:rect(fr,610,b-704,890,b-698,ACC);
    rect(fr,120,b,960,b+4,(120,124,134))
    lines(fr,t,[[('Paid in','Light',58,LG,w[5][0])],[('₹1,00,000','Bold',82,WH,w[5][1])]],440,150);lines(fr,t,[[('Today','Light',58,LG,w[5][3])],[('₹1,00,600','Bold',82,ACC,w[5][4])]],440,580)
    note(fr,"One person's policy, not every ULIP",True,1390);inset(fr,t,540,1530,105)
def s6(fr,t):
    b=1300;u=ease((t-w[6][5])/.6);rect(fr,200,b-72,460,b,RED);h=int(684*u);rect(fr,620,b-h,880,b,GRN);rect(fr,120,b,960,b+4,(190,186,176))
    lines(fr,t,[[('His ULIP','Light',58,D,0)],[('₹600','Bold',92,RED,0)]],b-280,212);lines(fr,t,[[('Bank RD','Light',58,D,w[6][1])],[('₹5,700','Bold',92,GRN,w[6][6])]],b-900,610)
    note(fr,'Gain in 20 months. RD at 6.5% a year, before tax.',y=1370);inset(fr,t,540,1520,110)
def s7(fr,t):
    cput(fr,disc(410,ACC),540,1350);him(fr,t,3869,st[7]);lines(fr,t,[[('To be fair:','Light',84,D,w[7][0])],[('charges','Bold',98,D,w[7][3]),('+','Light',80,D,w[7][4]),('life cover','Bold',98,D,w[7][5])],[('pull ULIPs down early on','Light',72,D,w[7][7])]],330)
def s8(fr,t):
    ghost(fr,t,'no idea',640,(48,52,62),1,st[8],330);him(fr,t,4059,st[8],dim=.95);lines(fr,t,[[('But he had','Light',84,LG,w[8][0])],[('no idea','Bold',170,WH,w[8][3])]],330)
def s9(fr,t):
    lines(fr,t,[[('These plans are sold on','Light',74,D,w[9][1])]],430);u=ease((t-w[9][7])/.9);v=(100000 if u>.985 else int(100000*u)) if t>w[9][7] else 0
    if v:
        a=str(v);a=a if len(a)<4 else (a[:-3]+','+a[-3:] if len(a)<6 else a[:-5]+','+a[-5:-3]+','+a[-3:]);cput(fr,word('₹'+a,'Bold',90+int(110*u)//2*2,D),540,800)
    lines(fr,t,[[('a big future number','Bold',98,D,w[9][6])]],980);inset(fr,t,540,1400,150)
def s10(fr,t):
    lines(fr,t,[[('“Pay for','Light',80,LG,w[10][0]),('10 years','Bold',112,WH,w[10][2])]],420)
    for i in range(10):
        a=ease((t-w[10][1]-i*.06)/.15)
        if a>0:cput(fr,box(76,76,ACC,12),128+i*92,680,a)
    lines(fr,t,[[('then get','Light',80,LG,w[10][4])],[('₹1 lakh','Bold',210,WH,w[10][6])],[('a month”','Light',88,LG,w[10][8])]],820);inset(fr,t,540,1470,130)
def s11(fr,t):
    a,b=w[11][5],w[11][8]+.5;u=ease((t-a)/(b-a)) if t>a else 0;v=100000-44000*u;hh=int(640*v/100000);y=1190
    lines(fr,t,[[('At','Light',74,D,w[11][0]),('6% inflation','Bold',96,D,w[11][1])]],330)
    for k in range(0,740,20):rect(fr,170+k,y-640,170+k+10,y-637,(170,166,156))
    rect(fr,170,y-hh,910,y,ACC);vv=int(round(v/1000))*1000;tx='₹1,00,000' if vv>=100000 else f'₹{vv//1000},000';cput(fr,word(tx,'Bold',140,D),540,y-hh/2+10)
    lines(fr,t,[[('what it buys today','Light',64,D,w[11][9])]],1200);note(fr,'₹1 lakh, 10 years from now, if prices rise 6% a year. Rounded.',y=1330);inset(fr,t,540,1475,115)
    
def s12(fr,t):cput(fr,disc(410,ACC),540,1350);him(fr,t,3300,st[12]);lines(fr,t,[[('And in','Light',84,D,w[12][0])],[('year one?','Bold',170,D,w[12][2])]],330)
def s13(fr,t):
    x0,x1,y0,y1=150,930,860,1130;put(fr,box(780,270,(38,42,52),20),x0,y0);p=.25*ease((t-w[13][9])/.6) if t<w[14][0] else .25+.35*ease((t-w[14][3])/.6);c=ACC if t<w[14][3] else RED
    if p>0:put(fr,box(max(4,int(780*p)),270,c,20),x0,y0)
    lines(fr,t,[[('First-year commission on','Light',62,LG,w[13][1])],[('fixed-payout plans','Bold',84,WH,w[13][1])]],400)
    if t<w[14][3]:lines(fr,t,[[('25%','Bold',230,ACC,w[13][9]),('on average','Light',62,LG,w[13][9]+.1)]],600,150)
    else:lines(fr,t,[[('60%','Bold',230,RED,w[14][3]),('at the highest','Light',54,LG,w[14][3]+.1)]],600,150)
    put(fr,word('of your first-year premium','Medium',48,WH),126,1150);note(fr,'Source: IRDAI consultation paper, 23 Sept 2026',True,1290);inset(fr,t,540,1470,125)
def s15(fr,t):
    put(fr,box(900,672,(255,255,255),14,(205,205,200)),90,480);rect(fr,92,494,988,566,(33,115,70));put(fr,word('Date','SemiBold',42,WH),110,472);put(fr,word('Amount','SemiBold',42,WH),560,472)
    R=[('5 Apr 2025','−5,000'),('5 May 2025','−5,000'),('5 Jun 2025','−5,000'),('… every premium','…'),('5 Nov 2026','−5,000'),('Today','+1,00,600')]
    for i,(a,b) in enumerate(R):
        t0=w[15][2]+i*.22 if i<5 else w[15][10];u=ease((t-t0)/.2);y=590+i*92
        if i==5 and u>0:put(fr,box(894,88,(253,243,216)),93,y-10)
        if u>0:put(fr,word(a,'Medium',46,D),110,y-24,u);put(fr,word(b,'Bold',46,GRN if i==5 else D),560,y-24,u)
        rect(fr,92,y+80,988,y+82,(226,226,222))
    lines(fr,t,[[('Check yours in','Light',76,D,w[15][0]),('Excel','Bold',96,D,w[15][8])]],320)
    if t>w[15][12]:
        f='=XIRR(amounts, dates)';n=int(len(f)*min(1,(t-w[15][12])/.7));put(fr,box(900,112,INK,16),90,1190);put(fr,word(f[:max(1,n)],'SemiBold',58,ACC),110,1178)
    note(fr,'Sample dates. Amount paid is minus, value today is plus.',y=1350);inset(fr,t,540,1490,110)
def s16(fr,t):
    ghost(fr,t,'digits',620,(48,52,62),1,st[16],400);him(fr,t,1831,st[16],dim=.95);lines(fr,t,[[('His real return?','Light',84,LG,w[16][0])],[('double digits','Bold',132,WH,w[16][3])]],330);strike(fr,t,w[16][4]+.15,140,940,516)
def s17(fr,t):
    u=ease((t-w[17][0])/.35);cput(fr,word('0.7%','Bold',420,D),540,820,min(1,u*1.5),.88+.12*u if u<1 else 1);lines(fr,t,[[('a year','Light',110,D,w[17][3])]],1080);note(fr,"On fund value. Doesn't count the life cover.",y=1330)
def s18(fr,t):
    cput(fr,disc(410,ACC),540,1350);him(fr,t,1926,st[18]);lines(fr,t,[[('When did you last','Light',84,D,w[18][0])],[('check','Bold',150,D,w[18][4]),('yours?','Bold',150,(200,120,0),w[18][5])]],330)
st0b=w[0][5]-.12
SC=[(0,'p',s0,0),(st0b,'k',s0b,'l'),(st[1],'p',s1,'u'),(st[2],'k',s2,'l'),(st[3],'p',s3,'u'),(st[5],'k',s5,'l'),(st[6],'p',s6,'l'),(st[7],'p',s7,'u'),(st[8],'k',s8,'d'),(st[9],'p',s9,'l'),(st[10],'k',s10,'u'),(st[11],'p',s11,'l'),(st[12],'p',s12,'u'),(st[13],'k',s13,'l'),(st[15],'p',s15,'u'),(st[16],'k',s16,'l'),(st[17],'a',s17,'c'),(st[18],'p',s18,'c')]
def scene(i,t):fr=G[SC[i][1]].copy();SC[i][2](fr,t);return fr
TD=.3;tag=bgra(Image.new('RGBA',(10,10)))
def frame(n):
    t=n/FPS;i=max(k for k in range(len(SC)) if t>=SC[k][0]-1e-6);u=(t-SC[i][0])/TD
    if i==0 or u>=1:fr=scene(i,t)
    else:
        m=SC[i][3];e=ease(u) if m!='c' else u
        A=scene(i-1,SC[i][0]-.02);
        if m=='c':
            fr=A;cput(fr,disc(max(2,int(1250*u*u)),ACC),540,1100 if i==16 else 900)
            if u>.75:fr=cv2.addWeighted(fr,(1-u)*4,scene(i,t),1-(1-u)*4,0)
        else:
            B=scene(i,t);e=.5-.5*math.cos(math.pi*u);v=math.sin(math.pi*u);fr=np.empty_like(A)
            if m=='l':x=int(W*e);fr[:,:W-x]=A[:,x:];fr[:,W-x:]=B[:,:x];k=(int(150*v)|1,1)
            elif m=='u':y=int(H*e);fr[:H-y]=A[y:];fr[H-y:]=B[:y];k=(1,int(190*v)|1)
            else:y=int(H*e);fr[y:]=A[:H-y];fr[:y]=B[H-y:];k=(1,int(190*v)|1)
            if max(k)>2:fr=cv2.blur(fr,k)
    return fr
def used():
    S2=set();f=[s0,s2,s7,s8,s12,s16,s18]
    for i,c in enumerate(SC):
        if c[2] in f:
            e=SC[i+1][0]+.02 if i+1<len(SC) else END
            for n in range(int(c[0]*30)-2,int(e*30)+5):S2.add(max(0,n)//3*3);S2.add(max(0,n)//3*3+3)
    return sorted(S2)
if __name__=='__main__':
    c=sys.argv[1]
    if c=='t':print([round(x[0],2) for x in SC],len(used()),w[-1][-1])
    if c=='mm':
        sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit');import cut;os.makedirs('mt',exist_ok=True)
        for n in used():
            if not os.path.exists(f'mt/{n}.png'):cv2.imwrite(f'mt/{n}.png',cut.matte(srcf(n)[0:592,330:1070]))
    if c=='s':
        im=[cv2.resize(frame(int(float(x)*30)),(360,640),interpolation=cv2.INTER_AREA) for x in sys.argv[2:]];cv2.imwrite('st.jpg',np.vstack([np.hstack(im[i:i+7]) for i in range(0,len(im),7)]))
    if c=='r':
        p=subprocess.Popen('ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s 1080x1920 -r 30 -i - -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -movflags +faststart v.tmp.mp4'.split(),stdin=subprocess.PIPE)
        for n in range(N):p.stdin.write(frame(n).tobytes())
        p.stdin.close();print(p.wait())
