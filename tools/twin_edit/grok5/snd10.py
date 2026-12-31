import sys,numpy as np,soundfile as sf,subprocess
sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit')
import sfx;from e10 import T,END
subprocess.run('ffmpeg -v error -y -i vo.wav -af "highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2:attack=10:release=140:makeup=2" -ac 1 -ar 48000 v.wav',shell=True,check=True)
v=sf.read('v.wav')[0];o=np.zeros(int(END*48000));n=min(len(v),len(o));o[:n]=v[:n]
ev=[(T(1,'eight')-.1,'tap',1.2),(T(2,'nine')-.1,'tap',1.2),(T(3,'five')-.02,'number'),(T(6,'looped'),'tap'),(T(10,'performed')+.15,'page'),(T(10,'model')+.6,'slide',1.1),(T(11,'sixth',1)-.03,'number'),(T(12)+.45,'page'),(T(13,'five')-.05,'number',.8),(T(14,'limited'),'tick'),(T(16,'plus')-.02,'tap',1.2),(T(18,'twenty')-.05,'number'),(T(19,'already')+.05,'close',.9)]
sf.write('mix0.wav',sfx.mix(o,ev),48000);print(len(ev))
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 -ac 2 mix.wav',shell=True,check=True)
