import json,os,subprocess,cv2,numpy as np
D="C:/Users/hello/OneDrive/Desktop/"
R=[r["path"] for r in json.load(open("inv.json")) if not os.path.basename(r["path"]).startswith("._") and not r["path"].endswith("LRF")]
def src(c):
    if c[0]=="I": return D+next(p for p in R if "/VID_" in p and p.endswith(f"_{c[1:]}.insv"))
    return D+next(p for p in R if p.endswith(f"_{c[1:]}_D.MP4"))
EQ="split[a][b];[a]crop=iw/2:ih:0:0,transpose=1[l];[b]crop=iw/2:ih:iw/2:0,transpose=2[r];[l][r]hstack,v360=dfisheye:equirect:ih_fov=204:iv_fov=204"
def frames(c,t,d,w,fps=30):
    """equirect frames (w x w/2) as a generator"""
    p=subprocess.Popen(["ffmpeg","-v","error","-ss",str(t),"-t",str(d+.2),"-i",src(c),"-filter_complex",f"{EQ}:w={w}:h={w//2},fps={fps}","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
    n=w*w//2*3
    while True:
        b=p.stdout.read(n)
        if len(b)<n: break
        yield np.frombuffer(b,np.uint8).reshape(w//2,w,3)
def flat(E,yaw,pitch,roll,hfov,W=1080,H=1920,interp=cv2.INTER_CUBIC):
    f=W/2/np.tan(np.radians(hfov/2)); x,y=np.meshgrid((np.arange(W)-W/2+.5).astype(np.float32),(np.arange(H)-H/2+.5).astype(np.float32))
    f=np.float32(f); yaw,pitch,roll=map(float,(yaw,pitch,roll)); r=np.radians(roll); x,y=x*np.cos(r)-y*np.sin(r),x*np.sin(r)+y*np.cos(r)
    p=np.radians(pitch); z=np.full_like(x,f); y2=y*np.cos(p)-z*np.sin(p); z2=y*np.sin(p)+z*np.cos(p)
    lon=np.arctan2(x,z2)+np.radians(yaw); lat=np.arctan2(-y2,np.hypot(x,z2)); h,w=E.shape[:2]
    mx=((lon/(2*np.pi)+.5)%1*w-.5).astype(np.float32); my=((.5-lat/np.pi)*h-.5).astype(np.float32)
    return cv2.remap(E,mx,my,interp,borderMode=cv2.BORDER_WRAP)
