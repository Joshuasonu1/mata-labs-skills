import sys,subprocess,numpy as np
o,vo=sys.argv[1:3]; L=lambda f,*a:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,*a,'-f','f32le','-ac','1','-ar','48000','-'],capture_output=True).stdout,np.float32)
v,x=L(vo,'-af','loudnorm=I=-15:TP=-2'),L(f'out/{o}_fxL.wav'); db=lambda y:20*np.log10(np.sqrt((y**2).mean())+1e-6); vr=db(v[np.abs(v)>.02])
n=len(x)//4800; e=np.array([db(x[i*4800:(i+1)*4800]) for i in range(n)])-vr; pk=[i for i in range(1,n-1) if e[i]>=e[i-1] and e[i]>e[i+1] and e[i]>-25]
print(o,'peaks',len(pk),'median vs voice',round(float(np.median(e[pk])),1),'range',round(float(np.percentile(e[pk],10)),1),round(float(np.percentile(e[pk],90)),1))
