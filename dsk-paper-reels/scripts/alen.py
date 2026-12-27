import torch,json,subprocess,re,numpy as np
from torchaudio.pipelines import MMS_FA as B
TT={1: 'chief minister garu\nyou should be teaching at i s b\nurgently\nbecause one share was worth four hundred and fifty rupees\nthirteen months later\ntwo thousand four hundred and seventy\nthat is four hundred and forty nine per cent\napollo\neighteen per cent\nkims\neight per cent\nwhat the biggest hospitals could not do\nmedicover did\nwhat medicine was it taking sir\nwait\nthe real story is not in the price\nit is in the shareholder list\nin march twenty twenty four\nfour people held twenty point six seven per cent of this company\ntoday the same four\nare partners in your daughters school company\nscreenshot this number\ndrop it in your family group\nbecause the next question\nbelongs to all of us\nyou have time to cut ribbons for medicover\nbut how many days was osmanias heart cath lab shut\nthe high court had to ask\ni am not asking why you cut the ribbon\ni am asking who holds the shares\ndid you tell the assembly about this link\nif you did not\nthat is called conflict of interest\nthat is in the i s b syllabus too sir', 2: 'revanth reddy garu\nare you the education minister\nor the corporate education minister\nthe father holds the education department\nthe daughter holds the schools\nyour daughters share in mindvault\neighty per cent\ncapital on paper\nnineteen point seven five lakh rupees\nbut the plan reportedly is fifty schools\nthe fee reportedly two and a half lakh a student\nwhose money is it sir\nnow hear another number\neight thousand five hundred and ninety one crore\nthis is not some companys profit\nit is the unpaid fees of poor students\nis there a student in your home\nwhose certificate is stuck because the fee never came\ncomment the colleges name right now\nevery name\nis a question to this government\nthese are s c s t b c e b c and minority children\nsince you took office\nsix thousand and thirty two crore in new dues\nreleased\njust two thousand eight hundred and seventy six crore\na draft bill to control private school fees\nreached your government nearly two years ago\nwhere is the law\nthe father writes the rules\nhis child runs the schools\nand the one who drops out for want of fees\nis the poor familys child\nso tell us\nwhose education minister are you'}
d='cuda'; m=B.get_model().to(d).eval(); D=B.get_dict(); A=B.get_aligner()
res={}
for k in(1,2):
    L=TT[k].split("\n")
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'en{k}.wav','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    with torch.inference_mode(): e,_=m(torch.from_numpy(x)[None].to(d))
    W=[w for l in L for w in l.split()]; sp=A(e[0],[[D[c] for c in w] for w in W]); r=len(x)/e.shape[1]/16000
    i=0; o=[]
    for l in L:
        n=len(l.split()); g=sp[i:i+n]; ws=[[W[i+j],round(q[0].start*r,3),round(q[-1].end*r,3)] for j,q in enumerate(g)]; i+=n
        sc=sum(s.score*len(s) for q in g for s in q)/sum(len(s) for q in g for s in q); o.append([l,ws[0][1],ws[-1][2],round(float(sc),2),ws])
    res[k]=o
json.dump(res,open('alen.json','w'))
for k in(1,2):
    print('##',k)
    for l in res[k]: print(l[3],' '.join(f'{w}@{a:.2f}' for w,a,b in l[4]),f'|{l[2]:.2f}')
