import sys;sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit')
from e11 import *
# light cover: question on top, score cards, him in the lower half behind the curved edge
im=cv2.resize(cv2.imread('/home/claude/preview/Office look natural.png'),(1080,1920))
fr=G['a'].copy()
at(fr,'Can AI replace','Light',112,D,540,278);at(fr,'your job?','Bold',180,D,540,420);at(fr,'How exposed each job is to AI','SemiBold',50,D,540,566)
for i,(a,b,c) in enumerate([('Software developer','69%',RED),('Financial analyst','57%',RED),('Nurse','6%',GRN)]):
    y=664+i*122;card(fr,540,y,900,106,26);lt(fr,a,'SemiBold',54,D,130,y);w_=F('Bold',78).getlength(b);lt(fr,b,'Bold',78,c,950-w_,y)
top=1010;s=.98;y0=320
p=cv2.warpAffine(im,np.float32([[s,0,540-540*s],[0,s,top-y0*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE);m=PM(top,80);l=PM(top-10,90)
fr=(fr*(1-l)+255*l);fr=(fr*(1-m)+np.clip(p*1.04,0,255)*m).astype(np.uint8)
cv2.imwrite('/home/claude/preview/Job AI cover.png',fr);cv2.imwrite('c.jpg',cv2.resize(fr,(540,960),interpolation=cv2.INTER_AREA))
