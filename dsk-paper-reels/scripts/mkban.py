import re
e=open('eng.js',encoding='utf8').read()
if 'isT=' not in e:
    e=e.replace("z*.65:z,","z*.65:isT(s)?z*.98:z,").replace("?' u':'',","?' u':isT(s)?' te':'',").replace("const UR=","const isT=s=>/[\\u0c00-\\u0c7f]/.test(s),UR=").replace("await document.fonts.load('80px An');","await document.fonts.load('80px An');if(window.LANG=='te'){await document.fonts.load('80px Rb','క');await document.fonts.load('700 40px Nt','క')}")
    assert e.count('isT(')==2+0 or e.count('isT(')>=2; open('eng.js','w',encoding='utf8').write(e)
RV="Photo: Prime Minister's Office, GODL-India"
def save(n,s,w,lang=''):
    s=s.replace('</head>','').replace('<link rel=stylesheet href=base.css>','<link rel=stylesheet href=base.css><link rel=stylesheet href=ban.css>')
    if lang: s=s.replace('<script src=eng.js>',f"<script>window.LANG='{lang}'</script><script src=eng.js>")
    s=s.replace('const strap=(x,y,o)=>el(','const strap=(x,y,o)=>0&&el(')
    if 'src=r1.js' in s: s=s.replace('<script src=r1.js></script>',f'<script src={w}></script><script src=r1b.js></script>')
    else:
        k=s.rindex('boot();'); s=s[:k]+f'</script><script src={w}></script><script src=ban.js></script><script>boot();'+s[k+7:]
    open(n,'w',encoding='utf8').write(s)
def rep(s,L):
    for a,b in L:
        assert s.count(a)>=1,a; s=s.replace(a,b)
    return s
# r1 engine
j=open('r1.js',encoding='utf8').read()
j=rep(j,[('const strap=(x,y,o)=>el(','const strap=(x,y,o)=>0&&el('),("strap(72,350,{t:T.s1+.15,o:T.m13-.15});","tx(X.one,72,340,170,{t:T.s1+.2,o:T.m13-.15});"),("S('dsk_vox_color',420,390,720,","S('rv',420,480,740,"),("scene(0);","SR.push([T.s8,END,X.ph||\"%s\"]);scene(0);"%RV)])
k=j.rindex('boot();'); j=j[:k]+"document.write('<script src=ban.js></'+'script><script>boot()</'+'script>');"
open('r1b.js','w',encoding='utf8').write(j)
o=lambda f:open(f,encoding='utf8').read()
save('b_r1en.html',o('r1en.html').replace("X:{","X:{one:'One share',",1),'wv_r1en.js')
save('b_r1ur.html',o('r1ur.html').replace("X:{","X:{one:'ایک شیئر',",1),'wv_r1ur.js')
# Reel 1 Telugu
s=o('r1te.html'); i=s.index('const CP='); T=re.search(r'T:\{.*?\}',s).group(0); C=[float(x) for x in re.findall(r'\[([\d.]+), "',s[i:s.index('const SR=')])]
cap=["ముఖ్యమంత్రి గారూ...","మీరు అర్జెంటుగా <b>ISBలో</b> పాఠాలు చెప్పాలి!","ఎందుకంటే...","ఒక్కో షేరు <b>450 రూపాయలు.</b>","13 నెలలు తిరిగేసరికి... <b>2,470!</b>","<b>449 శాతం!</b>","అపోలో... <b>18 శాతం.</b>","కిమ్స్... <b>8 శాతం.</b>","పెద్ద పెద్ద ఆస్పత్రులకు చేతకానిది...","<b>మెడికవర్‌కి</b> సాధ్యమైంది!","ఏ మందు వేసుకుంది సార్?","ఆగండి.","అసలు కథ ధరలో లేదు...","<b>వాటాదారుల జాబితాలో</b> ఉంది.","మార్చి 2024లో ఈ కంపెనీలో <b>20.67 శాతం</b> వాటా ఉన్న నలుగురు...","ఇప్పుడు మీ కుమార్తె స్కూళ్ల కంపెనీలో భాగస్వాములు!","ఈ అంకెను <b>స్క్రీన్‌షాట్</b> తీయండి.","మీ ఫ్యామిలీ గ్రూప్‌లో పెట్టండి.","ఎందుకంటే తర్వాతి ప్రశ్న... <b>మనందరిదీ.</b>","మెడికవర్‌కి రిబ్బన్ కట్ చేయడానికి మీకు టైం ఉంది.","ఉస్మానియాలో గుండె జబ్బుల క్యాథ్ ల్యాబ్ <b>ఎన్ని రోజులు</b> మూతపడిందో...","<b>హైకోర్టు</b> అడగాల్సి వచ్చింది!","రిబ్బన్ ఎందుకు కట్ చేశారని నేను అడగడం లేదు.","<b>షేర్లు ఎవరి చేతిలో</b> ఉన్నాయని అడుగుతున్నా!","ఈ సంబంధాన్ని <b>అసెంబ్లీకి</b> చెప్పారా?","చెప్పకపోతే...","దాని పేరు <b>కాన్‌ఫ్లిక్ట్ ఆఫ్ ఇంట్రెస్ట్!</b>","ఇది కూడా <b>ISB సిలబస్‌లో</b> ఉంటుంది సార్."]
assert len(cap)==len(C),(len(cap),len(C))
import json
D="మూలం: వాల్యుయేషన్ అంచనా ₹450; అమ్మకం ధర ₹2,469.58"; F="మూలం: సహృదయ జాబితా 31.03.2024; మైండ్‌వాల్ట్ రికార్డు 31.03.2026"; PH="ఫోటో: Prime Minister's Office, GODL-India"
SR=[[0,3.95,PH],[5.3,15,D],[15.2,24.4,"మూలం: అక్టో 2025 - నవం 2026. మెడికవర్ అన్‌లిస్టెడ్; మిగతావి స్టాక్ మార్కెట్ ధరలు"],[30.5,37.95,F],[37.95,41.2,D],[41.2,44.35,F],[47.05,52.05,"మూలం: తెలంగాణ హైకోర్టు, 21.12.2026<br>Photos: Adbh266 (CC BY-SA 3.0), Chanduclicks (CC BY-SA 4.0)"]]
X="""{ph:"%s",one:'ఒక్కో షేరు',b0:'తెలంగాణ',h1:'ముఖ్యమంత్రి',h2:'గారూ...',u1:'అర్జెంటుగా',u2:'ISBలో',u3:'పాఠాలు చెప్పాలి!',b1:'మెడికవర్: ఒక్కో షేరు',m1:'13 నెలలు',m2:'తిరిగేసరికి...',b2:'అదే 13 నెలలు',ap:'అపోలో',ki:'కిమ్స్',me:'మెడికవర్',p1:'పెద్ద ఆస్పత్రులకు',p2:'చేతకానిది',q1:'ఏ మందు',q2:'వేసుకుంది సార్?',w:'ఆగండి.',d1:'అసలు కథ',d2:'ధరలో లేదు',doc:'వాటాదారుల జాబితా',j:'వాటాదారుల జాబితా!',sh:'సహృదయ (మెడికవర్) · 31.03.2024',v:'వాటా',four:'నలుగురు',k1:'మీ కుమార్తె',k2:'స్కూళ్ల కంపెనీ',par:'భాగస్వాములు!',ans:'సమాధానం ఎక్కడ?',b6:'రిబ్బన్ కట్',r1:'రిబ్బన్ కట్‌కి',r2:'టైం ఉంది!',og:'ఉస్మానియా జనరల్ హాస్పిటల్',tc:'తెలంగాణ హైకోర్టు',cl:'క్యాథ్ ల్యాబ్ మూత!',hc:'హైకోర్టు అడిగింది!',b7:'నేను అడిగేది',a1:'రిబ్బన్ ఎందుకు అని',a2:'అడగడం లేదు',s1:'షేర్లు',s2:'ఎవరి చేతిలో?',as:'అసెంబ్లీకి చెప్పారా?',b8:'ISB సిలబస్',l2:'పాఠం 2',co:'కాన్‌ఫ్లిక్ట్ ఆఫ్',inn:'ఇంట్రెస్ట్!'}"""%PH
dj=lambda x:json.dumps(x,ensure_ascii=False)
s=s[:i]+f"const CP={dj([[a,b] for a,b in zip(C,cap)])};const SR={dj(SR)};const L={{{T},X:{X}}};</script><script src=r1.js></script>"
save('b_r1te.html',s,'wv_r1te.js','te')
# Reel 2 : closing photo
def r2(s): return rep(s,[("S('dsk_vox_color',420,390,720,","S('rv',420,480,740,")])
def addsr(s,t,ph): i=s.index('scene(0);'); return s[:i]+f'SR.push([{t},END,{dj(ph)}]);\n'+s[i:]
save('b_r2en.html',addsr(r2(o('r2en.html')),69.6,RV),'wv_r2en.js')
save('b_r2ur.html',addsr(r2(o('r2ur.html')),67.95,'<div><bdi>'+RV+'</bdi></div>'),'wv_r2ur.js')
s=o('r2.html'); i=s.index('const CP='); z=s.index('\n',i); C=[float(x) for x in re.findall(r'\[([\d.]+), "',s[i:z])]
cap=["రేవంత్ రెడ్డి గారూ...","మీరు <b>విద్యాశాఖ మంత్రా?</b>","<b>కార్పొరేట్</b> విద్యాశాఖ మంత్రా?","తండ్రి చేతిలో విద్యాశాఖ.","బిడ్డ చేతిలో స్కూళ్లు!","మైండ్‌వాల్ట్‌లో మీ కుమార్తె వాటా... <b>80 శాతం.</b>","కాగితం మీద మూలధనం... <b>19 లక్షల 75 వేలు.</b>","ప్లాన్ మాత్రం <b>50 స్కూళ్లట!</b>","ఒక్కో విద్యార్థికి <b>రెండున్నర లక్షల</b> ఫీజట!","డబ్బు ఎవరిది సార్?","ఇప్పుడు ఇంకో అంకె వినండి.","<b>8,591 కోట్లు!</b>","ఇది ఏ కంపెనీ లాభం కాదు...","పేద పిల్లల <b>ఫీజు బకాయి!</b>","మీ ఇంట్లో... ఫీజు రాక సర్టిఫికెట్ ఆగిన విద్యార్థి ఉన్నారా?","కాలేజీ పేరు ఇప్పుడే కామెంట్ చేయండి.","ప్రతి పేరూ... ఈ ప్రభుత్వానికి ఒక ప్రశ్న!","ఎస్సీ, ఎస్టీ, బీసీ, ఈబీసీ, మైనారిటీ బిడ్డల చదువు ఇది!","మీరొచ్చాక <b>6,032 కోట్ల</b> కొత్త బకాయి.","విడుదల చేసింది? <b>2,876 కోట్లే!</b>","ప్రైవేట్ స్కూల్ ఫీజుల కట్టడికి బిల్లు ముసాయిదా...","దాదాపు రెండేళ్ల క్రితమే మీ ప్రభుత్వానికి అందింది.","<b>చట్టం ఎక్కడ?</b>","రూల్స్ రాసేది తండ్రి.","స్కూల్ నడిపేది బిడ్డ.","ఫీజు రాక ఆగిపోయేది... పేదింటి బిడ్డ!","ఇప్పుడు చెప్పండి.","మీరు ఎవరి విద్యాశాఖ మంత్రి?"]
assert len(cap)==len(C),(len(cap),len(C)); s=s[:i]+'const CP='+dj([[a,b] for a,b in zip(C,cap)])+';'+s[z:]
i=s.index('const SR='); z=s.index('\n',i)
SR=[[0,4.95,PH],[8.8,16.2,"మూలం: MindVault Ventures LLP, 31.03.2026"],[16.2,22.4,"50 స్కూళ్లు, ₹2.5 లక్షల ఫీజు: బీఆర్ఎస్ ఆరోపణ, వార్తా కథనం 12.10.2026"],[24.25,31.25,"మూలం: అసెంబ్లీలో ప్రభుత్వ సమాధానం, 07.09.2026<br>Photo: Rcheth, CC BY-SA 3.0"],[40.1,44.4,"Photo: Nskjnv, CC BY-SA 4.0 (Wikimedia Commons)"],[44.5,51.95,"మూలం: అసెంబ్లీ సమాధానం, The South First"],[52,58.85,"మూలం: తెలంగాణ విద్యా కమిషన్, జనవరి 2025"],[58.95,65.2,PH]]
s=s[:i]+'const SR='+dj(SR)+';'+s[z:]
te=lambda a,b:(f"<div class=h style=\"font-size:{a}",f"<div class=\"h te\" style=\"font-size:{b}")
s=rep(s,[("'TELANGANA'","'తెలంగాణ'"),("'Revanth'","'రేవంత్'"),("'Reddy garu...'","'రెడ్డి గారూ...'"),("'Vidya Shakha'","'విద్యాశాఖ'"),("'Mantra?'","'మంత్రా?'"),("'Corporate?'","'కార్పొరేట్?'"),("'MINDVAULT VENTURES LLP'","'మైండ్‌వాల్ట్ వెంచర్స్ LLP'"),("'Tandri'","'తండ్రి'"),("'Bidda'","'బిడ్డ'"),("'Schoollu!'","'స్కూళ్లు!'"),("'Kumarte'","'కుమార్తె'"),("'vaata'","'వాటా'"),
("'PLAN VS MOOLADHANAM'","'ప్లాన్, మూలధనం'"),("'lakh'","'లక్షల'"),("'mooladhanam'","'మూలధనం'"),("'Kagitam'","'కాగితం'"),("'meeda...'","'మీద...'"),("'50 schoollata!'","'50 స్కూళ్లట!'"),('<div class="h" style="font-size:78px">Okko vidyarthiki','<div class="h te" style="font-size:66px">ఒక్కో విద్యార్థికి'),('₹2.5 lakh</div><div class="h" style="font-size:78px">feejata!','₹2.5</div><div class="h te" style="font-size:76px">లక్షల ఫీజట!'),("'Dabbu evaridi, sir?'","'డబ్బు ఎవరిది, సార్?'"),("'Inko anke'","'ఇంకో అంకె'"),("'vinandi...'","'వినండి...'"),
("'FEE REIMBURSEMENT'","'ఫీజు బకాయి'"),("'Company labham kaadu'","'కంపెనీ లాభం కాదు'"),("'Fee bakayi!'","'ఫీజు బకాయి!'"),("'MEE INTLO...'","'మీ ఇంట్లో...'"),("'Fee raaka'","'ఫీజు రాక'"),("'aagina'","'ఆగిన'"),('<div class=h style="font-size:74px;margin:auto">Certificate','<div class="h te" style="font-size:66px;margin:auto">సర్టిఫికెట్'),("'Aagindi'","'ఆగింది'"),("'Mee intlo'","'మీ ఇంట్లో'"),("'unnara?'","'ఉన్నారా?'"),("'College peru'","'కాలేజీ పేరు'"),("'comment cheyandi'","'కామెంట్ చేయండి'"),("________ College","________ కాలేజీ"),("'Oka prashna!'","'ఒక ప్రశ్న!'"),("'EVARI CHADUVU?'","'ఎవరి చదువు?'"),("['Minority'","['మైనారిటీ'"),("'Biddala chaduvu idi!'","'బిడ్డల చదువు ఇది!'"),
("'MEEROCCHAKA...'","'మీరొచ్చాక...'"),("'kotla kotha bakayi'","'కోట్ల కొత్త బకాయి'"),("'Vidudala?'","'విడుదల?'"),("'kotle vidudala'","'కోట్లే విడుదల'"),("'PRIVATE SCHOOL FEEJULU'","'ప్రైవేట్ స్కూల్ ఫీజులు'"),("'Billu'","'బిల్లు'"),("'musayida'","'ముసాయిదా'"),('<div class=h style="font-size:58px;margin:auto">Fee niyantrana','<div class="h te" style="font-size:52px;margin:auto">ఫీజు నియంత్రణ'),('<div class=h style="font-size:58px;margin:auto">billu','<div class="h te" style="font-size:52px;margin:auto">బిల్లు'),
("'JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC'","'జన ఫిబ్ర మార్చి ఏప్రి మే జూన్ జులై ఆగ సెప్టెం అక్టో నవం డిసెం'"),("font:400 150px/1.25 An","font:400 100px/1.8 Rb"),("'2 ellu ayyindi!'","'2 ఏళ్లు అయ్యింది!'"),("'Chattam ekkada?'","'చట్టం ఎక్కడ?'"),("'Rules rasedi'","'రూల్స్ రాసేది'"),("'School nadipedi'","'స్కూల్ నడిపేది'"),("'Fee raaka aagipoyedi'","'ఫీజు రాక ఆగిపోయేది'"),("'Pedinti bidda'","'పేదింటి బిడ్డ'"),("'IPPUDU CHEPPANDI'","'ఇప్పుడు చెప్పండి'"),("'Evari'","'మీరు ఎవరి'"),("slab('మీరు ఎవరి',72,330,250","slab('మీరు ఎవరి',72,335,160"),("tx('Vidya',72,612,145,{t:67.2,z:4});tx('Shakha',72,765,145,{t:67.5,z:4});hl('Mantri?',72,918,145","tx('విద్యాశాఖ',72,590,150,{t:67.2,z:4,max:560});hl('మంత్రి?',72,790,170"),
('<div class=h style="font-size:250px;color:#E90878;-webkit-text-stroke:16px #fff;paint-order:stroke fill">kotlu','<div class="h te" style="font-size:200px;padding:0 14px 20px;color:#E90878;text-shadow:-8px 0 #fff,8px 0 #fff,0 8px #fff,0 -8px #fff,6px 6px #fff,-6px 6px #fff,6px -6px #fff,-6px -6px #fff,3px 7px #fff,-3px 7px #fff,7px 3px #fff,-7px 3px #fff">కోట్లు')])
save('b_r2te.html',addsr(r2(s),65.3,PH),'wv_r2te.js','te')
