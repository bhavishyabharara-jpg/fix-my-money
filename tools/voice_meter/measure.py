import sys,base64,json
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch();g=b.new_page();g.goto('about:blank');g.add_script_tag(content=open(''+__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/an.js').read())
    for f in sys.argv[1:]:
        d=base64.b64encode(open(f,'rb').read()).decode()
        r=g.evaluate('async s=>{const b=Uint8Array.from(atob(s),c=>c.charCodeAt(0));return __an(b.buffer)}',d);P=r.pop('P');print(f.split('/')[-1],json.dumps(r));print('   ',P)
