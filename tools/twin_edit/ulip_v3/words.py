import sys,json,subprocess,re
sys.path.insert(0,'/tmp/u5');from pocketsphinx import Decoder;import wave
L=["a trader manages a hundred crore for one client","his own ulip made him six hundred rupees","the same money in bank f d s would have made about five thousand seven hundred","but he thought it was earning double digits","so how did he miss it","because policies are often sold on a big future number","like payout plans","pay for ten years","then get one lakh a month","not on what you have earned so far","why","follow the incentive","first year commission on ulips averages fourteen percent of the premium","it can go up to thirty three","so the biggest payout comes in year one","but more than half of life policies stop before year five","just when charges usually start coming down","so the regulator has proposed a limit on first year commission","and higher pay in later years","if the policy lasts","so","how do you check yours","put every premium in excel as a minus with its date","then today's fund value","from your insurer's app as a plus","then use the x i r r function","that is what you have really earned"]
D=dict(ulip="Y UW L IH P",ulips="Y UW L IH P S",crore="K R AO R",lakh="L AE K",rupees="R UW P IY Z",excel="IH K S EH L",f="EH F",d="D IY",s="EH S",x="EH K S",i="AY",r="AA R",payout="P EY AW T",premium="P R IY M IY AH M",commission="K AH M IH SH AH N")
D["insurer's"]="IH N SH UH R ER Z";D["today's"]="T AH D EY Z"
seg=json.load(open('/tmp/u5/segs3.json'));P=eval(re.search(r'P=(\[.*?\])\n',open('/tmp/u5/asm3.py').read()).group(1));W=[]
for (t,k,a),p,tx in zip(seg,P,L):
    d=p[2]-p[1];subprocess.run(f'ffmpeg -v error -y -ss {max(0,t-.05)} -t {d+.15} -i /tmp/u5/vo3.wav -ac 1 -ar 16000 q.wav',shell=True)
    x=Decoder(samprate=16000,loglevel="FATAL",beam=1e-80,wbeam=1e-60,pbeam=1e-80)
    for w in set(tx.split()):
        if w in D:x.add_word(w+'(9)' if x.lookup_word(w) else w,D[w],True)
        elif x.lookup_word(w) is None:print('OOV',w)
    a=wave.open('q.wav');b=a.readframes(a.getnframes());r=None
    try:
        x.set_align_text(tx);x.start_utt();x.process_raw(b,full_utt=True);x.end_utt();r=[(s.word.split('(')[0],s.start_frame/100) for s in x.seg() if s.word[0] not in '<[']
    except Exception as e:print('ERR',tx,e)
    if not r or len(r)!=len(tx.split()):
        print('fallback',tx);ws=tx.split();n=sum(len(q)+1 for q in ws);o=0;r=[]
        for q in ws:r.append((q,.05+d*o/n));o+=len(q)+1
    W.append([[q,round(max(0,t-.05)+z,2)] for q,z in r])
json.dump(W,open('w.json','w'));[print(i,' '.join(f'{q}@{z}' for q,z in l)) for i,l in enumerate(W)]
