# 2026 photo-filled year recap. python reel.py first last out.mp4 [check]
import cv2,numpy as np,subprocess as sp,sys
from PIL import Image,ImageDraw,ImageFont
from shots import SH
cv2.setNumThreads(2)
W,H=1080,1920;PER=.4615;B=lambda k:round(k*PER*30);DROP=B(16);TB=(.5,1,1.5,2)
FT='C:/Windows/Fonts/BebasNeue Bold.ttf'
import os
if not os.path.exists(FT):FT=os.path.expanduser('~/AppData/Local/Microsoft/Windows/Fonts/BebasNeue Bold.ttf')
ease=lambda x:1-(1-np.clip(x,0,1))**3
# timeline after the drop: (shot,frames,[tiles])
TL=[(n,.5,[]) for n in('s1','u1','u2','s2','u3','u4','s3','u5')]+[('A',4,['z1','z2','z3','z4'])]+[(n,.5,[]) for n in('u6','s4','u7','s5')]+[('B',4,['z5','z6','z7','z8'])]+[('u8',.5,[]),('u9',.5,[])]+[(f'w{i}',.5,[]) for i in range(1,9)]+[('C',4,['p1','p2','p4','p3']),('O',1,[]),('E',8,[])]
CUT=[];bt=16
for n,d,z in TL:CUT.append((B(bt),n,B(bt+d)-B(bt),z));bt+=d
t=B(bt)
END=t
POS=[(60,300),(540,690),(110,1010),(560,1270)]   # tile top-left, 460 wide
def digit(ch):
    im=Image.new('L',(470,800),0);d=ImageDraw.Draw(im);f=ImageFont.truetype(FT,900);b=d.textbbox((0,0),ch,font=f)
    q=Image.new('L',(b[2]-b[0],b[3]-b[1]),0);ImageDraw.Draw(q).text((-b[0],-b[1]),ch,font=f,fill=255)
    return np.asarray(q.resize((470,800),Image.LANCZOS),np.float32)[...,None]/255
DG=[(digit('2'),55,130),(digit('0'),555,130),(digit('2'),55,975),(digit('6'),555,975)]
class V:
    def __init__(s,n):s.c=cv2.VideoCapture(f'c/{n}.mp4');s.i=-1;s.f=None
    def at(s,k):
        while s.i<k:
            ok,f=s.c.read()
            if not ok:break
            s.f=f;s.i+=1
        return s.f
STILL=None
def stills():
    L=[]
    for n in SH:
        f=V(n).at(6);h,w=f.shape[:2]
        # 235x200 cell, cut from the upper-middle where people are
        cw=int(w*.8);chh=int(cw*200/235);y=int(np.clip(h*(.40 if h>w else .36)-chh/2,0,h-chh));x=(w-cw)//2
        L.append(cv2.resize(f[y:y+chh,x:x+cw],(235,200),interpolation=cv2.INTER_AREA))
    return [L[i] for i in np.random.default_rng(5).permutation(len(L))]
def opening(i):
    global STILL
    if STILL is None:STILL=stills()
    f=np.zeros((H,W,3),np.float32);b=next(q for q in range(40,-1,-1) if B(q)<=i)
    z=1+.05*i/DROP
    for k,(m,x,y) in enumerate(DG):
        t0=B(k*4)+(3 if k==0 else 0)
        if i<t0:continue
        box=np.zeros((800,470,3),np.float32)
        for c in range(8):
            r,q=divmod(c,2);a=float(ease((i-t0-c*3)/9))
            if a<=0:continue
            # one cell of each digit changes on every beat, faster just before the drop
            n=k*8+c
            step=(i-B(14))//7 if i>=B(14) else -1
            sw=(max(0,b-k*4)+7-c)//4 if step<0 else 40+step*3+c
            im=STILL[(n+sw*13)%len(STILL)]
            hh=int(200*a);box[r*200:r*200+hh,q*235:q*235+235]=im[:hh]
        f[y:y+800,x:x+470]=box*m
    M=cv2.getRotationMatrix2D((W/2,H/2),0,z);return cv2.warpAffine(f,M,(W,H))
vg=1-.28*np.clip((np.hypot((np.arange(W)[None]-W/2)/W,(np.arange(H)[:,None]-H/2)/H)-.3)/.45,0,1)[...,None].astype(np.float32)
def text():
    im=Image.new('RGBA',(W,H));d=ImageDraw.Draw(im)
    def c(s,y,z,col):
        f=ImageFont.truetype(FT,z);w=d.textlength(s,font=f);d.text(((W-w)/2,y),s,font=f,fill=col)
    c('VYRICHERLA',1150,92,(255,255,255));c('VIRESH',1225,220,(255,213,30));c('CHANDRA DEV',1422,92,(255,255,255))
    return np.asarray(im,np.float32)
TX=text();O={}
import json;CAP=json.load(open('cap.json'))
def get(n):
    if n not in O:
        for k in list(O):
            if len(O)>6:del O[k]
        O[n]=V(n)
    return O[n]
def frame(i):
    if i<DROP:return opening(i)
    s,n,d,z=[c for c in CUT if c[0]<=i][-1];k=i-s
    f=get(n).at(int(k*{'A':54/60,'C':41/60}.get(n,1)) if n!='w1' else 14+int(k*16/12)).astype(np.float32)
    zm=1+(.10*(1-float(ease(k/7))) if d<=30 else 0)+.0006*k
    f=cv2.warpAffine(f,cv2.getRotationMatrix2D((W/2,H*.42),0,zm),(W,H))*vg
    for j,q in enumerate(z):
        tb=round(TB[j]*PER*30);kk=k-tb
        if kk<0:continue
        a=float(ease((kk+1)/5));im=get(q).at(8+int(kk*min(1,(CAP[q]-9)/max(1,d-tb))))[14:-2,13:-13];w=int(460*(.72+.28*a));h=int(w*500/480)
        x,y=POS[j];x+=(460-w)//2;y+=(479-h)//2
        im=cv2.resize(im,(w,h),interpolation=cv2.INTER_AREA).astype(np.float32)
        f[y+14:y+h+14,x+10:x+w+10]*=.55;f[y:y+h,x:x+w]=im
    if n=='E':
        g=float(ease((k-10)/20));yy=np.clip((np.arange(H)-900)/500,0,1)[:,None,None]
        f*=1-.72*g*yy.astype(np.float32);al=TX[...,3:]/255*g;sh=int(24*(1-g))
        T=np.roll(TX,sh,0);al=np.roll(al,sh,0);f=f*(1-al)+T[...,2::-1]*al
        if k>d-20:f*=max(0,(d-k)/20)
    if i-DROP<5:f=f+(255-f)*(.55*(1-(i-DROP)/5))
    return f
if __name__=='__main__':
    a,b,out=int(sys.argv[1]),min(int(sys.argv[2]),END),sys.argv[3]
    if len(sys.argv)>4:
        T=[20,45,90,130,180,205,214]+[c[0]+min(c[2]-2,54 if c[2]>30 else 4) for c in CUT];T.append(END-60);R=[]
        for i in T:
            q=cv2.resize(np.clip(frame(i),0,255).astype(np.uint8),(180,320),interpolation=cv2.INTER_AREA);cv2.putText(q,f'{i/30:.1f}',(4,14),0,.45,(0,255,255),1);R.append(q)
        while len(R)%12:R.append(R[0]*0)
        cv2.imwrite(out,np.vstack([np.hstack(R[j:j+12]) for j in range(0,len(R),12)]));print(END,END/30);sys.exit()
    E=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-c:v','libx264','-threads','4','-preset','veryfast','-crf','16','-pix_fmt','yuv420p',out],stdin=sp.PIPE)
    for i in range(a,b):E.stdin.write(np.clip(frame(i),0,255).astype(np.uint8).tobytes())
    E.stdin.close();print(out,E.wait(),b-a)
