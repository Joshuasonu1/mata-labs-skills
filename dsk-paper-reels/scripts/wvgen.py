import sys,json,subprocess,numpy as np
v,o=sys.argv[1:3]; a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',v,'-ar','24000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)
n=int(len(a)/800); e=np.geomspace(110,6000,25); fr=np.fft.rfftfreq(1600,1/24000); W=[]
for i in range(n):
    s=a[max(0,i*800-400):][:1600]; s=np.pad(s,(0,1600-len(s))); m=np.abs(np.fft.rfft(s*np.hanning(1600)))
    W.append([m[(fr>=x)&(fr<max(y,x+16))].max(initial=0) for x,y in zip(e,e[1:])])
W=np.array(W); W=W/np.maximum(np.percentile(W,97,axis=0),1e-6); W=np.clip(W,0,1)**.55
for i in range(1,n): W[i]=np.maximum(W[i],W[i-1]*.72)
open(o,'w').write('window.WAVE='+json.dumps(np.round(W,2).tolist()))
