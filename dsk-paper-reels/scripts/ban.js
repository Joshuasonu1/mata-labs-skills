// speaker banner (option C): cut-out photo + wave driven by the voice (WAVE = 24 bands per frame)
const LG=UR?'ur':window.LANG||'en',NM={te:['డా. దాసోజు శ్రవణ్ కుమార్','ఎమ్మెల్సీ, బీఆర్ఎస్'],en:['Dr. Dasoju Sravan Kumar','MLC, BRS'],ur:['ڈاکٹر داسوجو شراون کمار','ایم ایل سی، بی آر ایس']}[LG];
if(LG=='te')document.body.classList.add('te');
const ban=document.createElement('div');ban.id='ban';ban.innerHTML=`<img src=a/s_dsk_vox_color.png style="position:absolute;left:${UR?610:-92}px;top:1288px;width:560px"><b>${NM[0]}<span>${NM[1]}</span></b>`;document.body.append(ban);
const bars=[...Array(40)].map(()=>{const i=document.createElement('i');ban.append(i);return i}),r0=window.render,CS={};
const cz=h=>{if(CS[h])return CS[h];let z=UR?39:46;cap.style.fontSize=z+'px';while(cap.offsetHeight>(UR?128:126)&&z>28)cap.style.fontSize=--z+'px';return CS[h]=z};
for(const c of CP)c[1]=c[1].replace(/<br>/g,' ');
window.render=t=>{r0(t);if(cap.innerHTML)cap.style.fontSize=cz(cap.innerHTML)+'px';const f=WAVE[Math.min(WAVE.length-1,Math.round(t*30))];
 bars.forEach((b,k)=>{const m=Math.abs(k-19.5)*1.2|0,h=14+f[Math.min(23,m)]*(1-m/24*.35)*230;b.style.cssText=`left:${(UR?50:400)+k*16}px;top:${1690-h/2}px;height:${h}px;background:${k%4==1?'#ffe042':'#E90878'}`})};
