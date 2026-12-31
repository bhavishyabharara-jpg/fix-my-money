import sys;sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit');import cut
from e10 import *
im=cv2.resize(cv2.imread('/home/claude/preview/Office look natural.png'),(1080,1920));m=cut.matte(im).astype(np.float32)/255
print(im.shape,m.shape);cv2.imwrite('cm.png',(m*255).astype(np.uint8))
S=1.0;DY=300   # him lower in the frame, wall above
def place(a,bv):return cv2.warpAffine(a,np.float32([[S,0,540-540*S],[0,S,DY]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=bv)
p=place(im,cv2.BORDER_REFLECT);mm=place(m,cv2.BORDER_CONSTANT)[...,None]
sm=cv2.resize(im,(270,480));ms=cv2.dilate((cv2.resize(m,(270,480))>.1).astype(np.uint8),np.ones((13,13),np.uint8));ip=cv2.resize(cv2.inpaint(sm,ms,7,cv2.INPAINT_TELEA),(1080,1920),interpolation=cv2.INTER_CUBIC)
bg=cv2.GaussianBlur(cv2.warpAffine(ip,np.float32([[1.25,0,-135],[0,1.25,0]]),(W,H)).astype(np.float32),(0,0),12)*np.array([.30,.27,.30]) # room pushed back
y=np.linspace(0,1,H)[:,None,None];bg*=1-.35*np.clip(1-y/.5,0,1)
fr=np.clip(bg,0,255).astype(np.uint8)
at(fr,'5','Bold',1050,ACC,540,735)
fr=(fr*(1-mm)+np.clip(p*1.04,0,255)*mm).astype(np.uint8)
g=np.clip((np.linspace(0,1,H)-.62)/.14,0,1)[:,None,None]*.86;fr=(fr*(1-g)).astype(np.uint8)
at(fr,'Why did Musk','Light',96,WH,540,1352);at(fr,'skip 2 versions?','Bold',122,WH,540,1470)
for i,v in enumerate(['Grok 4.8','Grok 4.9']):
    cx=330+i*420;bx(fr,cx,1610,350,104,WH,52);at(fr,v,'Bold',60,D,cx,1612);ln(fr,(cx-150,1630),(cx+150,1592),RED,9)
cv2.imwrite('/home/claude/preview/Grok 5 cover.png',fr);cv2.imwrite('c.jpg',cv2.resize(fr,(540,960),interpolation=cv2.INTER_AREA))
