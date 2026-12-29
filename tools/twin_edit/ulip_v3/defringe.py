"""Edge clean-up for a dark-haired person against a light wall: solid ears, neutral hair edge, no wall colour."""
import cv2,numpy as np
def defringe(f,m,tight=70,depth=7):
    h=f.shape[0];hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);b,g,r=[f[...,i].astype(np.int16) for i in range(3)]
    # ears: skin-coloured pixels the matte left half transparent
    y0,y1=int(h*.30),int(h*.56);skin=((r-b>38)&(r-g>14)&(m>25)).astype(np.uint8);skin[:y0]=0;skin[y1:]=0
    skin=cv2.morphologyEx(skin,cv2.MORPH_OPEN,np.ones((5,5),np.uint8));skin=cv2.morphologyEx(skin,cv2.MORPH_CLOSE,np.ones((13,13),np.uint8));m=cv2.max(m,cv2.GaussianBlur(cv2.erode(skin,np.ones((3,3),np.uint8))*255,(0,0),1.2))
    a=cv2.convertScaleAbs(cv2.subtract(m,tight),alpha=255/(255-tight-10))
    solid=cv2.erode((m>=250).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*depth+1,)*2));q=int(h*.36)
    near=cv2.dilate((m<200).astype(np.uint8),np.ones((45,45),np.uint8));wall=((hsv[...,2]>70)&(hsv[...,1]<90)&(near>0)).astype(np.uint8);wall[q:]=0;wall=cv2.dilate(wall,np.ones((5,5),np.uint8));solid[wall>0]=0
    _,lab=cv2.distanceTransformWithLabels(1-solid,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL);ys,xs=np.nonzero(solid);lut=np.zeros((lab.max()+1,3),np.uint8);lut[lab[ys,xs]]=f[ys,xs]
    fill=cv2.GaussianBlur(lut[lab],(0,0),2.5).astype(np.float32);lum=fill.mean(2);dark=(lum<85)[...,None]
    fill=np.where(dark,np.clip(lum,14,34)[...,None]*np.float32([1.02,.98,1.0]),fill)      # hair edge: neutral near-black
    k=cv2.GaussianBlur((1-solid).astype(np.float32),(0,0),1.4)[...,None];k=np.where(dark,k,k*0);k=cv2.GaussianBlur(k.astype(np.float32),(0,0),1.)[...,None];k[q:]*=np.clip(1-np.arange(h-q)/70,0,1)[:,None,None]
    z=int(h*.215);e=cv2.GaussianBlur(cv2.erode(a,np.ones((5,5),np.uint8)),(0,0),1);a[z:]=e[z:]
    return (f*(1-k)+fill*k).astype(np.uint8),a
