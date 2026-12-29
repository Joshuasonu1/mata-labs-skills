import subprocess as sp,numpy as np,wave,glob
from reel2 import CUT,END as EF,DROP,PER,TB,B
X='C:/Users/hello/OneDrive/Desktop/sfx 1/';L='C:/Users/hello/OneDrive/Desktop/SFX from Envato (SDOT + DSK)/library/';SR=48000;D=DROP/30;END=EF/30;N=int(END*SR)
def ld(f,*p):
    b=sp.run(['ffmpeg','-v','error',*p,'-i',f,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).copy()
m=ld('C:/Users/hello/Downloads/ReelAudio-67523.mp3','-ss',f'{15.104-D:.3f}','-t',str(END))
mus=np.zeros((N,2),np.float32);mus[:len(m)]=m[:N];mus*=.16/np.sqrt((mus[int(D*SR):]**2).mean());fxb=np.zeros((N,2),np.float32)
def fx(f):
    a=ld(f);e=np.abs(a).max(1);p=e.max();i=max(0,int(np.argmax(e>.06*p))-240);a=a[i:]/p;return a,int(np.abs(a).max(1).argmax())/SR
one=lambda p:glob.glob(p)[0]
pt=X+'book-pages-paper-turn-flick-2026-11-24-03-35-14-utc/Page Turning SFX/'
pg=[fx(pt+f'Page Turn {k}.wav') for k in('01','08','14','03')]
bw=[fx(L+f'16_map/Big Whoosh {k}.wav') for k in(1,3,4)];sw=fx(L+'11_whoosh/Whooshes EC02_69_2.wav')
ris=fx(L+'15_riser/Short Riser 2.wav');bas=fx(L+'14_impact/bass_impact.mp3')
log=[]
def put(nm,s,t,g,peak=True,mx=2.,fo=.25,pre=9):
    a,pk=s;c=0
    if peak and pk>pre:c=int((pk-pre)*SR);pk=pre
    a=a[c:c+int(mx*SR)].copy();n=min(len(a),int(fo*SR));a[-n:]*=np.linspace(1,0,n)[:,None]**2
    if c:q=int(.08*SR);a[:q]*=np.linspace(0,1,q)[:,None]
    i=int((t-(pk if peak else 0))*SR)
    if i<0:a=a[-i:];i=0
    a=a[:N-i];ref=np.sqrt((mus[i:i+len(a)]**2).mean());fxb[i:i+len(a)]+=a*g
    log.append((round(t,2),nm,round(20*np.log10(np.sqrt((a[:int(.4*SR)]**2).mean())*g/ref+1e-6),1)))
print('peaks',[(round(s[1],2),round(len(s[0])/SR,1)) for s in(*pg,*bw,sw,ris,bas)])
for k in range(4):put('soft whoosh',sw,B(k*4)/30+.18,.30+.03*k,mx=1.1)
put('riser',ris,D,.34,mx=4);put('bass hit',bas,D,.62,mx=2.2,fo=1)
j=0
for f,n,d,z in CUT:
    t=f/30
    if z:
        put('deep whoosh',bw[j%3],t,.34,mx=1.3,fo=.6,pre=.35);j+=1
        for q in range(4):put('page flick',pg[q],t+TB[q]*PER+.03,.55,mx=.5,pre=.1)
    elif n=='w1':put('deep whoosh',bw[2],t,.26,mx=1.1,fo=.6,pre=.35)
    elif n=='E':put('bass hit',bas,t,.42,mx=2.5,fo=1.2);put('soft whoosh',sw,t+.5,.24,mx=1.2)
# music dips a little under the two bass hits so they stay clean
g=np.ones(N,np.float32);x=np.arange(N)/SR
for h in(D,CUT[-1][0]/30):g*=1-.22*np.where(x>=h,np.exp(-(x-h)/.25),0)
mix=mus*g[:,None]+fxb;fd=int(.9*SR);mix[-fd:]*=np.linspace(1,0,fd)[:,None]
for l in log:print(l)
w=wave.open('n0.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);p=np.abs(mix).max();w.writeframes((mix/max(1,p)*32000).astype(np.int16).tobytes())
