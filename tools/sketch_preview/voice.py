"""Free offline voice for sketch previews. No HeyGen credits. Needs the Kokoro model folder (see README)."""
import os, re, numpy as np
RATE = 24000
def make(lines, model, sid=33, speed=1.0):
    import sherpa_onnx as so
    j = lambda n: os.path.join(model, n)
    here = os.path.dirname(os.path.abspath(__file__)); lex = os.path.join(model, "lexicon-plus.txt")   # words.txt: Indian money words the voice lacks
    mine = [l for l in open(os.path.join(here, "words.txt"), encoding="utf8") if l.strip()]; own = {l.split()[0] for l in mine}
    base = [l for l in open(j("lexicon-gb-en.txt"), encoding="utf8") if l.split(" ")[0] not in own]; open(lex, "w", encoding="utf8").writelines(base + mine)
    known = own | {l.split(" ")[0] for l in base}
    miss = {w for s in lines for w in re.findall(r"[a-z']+", s.lower()) if w not in known}
    if miss: raise SystemExit(f"Add these to words.txt, or the voice will skip them: {sorted(miss)}")
    k = so.OfflineTtsKokoroModelConfig(model=j("model.onnx"), voices=j("voices.bin"), tokens=j("tokens.txt"),
        data_dir=j("espeak-ng-data"), lexicon=lex, dict_dir=j("dict"))
    t = so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(kokoro=k, num_threads=2)))
    out = []
    for s in lines:
        a = np.array(t.generate(s, sid=sid, speed=speed).samples, dtype=np.float32)
        loud = np.where(np.abs(a) > .012)[0]
        out.append(a[max(0, loud[0] - 700):loud[-1] + 1400] if len(loud) else a)
    return out
