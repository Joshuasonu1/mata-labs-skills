import sys,threading,http.server,subprocess,time,json
from playwright.sync_api import sync_playwright
pg,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start()
ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r','30','-i','-','-c:v','libx264','-preset','veryfast','-crf','16','-vf','scale=in_range=full:out_range=tv,format=yuv420p','-threads','3',o],stdin=subprocess.PIPE)
with sync_playwright() as p:
    br=p.chromium.launch(); g=br.new_page(viewport={'width':1080,'height':1920}); g.on('pageerror',lambda e:print('ERR',e)); g.goto(f'http://127.0.0.1:{sv.server_port}/{pg}'); g.wait_for_function("document.title=='ok'",timeout=60000); t0=time.time()
    for f in range(a,b):
        g.evaluate(f'render({f/30})'); ff.stdin.write(g.screenshot(type='jpeg',quality=95))
        if (f-a)%15==14: json.dump(dict(done=f-a+1,total=b-a,t0=t0,now=time.time()),open(f'../dsk_3d_looks/board/prog_{o}.json','w'))
    br.close()
ff.stdin.close(); print(o,'exit',ff.wait(),b-a,round(time.time()-t0),'s')
