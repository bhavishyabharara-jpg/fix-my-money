import sys,cv2,time,os;sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit');import cut
os.makedirs('tm',exist_ok=True);c=cv2.VideoCapture('twraw.mp4');R=[(0,5.4),(42.8,47.4),(64.4,68.6)];t0=time.time();n=0;k=0
while 1:
    ok,f=c.read()
    if not ok:break
    t=n/25-.8
    if any(a<=t+.05<=b+.05 for a,b in R) and not os.path.exists(f'tm/{n}.png'):cv2.imwrite(f'tm/{n}.png',cut.matte(f[120:1920]));k+=1
    n+=1
print(k,time.time()-t0)
