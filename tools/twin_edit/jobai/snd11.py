import sys,numpy as np,soundfile as sf,subprocess
sys.path.insert(0,'/home/claude/fix-my-money/tools/twin_edit')
import sfx;from e11 import T,END
subprocess.run('ffmpeg -v error -y -i vo.wav -af "highpass=f=75,equalizer=f=220:t=q:w=1:g=1.5,equalizer=f=3500:t=q:w=1.2:g=2,acompressor=threshold=-20dB:ratio=2:attack=10:release=140:makeup=2" -ac 1 -ar 48000 v.wav',shell=True,check=True)
v=sf.read('v.wav')[0];o=np.zeros(int(END*48000));n=min(len(v),len(o));o[:n]=v[:n]
ev=[(T(1,'independent')+.1,'page'),(T(2,'sixty')-.05,'number',.8),(T(3,'fifty')-.05,'number',.8),(T(5,'six')-.05,'number'),(T(7,'software'),'tap'),(T(8,'fixing'),'tick'),(T(8,'writing'),'tick'),(T(8,'analysing'),'tick'),(T(11,'nine')-.03,'number'),(T(13,'judgment')-.05,'tap',1.2),(T(13,'work')-.05,'tap',1.2),(T(16,'perform')+.1,'tick'),(T(17,'comments'),'close',.9)]
sf.write('mix0.wav',sfx.mix(o,ev),48000);print(len(ev))
subprocess.run('ffmpeg -v error -y -i mix0.wav -af loudnorm=I=-14:TP=-1.2 -ar 48000 -ac 2 mix.wav',shell=True,check=True)
