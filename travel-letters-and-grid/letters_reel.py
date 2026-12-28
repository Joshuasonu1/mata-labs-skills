import cv2,numpy as np,subprocess,sys
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920; out=sys.argv[1]
ez=lambda p:1-(1-min(max(p,0),1))**3
sm=lambda p:(lambda q:q*q*(3-2*q))(min(max(p,0),1))
class Clip:
    def __init__(s,n,st=0): s.c=cv2.VideoCapture(n+'.mp4'); s.c.set(1,st); s.l=None
    def __call__(s):
        ok,f=s.c.read()
        if ok:s.l=f
        return s.l
def zoom(f,z):
    return cv2.warpAffine(f,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),borderMode=cv2.BORDER_REPLICATE) if abs(z-1)>1e-3 else f
E=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','noise=alls=4:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','18','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
n=[0]
def put(f): E.stdin.write(np.ascontiguousarray(f).tobytes()); n[0]+=1
# --- letters
word='JAPAN'; src=['koi','shibuya_screens','pagoda','jizo','lantern_izakaya']
font=ImageFont.truetype('C:/Windows/Fonts/impact.ttf',100); gap=14
def widths(fs): 
    f=ImageFont.truetype('C:/Windows/Fonts/impact.ttf',fs); return f,[f.getbbox(c) for c in word]
fs=300
while True:
    f,bb=widths(fs+4)
    if sum(b[2]-b[0] for b in bb)+gap*4>960: break
    fs+=4
f,bb=widths(fs); tw=sum(b[2]-b[0] for b in bb)+gap*4; x=(W-tw)//2; cap=f.getbbox('N'); top=H//2-(cap[3]-cap[1])//2-60
masks=[];boxes=[]
for c,b in zip(word,bb):
    m=Image.new('L',(W,H)); ImageDraw.Draw(m).text((x-b[0],top-cap[1]),c,font=f,fill=255); m=np.asarray(m); masks.append(m)
    ys,xs=np.where(m>0); boxes.append((xs.min(),ys.min(),xs.max()+1,ys.max()+1)); x+=b[2]-b[0]+gap
PER=0.4614999999999993; DROP=15.104; B=lambda k:round(k*PER*30)
class Slow:
    def __init__(s,c,r): s.c=c;s.r=r;s.i=0;s.a=c();s.b=c()
    def __call__(s):
        f=(s.i%s.r)/s.r
        if s.i and s.i%s.r==0: s.a=s.b;s.b=s.c()
        s.i+=1
        return s.a if f==0 else cv2.addWeighted(s.a,1-f,s.b,f,0)
clips=[Slow(Clip(s),r) for s,r in zip(src,(2,2,3,2,2))]
def place(img,cx,cy,h):
    w=int(h*W/H); r=cv2.resize(img,(w,int(h)),interpolation=cv2.INTER_AREA if h<H else cv2.INTER_LINEAR); o=np.zeros((H,W,3),np.uint8)
    X=int(cx-w/2);Y=int(cy-h/2); x0,y0=max(X,0),max(Y,0); x1,y1=min(X+w,W),min(Y+int(h),H); o[y0:y1,x0:x1]=r[y0-Y:y1-Y,x0-X:x1-X]; return o
def comp(o,l,m): a=(m.astype(np.float32)/255)[...,None]; return (o*(1-a)+l*a).astype(np.uint8)
b=boxes[2]; ax=b[0]+0.17*(b[2]-b[0]); ay=(b[1]+b[3])/2
Z0=B(14);ZD=(B(16)-Z0)/.74
for i in range(B(16)):
    o=np.zeros((H,W,3),np.uint8); p=sm((i-Z0)/ZD); z=45**p
    M=np.float32([[z,0,ax*(1-z)+(W/2-ax)*p],[0,z,ay*(1-z)+(H/2-ay)*p]])
    for k in range(5):
        s=B(2*k)
        if i<s: continue
        im=clips[k](); r=ez((i-s+1)/12); bx=boxes[k]; cx,cy=(bx[0]+bx[2])/2,(bx[1]+bx[3])/2; hh=(bx[3]-bx[1])*1.55
        if hh*W/H<(bx[2]-bx[0]): hh=(bx[2]-bx[0])*H/W*1.05
        m=masks[k].copy(); cut=int(bx[1]+(bx[3]-bx[1])*r); m[cut:]=0
        if k==2 and p>0: q=sm((i-Z0+1)/9); l=place(im,cx+(W/2-cx)*q,cy+(H/2-cy)*q,hh+(H+4-hh)*q)
        else: l=place(im,cx,cy,hh)
        if p>0:
            m=cv2.warpAffine(m,M,(W,H))
            if k!=2: l=cv2.warpAffine(l,M,(W,H))
        o=comp(o,l,m)
    put(o)
D=16
def cut(c,b0,b1,st=0,punch=.10,push=.04):
    c=c if isinstance(c,Clip) else Clip(c,st); f0,f1=B(D+b0),B(D+b1); assert n[0]==f0,(n[0],f0)
    hits=[B(D+b0+k) for k in range(int(np.ceil(b1-b0)))]
    for f in range(f0,f1):
        h=max(x for x in hits if x<=f); a=punch if h==f0 else punch*.45
        put(zoom(c(),1+a*(1-ez((f-h)/9))+push*(f-f0)/(f1-f0)))
cut(clips[2].c,0,2)
for k,(c,s) in enumerate((('arcade',10),('street',20),('koi',50),('jizo',30),('upsteps',10),('gate',10))): cut(c,2+k,3+k,s)
bg=Clip('oldtown'); P=[('omikuji',0,90,300,430),('hall',5,560,470,400),('river',5,130,1010,430),('door',5,520,1090,420)]
pc=[Clip(a,s) for a,s,*_ in P]; f0,f1=B(D+8),B(D+14)
for f in range(f0,f1):
    i=f-f0; o=zoom(bg(),1+.05*i/(f1-f0)+.08*(1-ez(i/9))); o=(o*(1-0.35*ez(i/12))).astype(np.uint8)
    for k,(a,s,X,Y,w) in enumerate(P):
        t=f-B(D+9+k)
        if t<0: continue
        q=ez((t+1)/6); ww=int(w*(.8+.2*q)); h=int(ww*1.25); im=pc[k](); im=cv2.resize(im[285:1635],(ww,h),interpolation=cv2.INTER_AREA)
        xx=X+(w-ww)//2; yy=Y+(int(w*1.25)-h)//2; sh=o[yy+14:yy+h+14,xx+10:xx+ww+10]; sh[:]=(sh*.55).astype(np.uint8)
        o[yy:yy+h,xx:xx+ww]=im
    put(o)
cut('steps',14,16,20); cut('forest',16,17,20); cut('hall',17,18,45)
for k,(c,s) in enumerate((('redshop',10),('lane',20),('omikuji',40),('takayama_old_street',20))): cut(c,18+k/2,18.5+k/2,s,.06,.02)
cut('lantern_izakaya',20,21,20); cut('shibuya_tower',21,22,35); cut('shibuya_screens',22,23,50); cut('garden',23,24,10)
tor=Clip('torii',45); ft=ImageFont.truetype('C:/Windows/Fonts/impact.ttf',64); m=Image.new('L',(W,H)); d=ImageDraw.Draw(m); t='J A P A N   2 0 2 6'; d.text(((W-d.textlength(t,font=ft))/2,330),t,font=ft,fill=255); tm=np.asarray(m)
f0,f1=B(D+24),B(D+32); ti=B(D+26)
for f in range(f0,f1):
    i=f-f0; o=zoom(tor(),1+.08*(1-ez(i/12))+.05*i/(f1-f0)); a=ez((f-ti+1)/8) if f>=ti else 0
    if a>0: o=comp(o,np.full_like(o,245),(tm*a).astype(np.uint8))
    if f>f1-26: o=(o*(1-(f-f1+26)/25)).clip(0,255).astype(np.uint8)
    put(o)
E.stdin.close(); print(n[0],E.wait())
c=cv2.VideoCapture(out); T=[]
K=[B(0)+3,B(2)+4,B(8)+10,B(13)]+[B(16)-x for x in (20,14,10,7,5,3,1)]+[B(16)]+[B(16+x)+4 for x in (2,3,4,5,6,7,8,9,10,11,12,13.5,14,15,16,17,18,18.5,19,19.5,20,21,22,23,24,26)]
for k in K[:36]:
    c.set(1,k); g=cv2.resize(c.read()[1],(165,293),interpolation=cv2.INTER_AREA); cv2.putText(g,str(k),(4,16),0,.45,(0,255,255),1); T.append(g)
while len(T)<36: T.append(T[-1]*0)
cv2.imwrite('qa.jpg',np.vstack([np.hstack(T[i:i+12]) for i in range(0,36,12)]))
open('sync.txt','w').write(f'{DROP-16*PER} {n[0]/30}')
