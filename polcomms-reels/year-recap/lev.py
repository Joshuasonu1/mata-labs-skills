import subprocess as sp,re
def I(f):
    s=sp.run(['ffmpeg','-hide_banner','-nostats','-i',f,'-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr;s=s[s.rindex('Summary'):]
    return float(re.search(r'I:\s+(-?[\d.]+)',s)[1]),float(re.search(r'Peak:\s+(-?[\d.]+)',s)[1])
g=-14-I('n0.wav')[0]
for _ in range(3):
    sp.run(['ffmpeg','-v','error','-y','-i','n0.wav','-af',f'volume={g}dB,alimiter=limit=.82:level=0:attack=3:release=80','-ar','48000','n.wav']);a=I('n.wav');print('gain',round(g,1),a)
    if abs(a[0]+14)<.3:break
    g+=-14-a[0]
