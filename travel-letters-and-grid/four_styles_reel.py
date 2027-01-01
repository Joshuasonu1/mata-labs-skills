import cv2,numpy as np,subprocess,sys,wave
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
import shots; from eq import src
U="C:/Users/hello/AppData/Local/Microsoft/Windows/Fonts/"; WF="C:/Windows/Fonts/"
GAR=WF+"GARAIT.TTF"; OCR=WF+"OCRAEXT.TTF"; JP=WF+"YuGothB.ttc"; BEB=U+"BebasNeue-Regular.ttf"; POP=U+"Poppins-Medium.ttf"; MARK=U+"PermanentMarker-Regular.ttf"; SAT=U+"Satisfy-Regular.ttf"
W,H=1080,1920; rng=np.random.default_rng(7)
META={s[0]:s for s in shots.T}
_cache={}
def clip(n):
    if n not in _cache:
        if len(_cache)>2: _cache.pop(next(iter(_cache)))
        c=cv2.VideoCapture(f"v/{n}.mp4"); L=[]
        while True:
            r,f=c.read()
            if not r: break
            L.append(f)
        _cache[n]=L
    return _cache[n]
def fr(n,i): L=clip(n); return L[min(i,len(L)-1)]
ez=lambda x:1-(1-np.clip(x,0,1))**3
def curve(pts): x,y=zip(*pts); return np.clip(np.interp(np.arange(256),x,y),0,255).astype(np.uint8)
def grade(f,lut,sat):
    f=cv2.LUT(f,lut); k=np.array([[.114,.587,.299]]*3)*(1-sat)+np.eye(3)*sat; return cv2.transform(f,k)
mk=lambda b,g,r:np.stack([curve(b),curve(g),curve(r)],1)[None].astype(np.uint8)
LA=mk([(0,26),(70,70),(180,165),(255,222)],[(0,20),(70,70),(180,184),(255,243)],[(0,18),(70,76),(180,200),(255,254)])
LB=mk([(0,14),(60,70),(140,134),(255,216)],[(0,6),(60,56),(140,142),(255,240)],[(0,0),(60,46),(140,154),(255,255)])
LC=mk([(0,0),(55,38),(128,130),(200,214),(255,255)],[(0,0),(55,38),(128,130),(200,214),(255,255)],[(0,0),(55,40),(128,136),(200,220),(255,255)])
LD=mk([(0,12),(70,82),(160,176),(255,246)],[(0,10),(70,84),(160,180),(255,250)],[(0,12),(70,88),(160,184),(255,253)])
GR=[cv2.resize(rng.normal(0,1,(H*2//3,W*2//3)).astype(np.float32),(W,H)) for _ in range(5)]
yy,xx=np.mgrid[0:H,0:W].astype(np.float32); VG=np.clip(1-.34*(((xx-W/2)/(W*.75))**2+((yy-H/2)/(H*.72))**2),0,1)[...,None]
def grain(f,i,a): return np.clip(f.astype(np.float32)+GR[i//2%5][...,None]*a,0,255).astype(np.uint8)
def halo(f,a=.35):
    s=cv2.resize(f,(135,240)); m=np.clip(s.astype(np.float32)-190,0,65)*3; m=cv2.GaussianBlur(m,(0,0),5)*np.array([.25,.55,1]); return np.clip(f+cv2.resize(m.astype(np.float32),(W,H))*a,0,255).astype(np.uint8)
def zoom(f,z,dx=0,dy=0,rot=0): M=cv2.getRotationMatrix2D((W/2,H/2),rot,z); M[:,2]+=(dx,dy); return cv2.warpAffine(f,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
@lru_cache(300)
def text(t,font,size,col,track=0,shadow=0,stroke=0):
    F=ImageFont.truetype(font,size); d=ImageDraw.Draw(Image.new("L",(1,1))); w=int(sum(d.textlength(c,font=F)+track for c in t)) if track else int(d.textlength(t,font=F)); p=60
    im=Image.new("RGBA",(w+2*p,int(size*1.6)+2*p),(0,0,0,0)); a=ImageDraw.Draw(im)
    def put(D,c):
        if track:
            x=p
            for ch in t: D.text((x,p),ch,font=F,fill=c,stroke_width=stroke,stroke_fill=c); x+=d.textlength(ch,font=F)+track
        else: D.text((p,p),t,font=F,fill=c,stroke_width=stroke,stroke_fill=c)
    put(a,col+(255,))
    if shadow:
        s=Image.new("RGBA",im.size,(0,0,0,0)); put(ImageDraw.Draw(s),(0,0,0,shadow)); s=s.filter(ImageFilter.GaussianBlur(10)); im=Image.alpha_composite(Image.alpha_composite(s,s),im)
    b=im.getbbox(); im=im.crop(b); return np.array(im)[:,:,[2,1,0,3]]
def put(f,t,cx,cy,al=1.,anchor="c"):
    h,w=t.shape[:2]; x=int(cx-(w/2 if anchor=="c" else 0 if anchor=="l" else w)); y=int(cy-h/2)
    x0,y0,x1,y1=max(x,0),max(y,0),min(x+w,W),min(y+h,H)
    if x1<=x0 or y1<=y0 or al<=0: return f
    s=t[y0-y:y1-y,x0-x:x1-x]; a=s[...,3:]/255.*al; f[y0:y1,x0:x1]=(f[y0:y1,x0:x1]*(1-a)+s[...,:3]*a).astype(np.uint8); return f
def sc(t,z): return cv2.resize(t,None,fx=z,fy=z,interpolation=cv2.INTER_AREA if z<1 else cv2.INTER_LINEAR)
WHT=(255,255,255); HOOK="What Japan taught me"
# timeline rows: shot, length, offset, group key
G={"A":("8 MAY","Asakusa","浅草"),"S":("9 MAY","Shibuya","渋谷"),"J":("12 MAY","Japan","日本"),"T":("14 MAY","Takayama","高山"),"L":("18 MAY","Japan","日本"),"H":None,"E":None}
TL={"1":[("01s",60,0,"H"),("03",54,0,"A"),("04",54,0,"A"),("05",54,0,"S"),("21",48,0,"S"),("07",45,0,"S"),("08",30,0,"J"),("09",54,0,"T"),("22",50,8,"T"),("11",54,0,"T"),("12",54,0,"T"),("13",54,0,"T"),("14",57,0,"T"),("10",42,0,"T"),("15",54,0,"L"),("16",120,0,"E")],
"2":[("01s",60,0,"H"),("04",60,0,"A"),("05",54,0,"S"),("23",54,0,"S"),("08",30,0,"J"),("10",60,0,"T"),("11",60,0,"T"),("27",54,0,"T"),("13",60,0,"T"),("28",60,0,"T"),("24",54,0,"T"),("15",60,0,"L"),("16",120,0,"E")],
"3":[("01s",60,0,"H"),("03",26,0,"A"),("04",26,20,"A"),("05",26,24,"S"),("06",24,0,"S"),("07",24,0,"S"),("08",26,0,"J"),("09",28,0,"T"),("22",24,20,"T"),("TRI",54,0,"T"),("12",28,10,"T"),("13",24,20,"T"),("14",26,10,"T"),("15",36,0,"L"),("16",78,10,"E")],
"4":[("01s",60,0,"H"),("03",54,0,"A"),("05",54,0,"S"),("21",48,0,"S"),("08",36,0,"J"),("09",54,0,"T"),("22",50,8,"T"),("12",54,0,"T"),("13",50,0,"T"),("14",54,0,"T"),("15",54,0,"L"),("16",120,0,"E")]}
Y0={"01s":230,"01":230,"08":430,"09":0,"16":430,"05":130,"07":100,"10":430,"11":250,"12":330,"15":420,"22":330,"21":330,"26":250,"23":300,"28":330}
def locate(st,i):
    p=0
    for k,(n,L,o,g) in enumerate(TL[st]):
        if i<p+L: return k,n,i-p,L,o,g
        p+=L
def gstart(st,k):
    g=TL[st][k][3]; j=k
    while j and TL[st][j-1][3]==g: j-=1
    return sum(r[1] for r in TL[st][j:k])
def leak(f,t,side):
    a=np.sin(np.pi*np.clip(t,0,1))*.85; gx=np.clip(1-np.abs(xx/W-(t*1.4-.2 if side else 1.2-t*1.4))*1.7,0,1)*(.65+.35*np.sin(yy/H*5+t*3)); g=(gx*a)[...,None]*np.array([40,120,255],np.float32); return (255-(255-f.astype(np.float32))*(255-g)/255).astype(np.uint8)
def s1(i):  # film diary
    k,n,j,L,o,g=locate("1",i); f=zoom(fr(n,j+o),1.03+.02*j/L,1.5*np.sin(i*.9),1.8*np.sin(i*1.3+1)); f=halo(grade(f,LA,.95)); f=(f*VG).astype(np.uint8); q=gstart("1",k)+j
    if q<9 and g!="H": f=leak(f,(q+2)/11,k%2)
    f=grain(f,i,7)
    if g in("H","E"):
        a,b=("What Japan","taught me") if g=="H" else ("More from","Japan soon"); al=1 if g=="H" else ez((q-12)/14)
        y=1270 if g=="H" else 330; put(f,text(a,GAR,178,WHT,0,170),540,y,al); put(f,text(b,GAR,178,WHT,0,170),540,y+155,al)
    else:
        d,p,_=G[g]; z=ez(q/12)*(1 if q<78 else max(0,1-(q-78)/10)); put(f,text(p,GAR,215,WHT,0,170),540,1390+int(18*(1-ez(q/12))),z)
    d={"H":"9 MAY","E":"14 MAY"}.get(g) or G[g][0]; dd="'26  05  %02d"%int(d.split()[0]); put(f,text(dd,OCR,54,(255,150,50),0,220),965,1560,.95,"r"); return f
SUB={"H":(HOOK,"日本が教えてくれたこと"),"A":("First stop, Asakusa.","はじまりは、浅草。"),"S":("Shibuya never slows down.","渋谷は眠らない。"),"J":("A slow afternoon.","ゆっくりした午後。"),"T":("Then Takayama went quiet.","静かな高山。"),"L":("A street lit by lanterns.","灯りの通り。"),"E":("More from Japan soon.","日本の旅、つづく。")}
T2={"27":("Water over stones.","川のせせらぎ。"),"13":("Koi in the shade.","木かげの鯉。"),"28":("Up to the shrine.","神社へ。"),"24":("Wishes tied to a rope.","結ばれたおみくじ。"),"11":("Old wooden streets.","古い町並み。")}
YEL=(255,214,64)
def s2(i):  # cinema
    def img(k,j):
        n,L,o,g=TL["2"][k]; f=zoom(fr(n,max(j,0)+o),1.02+.055*(j+8)/L); y=Y0.get(n,290); return f[y:y+1350].copy()
    k,n,j,L,o,g=locate("2",i); f=img(k,j); R=TL["2"]
    if k+1<len(R) and j>=L-7: a=(j-L+8)/8; f=cv2.addWeighted(img(k+1,0),a,f,1-a,0) if a<1 else img(k+1,0)
    f=grade(f,LB,1.08); C=np.zeros((H,W,3),np.uint8); C[250:1600]=f; C=halo(C,.22); C[250:1600]=(C[250:1600]*VG[285:1635]).astype(np.uint8); C=grain(C,i,3.5); C[:250]=0; C[1600:]=0
    key=n if n in T2 else g; e,jp=T2.get(n) or SUB[g]; q=j if n in T2 else gstart("2",k)+j; al=1 if i<60 else ez(q/8)
    if g=="H" or g=="E": put(C,text(e,GAR,106,YEL,0,200),540,1390,al); put(C,text(jp,JP,46,YEL,4,200),540,1492,al)
    else: put(C,text(e,POP,56,YEL,0,210),540,1440,al); put(C,text(jp,JP,42,YEL,3,210),540,1515,al)
    if g not in "HE": put(C,text(G[g][0]+"  2026",POP,32,(190,190,190),5),540,200,1)
    return C
RED=(232,38,42)
def s3(i):  # bold
    k,n,j,L,o,g=locate("3",i); R=TL["3"]
    def img(n,j,o):
        if n!="TRI": return fr(n,j+o)
        C=np.zeros((H,W,3),np.uint8)
        for a,(m,y) in enumerate((("11",620),("10",760),("28",700))):
            e=ez((j-a*5)/8); s=int((1-e)*W)*(1 if a%2 else -1); b=fr(m,j)[y:y+632]; C[a*644:a*644+632]=np.roll(b,0,1) if s==0 else cv2.warpAffine(b,np.float32([[1,0,s],[0,1,0]]),(W,632))
        return C
    f=img(n,j,o); z=1+.13*(1-ez(j/8))+.03*j/L; f=zoom(f,z) if n!="TRI" else f
    edge=min(j,L-1-j); first=k and j<3; last=k+1<len(R) and j>=L-3 and n!="01s"
    if (first or last) and n!="TRI":
        w={0:190,1:120,2:50}[j if first else L-1-j]; f=cv2.blur(np.roll(f,(w if first else -w)*(1 if k%2 else -1),1),(w,1))
    f=grade(f,LC,1.24); q=gstart("3",k)+j
    if k and q<4: s=[16,11,7,3][q]; f=np.dstack([np.roll(f[...,0],s,1),f[...,1],np.roll(f[...,2],-s,1)])
    f=(f*(.35+.65*VG)).astype(np.uint8)
    if g=="H":
        for a,(t,y,sz,c) in enumerate((("WHAT",1160,200,WHT),("JAPAN",1335,290,RED),("TAUGHT ME",1510,200,WHT))):
            e=1 if a==0 else ez((i-a*5+1)/5)
            if e>0: put(f,sc(text(t,BEB,sz,c,0,150),1+.35*(1-e)),540,y,e)
    elif g=="E":
        for a,(t,y,sz,c) in enumerate((("MORE FROM",320,190,WHT),("JAPAN SOON",500,250,RED))): e=ez((q-10-a*4)/6); put(f,sc(text(t,BEB,sz,c,0,150),1+.3*(1-e)),540,y-40,e)
    else:
        d,p,kj=G[g]; e=ez(q/7); t=text(p.upper(),BEB,340 if len(p)<8 else 300,WHT,0,150); t=sc(t,min(1,960/t.shape[1])); put(f,t,540,int(1330+120*(1-e)),e)
        b=text(d,BEB,74,WHT); h,w=b.shape[:2]; y=1508; x=int(540-w/2); a=int((w/2+30)*e); cv2.rectangle(f,(540-a,y-h//2-16),(540+a,y+h//2+16),RED[::-1],-1); put(f,b,540,y,ez((q-3)/5))
        for c,ch in enumerate(kj): put(f,text(ch,JP,150,WHT,0,140),930,330+c*165+int(-50*(1-e)),.95*e)
    return f
def paper():
    b=rng.normal(0,1,(H//6,W//6)).astype(np.float32); p=cv2.resize(cv2.GaussianBlur(b,(0,0),3),(W,H),interpolation=cv2.INTER_CUBIC)*14+GR[0]*3.2
    return np.clip(np.array([206,224,234],np.float32)+p[...,None],0,255).astype(np.uint8)
PAP=paper()
@lru_cache(20)
def stamp(d):
    im=Image.new("RGBA",(330,330),(0,0,0,0)); D=ImageDraw.Draw(im); c=(196,44,40,245); D.ellipse((8,8,322,322),fill=(252,250,245,0),outline=c,width=9); D.ellipse((28,28,302,302),outline=c,width=3)
    for t,F,s,y in(("JAPAN",BEB,62,92),(d,BEB,86,165),("2026",BEB,50,235)): D.text((165,y),t,font=ImageFont.truetype(F,s),fill=c,anchor="mm")
    a=np.array(im)[:,:,[2,1,0,3]]; m=cv2.resize(rng.random((110,110)).astype(np.float32),(330,330)); a[...,3]=(a[...,3]*np.clip(m*2.4,.25,1)).astype(np.uint8); im=Image.fromarray(a); bg=Image.new("RGBA",(330,330),(0,0,0,0)); ImageDraw.Draw(bg).ellipse((6,6,324,324),fill=(240,248,251,225)); return np.array(Image.alpha_composite(bg,im).rotate(13,resample=Image.BICUBIC))
ROT=[-2.2,2.6,-1.6,1.9,-2.8,2.1]
def card(f,n,lab,jp,rot,z,dx,C,al=1):
    y=Y0.get(n,290); w,h=860,1075; ph=cv2.resize(grade(f,LD,1.06)[y:y+1350],(w,h),interpolation=cv2.INTER_AREA); P=np.full((1330,930,3),(246,250,252),np.uint8); P[35:35+h,35:35+w]=ph
    X=np.zeros((1330,930,4),np.uint8); X[...,3]=255; X[...,:3]=P; t=text(lab,MARK,104 if len(lab)<12 else 76,(38,38,44)); tt=t.shape; yy0=1220-tt[0]//2; xx0=465-tt[1]//2; a=t[...,3:]/255.; X[yy0:yy0+tt[0],xx0:xx0+tt[1],:3]=(X[yy0:yy0+tt[0],xx0:xx0+tt[1],:3]*(1-a)+t[...,:3]*a)
    M=cv2.getRotationMatrix2D((465,665),rot,z); M[:,2]+=(540-465+dx,880-665); Q=cv2.warpAffine(X,M,(W,H),flags=cv2.INTER_LINEAR); m=Q[...,3]; sh=cv2.resize(cv2.GaussianBlur(cv2.resize(m,(270,480)),(0,0),7+9*(z-1)*8),(W,H)); sh=np.roll(sh,(20+int(150*(z-1)),10),(0,1)); C=(C*(1-(sh/255.*.42*al)[...,None])).astype(np.uint8); a=(m/255.*al)[...,None]; return (C*(1-a)+Q[...,:3]*a).astype(np.uint8)
def tape(C,rot):
    T=np.zeros((74,290,4),np.uint8); T[...,:3]=(150,205,232); T[...,3]=165; T[:,::9,3]=150; M=cv2.getRotationMatrix2D((145,37),rot-3,1); M[:,2]+=(540-145,218-37); Q=cv2.warpAffine(T,M,(W,H)); a=(Q[...,3]/255.)[...,None]; return (C*(1-a)+Q[...,:3]*a).astype(np.uint8)
def s4(i):  # scrapbook
    k,n,j,L,o,g=locate("4",i); R=TL["4"]; C=PAP.copy()
    lab=lambda r:{"H":HOOK,"E":"More from Japan soon","J":"12 May","L":"Lantern street"}.get(r[3]) or G[r[3]][1]
    for b in (2,1):
        if k-b>=0: r=R[k-b]; C=card(fr(r[0],r[1]-1+r[2]),r[0],lab(r),"",ROT[(k-b)%6]*1.3,1,0,C)
    e=ez(j/8) if k else 1; C=card(fr(n,j+o),n,lab(R[k]),"",ROT[k%6]*(1+2*(1-e)),1+.16*(1-e),0,C,min(1,.25+e) if k else 1); 
    if e>.97: C=tape(C,ROT[k%6])
    q=gstart("4",k)+j; d={"H":"9 MAY","E":"14 MAY"}.get(g) or G[g][0]
    if k and q>=9: z=1+.5*(1-ez((q-9)/5)); put(C,sc(stamp(d),z),900,385,ez((q-8)/4))
    if g not in "HE": put(C,text({"A":"first stop","S":"Tokyo evenings","J":"slow afternoon","T":"the quiet town","L":"one more evening"}[g],SAT,84,(60,52,48)),540,1630,ez((q-6)/8))
    return C
ST={"1":s1,"2":s2,"3":s3,"4":s4}; NM={"1":"Reel 1 - Film Diary","2":"Reel 2 - Cinema","3":"Reel 3 - Bold","4":"Reel 4 - Scrapbook"}
N={s:sum(r[1] for r in TL[s]) for s in TL}
def audio(st):
    sr=48000; A=np.zeros((N[st]*1600,2)); p=0
    for n,L,o,g in TL[st]:
        s=META[{"TRI":"11","22":"11","23":"07","24":"14","28":"14","27":"13"}.get(n,n.replace("s",""))]; sz=L*1600; t0=s[2]+o/30
        if n=="01s": t0=.9
        b=subprocess.run(["ffmpeg","-v","error","-ss",str(t0),"-t",str(L/30),"-vn","-i",src(s[1]),"-map","0:a:0","-af","highpass=f=90","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
        a=np.frombuffer(b,np.float32).reshape(-1,2)[:sz].astype(float); a=np.clip(a*min(10**(-30/20)/(np.sqrt((a**2).mean())+1e-9),4),-.25,.25); k=min(2400,len(a)//3); e=np.ones(len(a)); e[:k]=np.linspace(0,1,k); e[-k:]=np.linspace(1,0,k); A[p:p+len(a)]+=a*e[:,None]; p+=sz
    A[-24000:]*=np.linspace(1,0,24000)[:,None]
    with wave.open(f"m{st}.wav","wb") as w: w.setnchannels(2);w.setsampwidth(2);w.setframerate(sr);w.writeframes((A*32767).astype("<i2").tobytes())
if __name__=="__main__":
    st=sys.argv[1]
    if sys.argv[2]=="test":
        R=[];p=0
        for r in TL[st]: R.append(cv2.resize(ST[st](p+min(r[1]-5,26)),(216,384),interpolation=cv2.INTER_AREA)); p+=r[1]
        R=[R[x] for x in np.linspace(0,len(R)-1,10).astype(int)]; cv2.imwrite(f"t{st}.jpg",np.hstack(R),[1,88]); print(st,N[st]/30)
    else:
        a,b=int(sys.argv[3]),min(int(sys.argv[4]),N[st]); e=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s","1080x1920","-r","30","-i","-","-vf","scale=out_color_matrix=bt709:out_range=tv","-c:v","libx264","-crf","17","-preset","veryfast","-pix_fmt","yuv420p","-profile:v","high","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709",sys.argv[2]],stdin=subprocess.PIPE)
        for i in range(a,b): e.stdin.write(ST[st](i).tobytes())
        e.stdin.close(); e.wait()
