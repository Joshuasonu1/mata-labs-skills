// tiny deterministic timeline: el(html,x,y,{t,k,o,r,w,z}) ; render(t)
const E=[],SC=[],c01=x=>Math.max(0,Math.min(1,x)),out=x=>1-Math.pow(1-c01(x),3),back=x=>{x=c01(x);const c=1.9;return 1+(c+1)*Math.pow(x-1,3)+c*Math.pow(x-1,2)};
const N='#162C46',P='#E90878',Y='#ffe042',Wt='#fff';
let cur;const isT=s=>/[\u0c00-\u0c7f]/.test(s),UR=!!window.URDU,isU=s=>/[\u0600-\u06ff]/.test(s),ux=(s,z)=>UR&&isU(s)?z*.65:isT(s)?z*.98:z,uc=s=>UR&&isU(s)?' u':isT(s)?' te':'',ub=s=>UR&&isU(s)?s.replace(/(₹?[0-9][0-9.,]*%?)/g,'<bdi dir=ltr class=n>$1</bdi>'):s;
const scene=(t,cls='')=>{const r=document.createElement('div');r.className='sc '+cls;r.innerHTML='<div class=in></div><img class=edge src=a/t_edge'+(cls=='navy'?'n':cls=='pink'?'p':'')+'.png>';stage.append(r);cur={t,r,i:r.firstChild};SC.push(cur)};
const el=(h,x,y,o={})=>{const d=document.createElement('div');d.className='e';d.innerHTML=h;d.style.cssText=`left:${x}px;top:${y}px;z-index:${o.z||1}`;cur.i.append(d);const q={d,x,y,t:0,k:'up',r:0,o:1e9,max:1024,...o};E.push(q);return q};
const im=(n,x,y,w,o)=>el(`<img src=a/${n}.png style="width:${w}px">`,x,y,{max:9999,...o});
const tx=(s,x,y,z,o={})=>el(`<div class="h${uc(s)}" style="font-size:${ux(s,z)}px;color:${o.c||N}">${ub(s)}</div>`,x,y,o);
const hl=(s,x,y,z,o={})=>el(`<div class="h hl${uc(s)}" style="font-size:${ux(s,z)}px;color:${N}">${ub(s)}</div>`,x,y,{hl:1,...o});
const slab=(s,x,y,z,r,o={})=>el(`<div class="h sl${uc(s)}" style="font-size:${ux(s,z)}px;background:${o.b||P};color:${o.c||Wt}">${ub(s)}</div>`,x,y,{k:'slam',r,z:5,...o});
const bd=(s,t)=>el(`<div class=bd>${s}</div>`,72,262,{t,k:'left',z:6});
const cut=(n,x,y,w,o)=>im(n,x,y,w,o);
function fit(){for(const q of E){const h=q.d.querySelector('.h');if(!h)continue;let z=parseFloat(h.style.fontSize);while(q.x+h.offsetWidth>q.max&&z>24){z-=2;h.style.fontSize=z+'px'}}if(UR)for(const q of E)if(!q.nm){q.d.style.left=(1080-q.x-q.d.offsetWidth)+'px';if(q.k=='left')q.k='right';else if(q.k=='right')q.k='left'}}
window.render=t=>{let s=0;while(s<SC.length-1&&t>=SC[s+1].t)s++;
 let shx=0,shy=0;for(const q of E)if(q.k=='slam'&&!q.soft&&t>=q.t+.1&&t<q.t+.42){const a=(1-(t-q.t-.1)/.32)*13;shx+=a*Math.sin((t-q.t)*95);shy+=a*Math.cos((t-q.t)*80)}
 stage.style.transform=`translate(${shx}px,${shy}px)`;
 SC.forEach((c,i)=>{const l=t-c.t,p=i?out(l/.42):1,vis=i==s||(i==s-1&&t-SC[s].t<.42);c.r.style.display=vis?'':'none';if(!vis)return;c.r.style.zIndex=i;c.r.style.transform=`translateY(${(1-p)*1330}px)`;const n=SC[i+1]?SC[i+1].t:END,k=1+.03*c01(l/(n-c.t));c.i.style.transform=`scale(${k})`});
 E.forEach((q,i)=>{const l=t-q.t,x=l-(q.o-q.t);if(l<0||x>.22){q.d.style.visibility='hidden';return}q.d.style.visibility='visible';let a=1,dx=0,dy=0,s=1,r=q.r;const sw=Math.sin(t*1.1+i*1.7);
  if(q.k=='up'){const p=back(l/.42);dy=(1-p)*170;a=c01(l/.1);r+=(1-p)*5}else if(q.k=='left'){dx=(back(l/.4)-1)*340;a=c01(l/.08)}else if(q.k=='right'){dx=(1-back(l/.4))*420;a=c01(l/.08)}
  else if(q.k=='slam'){const p=out(l/.16);s=1+(1-p)*1.1;a=c01(l/.07);s*=1-.05*Math.sin(Math.PI*c01((l-.16)/.2))}else if(q.k=='pop'){s=Math.max(.01,back(l/.28))}else if(q.k=='rise'){dy=(1-out(l/.7))*760}else if(q.k=='drop'){const p=out(l/.3);dy=-(1-p)*420;r+=(1-p)*-14;a=c01(l/.08)}
  if(q.fl!==0){r+=sw*.35;dy+=Math.cos(t*.9+i)*2.2}
  if(x>0){a*=1-x/.22;dy+=x*200}
  q.d.style.opacity=a;q.d.style.transform=`translate(${dx}px,${dy}px) rotate(${r}deg) scale(${s})`;
  if(q.hl)q.d.firstChild.style.backgroundSize=`${100*out((l-.16)/.32)}% 54%`;if(q.f)q.f(q.d,l,t)});
 let ci=CP.length-1;while(ci>0&&t<CP[ci][0])ci--;const cs=CP[ci][0],stale=s>0&&cs<SC[s].t-.35&&t>=SC[s].t+.1;cap.innerHTML=stale?'':CP[ci][1];const u=ci?out((t-cs)/.16):1;cap.style.opacity=u;cap.style.transform=`translateY(${(1-u)*16}px)`;
 src.innerHTML=(SR.find(c=>t>=c[0]&&t<c[1])||[0,0,''])[2]};
const boot=async()=>{if(UR)for(const L of [CP,SR])for(const r of L){const k=r.length-1;r[k]=r[k].replace(/₹[0-9][0-9.,]*[0-9]/g,'<bdi dir=ltr>$&</bdi>');if(L===SR)r[k]='<div>'+r[k]+'</div>'}await document.fonts.load('80px An');if(window.LANG=='te'){await document.fonts.load('80px Rb','క');await document.fonts.load('700 40px Nt','క')}await document.fonts.load('800 40px In');if(UR){document.body.classList.add('ur');await document.fonts.load('700 60px Nq','ا')}await document.fonts.ready;await Promise.all([...document.images].map(i=>i.decode().catch(()=>{window.BAD=(window.BAD||'')+i.src})));fit();render(0);document.title='ok'};
