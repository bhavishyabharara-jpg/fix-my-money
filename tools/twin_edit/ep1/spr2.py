from PIL import Image,ImageDraw,ImageFont,ImageFilter
import glob
G='/usr/share/fonts/truetype/google-fonts/'
import os
def P(n):
    if os.path.exists(f'/tmp/hk/{n}.ttf'): return f'/tmp/hk/{n}.ttf'
    for c in (n,'ExtraBold','Bold'):
        p=G+f'Poppins-{c}.ttf'
        if os.path.exists(p): return p
HW='/tmp/hk/kalam.ttf' if os.path.exists('/tmp/hk/kalam.ttf') else (glob.glob('/usr/share/fonts/**/Kalam-Bold.ttf',recursive=True)+glob.glob('/usr/share/fonts/**/Caveat*.ttf',recursive=True)+[P('Bold')])[0]
F=lambda n,s: ImageFont.truetype(HW if n=='H' else P(n),s)
INK=(22,26,34);MG=(255,184,40);RED=(218,40,36);GRN=(16,142,86);OR=(240,104,24);OL=(78,92,48);W=(255,255,255);PAPER=(251,247,238)
def shadow(im,blur=22,op=.45,dy=14,pad=50):
    c=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(0,0,0,0));s=Image.new('RGBA',im.size,(0,0,0,255));s.putalpha(im.split()[3].point(lambda v:int(v*op)))
    c.paste(s,(pad,pad+dy));c=c.filter(ImageFilter.GaussianBlur(blur));c.alpha_composite(im,(pad,pad));return c
def line(parts,name,size,stroke=10):
    f=F(name,size);w=int(sum(f.getlength(t) for t,_ in parts))+60;a,d_=f.getmetrics();im=Image.new('RGBA',(w,a+d_+30),(0,0,0,0));d=ImageDraw.Draw(im);x=30
    for t,c in parts:d.text((x,12),t,font=f,fill=c,stroke_width=stroke,stroke_fill=(16,18,24));x+=f.getlength(t)
    return shadow(im,10,.6,5,30)
def tagbox(lines,bg,px=44,py=26,r=26,gap=2,center=True):
    # lines: (text,font,size,color)
    ms=[];w=h=0
    for t,n,s,c in lines:
        f=F(n,s);b=f.getbbox(t);ms.append((f,b));w=max(w,f.getlength(t));h+=b[3]-b[1]+gap+14
    im=Image.new('RGBA',(int(w)+2*px,int(h)+2*py-14),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,im.width-1,im.height-1),r,fill=bg);y=py
    for (t,n,s,c),(f,b) in zip(lines,ms):
        x=(im.width-f.getlength(t))/2 if center else px
        d.text((x,y-b[1]),t,font=f,fill=c);y+=b[3]-b[1]+gap+14
    return shadow(im)
def bill(stage):
    im=Image.new('RGBA',(900,470),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,899,469),30,fill=PAPER);d.rounded_rectangle((0,0,899,96),30,fill=INK);d.rectangle((0,60,899,96),fill=INK)
    d.text((40,20),'CAR BILL',font=F('Bold',40),fill=W);f=F('Medium',28);d.text((860-f.getlength('example'),30),'example',font=f,fill=(180,186,200))
    d.text((40,130),'Gaadi ki keemat',font=F('Medium',36),fill=(90,94,104));t='₹15,00,000';f=F('Bold',50);d.text((860-f.getlength(t),118),t,font=f,fill=INK)
    d.line((40,216,860,216),fill=(214,208,196),width=3)
    if stage:d.rounded_rectangle((22,240,878,340),18,fill=(255,216,96))
    c=INK if stage else (120,124,132);d.text((40,262),'TCS (1%)',font=F('Bold',40),fill=c);t='₹15,000' if stage else '. . .';f=F('Bold',54);d.text((860-f.getlength(t),250),t,font=f,fill=RED if stage else c)
    d.text((40,378),'₹10 lakh se upar ki gaadi par',font=F('Medium',32),fill=(90,94,104));return shadow(im)
def perfume(final):
    S=2;im=Image.new('RGBA',(400*S,470*S),(0,0,0,0));d=ImageDraw.Draw(im);r=lambda b,rad,**k:d.rounded_rectangle([v*S for v in b],rad*S,**k)
    r((165,30,235,95),10,fill=(196,150,60));r((180,90,220,125),4,fill=(150,110,40));r((95,120,305,375),34,fill=(236,150,190));r((112,190,288,360),24,fill=(248,186,212));r((118,136,142,350),12,fill=(255,226,238))
    f=F('SemiBold',30*S);t='perfume';d.text((200*S-f.getlength(t)/2,235*S),t,font=f,fill=(120,40,80))
    t='₹15,000' if final else 'FREE';f=F('Black',(56 if final else 72)*S);w=f.getlength(t);tag=Image.new('RGBA',(int(w)+60*S,110*S),(0,0,0,0));q=ImageDraw.Draw(tag);q.rounded_rectangle((0,0,tag.width-1,tag.height-1),20*S,fill=RED if final else GRN);b=f.getbbox(t);q.text((30*S,(tag.height-(b[3]-b[1]))/2-b[1]),t,font=f,fill=W);tag=tag.rotate(-8,Image.BICUBIC,expand=True)
    im.alpha_composite(tag,((im.width-tag.width)//2,320*S));return shadow(im.resize((400,470),Image.LANCZOS))
def toast():
    im=Image.new('RGBA',(820,190),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,819,189),34,fill=(250,250,252));d.rounded_rectangle((26,26,164,164),24,fill=(34,38,48))
    d.ellipse((60,42,130,112),outline=(200,204,214),width=8);d.ellipse((76,122,114,152),fill=(200,204,214));d.text((196,34),'Naya speaker',font=F('Bold',42),fill=INK);d.text((196,98),'₹14,999',font=F('SemiBold',40),fill=(90,94,104))
    d.rounded_rectangle((560,56,792,136),40,fill=OR);f=F('Bold',34);d.text((676-f.getlength('BUY NOW')/2,72),'BUY NOW',font=f,fill=W);return shadow(im)
def step(n,a,b,col):
    im=Image.new('RGBA',(900,136),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,899,135),28,fill=PAPER);d.ellipse((24,24,112,112),fill=col);f=F('Black',48);d.text((68-f.getlength(n)/2,32),n,font=f,fill=W)
    d.text((140,38),a,font=F('Medium',38),fill=(84,88,98));x=140+F('Medium',38).getlength(a)+14;d.text((x,33),b,font=F('Bold',44),fill=col);return shadow(im,16,.4,10,40)
def ledger():
    im=Image.new('RGBA',(940,330),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,939,329),18,fill=(252,246,226));
    for y in (110,205,300):d.line((0,y,940,y),fill=(170,190,214),width=3)
    d.line((96,0,96,330),fill=(224,110,110),width=4);d.line((640,0,640,330),fill=(224,110,110),width=3)
    d.text((120,34),'Kharcha ka hisaab',font=F('H',52),fill=(40,56,110));d.text((120,128),'"Free" perfume',font=F('H',60),fill=(40,56,110));f=F('H',66);d.text((912-f.getlength('₹15,000'),124),'₹15,000',font=f,fill=RED);d.line((655,200,915,194),fill=RED,width=6);return shadow(im).rotate(-2,Image.BICUBIC,expand=True)
