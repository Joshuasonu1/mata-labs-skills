import numpy as np,scipy.io.wavfile as w,scipy.signal as S,sys
sr,x=w.read(sys.argv[1]); x=x/32768.; b=S.butter(4,150,'low',fs=sr,output='sos'); e=np.abs(S.sosfiltfilt(b,x)); e=np.sqrt(S.sosfiltfilt(S.butter(2,30,'low',fs=sr,output='sos'),e**2).clip(0))
d=np.maximum(0,np.gradient(e)); 
lo,hi=float(sys.argv[2]),float(sys.argv[3]); best=(0,)
for per in np.arange(.455,.468,.0001):
    for off in np.arange(0,per,.004):
        t=np.arange(lo+off,hi,per); s=d[(t*sr).astype(int)].mean()
        if s>best[0]: best=(s,per,lo+off)
print(best[1],best[2],60/best[1])
