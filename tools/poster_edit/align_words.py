import wave,json
from pocketsphinx import Decoder
S=["an f and o trader manages a hundred crore for his client","his own ulip made him six hundred rupees","he told me it was earning double digits","so we opened the statement","five thousand a month for twenty months","one lakh in one lakh six hundred today","a bank r d would have made five thousand seven hundred","to be fair charges and life cover pull ulips down early on","but he had no idea","because these plans are sold on a big future number","pay for ten years then get one lakh a month","at six percent inflation that buys what fifty six thousand buys today","and in year one","on fixed payout plans the regulator's paper says commission averages a quarter of your premium","it can touch sixty percent","so put every premium and its date in excel then today's value type x i r r","his real return not double digits","zero point seven percent","when did you last check yours"]
d=Decoder(samprate=16000,loglevel="FATAL",beam=1e-80,wbeam=1e-60,pbeam=1e-80)
for w,p in dict(ulip="Y UW L IH P",ulips="Y UW L IH P S",crore="K R AO R",lakh="L AE K",rupees="R UW P IY Z",payout="P EY AW T",excel="IH K S EH L",f="EH F",o="OW",r="AA R",d="D IY",x="EH K S",i="AY").items():
    if d.lookup_word(w) is None or w in("lakh",):d.add_word(w,p,True)
miss=[w for w in " ".join(S).split() if d.lookup_word(w) is None];print("miss",miss)
a=wave.open("vo16.wav").readframes(10**8)
d.set_align_text(" ".join(S));d.start_utt();d.process_raw(a,full_utt=True);d.end_utt()
seg=[(s.word.split("(")[0],s.start_frame/100,s.end_frame/100) for s in d.seg() if s.word[0] not in "<["]
i=0
for n,s in enumerate(S):
    k=len(s.split());g=seg[i:i+k];i+=k;print(n,g[0][1],g[-1][2]," ".join(f"{w}@{x:.2f}" for w,x,_ in g))
json.dump(seg,open("words.json","w"))
