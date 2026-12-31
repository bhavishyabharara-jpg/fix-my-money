import sys;sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit');import cut
from e10 import *
im=cv2.resize(cv2.imread('/home/claude/preview/Office look natural.png'),(1080,1920));m=cut.matte(im).astype(np.float32)/255
print(im.shape,m.shape);cv2.imwrite('cm.png',(m*255).astype(np.uint8))
S=1.0;DY=300   # him lower in the frame, wall above
def place(a,bv):return cv2.warpAffine(a,np.float32([[S,0,540-540*S],[0,S,DY]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=bv)
p=place(im,cv2.BORDER_REFLECT);mm=place(m,cv2.BORDER_CONSTANT)
core=cv2.erode((mm>.97).astype(np.uint8),np.ones((9,9),np.uint8));yy=np.arange(H)[:,None]
w=cv2.GaussianBlur(core.astype(np.float32),(0,0),6)[...,None]+1e-4
inner=cv2.GaussianBlur(p.astype(np.float32)*core[...,None],(0,0),6)/w   # colour from just inside
edge=(1-cv2.GaussianBlur(core.astype(np.float32),(0,0),1.5))[...,None]*(yy<1130)[...,None]*(w>.02)
p=np.clip(p*(1-edge)+np.minimum(p,inner)*edge,0,255).astype(np.uint8)
mm=np.clip((mm-.30)/.62,0,1)[...,None]
bg=cv2.GaussianBlur(place(im,cv2.BORDER_REPLICATE).astype(np.float32),(0,0),5)*np.array([.30,.27,.30]) # room pushed back
y=np.linspace(0,1,H)[:,None,None];bg*=1-.35*np.clip(1-y/.5,0,1)
fr=np.clip(bg,0,255).astype(np.uint8)
at(fr,'Grok 5','Bold',300,ACC,540,490)
fr=(fr*(1-mm)+np.clip(p*1.04,0,255)*mm).astype(np.uint8)
g=np.clip((np.linspace(0,1,H)-.62)/.14,0,1)[:,None,None]*.86;fr=(fr*(1-g)).astype(np.uint8)
at(fr,'Why did Musk skip','Light',98,WH,540,1352);at(fr,'2 Grok versions?','Bold',124,WH,540,1470)
for i,v in enumerate(['4.8','4.9']):
    cx=400+i*280;bx(fr,cx,1612,230,108,WH,54);at(fr,v,'Bold',68,D,cx,1614);ln(fr,(cx-88,1638),(cx+88,1588),RED,9)
cv2.imwrite('/home/claude/preview/Grok 5 cover.png',fr);cv2.imwrite('c.jpg',cv2.resize(fr,(540,960),interpolation=cv2.INTER_AREA))
