import subprocess,sys,numpy as np,cv2
cv2.setNumThreads(3)
W,H,N,C,R=1080,1350,300,30,36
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
ease=lambda p:1-(1-np.clip(p,0,1))**3
blob=cv2.resize(rng.random((10,8)).astype(np.float32),(C,R),interpolation=cv2.INTER_CUBIC); blob=(blob-blob.min())/np.ptp(blob)
mix=lambda r:np.clip(0.6*r+0.4*blob,0,1)
thr=mix(rng.random((R,C))); prev=np.zeros((R,C),bool); fl=np.zeros((R,C),np.float32)
warm=np.array([200,232,255],np.float32)
def line(f,sl,tip):
    s=f[sl].astype(np.float32)*0.38
    f[sl]=np.clip(s+(warm*0.95-s)*tip,0,255).astype(np.uint8)
A,B=frames(a),frames(b) if b!='-' else None
for i in range(N):
    t=i/30; f=push(next(A),i)
    if B is not None:
        nb=next(B)
        if t>=5.9:
            g=cv2.resize(nb,(W,H))
            if i%4==0:
                m=rng.random((R,C))<0.28; thr=np.where(m,mix(rng.random((R,C))),thr)
            r=ease((t-5.9)/2.4); col=(np.arange(C)+.5)/C
            p=np.clip((col-(1-0.78*r))/0.62,0,1)**1.2*1.08*r
            on=thr<p[None]
            fl=np.where(on!=prev,1.0,fl*0.72).astype(np.float32); prev=on
            M=on[ri][:,ci]; f[M]=g[M]
            q=(fl*0.55*(p[None]>0.0))[ri][:,ci]; k=q>0.02
            v=f[k].astype(np.float32); f[k]=np.clip(v+(warm-v)*q[k][:,None],0,255).astype(np.uint8)
        for j,x in enumerate(xs):
            u=(t-2.5-0.024*j)/1.0; h=int(H*ease(u))
            if h>0:
                tip=np.clip(1-(h-np.arange(h))/190,0,1)**2*(1 if u<1 else max(0,1-(u-1)*4))
                line(f,(slice(0,h),slice(x-1,x+1)),tip[:,None,None])
        for j,y in enumerate(ys):
            u=(t-4.25-0.018*j)/0.9; w=int(W*ease(u))
            if w>0:
                tip=np.clip(1-np.arange(w)/190,0,1)**2*(1 if u<1 else max(0,1-(u-1)*4))
                line(f,(slice(y-1,y+1),slice(W-w,W)),tip[None,:,None])
    E.stdin.write(f.tobytes())
E.stdin.close(); print(out,E.wait())
