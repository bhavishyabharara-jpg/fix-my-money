import subprocess,re
from concurrent.futures import ThreadPoolExecutor as P
N=int(60.1*30);k=8;b=[N*i//k for i in range(k+1)]
def g(i):return subprocess.run(['python3','e11.py','r',str(b[i]),str(b[i+1]),f'p{i}.mp4']).returncode
with P(3) as e:print(list(e.map(g,range(k))))
open('l.txt','w').write(''.join(f"file 'p{i}.mp4'\n" for i in range(k)))
print(subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','l.txt','-i','mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart','/home/claude/preview/Job AI reel.mp4']).returncode)
