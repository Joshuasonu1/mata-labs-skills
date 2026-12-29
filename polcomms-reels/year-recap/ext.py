import subprocess as sp,os
from shots import SH
for n,(f,t,d,c,o) in SH.items():
    p=f'c/{n}.mp4'
    if os.path.exists(p):continue
    r=sp.run(['ffmpeg','-v','error','-y','-ss',str(t),'-threads','2','-i',f,'-an','-vf',f'crop={c},scale={o}:flags=lanczos,unsharp=5:5:0.4,fps=30,setsar=1','-frames:v',str(d),'-c:v','libx264','-threads','2','-preset','ultrafast','-crf','14','-pix_fmt','yuv420p','c/_t.mp4'],capture_output=True,text=True)
    print(n,r.returncode,r.stderr[:150],flush=True)
    if r.returncode==0:os.replace('c/_t.mp4',p)
