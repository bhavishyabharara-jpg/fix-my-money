import sys,json,subprocess,wave
from pocketsphinx import Decoder
from asm import P
D={"anthropic's":'AE N TH R AA P IH K S','anthropic':'AE N TH R AA P IH K','analyses':'AE N AH L AY Z IH Z','analysing':'AE N AH L AY Z IH NG','prioritising':'P R AY AO R AH T AY Z IH NG','x':'EH K S','a':'EY','i':'AY','grok':'G R AA K','c':'S IY','musk':'M AH S K','elon':'IY L AA N','tesla':'T EH S L AH','spacex':'S P EY S EH K S',"musk's":'M AH S K S'}
seg=json.load(open('segs.json'));W=[]
for (t,e),p in zip(seg,P):
    tx=p[4];subprocess.run(f'ffmpeg -v error -y -ss {max(0,t-.03)} -t {e-t+.06} -i vo.wav -ac 1 -ar 16000 q.wav',shell=True)
    x=Decoder(samprate=16000,loglevel="FATAL",beam=1e-80,wbeam=1e-60,pbeam=1e-80)
    for w in set(tx.split()):
        if w in D and w not in ('a','i'):x.add_word(w+'(9)' if x.lookup_word(w) else w,D[w],True)
        elif x.lookup_word(w) is None:print('OOV',w)
    a=wave.open('q.wav');b=a.readframes(a.getnframes());r=None
    try:x.set_align_text(tx);x.start_utt();x.process_raw(b,full_utt=True);x.end_utt();r=[(s.word.split('(')[0],s.start_frame/100) for s in x.seg() if s.word[0] not in '<[']
    except Exception as z:print('ERR',tx,z)
    if not r or len(r)!=len(tx.split()):
        print('fallback',tx);ws=tx.split();n=sum(len(q)+1 for q in ws);o=0;r=[]
        for q in ws:r.append((q,.06+(e-t)*o/n));o+=len(q)+1
    W.append([[q,round(max(0,t-.03)+z,2)] for q,z in r])
json.dump(W,open('w.json','w'));[print(i,' '.join(f'{q}@{z}' for q,z in l)) for i,l in enumerate(W)]
