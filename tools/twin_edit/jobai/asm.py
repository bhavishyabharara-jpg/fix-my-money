import numpy as np,soundfile as sf,json,subprocess
SR=48000
P=[('p1',.36,1.53,.42,"can a i replace your job"),('p1',2.02,7.64,.5,"an independent developer has built a website that analyses over one thousand job profiles using anthropic's research"),
('p1',8.27,11.47,.38,"software developers have an a i exposure score of sixty nine percent"),('p1',11.97,14.05,.5,"financial analysts score fifty seven percent"),('p1',14.69,15.49,.4,"registered nurses"),('p1',15.99,16.81,.5,"just six percent"),
('p1',17.14,19.17,.5,"but the most interesting part isn't the score"),('p1',19.65,24.43,.5,"search for software developer and the website breaks down the individual responsibilities of the profession"),
('p1',25.49,31.19,.5,"it shows that a i is already being used for fixing bugs writing tests and even analysing software requirements"),('p1',31.68,33.70,.5,"and this is starting to reflect in hiring decisions"),
('p1',34.62,39.56,.38,"at anthropic itself junior roles went from accounting for twenty seven percent of technical hiring"),('p1',40.0,40.92,.40,"to just nine percent"),('p1',41.42,43.13,.48,"even as overall technical hiring grew"),
('p1',43.58,48.12,.55,"hiring managers are increasingly prioritising judgment and the ability to work with a i"),('p1',49.0,54.03,.5,"now the calculator uses american job profiles so it cannot predict whether you'll lose your job in india"),
('p1',54.55,59.26,.4,"but you can use it to identify which of your daily responsibilities a i is already being used for"),('p1',59.76,61.98,.5,"and start learning how to perform them better with a i"),('p1',62.48,64.12,1.3,"i've shared the calculator in the comments")]
K=1.05
if __name__=='__main__':
    X={k:sf.read(k+'.wav')[0] for k in('p1',)}
    for k in X:x=X[k];v=abs(x)>.02;X[k]=x*(.1/np.sqrt((x[v]**2).mean()))
    out=[np.zeros(int(.04*SR))];t=.04;T=[]
    for k,a,b,g,_ in P:
        s=X[k][int(max(0,a-.03)*SR):int((b+.05)*SR)].copy();f=int(.012*SR);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
        T.append((t,t+len(s)/SR));z=np.zeros(int(max(0,g-.08)*SR));out+=[s,z];t+=(len(s)+len(z))/SR
    x=np.concatenate(out);x*=.86/abs(x).max();sf.write('vo0.wav',x,SR)
    subprocess.run(f'ffmpeg -v error -y -i vo0.wav -af "rubberband=tempo={K}:pitchq=quality" -ar 48000 -ac 1 vo.wav || ffmpeg -v error -y -i vo0.wav -af atempo={K} -ar 48000 -ac 1 vo.wav',shell=True)
    json.dump([(round(a/K,3),round(b/K,3)) for a,b in T],open('segs.json','w'));y=sf.read('vo.wav')[0];print(round(t,2),round(len(y)/SR,2))
