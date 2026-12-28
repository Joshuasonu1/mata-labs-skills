# python grid_reel.py <first transition> <last transition> <out> [check]   transitions 0..n-2, last part also holds the final shot
import cv2,numpy as np,subprocess,sys
cv2.setNumThreads(3)
W,H,C,R=1080,1920,30,53; n=15; FPS=30
# per transition (frames): clean, lines fade in, flicker
TR=[(48,84,63)]+[(24,52,44)]*(n-2)
OUT=26; TAIL=135      # lines dissolve after flicker; final hold
DIR=['r','l','b','c','r','l','c','r','t','l','r','b','l','r']
a0,a1,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; chk=len(sys.argv)>4
xs=np.round(np.arange(1,C)*W/C).astype(int); ys=np.round(np.arange(1,R)*H/R).astype(int)
ci=np.arange(W)*C//W; ri=np.arange(H)*R//H
core=np.zeros((H,W),np.float32)
for x in xs:core[:,x-1:x+1]=1
for y in ys:core[y-1:y+1,:]=1
glow=cv2.GaussianBlur(core,(0,0),4.5); glow/=glow.max(); edge=cv2.GaussianBlur(core,(0,0),1.1); edge/=edge.max()
shift=lambda g,d:cv2.warpAffine(g,np.float32([[1,0,d],[0,1,d*.4]]),(W,H))
# TV fringe: blue / green / red copies of the line sit slightly apart
RGB=np.dstack([shift(edge,-2.6),edge,shift(edge,2.6)])*np.float32([1.0,.86,.95])+glow[...,None]*np.float32([.34,.26,.22])
scan=(np.arange(H)%4<2).astype(np.float32)[:,None]
yy=np.linspace(0,1,H,dtype=np.float32)[:,None]; sm=lambda p:np.clip(p,0,1)**2*(3-2*np.clip(p,0,1))
def noise(rng,w,h):
    b=cv2.resize(rng.random((h,w)).astype(np.float32),(W//8,H//8),interpolation=cv2.INTER_CUBIC);return (b-b.min())/np.ptp(b)
class Rd:
    def __init__(s,k):s.c=cv2.VideoCapture(f's2/{k+1:02d}.mp4');s.l=None
    def __next__(s):
        ok,f=s.c.read();s.l=f if ok else s.l;return s.l
def lines(f,A,g,t,N1,N2):
    """A 0..1 how present the lines are, t seconds"""
    if A<=.004:return f
    # soft patches decide where lines surface first; a slow bright band rolls down like an old TV
    k=.5+.5*np.sin(t*.9); field=N1*(1-k)+N2*k
    loc=np.clip((A*1.75-field*.95)/.8,0,1); loc=cv2.resize(loc*loc*(3-2*loc),(W,H),interpolation=cv2.INTER_LINEAR)
    band=np.exp(-(((yy-(t*.23)%1.3+.15)/.10)**2)); lum=(.50+.62*band)*(1+.05*np.sin(t*41)+.04*np.sin(t*67))
    m=(loc*lum)[...,None]*A**.6
    x=f.astype(np.float32); y=x*(1-.30*(core*loc*A**.6)[...,None])          # dark core keeps it visible on sky
    y+=RGB*m*(np.float32([255,236,214])-y*.55)*.44
    y*=1-(.045*A*scan*(.4+band))[...,None]                                     # faint scan lines
    return np.clip(y,0,255).astype(np.uint8)
def push(f,u,z0=1.0,z1=1.05):
    z=z0+(z1-z0)*u;return cv2.warpAffine(f,np.float32([[z,0,W/2*(1-z)],[0,z,H/2*(1-z)]]),(W,H),flags=cv2.INTER_LINEAR)
starts=[0]
for c,l,k in TR:starts.append(starts[-1]+c+l+k)
if a0==0:pass
if not chk:P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','noise=alls=4:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','18','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',out],stdin=subprocess.PIPE)
warm=np.array([235,240,255],np.float32); cc,rr=np.meshgrid((np.arange(C)+.5)/C,(np.arange(R)+.5)/R)
def fields(k):
    q=np.random.default_rng(100+k);return noise(q,4,6),noise(q,5,8)
keep=[]
for k in range(a0,a1+1):
    c,l,fk=TR[k]; T0=starts[k]; A=Rd(k); pk=TR[k-1][2] if k else 0
    for _ in range(pk):next(A)                       # already seen during previous flicker
    La=pk+c+l+fk; Bv=Rd(k+1); Lb=fk+(sum(TR[k+1]) if k+1<len(TR) else TAIL)
    rng=np.random.default_rng(k); N1,N2=fields(k); O1,O2=fields(k-1) if k else (N1,N2)
    d={'r':1-cc,'l':cc,'c':np.hypot(cc-.5,(rr-.5)*1.3)/.8,'b':1-rr,'t':rr}[DIR[k]]
    bl=cv2.resize(rng.random((9,7)),(C,R),interpolation=cv2.INTER_CUBIC);bl=(bl-bl.min())/np.ptp(bl)
    thr=.6*rng.random((R,C))+.4*bl; prev=np.zeros((R,C),bool); fl=np.zeros((R,C),np.float32)
    for i in range(c+l+fk):
        F=T0+i; t=F/FPS; f=push(next(A),(pk+i)/La)
        if i>=c+l:
            u=(i-c-l)/(fk-1); g=push(next(Bv),(i-c-l)/Lb)
            if i%5==0:
                m=rng.random((R,C))<.22*(1-u); thr=np.where(m,.6*rng.random((R,C))+.4*bl,thr)
            r=u**1.7                                   # first squares are rare, then it spreads
            p=r*(2.0-.0)-d*.92+ .03*(u>.02); p=np.clip(p,0.02*min(1,u*8),1.05); on=thr<p
            if u>=.985:on[:]=True
            fl=np.where(on!=prev,1.,fl*.74).astype(np.float32); prev=on.copy()
            M=on[ri][:,ci]; f[M]=g[M]; q=(fl*.34)[ri][:,ci]; z=q>.02; v=f[z].astype(np.float32); f[z]=np.clip(v+(warm-v)*q[z][:,None],0,255).astype(np.uint8)
        a=float(sm((i-c)/(l*1.12))) if i>=c else 0.
        if k and i<OUT:f=lines(f,float(1-sm(i/OUT)),0,t,O1,O2)
        if a>0:f=lines(f,a,0,t,N1,N2)
        if chk:
            if i in (c-1,c+l//4,c+l//2,c+3*l//4,c+l,c+l+fk//4,c+l+fk//2,c+l+3*fk//4,c+l+fk-1):keep.append(f.copy())
        else:P.stdin.write(f.tobytes())
    if k==len(TR)-1:
        for i in range(TAIL):
            f=push(next(Bv),(fk+i)/Lb)
            if i<OUT:f=lines(f,float(1-sm(i/OUT)),0,(starts[-1]+i)/FPS,N1,N2)
            f=(f*min(1,(TAIL-1-i)/14)).astype(np.uint8)
            if not chk:P.stdin.write(f.tobytes())
if chk:
    cv2.imwrite(out,np.vstack([np.hstack([cv2.resize(x,(324,576),interpolation=cv2.INTER_AREA) for x in keep[i:i+5]]+[np.zeros((576,324,3),np.uint8)]*(5-len(keep[i:i+5]))) for i in range(0,len(keep),5)]))
    cv2.imwrite('crop.png',np.hstack([keep[2][500:1000,100:640],keep[4][500:1000,100:640]]))
else:P.stdin.close();P.wait()
print(out,'total frames',starts[-1]+TAIL,'=',(starts[-1]+TAIL)/30)
