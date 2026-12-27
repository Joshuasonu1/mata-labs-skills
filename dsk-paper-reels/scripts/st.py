import sys,threading,http.server
from playwright.sync_api import sync_playwright
from PIL import Image
pg,out,ts=sys.argv[1],sys.argv[2],[float(x) for x in sys.argv[3].split(',')]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{sv.server_port}/{pg}'); g.wait_for_function("document.title=='ok'",timeout=30000); print('bad',g.evaluate('window.BAD||0'))
    n=(len(ts)+1)//2; W=Image.new('RGB',(n*250,2*444),'#111')
    for i,t in enumerate(ts): g.evaluate(f'render({t})'); g.screenshot(path=f'_f{i}.png'); W.paste(Image.open(f'_f{i}.png').convert('RGB').resize((246,437)),(i%n*250,i//n*444))
    W.save(out); b.close()
