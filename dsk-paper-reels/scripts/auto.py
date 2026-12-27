import sys,json,threading,http.server
from playwright.sync_api import sync_playwright
PG,VO,OUT=sys.argv[1:4]
class H(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
sv=http.server.ThreadingHTTPServer(('127.0.0.1',0),H); threading.Thread(target=sv.serve_forever,daemon=True).start()
with sync_playwright() as p:
    b=p.chromium.launch(); g=b.new_page(); g.goto(f'http://127.0.0.1:{sv.server_port}/{PG}'); g.wait_for_function("document.title=='ok'",timeout=60000)
    D=g.evaluate("({END,MUTE,S:SC.map(c=>c.t),FX:window.FX||[],E:E.map(q=>({t:q.t,k:q.k,hl:!!q.hl,soft:!!q.soft,z:parseFloat((q.d.querySelector('.h')||{style:{}}).style.fontSize)||0}))})"); b.close()
END=D['END']
import subprocess,glob,numpy as np,wave
R='C:/Users/hello/OneDrive/Desktop/sfx 1/'; SR=48000
ALL=[x for x in glob.glob(R+'**/*.*',recursive=True) if 'MACOSX' not in x]
import os
def load(n):
    f=[x for x in ALL if os.path.basename(x)==n][0]
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
    e=np.abs(a).max(1); i=int(np.argmax(e>e.max()*.05)); return a[max(0,i-240):]/e.max()
C={}
WA=[[0, 0], [1.6, 1.2], [2.75, 1.7], [3.2, 2.15], [3.95, 2.9], [4.95, 4], [4.95, 4], [5.7, 4.75], [7.15, 5.45], [7.85, 6.15], [9.2, 7.35], [11.1, 8.25], [11.75, 8.9], [12.2, 10], [12.2, 10], [12.8, 10.6], [14.05, 10.75], [14.75, 11.45], [17.1, 12.95], [19.2, 15.05], [22.45, 19], [22.45, 19], [24.25, 20.25], [25.6, 21.6], [30.2, 24.15], [30.9, 24.85], [31.3, 27], [31.3, 27], [31.6, 27.6], [35.0, 30.25], [35.6, 30.85], [40, 35], [40, 35], [44.95, 37.95], [47.1, 40.1], [49.35, 41.75], [50.5, 42.9], [52, 45], [52, 45], [52.9, 46.2], [56.6, 49.8], [57.0, 50.2], [58.9, 52], [58.9, 52], [60.63, 54], [62.35, 56], [65.3, 58], [65.3, 58], [66.5, 58.95], [67.1, 59.55], [69.6, 62]]
def inv(t):
    for (a,b),(c,d) in zip(WA,WA[1:]):
        if d>b and b<=t<d: return a+(c-a)*(t-b)/(d-b)
    return WA[-1][0]
mix=np.zeros((int(END*SR),2),np.float32)
def put(t,n,g,dur=None,peak=False,fade=.08):
    C.setdefault(n,None) is None and C.update({n:load(n)}); a=C[n].copy()
    if dur: a=a[:int(dur*SR)]
    k=min(len(a),int(fade*SR)); a[-k:]*=np.linspace(1,0,k)[:,None]
    i=int(t*SR)-(int(np.abs(a).max(1).argmax()) if peak else 0)
    if i<0: a=a[-i:]; i=0
    a=a[:len(mix)-i]; mix[i:i+len(a)]+=a*10**(g/20)

W='Whooshes EC02_69_2.wav';P='Digital Ui Notification Pop-up.wav';I='Cinematic Noise Impact.wav';H_='Hit Trailer Tension.wav';Dr='Drop Piece Of Paper 02.wav';ST='Old Rubber Stamp 02.wav';SL=['Paper Slide 1.wav','Paper Slide 2.wav','Paper Slide 3.wav']
last={}; n=0
def P_(t,f,g,gap,**k):
    if t-last.get(f,-9)>=gap: put(t,f,g,**k); last[f]=t; return 1
put(.02,H_,-8,2); put(.05,Dr,-6)
for i,t in enumerate(D['S'][1:]): put(t,SL[i%3],-5); put(t,W,-12,.6)
big=-9
for e in sorted(D['E'],key=lambda e:e['t']):
    t=e['t']
    if t<=0: continue
    if e['k']=='slam':
        P_(t+.1,ST,-5 if e['soft'] else -1.5,.3,peak=True)
        if not e['soft'] and t-big>1.4: put(t+.1,I,-3 if e['z']>=300 else -9,1.5,True); big=t
    elif e['hl']: n+=1; P_(t+.14,'OBJWrite_Marker Pen Highlighter Draw Line 0%d.wav'%(n%4+1),-7,.5,dur=.6)
    elif e['k']=='pop': P_(t+.05,P,-10,.15)
    elif e['k'] in('drop','left','right'): P_(t+.1,Dr,-5,.35)
    elif e['k']=='up' and e['z']: P_(t+.1,Dr,-9,.45)
for f in D['FX']: put(f[0],f[1],f[2],f[3] if len(f)>3 else None)
p=np.abs(mix).max(); mix*=min(1,.7/p)
w=wave.open(f'out/{OUT}_fx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close()
a,b=D['MUTE']; F=lambda *c: subprocess.run(['ffmpeg','-v','error','-y',*c],check=True); E_=f'{END}'
F('-i',f'out/{OUT}_fx.wav','-af','acompressor=threshold=0.03:ratio=3:attack=2:release=120:makeup=4,volume=-2.5dB,alimiter=limit=0.5:level=0',f'out/{OUT}_fxL.wav')
F('-stream_loop','1','-i','C:/Users/hello/Downloads/investigation-2026-11-24-04-10-30-utc/Investigation.wav','-af',f"atrim=0:{END},asetpts=PTS-STARTPTS,volume='if(lt(t,{a}),1,if(lt(t,{b}),0,min(1,(t-{b})/0.8)))':eval=frame,afade=t=in:d=0.3,afade=t=out:st={END-1.2}:d=1.2,volume=-7dB,aresample=48000",f'out/{OUT}_bg.wav')
F('-i',VO,'-i',f'out/{OUT}_fxL.wav','-i',f'out/{OUT}_bg.wav','-filter_complex',f"[0]loudnorm=I=-15:TP=-2,aresample=48000,aformat=channel_layouts=stereo,apad=whole_dur={END},asplit=3[v][k][k2];[1][k]sidechaincompress=threshold=0.12:ratio=1.6:attack=15:release=150[d];[2][k2]sidechaincompress=threshold=0.06:ratio=2:attack=20:release=350[b];[v][d][b]amix=3:normalize=0,alimiter=limit=0.8:level=0[m]",'-map','[m]','-t',E_,'-ar','48000',f'out/{OUT}.wav')
r=subprocess.run(['ffmpeg','-hide_banner','-i',f'out/{OUT}.wav','-af','ebur128=framelog=quiet:peak=true','-f','null','-'],capture_output=True,text=True).stderr
print(OUT,[l.strip() for l in r.split('\n') if 'I:' in l or 'Peak:' in l],'events',len(D['E']))
