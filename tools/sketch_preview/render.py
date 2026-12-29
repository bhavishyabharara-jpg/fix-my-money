"""python render.py beats_x.py MODEL_DIR out.mp4 [voice id, 33] [speed, 1.0]"""
import sys, os, subprocess, importlib.util, numpy as np, soundfile as sf, cairo, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice; from draw import *
mod, model, out = sys.argv[1:4]; sid = int((sys.argv[4:5] or [33])[0]); sp = float((sys.argv[5:6] or [1.0])[0]); FPS = 15
s = importlib.util.spec_from_file_location("b", mod); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); B = m.BEATS
REAL = os.environ.get('REAL')          # REAL=file.json: {"wav": path, "starts": [one per beat]} uses a finished voice instead
A = [] if REAL else voice.make([b[0] for b in B], model, sid, sp); T = [0]; wav = []
for a, b in zip(A, B): x = np.concatenate([a, np.zeros(int(b[3]*.85*voice.RATE), np.float32)]); wav.append(x); T.append(T[-1]+len(x)/voice.RATE)
if REAL:
    import json; q = json.load(open(REAL)); x, sr = sf.read(q['wav'], dtype='float32'); voice.RATE = sr; wav = [x]; T = q['starts'] + [len(x)/sr]; T[0] = 0; assert len(T) == len(B)+1
wav = np.concatenate(wav); wav *= .9/np.abs(wav).max(); sf.write(out+".wav", wav, voice.RATE)
def caption(p, t, y):
    ws = [(w, i % 2) for i, part in enumerate(t.split("*")) for w in part.split()]; size = 44; c = p.c
    c.select_font_face("Poppins", 0, 1)
    while 1:
        c.set_font_size(size); sp_ = size*.27; L = [[]]
        for w, k in ws:
            if sum(c.text_extents(a).x_advance+sp_ for a, _ in L[-1])+c.text_extents(w).x_advance > 480 and L[-1]: L.append([])
            L[-1].append((w, k))
        if len(L) <= 2: break
        size -= 2
    for i, l in enumerate(L):
        x = W/2-(sum(c.text_extents(a).x_advance for a, _ in l)+sp_*(len(l)-1))/2
        for w, k in l:
            if w[0] in ',.?”': x -= sp_
            c.set_font_size(size); x += p.text(w, x, y+i*size*1.12, size, (.86, .3, 0) if k else INK, -1)+sp_
def frame(t):
    i = max(k for k in range(len(B)) if T[k] <= t+1e-6); u = T[i+1]-T[i]; v = t-T[i]
    sfc = cairo.ImageSurface(cairo.FORMAT_RGB24, 720, 1280); c = cairo.Context(sfc); c.set_source_rgb(*PAPER); c.paint()
    sfc.set_device_scale(720/W, 720/W); p = Pen(sfc, i*1000+int(t*6))
    B[i][2](p, v, u)
    caption(p, B[i][1], 705)
    a = wav[int(t*voice.RATE):int((t+.07)*voice.RATE)]; lvl = float(min(1, np.sqrt((a**2).mean())*5)) if len(a) else 0.
    p.man(270, 1000, .82, shirt=INK, mood=lvl, arms=(25, 25), t=t, legs=False)          # the twin, talking
    p.text("SKETCH" + (" / " + B[i][4] if len(B[i]) > 4 else ""), 14, 30, 17, GREY, -1); p.poly([(0, 957), (W*t/T[-1], 957)], RED, 6); return sfc
if __name__ == "__main__":
    print(f"{T[-1]:.1f} s, {len(B)} beats"); [print(f"{T[i]:5.1f}", b[0]) for i, b in enumerate(B)]
    f = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr0", "-s", "720x1280", "-r", str(FPS), "-i", "-", "-i", out+".wav",
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", "-shortest", out], stdin=subprocess.PIPE)
    for k in range(int(T[-1]*FPS)): x = frame(k/FPS); x.flush(); f.stdin.write(bytes(x.get_data()))
    f.stdin.close(); f.wait(); os.remove(out+".wav")
