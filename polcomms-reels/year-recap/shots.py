# name:(file,start,frames,crop w:h:x:y,out WxH)
V='C:/Users/hello/Downloads/dsk mass reel/viresh_reels/';Z='C:/Users/hello/Downloads/viresh sir zptc reel 1.mp4'
sea=(V+'DfSeaM1JQda.mp4','928:1650:76:270');u5=(V+'DfU5g1Bp8OR.mp4','928:1650:76:270');win=(V+'DfeY6pezSIh.mp4','1080:1920:0:0')
pj=V+'Dfrqy6gJBdp.mp4';F='1080:1920';T='480:500'
SH={}
def a(n,s,t,d,c=None,o=F):SH[n]=(s[0] if isinstance(s,tuple) else s,t,d,c or s[1],o)
a('s1',sea,1.0,16);a('u1',u5,3.3,16);a('u2',u5,5.5,16);a('s2',sea,8.0,16);a('u3',u5,14.3,16);a('u4',u5,20.9,16);a('s3',sea,33.2,16);a('u5',u5,25.3,16)
a('A',u5,0.0,62);a('u6',u5,18.7,16);a('s4',sea,19.3,16);a('u7',u5,23.1,16);a('s5',sea,37.8,16)
a('B',u5,31.6,70);a('u8',u5,8.4,20);a('u9',u5,12.1,20)
for n,t in(('w1',5.95),('w2',7.6),('w3',9.5),('w4',15.8),('w5',20.0),('w6',22.2),('w7',25.5),('w8',34.8)):a(n,win,t,30)
a('C',pj,15.3,70,'600:1066:300:310');a('O',V+'Df95ERnJMyF.mp4',10.0,34,'530:942:330:800')
a('E',sea,22.0,165)
for n,t in(('z1',36),('z2',5),('z3',44),('z4',51),('z5',54),('z6',46),('z8',59.45)):a(n,Z,t,70,'836:870:122:418',T)
a('p1',pj,2.2,70,'1000:1040:40:320',T);a('p2',V+'DcTgOpyJTV_.mp4',12,70,'900:938:480:560',T);a('p3',Z,24.1,70,'836:870:122:418',T);a('p4',Z,40.95,60,'836:870:122:418',T)
a('z7',Z,67.95,34,'836:870:122:418',T)
