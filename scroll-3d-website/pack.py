import sys,base64,json,glob,io
from PIL import Image
o=sys.argv[1];m=sys.argv[2]
def enc(im,q):
    b=io.BytesIO();im.convert('RGB').save(b,'JPEG',quality=q,optimize=True);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
F={}
for n in ['a_02','a_04','a_10','a_13','b_02','b_05','b_07','c1_02','c2_02','c3_01','c5_02','p3_01']:
    im=Image.open(f'{o}/fr2/{n}.jpg')
    if n[0]=='a': im=im.crop((52,244,668,1000))
    if n in('b_02','b_05','b_07'): im=im.crop((96,412,624,804))
    F[n]=enc(im,84)
R=[enc(Image.open(f),78) for f in sorted(glob.glob(o+'/rl/*.jpg'))]
s='window.FRAMES='+json.dumps(F)+';window.REEL='+json.dumps(R)+';'
open(m+'/assets/frames.js','w').write(s);print(len(R),'reel frames',len(s)//1024,'KB')
