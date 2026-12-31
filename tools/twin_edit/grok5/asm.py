import numpy as np,soundfile as sf,json,subprocess
SR=48000
P=[('p1',.32,2.49,.45,"elon musk just skipped two versions of grok"),('p1',2.9,4.04,.32,"no grok four point eight"),('p1',4.44,5.59,.45,"no grok four point nine"),('p1',5.9,7.03,.6,"he's gone straight to grok five"),('p1',7.66,8.25,.5,"here's what happened"),
('p2',.36,5.54,.42,"two weeks ago x a i was preparing to release two a i models both almost the same size"),('p2',6.07,9.44,.55,"but the second model had a different design called a looped architecture"),
('p3',.35,5.01,.45,"in a conventional a i model information passes through a series of processing layers"),('p3',5.48,9.04,.22,"a looped model can process that information through some of the same layers again"),('p3',9.51,13.53,.55,"allowing it to tackle more complex problems without making the model significantly bigger"),
('p4',.33,7.85,.55,"it performed so much better in internal testing that musk replaced the original grok four point eight with the model meant for grok four point nine"),('p4',8.43,14.39,.5,"four days ago musk shared an internal benchmark chart where grok jumped from twenty sixth to sixth position"),
('p5',.33,8.53,.45,"and today he claims it's beating every publicly available frontier a i model on certain real world engineering tests at tesla and spacex"),('p5',9.12,10.39,.5,"so he's calling it grok five"),('p5',10.92,14.44,.6,"it's currently in limited beta with independent testing still awaited"),
('p6',.36,1.55,.5,"but here's the interesting part"),('p6',2.1,7.74,.42,"musk's team has also rebuilt its a i training software from scratch using c and c plus plus"),('p6',8.25,12.41,.36,"according to him training their next model would previously have taken over six months"),('p6',12.88,14.79,.5,"now it could take just twenty days"),('p6',15.17,18.94,1.3,"and that model with twice as many parameters is already being trained")]
K=1.08
if __name__=='__main__':
    X={k:sf.read(k+'.wav')[0] for k in['p%d'%i for i in range(1,7)]}
    for k in X:x=X[k];v=abs(x)>.02;X[k]=x*(.1/np.sqrt((x[v]**2).mean()))
    out=[np.zeros(int(.04*SR))];t=.04;T=[]
    for k,a,b,g,_ in P:
        s=X[k][int(max(0,a-.03)*SR):int((b+.05)*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
        T.append((t,t+len(s)/SR));z=np.zeros(int(max(0,g-.08)*SR));out+=[s,z];t+=(len(s)+len(z))/SR
    x=np.concatenate(out);x*=.86/abs(x).max();sf.write('vo0.wav',x,SR)
    subprocess.run(f'ffmpeg -v error -y -i vo0.wav -af "rubberband=tempo={K}:pitchq=quality" -ar 48000 -ac 1 vo.wav || ffmpeg -v error -y -i vo0.wav -af atempo={K} -ar 48000 -ac 1 vo.wav',shell=True)
    json.dump([(round(a/K,3),round(b/K,3)) for a,b in T],open('segs.json','w'));y=sf.read('vo.wav')[0];print(round(t,2),round(len(y)/SR,2))
