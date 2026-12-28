import subprocess,sys,numpy as np,cv2
cv2.setNumThreads(3)
W,H,N,C,R=1080,1350,300,30,37
a,b,out,seed=sys.argv[1],sys.argv[2],sys.argv[3],int(sys.argv[4])
def frames(n):
    c=cv2.VideoCapture(n+'.mp4'); last=None
    while True:
        ok,f=c.read()
        if ok:last=f
        yield last
def push(f,i,d=1):
    p=i/(N-1); p=p*p*(3-2*p); w=1188-108*p; h=w*1.25
    x0=(1188-w)/2; y0=(1486-h)/2; s=W/w
    return cv2.warpAffine(f,np.float32([[s,0,-x0*s],[0,s,-y0*s]]),(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
E=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','noise=alls=5:allf=t,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','fast','-crf','18','-threads','4','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out],stdin=subprocess.PIPE)
rng=np.random.default_rng(seed)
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
ease=lambda p:1-(1-np.clip(p,0,1))**3
blob=cv2.resize(rng.random((10,8)).astype(np.float32),(C,R),interpolation=cv2.INTER_CUBIC); blob=(blob-blob.min())/np.ptp(blob)
mix=lambda r:np.clip(0.6*r+0.4*blob,0,1)
thr=mix(rng.random((R,C))); prev=np.zeros((R,C),bool); fl=np.zeros((R,C),np.float32)
warm=np.array([200,232,255],np.float32)
q_=np.random.default_rng(500+seed);N1,N2=noise(q_,4,5),noise(q_,5,7)
A,B=frames(a),frames(b) if b!='-' else None
for i in range(N):
    t=i/30; f=push(next(A),i)
    if B is not None:
        nb=next(B)
        if t>=5.9:
            g=cv2.resize(nb,(W,H))
            if i%4==0:
                m=rng.random((R,C))<0.28; thr=np.where(m,mix(rng.random((R,C))),thr)
            r=float(np.clip((t-5.9)/3.7,0,1))**1.35; col=(np.arange(C)+.5)/C
            p=np.clip((col-(1-0.78*r))/0.62,0,1)**1.2*1.08*r
            on=thr<p[None]
            fl=np.where(on!=prev,1.0,fl*0.78).astype(np.float32); prev=on
            M=on[ri][:,ci]; f[M]=g[M]
            q=(fl*0.36*(p[None]>0.0))[ri][:,ci]; k=q>0.02
            v=f[k].astype(np.float32); f[k]=np.clip(v+(warm-v)*q[k][:,None],0,255).astype(np.uint8)
        f=lines(f,float(sm((t-2.3)/3.6)),0,t,N1,N2)
    E.stdin.write(f.tobytes())
E.stdin.close(); print(out,E.wait())
