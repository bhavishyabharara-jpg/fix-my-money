"""Remove the old wall's colour from a cut-out's soft edge.
Edge pixels take the colour of the nearest fully solid pixel inside the person; the matte is tightened by ~2 px."""
import cv2,numpy as np
def defringe(f,m,tight=70,depth=7):
    a=cv2.convertScaleAbs(cv2.subtract(m,tight),alpha=255/(255-tight-10))
    solid=cv2.erode((m>=250).astype(np.uint8),cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(2*depth+1,)*2))
    q=int(f.shape[0]*.215)
    # light wall showing through dark hair: bright, low-colour pixels near the edge
    hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV);near=cv2.dilate((m<200).astype(np.uint8),np.ones((45,45),np.uint8))
    wall=((hsv[...,2]>95)&(hsv[...,1]<90)&(near>0)).astype(np.uint8);wall[q:]=0;wall=cv2.dilate(wall,np.ones((3,3),np.uint8));solid[wall>0]=0
    _,lab=cv2.distanceTransformWithLabels(1-solid,cv2.DIST_L2,5,labelType=cv2.DIST_LABEL_PIXEL)
    ys,xs=np.nonzero(solid);lut=np.zeros((lab.max()+1,3),np.uint8);lut[lab[ys,xs]]=f[ys,xs]
    fill=cv2.GaussianBlur(lut[lab],(0,0),1.5);k=cv2.GaussianBlur((1-solid).astype(np.float32),(0,0),1.2)[...,None]
    k[q:]*=np.clip(1-np.arange(f.shape[0]-q)/60,0,1)[:,None,None]  # ears and jaw: outline tightened only
    a[q:]=cv2.GaussianBlur(cv2.erode(a[q:],np.ones((5,5),np.uint8)),(0,0),1)
    return (f*(1-k)+fill*k).astype(np.uint8),a
