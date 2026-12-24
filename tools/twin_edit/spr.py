from PIL import Image,ImageDraw,ImageFont,ImageFilter
import numpy as np, random, math
P='/home/claude/fix-my-money/engine/fonts/Poppins-%s.ttf'
import subprocess
AN=subprocess.run(['fc-match','-f','%{file}','Anton'],capture_output=True,text=True).stdout
F=lambda n,s: ImageFont.truetype(AN if n=='A' else P%n,s)
INK=(20,24,33);MG=(255,178,30);RED=(222,38,34);PAPER=(250,246,238);GRN=(18,140,84);W=(255,255,255)
def shadow(im,blur=24,op=.45,dy=16,pad=60):
    c=Image.new('RGBA',(im.width+2*pad,im.height+2*pad),(0,0,0,0)); a=im.split()[3].point(lambda v:int(v*op))
    s=Image.new('RGBA',im.size,(0,0,0,255)); s.putalpha(a); c.paste(s,(pad,pad+dy)); c=c.filter(ImageFilter.GaussianBlur(blur)); c.alpha_composite(im,(pad,pad)); return c
def text(parts,name,size,stroke=0,sc=(0,0,0),sh=True):
    f=F(name,size); w=int(sum(f.getlength(t) for t,_ in parts))+40; asc,des=f.getmetrics()
    im=Image.new('RGBA',(w,asc+des+20),(0,0,0,0)); d=ImageDraw.Draw(im); x=20
    for t,c in parts: d.text((x,6),t,font=f,fill=c,stroke_width=stroke,stroke_fill=sc); x+=f.getlength(t)
    return shadow(im,12,.75,6,40) if sh else im
def pill(t,name,size,bg,fg,px=34,py=16,r=22):
    f=F(name,size); w=int(f.getlength(t))+2*px; b=f.getbbox('AhgK'); h=b[3]-b[1]+2*py
    im=Image.new('RGBA',(w,h),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,w-1,h-1),r,fill=bg); d.text((px,py-b[1]),t,font=f,fill=fg); return shadow(im,16,.4,8,40)
def garland(L,seed):
    random.seed(seed); im=Image.new('RGBA',(130,L+20),(0,0,0,0)); y=0
    while y<L:
        base=MG if (y//320)%2==0 else (240,96,22)
        for k in range(26):
            a=random.random()*6.28; r=random.random()*30; q=random.randint(-34,26)
            c=tuple(max(0,min(255,v+q)) for v in base); x0=65+r*math.cos(a); y0=y+38+r*.8*math.sin(a); s=random.randint(9,15)
            ImageDraw.Draw(im).ellipse((x0-s,y0-s*.75,x0+s,y0+s*.75),fill=c+(255,))
        y+=54
    return im.filter(ImageFilter.GaussianBlur(1.6))
def form(stage):
    # an illustrative nomination card, not a copy of any official form
    im=Image.new('RGBA',(900,640),(0,0,0,0)); d=ImageDraw.Draw(im); d.rounded_rectangle((0,0,899,639),34,fill=PAPER)
    d.rounded_rectangle((0,0,899,118),34,fill=(28,58,110)); d.rectangle((0,70,899,118),fill=(28,58,110))
    d.text((44,30),'PF Nomination',font=F('Bold',46),fill=W); f=F('Medium',30); d.text((856-f.getlength('pehli naukri'),42),'pehli naukri',font=f,fill=(190,208,240))
    if stage: d.rectangle((38,346,44+F('Bold',52).getlength('Mummy / Papa')+12,424),fill=(255,214,70))
    for i,(k,v) in enumerate([('Status','Unmarried'),('Nominee','Mummy / Papa' if stage else ''),('Share','100%')]):
        y=156+i*156; d.text((44,y),k,font=F('Regular',30),fill=(110,112,120)); d.line((44,y+128,856,y+128),fill=(214,208,196),width=3)
        if v: d.text((44,y+40),v,font=F('Bold',52),fill=INK)
    return im
def rings():
    S=2; im=Image.new('RGBA',(760*S,420*S),(0,0,0,0)); 
    for cx,fr in ((270,0),(490,1)):
        for w,c in ((46,(150,96,10)),(36,(236,168,40)),(14,(255,226,140))):
            ImageDraw.Draw(im).ellipse(((cx-150)*S,60*S,(cx+150)*S,360*S),outline=c+(255,),width=w*S//1 if w>40 else w*S)
    # interlock: redraw left ring's upper right arc
    d=ImageDraw.Draw(im)
    for w,c in ((46,(150,96,10)),(36,(236,168,40)),(14,(255,226,140))): d.arc((120*S,60*S,420*S,360*S),-70,-15,fill=c+(255,),width=w*S)
    return im.resize((760,420),Image.LANCZOS)
def stamp():
    f=F('A',170); w=int(f.getlength('INVALID'))+90; im=Image.new('RGBA',(w,270),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((8,8,w-9,261),26,outline=RED+(255,),width=16); b=f.getbbox('INVALID'); d.text((45,(270-(b[3]-b[1]))//2-b[1]),'INVALID',font=f,fill=RED+(255,))
    a=np.array(im); n=np.random.default_rng(3).random((27,w//10+1)); n=np.array(Image.fromarray((n*255).astype(np.uint8)).resize((w,270),Image.BICUBIC)); a[...,3]=(a[...,3]*np.where(n<45,.45,1)).astype(np.uint8)
    return Image.fromarray(a).rotate(11,Image.BICUBIC,expand=True)
