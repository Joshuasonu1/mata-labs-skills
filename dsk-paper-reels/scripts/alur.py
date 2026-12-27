import torch,json,subprocess,re,numpy as np
from torchaudio.pipelines import MMS_FA as B
TT={1: 'wazire aala sahab\naap ko to fauran aai es bi men parhana chahiye\nkyunke\nek sheyar chaar sau pachaas rupaye ka tha\nterah maheene baad\ndo hazaar chaar sau sattar ka\nchaar sau unchaas feesad\napolo\natharah feesad\nkims\naath feesad\nbare bare haspataal jo na kar sake\nmidiya kavar ne kar dikhaya\nkaun si dawa khaai thi sahab\nrukiye\nasal kahani qeemat men nahin\nsheyar holdarz ki fehrist men hai\nmarch do hazaar chaubees men jin chaar logon ke paas\nis kampani ka bees point chhe saat feesad hissa tha\nwahi ab aap ki beti ki iskool kampani men partner hain\nis nambar ka iskreen shaat lijiye\napne faimili grup men daaliye\nkyunke agla sawaal\nham sab ka hai\nmidiya kavar ke riban kaatne ke liye aap ke paas waqt hai\nlekin usmania men dil ke mareezon ki kaith laib kitne din band rahi\nye hai kort ko poochhna para\nmain ye nahin poochh raha ke riban kyun kaata\nmain poochh raha hoon ke sheyar kis ke haath men hain\nkya aap ne asembli ko ye taalluq bataya\nnahin bataya\nto ise kehte hain mafaadaat ka takrao\nye bhi aai es bi ke silebas men hota hai sahab', 2: 'revant reddi sahab\naap wazire taaleem hain\nya karporet wazire taaleem\nbaap ke haath men mehkamae taaleem\nbeti ke haath men iskool\nmaaind waalt men aap ki beti ka hissa\nassi feesad\nkaaghaz par sarmaya\nunnees laakh pachhattar hazaar\naur plaan suna hai pachaas iskoolon ka\nfi taalibe ilm fees suna hai dhaai laakh\npaisa kis ka hai sahab\nab ek aur nambar suniye\naath hazaar paanch sau ikyaanwe karor\nye kisi kampani ka munaafa nahin\nghareeb bachchon ki baqaya fees hai\nkya aap ke ghar men koi taalibe ilm hai\njis ka sartifiket fees na aane se ruka hua hai\nkaalej ka naam abhi kament kijiye\nhar naam\nis hukoomat se ek sawaal hai\nye es si es ti bi si i bi si aur aqalliyati bachchon ki taaleem hai\naap ke aane ke baad chhe hazaar battees karor ka naya baqaya\naur jaari kiya\nsirf do hazaar aath sau chhihattar karor\npraaivet iskoolon ki fees par lagaam lagaane waale bil ka musawwada\ntaqreeban do saal pehle aap ki hukoomat ko mil chuka hai\nqaanoon kahan hai\nqaaide banaaye baap\niskool chalaaye beti\naur fees na milne par ruk jaaye\nghareeb ka bachcha\nab bataaiye\naap kis ke wazire taaleem hain'}
d='cuda'; m=B.get_model().to(d).eval(); D=B.get_dict(); A=B.get_aligner()
res={}
for k in(1,2):
    L=TT[k].split("\n")
    x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',{1:'ur_3.wav',2:'us_1.wav'}[k],'-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
    with torch.inference_mode(): e,_=m(torch.from_numpy(x)[None].to(d))
    W=[w for l in L for w in l.split()]; sp=A(e[0],[[D[c] for c in w] for w in W]); r=len(x)/e.shape[1]/16000
    i=0; o=[]
    for l in L:
        n=len(l.split()); g=sp[i:i+n]; ws=[[W[i+j],round(q[0].start*r,3),round(q[-1].end*r,3)] for j,q in enumerate(g)]; i+=n
        sc=sum(s.score*len(s) for q in g for s in q)/sum(len(s) for q in g for s in q); o.append([l,ws[0][1],ws[-1][2],round(float(sc),2),ws])
    res[k]=o
json.dump(res,open('alur.json','w'))
for k in(1,2):
    print('##',k)
    for l in res[k]: print(l[3],' '.join(f'{w}@{a:.2f}' for w,a,b in l[4]),f'|{l[2]:.2f}')
