import sys; from eq import *; from shots import T
ENC=["-c:v","libx264","-crf","14","-preset","veryfast","-threads","4","-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-color_range","tv"]
def g(x,s):
    r=int(3*s); k=np.exp(-.5*(np.arange(-r,r+1)/s)**2); k/=k.sum(); return np.convolve(np.pad(x,r,mode="edge"),k,"valid")
def go(s):
    n,c,t,N=s[:4]; o=f"v/{n}.mp4"
    if c[0]=="O":
        subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",src(c),"-vf","fps=30,scale=1080:1920:flags=lanczos,eq=contrast=1.03:saturation=1.04,setsar=1","-frames:v",str(N),"-an",*ENC,o]); return
    _,_,_,_,K,pi,ro,fov,gam=s; tt=np.arange(N)/30; yaw=np.interp(tt,[k[0] for k in K],[k[1] for k in K])
    low=[]
    for i,E in enumerate(frames(c,t,N/30,1280)):
        if i>=N: break
        low.append(cv2.cvtColor(flat(E,yaw[i],pi,ro,fov,270,480,cv2.INTER_LINEAR),cv2.COLOR_BGR2GRAY))
    d=[(0,0,0)]
    for a,b in zip(low,low[1:]):
        p=cv2.goodFeaturesToTrack(a,300,.01,6); q,st,_=cv2.calcOpticalFlowPyrLK(a,b,p,None); k=st.ravel()==1; M,_=cv2.estimateAffinePartial2D(p[k],q[k],ransacReprojThreshold=1.5)
        if M is None: d.append((0,0,0)); continue
        an=np.arctan2(M[1,0],M[0,0]); cx=M@np.array([135,240,1]); d.append((cx[0]-135,cx[1]-240,an))
    P=np.cumsum(d,0); P=np.vstack([P,np.repeat(P[-1:],N-len(P),0)]) if len(P)<N else P
    C=np.stack([P[:,i]-g(P[:,i],14) for i in range(3)],1); px=np.degrees(1/(135/np.tan(np.radians(fov/2))))
    lut=((np.arange(256)/255)**(1/gam)*255).astype(np.uint8)
    e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","eq=contrast=1.03:saturation=1.04,unsharp=5:5:0.35,scale=out_color_matrix=bt709:out_range=tv",*ENC,o],stdin=subprocess.PIPE)
    i=0
    for E in frames(c,t,N/30,3840):
        if i>=N: break
        F=cv2.LUT(flat(E,yaw[i]+C[i,0]*px,pi-C[i,1]*px,ro+np.degrees(C[i,2]),fov),lut); e.stdin.write(F.tobytes()); i+=1
    while i<N: e.stdin.write(F.tobytes()); i+=1
    e.stdin.close(); e.wait(); print(n,"jit px(1080)",np.round(np.abs(np.diff(P,axis=0)).mean(0)[:2]*4,1),flush=True)
for s in T:
    if s[0] in sys.argv[1].split(","): go(s)
