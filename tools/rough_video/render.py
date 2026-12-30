"""python render.py WORKDIR out.mp4 [t1,t2,... = stills only]   WORKDIR holds data.json, v.wav and node_modules/three"""
import sys,os,shutil,subprocess,threading,http.server,functools,json,glob
from playwright.sync_api import sync_playwright
H=os.path.dirname(os.path.abspath(__file__));w,out=sys.argv[1:3];st=[float(x) for x in sys.argv[3].split(',')] if len(sys.argv)>3 else None;FPS=15
shutil.copy(H+'/'+os.environ.get('PAGE','page.html'),w+'/page.html');[shutil.copy(f,w) for f in glob.glob(w+'/node_modules/three/build/three.*.js')];os.path.exists(w+'/f') or os.symlink('/usr/share/fonts/opentype/inter',w+'/f')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a):pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(Q,directory=w));threading.Thread(target=sv.serve_forever,daemon=True).start()
dur=json.load(open(w+'/data.json'))['dur']
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page(viewport=dict(width=720,height=1440))
    g.on('console',lambda m:print(m.text) if m.type=='error' else 0);g.on('pageerror',lambda e:print('ERR',e))
    g.goto(f'http://127.0.0.1:{sv.server_port}/page.html');g.wait_for_function('window.ready',timeout=60000)
    if st:
        for i,t in enumerate(st):g.evaluate('t=>seek(t)',t);g.screenshot(path=f'{w}/st{i:02d}.png')
    else:
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-i',w+'/v.wav','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-movflags','+faststart','-shortest',out],stdin=subprocess.PIPE)
        for k in range(int(dur*FPS)):g.evaluate('t=>seek(t)',k/FPS);f.stdin.write(g.screenshot(type='jpeg',quality=92))
        f.stdin.close();f.wait()
    b.close()
