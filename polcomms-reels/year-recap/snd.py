import subprocess as sp,numpy as np,wave
X='C:/Users/hello/OneDrive/Desktop/sfx 1/';SR=48000;U=.4;D=7.2;END=25.6
def ld(f,*p):
    b=sp.run(['ffmpeg','-v','error',*p,'-i',f,'-vn','-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout
    return np.frombuffer(b,np.float32).reshape(-1,2).copy()
m=ld('C:/Users/hello/Downloads/Mana Viresh Babu.mp3.mpeg','-ss',str(31.08-D),'-t',str(END))
N=int(END*SR);mix=np.zeros((N,2),np.float32);mix[:len(m)]=m[:N];mix*=.16/np.sqrt((mix[int(10*SR):]**2).mean())
def fx(f):
    a=ld(X+f);e=np.abs(a).max(1);p=e.max();i=int(np.argmax(e>.12*p));return a[max(0,i-240):]/p,(int(e.argmax())-max(0,i-240))/SR
pop=fx('ui-pop-up-2026-12-06-09-35-46-utc/Digital Ui Notification Pop-up.wav');wh=fx('soft-whoosh-2026-11-24-04-06-47-utc/Whooshes EC02_69_2.wav');zw=fx('zoom-whoosh-2026-11-24-07-25-38-utc/Zoom Whoosh.wav')
ris=fx('short-riser-2026-11-24-02-42-45-utc (2)/Short Riser 1.wav');imp=fx('impact-cinematic-2026-12-06-09-50-31-utc/Cinematic Noise Impact.wav');sh=fx('camera-shutter-2026-11-24-08-20-27-utc/Camera Shutter 1.wav')
def put(s,t,g,peak=False,mx=2.5):
    a,pk=s;a=a[:int(mx*SR)].copy();n=min(len(a),2400);a[-n:]*=np.linspace(1,0,n)[:,None];i=int((t-(pk if peak else 0))*SR)
    if i<0:a=a[-i:];i=0
    a=a[:N-i];mix[i:i+len(a)]+=a*g
print('peaks',[round(s[1],2) for s in(pop,wh,zw,ris,imp,sh)],[round(len(s[0])/SR,2) for s in(pop,wh,zw,ris,imp,sh)])
for k in range(4):put(wh,.1+k*4*U,.35,mx=1)
put(ris,D,.5,True,4);put(imp,D,.75)
t=D
from reel import CUT
for f,n,d,z in CUT:
    t=f/30
    if z:
        put(zw,t,.3,True)
        for j in range(4):put(pop,t+U*(j+.5),.42,mx=.6)
    elif d==12 and n[0]=='w' or n=='O':put(sh,t,.3,mx=.5)
    elif n=='E':put(imp,t,.5);put(wh,t+.35,.3,mx=1.2)
mix[-int(.8*SR):]*=np.linspace(1,0,int(.8*SR))[:,None]
w=wave.open('mix0.wav','wb');w.setnchannels(2);w.setsampwidth(2);w.setframerate(SR);p=np.abs(mix).max();w.writeframes((mix/max(1,p)*32000).astype(np.int16).tobytes())
