import cv2,numpy as np,onnxruntime as o,sys,time
S=None
def matte(bgr):
    global S
    if S is None:
        so=o.SessionOptions(); so.intra_op_num_threads=2; S=o.InferenceSession('/tmp/bg/m.onnx',so)
    i=S.get_inputs()[0]; n=1024
    x=cv2.resize(cv2.cvtColor(bgr,cv2.COLOR_BGR2RGB),(n,n),interpolation=cv2.INTER_AREA).astype(np.float32)
    x=((x-128)/256).transpose(2,0,1)[None]
    if '16' in i.type: x=x.astype(np.float16)
    y=S.run(None,{i.name:x})[0]
    y=np.squeeze(y).astype(np.float32)
    y=cv2.resize(y,(bgr.shape[1],bgr.shape[0]),interpolation=cv2.INTER_LINEAR)
    return (np.clip(y,0,1)*255).astype(np.uint8)
if __name__=='__main__':
    f=cv2.imread('f.png'); t=time.time(); a=matte(f); print(f.shape,time.time()-t)
    A=a[...,None]/255; g=np.full_like(f,0); g[:]=(90,40,10)
    cv2.imwrite('o.png',cv2.resize(np.hstack([f,cv2.cvtColor(a,cv2.COLOR_GRAY2BGR),(f*A+g*(1-A)).astype(np.uint8)]),None,fx=.5,fy=.5))
