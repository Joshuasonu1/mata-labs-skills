(function(){
"use strict";
var $=function(s){return document.querySelector(s)}, secs=[].slice.call(document.querySelectorAll("section")), N=secs.length;
var calm=matchMedia("(prefers-reduced-motion:reduce)").matches, approved=false, approvedAt=0;

document.querySelectorAll("h1,h2").forEach(function(h){var w=h.textContent.split(" ");h.setAttribute("aria-label",h.textContent);h.innerHTML=w.map(function(x,i){return'<span class="w" aria-hidden="true"><span style="transition-delay:'+(i*70)+'ms">'+x+"</span></span>"}).join(" ")});
/* ---------- page controls (no network, no link to the real app) ---------- */
var rail=$(".rail"),still=false; secs.slice(1).forEach(function(s){var a=document.createElement("a");a.href="#"+s.id;a.innerHTML="<i></i>"+s.dataset.name;rail.appendChild(a)});
document.querySelectorAll("[data-app]").forEach(function(a){a.href=(window.FLOWFORGE_URL||"").replace(/\/$/,"")+a.dataset.app});
var sent=false;function decide(v){approved=v===1;sent=v===2;approvedAt=performance.now();$("#ok").textContent=approved?"Undo":"Approve reel";$("#back").hidden=approved;$("#back").textContent=sent?"Undo":"Send it back";$("#ok").hidden=sent;$("#state").textContent=approved?"Approved. Scroll on to see it go out.":sent?"Sent back. FlowForge asks what to change.":"";$("#state").style.color=sent?"var(--ember)":""}
$("#ok").onclick=function(){decide(approved?0:1);if(!approved)this.focus()};$("#back").onclick=function(){decide(sent?0:2)};
var mo=$(".motion");mo.onclick=function(){still=!still;this.setAttribute("aria-pressed",still);this.lastElementChild.textContent=still?"Play motion":"Pause motion";dispatchEvent(new Event("wake"))};if(calm)mo.hidden=true;

var tops=[]; function measure(){tops=secs.map(function(s){return s.offsetTop})}
function progress(){ // 0..N-1, holds on each step then travels
  var y=scrollY,i=0;while(i<N-1&&y>=tops[i+1])i++;
  if(i>=N-1)return N-1; var f=(y-tops[i])/(tops[i+1]-tops[i]); return i+Math.max(0,Math.min(1,f));
}
var cur=-1; function mark(p){for(var z=0;z<rail.children.length;z++){var q=Math.max(0,Math.min(1,p-z-.42));if(z===N-2)q=p>N-1.3?1:0;rail.children[z].style.setProperty('--f',q.toFixed(3))}var i=Math.min(N-1,Math.floor(p+.5));if(i===cur)return;cur=i;secs.forEach(function(s,k){s.classList.toggle("on",k===i)});[].forEach.call(rail.children,function(a,k){k===i-1?a.setAttribute("aria-current","step"):a.removeAttribute("aria-current")})}
measure();mark(progress());

function fallback(){document.body.classList.add("nogl");addEventListener("scroll",function(){mark(progress())},{passive:true});addEventListener("resize",measure)}
var T=window.THREE, R; if(!T)return fallback();
try{R=new T.WebGLRenderer({canvas:$("#world"),antialias:true,powerPreference:"high-performance"})}catch(e){return fallback()}
if("outputColorSpace" in R)R.outputColorSpace="srgb";else R.outputEncoding=3001;
R.toneMapping=T.NoToneMapping;R.autoClear=false;
var phone=innerWidth<800, dpr=Math.min(devicePixelRatio||1,1.5),dprMin=Math.min(dpr,1.25),lite=false;

(document.fonts?Promise.race([document.fonts.load("650 40px 'Inter Variable'"),new Promise(function(r){setTimeout(r,1500)})]):Promise.resolve()).catch(function(){}).then(loadPics).then(build);
var IMG={},REELS=[];function pic(u){return new Promise(function(ok){var i=new Image();i.onload=i.onerror=function(){ok(i)};i.src=u})}
function loadPics(){var F=window.FRAMES||{},k=Object.keys(F);return Promise.all(k.map(function(n){return pic(F[n]).then(function(i){IMG[n]=i})}))}

function build(){
var FONT="'Inter Variable','Segoe UI',sans-serif", seed=7;
function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
function tex(w,h,draw){var c=document.createElement("canvas");c.width=w;c.height=h;draw(c.getContext("2d"),w,h);var t=new T.CanvasTexture(c);if("colorSpace" in t)t.colorSpace="srgb";else t.encoding=3001;t.anisotropy=R.capabilities.getMaxAnisotropy();return t}
var scene=new T.Scene(), BG=new T.Color(0x07080c);scene.background=BG;scene.fog=new T.FogExp2(0x080a12,.0185);
var root=new T.Group();scene.add(root);
var cam=new T.PerspectiveCamera(40,1,.1,320);

/* soft studio panels for reflections */
var env=new T.Scene();function pan(c,x,y,z,w,h){var m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({color:c,side:2}));m.position.set(x,y,z);m.lookAt(0,0,0);env.add(m)}
env.background=new T.Color(0x05070d);pan(0xffffff,0,9,2,12,3);pan(0x5a8cff,-9,2,3,3,12);pan(0x8b5cf6,9,1,-3,2,12);pan(0xffb070,4,-1,10,7,1);
var pm=new T.PMREMGenerator(R);scene.environment=pm.fromScene(env,.03).texture;

/* glow sprites */
var glowT=tex(256,256,function(g){var a=g.createRadialGradient(128,128,0,128,128,128);a.addColorStop(0,"rgba(255,255,255,1)");a.addColorStop(.22,"rgba(255,255,255,.42)");a.addColorStop(.55,"rgba(255,255,255,.1)");a.addColorStop(1,"rgba(255,255,255,0)");g.fillStyle=a;g.fillRect(0,0,256,256)});
function glow(c,s,o,x,y,z,p){var m=new T.Sprite(new T.SpriteMaterial({map:glowT,color:c,transparent:true,opacity:o,blending:2,depthWrite:false,fog:false}));m.scale.setScalar(s);m.position.set(x,y,z);(p||root).add(m);return m}

/* small painted scenes used as video frames */
var MIX=["a_02","c1_02","b_05","c5_02","a_10","c2_02","b_07","c3_01","a_13","p3_01","b_02","a_04"];
function picture(g,x,y,w,h,k){var im=IMG[typeof k==="string"?k:MIX[k%MIX.length]];if(!im||!im.width){g.fillStyle="#17338a";g.fillRect(x,y,w,h);return}
 var z=Math.max(w/im.width,h/im.height),sw=w/z,sh=h/z;g.drawImage(im,(im.width-sw)/2,(im.height-sh)*.4,sw,sh,x,y,w,h)}
function card(w,h,q){var s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+q,y);s.lineTo(-x-q,y);s.quadraticCurveTo(-x,y,-x,y+q);s.lineTo(-x,-y-q);s.quadraticCurveTo(-x,-y,-x-q,-y);s.lineTo(x+q,-y);s.quadraticCurveTo(x,-y,x,-y-q);s.lineTo(x,y+q);s.quadraticCurveTo(x,y,x+q,y);var g=new T.ShapeGeometry(s,8),a=g.attributes.position,u=g.attributes.uv;for(var i=0;i<a.count;i++)u.setXY(i,a.getX(i)/w+.5,a.getY(i)/h+.5);var n=a.count,P=[],U=[],X=[],q0=g.index.array;for(i=0;i<n;i++){P.push(a.getX(i),a.getY(i),0);U.push(u.getX(i),u.getY(i))}for(i=0;i<n;i++){P.push(a.getX(i),a.getY(i),-.004);U.push(1-u.getX(i),u.getY(i))}for(i=0;i<q0.length;i+=3){X.push(q0[i],q0[i+1],q0[i+2]);X.push(n+q0[i],n+q0[i+2],n+q0[i+1])}var G=new T.BufferGeometry();G.setAttribute('position',new T.Float32BufferAttribute(P,3));G.setAttribute('uv',new T.Float32BufferAttribute(U,2));G.setIndex(X);return G}
/* flowing film */
var film=tex(phone?2048:4096,256,function(g,w,h){var n=w/256;g.fillStyle="#05070d";g.fillRect(0,0,w,h);for(var i=0;i<n;i++)picture(g,i*256+6,38,244,180,i*5+1);g.fillStyle="#cfdcff";for(i=0;i<n*8;i++){g.fillRect(i*32+8,11,16,14);g.fillRect(i*32+8,231,16,14)}});
film.wrapS=1000;
function v(x,y,z){return new T.Vector3(x,y,z)}
var path=new T.CatmullRomCurve3([v(-28,1.1,15),v(-13,1.1,7),v(-1,1.7,-6),v(9,2.2,-17),v(15,3,-34),v(9,5,-55),v(-3,3.6,-65),v(0,3.7,-78),v(0,3.7,-92),v(5,3.2,-106),v(0,5.2,-121),v(8,3,-134),v(12,3,-152),v(8,4.4,-168),v(0,5,-167)]);
(function(){var FL=phone?16.8:33.6,n=700,len=path.getLength(),pos=[],uv=[],ix=[],side=new T.Vector3(),q=new T.Quaternion();
 for(var i=0;i<=n;i++){var u=i/n,p=path.getPointAt(u),t=path.getTangentAt(u);side.set(0,1,0).addScaledVector(t,-t.y).normalize();q.setFromAxisAngle(t,Math.sin(u*15)*.75);side.applyQuaternion(q).multiplyScalar(1.05);
  pos.push(p.x+side.x,p.y+side.y,p.z+side.z,p.x-side.x,p.y-side.y,p.z-side.z);uv.push(u*len/FL,1,u*len/FL,0);if(i<n){var a=i*2;ix.push(a,a+1,a+2,a+1,a+3,a+2)}}
 var G=new T.BufferGeometry();G.setAttribute("position",new T.Float32BufferAttribute(pos,3));G.setAttribute("uv",new T.Float32BufferAttribute(uv,2));G.setIndex(ix);
 root.add(new T.Mesh(G,new T.MeshBasicMaterial({map:film,side:2,color:0xd5deff})))})();

/* light running along the film */
var trailU={t:{value:0}};
[[0x2f6bff,1.7,.5,.9,.05],[0x9b6bff,-.9,1.5,.7,.035],[0xff8a3c,.7,-1.4,1.15,.035],[0x7ea4ff,-1.6,-.7,.55,.03]].forEach(function(a,i){
 var c=new T.CatmullRomCurve3(path.points.map(function(q,k){return v(q.x+a[1]*Math.cos(k*1.1),Math.max(.25,q.y+a[2]*Math.sin(k*1.4+i)),q.z)}));
 var m=new T.ShaderMaterial({transparent:true,blending:2,depthWrite:false,uniforms:{t:trailU.t,c:{value:new T.Color(a[0])},s:{value:a[3]},o:{value:i*.37}},
 vertexShader:"varying float u;void main(){u=uv.x;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
 fragmentShader:"varying float u;uniform float t,s,o;uniform vec3 c;void main(){float f=fract(u*7.-t*s*.32+o);float p=pow(f,9.);gl_FragColor=vec4(c*(.10+p*5.5),1.);}"});
 root.add(new T.Mesh(new T.TubeGeometry(c,phone?320:640,a[4],6),m))});

/* 0: the mark, forged */
var logo=new T.Group();root.add(logo);
(function(){var a=new T.Shape(),b=new T.Shape();function c(s,m){m.forEach(function(k){k.length===2?s.lineTo(k[0],-k[1]):s.bezierCurveTo(k[0],-k[1],k[2],-k[3],k[4],-k[5])})}
 a.moveTo(7,-31);c(a,[[9,18,15,9,27,9],[62,9],[56.5,21.5],[54.6,25.6,51.5,27.5,47.2,27.5],[22.5,27.5],[15.6,27.5,10.6,29,7,31]]);
 b.moveTo(2,-56);c(b,[[4.5,43.5,10.5,32.5,22,32.5],[53,32.5],[47.8,43.6],[46.2,47,43.6,48.5,40,48.5],[28.3,48.5],[26,48.5,24.3,49.6,23.3,51.8],[21.1,56]]);
 var m=new T.MeshPhysicalMaterial({color:0xffffff,metalness:.35,roughness:.2,clearcoat:1,clearcoatRoughness:.06,envMapIntensity:.9});
 m.onBeforeCompile=function(h){h.uniforms.t=trailU.t;
  h.vertexShader="varying vec3 vP;\n"+h.vertexShader.replace("#include <begin_vertex>","#include <begin_vertex>\nvP=position;");
  h.fragmentShader="varying vec3 vP;uniform float t;\n"+h.fragmentShader
  .replace("#include <color_fragment>","#include <color_fragment>\nfloat gk=clamp((vP.x+vP.y*.5+34.)/68.,0.,1.);diffuseColor.rgb=mix(vec3(.004,.035,.62),vec3(.02,.24,1.),gk);")
  .replace("#include <emissivemap_fragment>","#include <emissivemap_fragment>\nfloat rim=pow(1.-abs(dot(normalize(vNormal),normalize(vViewPosition))),2.2);float sw=vP.x*.8+vP.y-(fract(t*.13)*190.-95.);float band=exp(-sw*sw*.012)+.45*exp(-(sw+13.)*(sw+13.)*.09);totalEmissiveRadiance+=vec3(.0,.05,.42)*(.25+gk*.5)+vec3(.12,.42,1.5)*rim+vec3(.35,.62,1.25)*band*.75;")};
 [a,b].forEach(function(s){var g=new T.ExtrudeGeometry(s,{depth:9,bevelEnabled:true,bevelThickness:2.6,bevelSize:1.5,bevelSegments:12,curveSegments:32});g.translate(-32,32,-4.5);var o=new T.Mesh(g,m);logo.add(o)});
 logo.scale.setScalar(phone?.14:.165);logo.position.set(0,5,0)})();
glow(0x2f6bff,38,.3,0,6,-9);
var halo=new T.Group();halo.position.set(0,5.4,-5);root.add(halo);
[[7.3,.05,0x4d82ff,5],[8,.022,0x9b6bff,4],[6.7,.02,0xffa35c,4]].forEach(function(a){var c=new T.Color(a[2]).multiplyScalar(a[3]),o=new T.Mesh(new T.TorusGeometry(a[0],a[1],8,200,Math.PI*(a[0]>7.9?1.4:a[0]>7?1.75:.9)),new T.MeshBasicMaterial({color:c,fog:false}));o.rotation.z=a[0];halo.add(o)});

var orbit=new T.Group();orbit.position.set(0,5.2,-1);orbit.rotation.set(.44,0,-.16);root.add(orbit);var moons=[];
for(var oi=0;oi<13;oi++){(function(i){var m=tex(360,640,function(g,w,h){picture(g,0,0,w,h,[1,3,11,5,7,0,4,9,11,1,8,2,5][i])}),o=new T.Mesh(card(1.25,2.22,.13),new T.MeshBasicMaterial({map:m}));o.userData={a:i/13*6.2832,y:(i%3-1)*.55,r:7.9+(i%2)*.7};moons.push(o);orbit.add(o)})(oi)}
var pn=phone?2600:7000,pa=new Float32Array(pn*3),pb=new Float32Array(pn*3),pk=new Float32Array(pn);
(function(){var tri=[],tot=0,A=v(0,0,0),B=v(0,0,0),C=v(0,0,0);logo.children.forEach(function(o){var g=o.geometry.index?o.geometry.toNonIndexed():o.geometry,a=g.attributes.position;for(var i=0;i<a.count;i+=3){A.fromBufferAttribute(a,i);B.fromBufferAttribute(a,i+1);C.fromBufferAttribute(a,i+2);tot+=B.clone().sub(A).cross(C.clone().sub(A)).length();tri.push([tot,a,i])}});
 for(var i=0;i<pn;i++){var q=rnd()*tot,lo=0,hi=tri.length-1;while(lo<hi){var mi=(lo+hi)>>1;tri[mi][0]<q?lo=mi+1:hi=mi}var z=tri[lo],x=rnd(),y=rnd();if(x+y>1){x=1-x;y=1-y}A.fromBufferAttribute(z[1],z[2]);B.fromBufferAttribute(z[1],z[2]+1).sub(A);C.fromBufferAttribute(z[1],z[2]+2).sub(A);A.addScaledVector(B,x).addScaledVector(C,y);pa[i*3]=A.x;pa[i*3+1]=A.y;pa[i*3+2]=A.z;var th=rnd()*6.28,rr=60+rnd()*110;pb[i*3]=Math.cos(th)*rr;pb[i*3+1]=(rnd()-.35)*90;pb[i*3+2]=Math.sin(th)*rr;pk[i]=rnd()}})();
var pg=new T.BufferGeometry();pg.setAttribute("position",new T.BufferAttribute(pa,3));pg.setAttribute("far",new T.BufferAttribute(pb,3));pg.setAttribute("k",new T.BufferAttribute(pk,1));
var pu={t:trailU.t,e:{value:0},x:{value:0},px:{value:1}};
var swarm=new T.Points(pg,new T.ShaderMaterial({transparent:true,blending:2,depthWrite:false,uniforms:pu,
 vertexShader:"attribute vec3 far;attribute float k;uniform float t,e,x,px;varying float a;varying float w;void main(){float g=clamp(e*1.7-k*.7,0.,1.);g=1.-pow(1.-g,3.);vec3 f=far;float an=(1.-g)*3.5+t*.05*(1.-g);f.xz=mat2(cos(an),-sin(an),sin(an),cos(an))*f.xz;vec3 p=mix(f,position,g);p+=normalize(position+vec3(.01))*x*(18.+70.*k);p+=normal*0.;p.y+=sin(t*1.3+k*40.)*.5*g;vec4 m=modelViewMatrix*vec4(p,1.);a=(mix(1.,.0,smoothstep(.75,1.,g))+smoothstep(0.,.2,x)+step(.93,k)*(.5+.5*sin(t*3.+k*300.)))*(1.-smoothstep(.55,1.,x));w=k;gl_PointSize=px*(26.+60.*k*k)/-m.z;gl_Position=projectionMatrix*m;}",
 fragmentShader:"varying float a;varying float w;void main(){float d=length(gl_PointCoord-.5);float s=smoothstep(.5,.0,d);vec3 c=w<.55?vec3(.25,.5,1.6):w<.85?vec3(.75,.45,1.7):vec3(1.7,.8,.3);gl_FragColor=vec4(c*s*s*a*1.5,1.);}"}));swarm.frustumCulled=false;logo.add(swarm);

/* speed streaks: only seen while scrolling */
var sn=phone?120:300,sp=new Float32Array(sn*6),sc=new Float32Array(sn*6);for(var si0=0;si0<sn;si0++){var sa=rnd()*6.28,sr=5+rnd()*15,z0=20-rnd()*270,ln=3+rnd()*9,cc=[[.3,.55,1.5],[.7,.45,1.6],[1.5,.75,.35]][si0%7===0?2:si0%2];for(var se=0;se<2;se++){var b0=(si0*2+se)*3;sp[b0]=Math.cos(sa)*sr;sp[b0+1]=Math.abs(Math.sin(sa)*sr*.8)+1;sp[b0+2]=z0-se*ln;for(var ch=0;ch<3;ch++)sc[b0+ch]=se?0:cc[ch]*1.6}}
var sg=new T.BufferGeometry();sg.setAttribute("position",new T.BufferAttribute(sp,3));sg.setAttribute("color",new T.BufferAttribute(sc,3));var streaks=new T.LineSegments(sg,new T.LineBasicMaterial({vertexColors:true,transparent:true,opacity:0,blending:2,depthWrite:false,fog:false}));streaks.frustumCulled=false;root.add(streaks);

/* 1: topics */
var topics=[["Assembly","a_02"],["Gold price","c1_02"],["Parliament","b_07"],["Hyderabad","c5_02"],["7 vs 6","a_04"],["Cash","c2_02"],["Rajya Sabha","b_02"],["Jewellery","c3_01"],["Lok Sabha","b_05"]], cards=[];
topics.forEach(function(t,i){var pick=i===4,m=tex(512,320,function(g,w,h){g.fillStyle=pick?"#2f6bff":"#121625";g.fillRect(0,0,w,h);picture(g,0,0,w,h*.68,t[1]);g.fillStyle=pick?"#fff":"#dfe3f2";g.font="650 56px "+FONT;g.fillText(t[0],28,h-32)});
 var c=i%3-1,r=Math.floor(i/3)-1,o=new T.Mesh(new T.BoxGeometry(4.2,2.62,.16),[0,0,0,0,1,0].map(function(f){return f?new T.MeshBasicMaterial({map:m,color:pick?0xffffff:0xa3abc4}):new T.MeshStandardMaterial({color:0x1a2036,metalness:.6,roughness:.35})}));
 o.position.set(c*4.7,5.4-r*3.05,-46-Math.abs(c)*-1.1-(rnd()*1.6));o.rotation.y=-c*.13;o.userData={y:o.position.y,k:rnd()*6,z:o.position.z,pick:pick};cards.push(o);root.add(o)});
glow(0x2f6bff,16,.4,0,5.4,-47.5);

/* 2: gates and voice */
var gates=[],bars=[];
for(var i=0;i<7;i++){var s=new T.Shape(),w=3.1,h=5.5;s.moveTo(-w,-h);s.lineTo(w,-h);s.lineTo(w,h);s.lineTo(-w,h);var ho=new T.Path(),d=.16;ho.moveTo(-w+d,-h+d);ho.lineTo(-w+d,h-d);ho.lineTo(w-d,h-d);ho.lineTo(w-d,-h+d);s.holes.push(ho);
 var gm=new T.Mesh(new T.ExtrudeGeometry(s,{depth:.3,bevelEnabled:false}),new T.MeshStandardMaterial({color:0x2a3564,metalness:.8,roughness:.25,emissive:0x2f6bff,emissiveIntensity:.3}));gm.position.set(0,5.6,-76-i*3.2);root.add(gm);gates.push(gm)}
var bg=new T.BoxGeometry(.13,1,.13),bm=new T.InstancedMesh(bg,new T.MeshBasicMaterial({color:new T.Color(0x5b8cff).multiplyScalar(2.6)}),120),M=new T.Matrix4(),Q=new T.Quaternion(),S=new T.Vector3(),V=new T.Vector3();bm.frustumCulled=false;root.add(bm);

/* 3: forge */
var forge=new T.Group();forge.position.set(0,5.2,-121);root.add(forge);
var core=new T.Mesh(new T.IcosahedronGeometry(1.7,4),new T.MeshBasicMaterial({color:new T.Color(0xff8a30).multiplyScalar(2.6),fog:false}));forge.add(core);
glow(0xff7a22,13,.7,0,0,0,forge);glow(0xff5a10,32,.3,0,0,-3,forge);
var rings=[];[2.9,3.5].forEach(function(r,i){var o=new T.Mesh(new T.TorusGeometry(r,.1,14,110),new T.MeshStandardMaterial({color:0xc6ccdf,metalness:1,roughness:.18}));o.rotation.x=1+i*.7;forge.add(o);rings.push(o)});
var wheel=new T.Group();wheel.position.y=-1.7;forge.add(wheel);
for(i=0;i<12;i++){(function(i){var m=tex(360,640,function(g,w,h){picture(g,0,0,w,h,[1,3,0,5,7,4,3,9,11,1,8,5][i]);});
 var o=new T.Mesh(card(1.8,3.2,.16),new T.MeshBasicMaterial({map:m,color:0xc9cfe6})),a=i/12*Math.PI*2;o.position.set(Math.cos(a)*7,Math.sin(i*2.1)*.7,Math.sin(a)*7);o.rotation.y=-a+Math.PI/2;wheel.add(o)})(i)}
var fl=new T.PointLight(0xff8a3c,5,24,1.6);fl.position.copy(forge.position);root.add(fl);
var ne=phone?160:380,ep=new Float32Array(ne*3),es=[];for(i=0;i<ne;i++)es.push([rnd()*6.3,rnd()*7+.6,rnd(),.05+rnd()*.12]);
var eg=new T.BufferGeometry();eg.setAttribute("position",new T.BufferAttribute(ep,3));var em=new T.Points(eg,new T.PointsMaterial({map:glowT,color:0xffa257,size:.24,transparent:true,blending:2,depthWrite:false}));em.position.set(0,0,-121);em.frustumCulled=false;root.add(em);

/* 4: the reel, waiting */
var reelC=document.createElement("canvas"),reelG=reelC.getContext("2d"),reelI=-1;reelC.width=576;reelC.height=1024;
var reelT=new T.CanvasTexture(reelC);if("colorSpace" in reelT)reelT.colorSpace="srgb";else reelT.encoding=3001;reelT.generateMipmaps=false;reelT.minFilter=T.LinearFilter;reelT.anisotropy=8;
function playReel(q){if(REELS.length<(window.REEL||[]).length)return;var n=Math.floor(q*8)%(REELS.length+10);n=Math.min(n,REELS.length-1);if(n===reelI||!REELS[n].width)return;reelI=n;reelG.drawImage(REELS[n],0,0,576,1024);reelT.needsUpdate=true}
(function(){var U=window.REEL||[],n=0;if(!U.length)return;pic(U[U.length-1]).then(function(i){reelG.drawImage(i,0,0,576,1024);reelT.needsUpdate=true});function nx(){if(n>=U.length)return;var k=n++;pic(U[k]).then(function(i){REELS[k]=i;setTimeout(nx,20)})}setTimeout(nx,3500)})();var ph=new T.Group();ph.position.set(0,5.9,-164);root.add(ph);
function slab(w,h,r,d,m){var s=new T.Shape(),x=-w/2,y=-h/2;s.moveTo(x+r,y);s.lineTo(x+w-r,y);s.quadraticCurveTo(x+w,y,x+w,y+r);s.lineTo(x+w,y+h-r);s.quadraticCurveTo(x+w,y+h,x+w-r,y+h);s.lineTo(x+r,y+h);s.quadraticCurveTo(x,y+h,x,y+h-r);s.lineTo(x,y+r);s.quadraticCurveTo(x,y,x+r,y);return new T.Mesh(new T.ExtrudeGeometry(s,{depth:d,bevelEnabled:true,bevelSize:.05,bevelThickness:.05,bevelSegments:4,curveSegments:16}),m)}
ph.add(slab(5.9,10.2,.6,.45,new T.MeshPhysicalMaterial({color:0x1c2233,metalness:.9,roughness:.22,clearcoat:1})));
var scr=new T.Mesh(new T.PlaneGeometry(5.5,9.78),new T.MeshBasicMaterial({map:reelT}));scr.position.z=.53;ph.add(scr);
var edgeM=new T.MeshBasicMaterial({color:0x5b8cff}),edge=slab(6.2,10.5,.72,.05,edgeM);edge.position.z=-.12;ph.add(edge);
var phG=glow(0x2f6bff,24,.5,0,0,-3,ph);

/* 5: out into the world */
var gone=[],gt=[0,1,3,4,5,7,8,9,11].map(function(k){return tex(360,640,function(g,w,h){picture(g,0,0,w,h,k)})});
for(i=0;i<44;i++){var o=new T.Mesh(card(2.3,4.1,.2),new T.MeshBasicMaterial({map:gt[(i*4+Math.floor(i/2)*3)%9]})),sd=i%2?1:-1;o.position.set(sd*(5.4+Math.floor(i/2)%3*3.2),2.6,-193-(sd<0?13:0)-Math.floor(i/2)*4.2);o.rotation.y=-sd*.5;o.userData.k=i;gone.push(o);root.add(o)}
glow(0x3d78ff,120,.75,0,8,-292);glow(0xffffff,34,.5,0,4,-290);

/* dust, lights, floor */
var dn=phone?350:900,dp=new Float32Array(dn*3);for(i=0;i<dn;i++){dp[i*3]=(rnd()-.5)*60;dp[i*3+1]=rnd()*22;dp[i*3+2]=24-rnd()*290}
var dg=new T.BufferGeometry();dg.setAttribute("position",new T.BufferAttribute(dp,3));var dust=new T.Points(dg,new T.PointsMaterial({map:glowT,color:0x9fb8ff,size:.13,transparent:true,opacity:.6,blending:2,depthWrite:false}));root.add(dust);
var key=new T.DirectionalLight(0xdfe8ff,1.15);key.position.set(-6,14,12);root.add(key);root.add(new T.HemisphereLight(0x6f8cff,0x080a12,.7));
var rip={t:trailU.t,m:{value:new T.Vector3(0,0,0)}};
var floor=new T.Mesh(new T.PlaneGeometry(400,460),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:rip,vertexShader:"varying vec3 w;varying float d;void main(){vec4 p=modelMatrix*vec4(position,1.);w=p.xyz;vec4 e=viewMatrix*p;d=-e.z;gl_Position=projectionMatrix*e;}",
 fragmentShader:"uniform float t;uniform vec3 m;varying vec3 w;varying float d;float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}void main(){float wet=n(w.xz*.32)*.65+n(w.xz*1.1)*.35;float a=mix(.93,.66,smoothstep(.2,.8,wet));a=mix(a,.74,smoothstep(14.,70.,d))*(1.-smoothstep(45.,190.,d));float q=length(w.xz-m.xy);float rg=pow(.5+.5*sin(q*2.6-t*5.),8.)*exp(-q*.42)*m.z;gl_FragColor=vec4(vec3(.0022,.003,.0075)+vec3(.06,.2,.9)*(rg*.8+exp(-q*q*.12)*.10*m.z),a);}"}));floor.rotation.x=-Math.PI/2;floor.position.set(0,0,-130);floor.renderOrder=-1;scene.add(floor);
var skyU={t:trailU.t,a:{value:new T.Color()},b:{value:new T.Color()}};
var sky=new T.Mesh(new T.SphereGeometry(250,32,20),new T.ShaderMaterial({side:1,depthWrite:false,fog:false,uniforms:skyU,vertexShader:"varying vec3 q;void main(){q=normalize(position);gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
 fragmentShader:"varying vec3 q;uniform float t;uniform vec3 a,b;float h(vec2 p){return fract(sin(dot(p,vec2(41.3,289.1)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}void main(){float y=abs(q.y);vec2 p=vec2(q.x*2.6+q.z*.8,y*1.8);float w=n(p*1.4+t*.035)+.5*n(p*3.-t*.05);float c=smoothstep(.55,1.35,w+.35*(1.-y))*exp(-y*2.3);vec3 k=vec3(.0024,.0032,.0085)+mix(a,b,n(p*.9+4.))*c*.15+a*.055*exp(-y*13.);gl_FragColor=vec4(k,1.);}"}));sky.frustumCulled=false;scene.add(sky);
var SKY=[[0x1747ff,0x6b2cff],[0x1c4dff,0x0f86c9],[0x4a2cff,0x1747ff],[0xff5a14,0x3a2bd0],[0x1c5cff,0x12a0a8],[0x2f6bff,0x6b3cff]].map(function(c){return[new T.Color(c[0]),new T.Color(c[1])]});

/* glow: draw to a buffer, blur the bright parts, add them back */
var HF=T.HalfFloatType,o1={type:HF,depthBuffer:false},main=new T.WebGLRenderTarget(4,4,{type:HF,samples:2}),L=[0,1,2,3].map(function(){return[new T.WebGLRenderTarget(4,4,o1),new T.WebGLRenderTarget(4,4,o1)]});
var qs=new T.Scene(),qc=new T.OrthographicCamera(-1,1,1,-1,0,1),quad=new T.Mesh(new T.PlaneGeometry(2,2));quad.frustumCulled=false;qs.add(quad);var VS="varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}";
function sm(f,u){return new T.ShaderMaterial({vertexShader:VS,fragmentShader:f,uniforms:u,depthTest:false,depthWrite:false})}
var mB=sm("varying vec2 u;uniform sampler2D s;void main(){vec3 c=min(texture2D(s,u).rgb,vec3(6.));float m=max(c.r,max(c.g,c.b));gl_FragColor=vec4(c*smoothstep(.75,1.5,m),1.);}",{s:{value:null}});
var mG=sm("varying vec2 u;uniform sampler2D s;uniform vec2 d;void main(){vec3 c=texture2D(s,u).rgb*.227;c+=(texture2D(s,u+d*1.385).rgb+texture2D(s,u-d*1.385).rgb)*.316;c+=(texture2D(s,u+d*3.23).rgb+texture2D(s,u-d*3.23).rgb)*.0703;gl_FragColor=vec4(c,1.);}",{s:{value:null},d:{value:new T.Vector2()}});
var mC=sm("varying vec2 u;uniform sampler2D s,a,b,c,e;uniform float t,fl;float h(vec2 p){return fract(sin(dot(p,vec2(12.9,78.2)))*43758.5);}void main(){vec3 k=texture2D(s,u).rgb;k+=texture2D(a,u).rgb*.42+texture2D(b,u).rgb*.36+texture2D(c,u).rgb*.3+texture2D(e,u).rgb*.24;k*=1.+fl;k=max(mix(vec3(dot(k,vec3(.3,.59,.11))),k,1.16),0.);float m=max(k.r,max(k.g,k.b));float n=m<.7?m:.7+.3*(1.-exp(-(m-.7)/.45));k*=n/max(m,.0001);k=mix(k,vec3(n),smoothstep(1.2,5.,m)*.75);k*=1.-.55*smoothstep(.35,.95,length((u-.5)*vec2(1.05,1.)));k=mix(k*12.92,1.055*pow(max(k,vec3(0.)),vec3(1./2.4))-.055,step(.0031308,k));k+=(h(u*vec2(917.,653.)+fract(t))-.5)*.012;gl_FragColor=vec4(k,1.);}",{s:{value:null},a:{value:null},b:{value:null},c:{value:null},e:{value:null},t:trailU.t,fl:{value:0}});
function trailLite(){streaks.visible=false}
function pass(m,to){quad.material=m;R.setRenderTarget(to);R.render(qs,qc)}
function sizeRT(){var w=Math.round(W*dpr),h=Math.round(H*dpr);main.setSize(w,h);L.forEach(function(l,i){var q=Math.pow(2,i+2);l[0].setSize(Math.ceil(w/q),Math.ceil(h/q));l[1].setSize(Math.ceil(w/q),Math.ceil(h/q))})}
function post(){mB.uniforms.s.value=main.texture;pass(mB,L[0][0]);L.forEach(function(l,i){mG.uniforms.s.value=i?L[i-1][0].texture:l[0].texture;mG.uniforms.d.value.set(1/l[0].width,0);pass(mG,l[1]);mG.uniforms.s.value=l[1].texture;mG.uniforms.d.value.set(0,1/l[0].height);pass(mG,l[0])});
 var q=mC.uniforms;q.s.value=main.texture;q.a.value=L[0][0].texture;q.b.value=L[1][0].texture;q.c.value=L[2][0].texture;q.e.value=L[3][0].texture;pass(mC,null)}

/* camera: step, position, look, sideways shift of the picture */
var K=[[0,0,4.6,21,0,5,0,1],[.5,13,5.4,0,3,5,-30,.3],[1,1.5,5.4,-27,0,5.2,-47,1],[1.5,-13,6,-50,-1,5,-78,.3],[2,-9,5.2,-64,0,5.2,-85,1],[2.5,-11.5,5.5,-94,0,5,-118,.3],[3,-1.5,10.6,-101,0,4.6,-121,1],[3.5,-13,6.5,-126,0,5.4,-158,.3],[4,-3,5.6,-145.5,0,5.7,-164,1],[4.5,-10,7.5,-164,0,5,-196,.2],[5,0,6.6,-172,0,5,-215,.95]];
function at(p,j){var i=0;while(i<K.length-2&&p>K[i+1][0])i++;var a=K[Math.max(0,i-1)][j],b=K[i][j],c=K[i+1][j],d=K[Math.min(K.length-1,i+2)][j],t=Math.max(0,Math.min(1,(p-K[i][0])/.5));
 return .5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t*t*t)}
function hold(p){var i=Math.floor(p),f=p-i;f=Math.max(0,Math.min(1,(f-.2)/.75));return i+f*f*(3-2*f)}

var W,H,fov,safeX=0,safeY=0;function safe(){var x=0,y=1e9;document.querySelectorAll('#top .w,#top p').forEach(function(e){var b=e.getBoundingClientRect(),q=$('#top .copy').getBoundingClientRect().top;x=Math.max(x,b.right);y=Math.min(y,b.top-q)});safeX=x/W*2-1+.13;safeY=1-y/H*2+.2}
function size(){W=innerWidth;H=innerHeight;phone=W<800;R.setPixelRatio(dpr);R.setSize(W,H,false);sizeRT();cam.aspect=W/H;safe();fov=cam.fov=W/H<1?60:W/H<1.5?54:40;measure()}
size();var rt;addEventListener("resize",function(){if(innerWidth===W&&Math.abs(innerHeight-H)<120&&phone)return;clearTimeout(rt);rt=setTimeout(function(){size();go()},80)});
var mx=0,my=0,sx=0,sy=0,moved=0,stop=false,ray=new T.Raycaster(),nd=new T.Vector2(),hit=new T.Vector3(),gp=new T.Plane(new T.Vector3(0,1,0),0);if(matchMedia("(pointer:fine)").matches&&!calm)addEventListener("pointermove",function(e){moved=1;mx=e.clientX/W-.5;my=e.clientY/H-.5});

var born=performance.now(),vel=0,skipIntro=calm||scrollY>60,p=hold(progress()),last=0,slow=0,t=0,run=false,blue=new T.Color(0x5b8cff),green=new T.Color(0x4ade9b);
function frame(now){
 run=false;if(document.hidden||stop)return;var dt=Math.min(.05,(now-last)/1000||.016);
 if(last&&now-last>32&&now-last<200){if(now-born>4500&&++slow>45){slow=0;if(dpr>dprMin){dpr=dprMin;R.setPixelRatio(dpr);R.setSize(W,H,false);sizeRT()}else if(!lite){lite=true;dust.visible=false;pg.setDrawRange(0,Math.round(pn*.45))}}}else slow=Math.max(0,slow-1);last=now;
 if(!calm&&!still)t+=dt;var raw=progress();mark(raw);var goal=hold(raw);p=calm?goal:p+(goal-p)*(1-Math.exp(-dt*6));
 sx+=(mx-sx)*.05;sy+=(my-sy)*.05;
 var np=skipIntro?1:Math.min(1,(now-born)/2600),e=1-Math.pow(1-np,4),q=1-e;vel+=(Math.min(1,Math.abs(goal-p)*2.2)-vel)*.12;
 var nf=fov+vel*11;if(Math.abs(nf-cam.fov)>.01){cam.fov=nf}
 cam.position.set(at(p,1)+sx*2.4+q*12,at(p,2)-sy*1.3-q*3.6,at(p,3)-q*9);cam.lookAt(at(p,4),at(p,5),at(p,6));
 var sh=at(p,7);if(phone)cam.setViewOffset(W,H,0,H*(H<700?.115:.155),W,H);else cam.setViewOffset(W,H,-W*(W/H<1.5?.235:.2)*sh,0,W,H);
 trailU.t.value=t;pu.e.value=calm?1:Math.min(1,np*1.02);pu.x.value=calm?0:Math.max(0,Math.min(1,(p-.03)*2.2));pu.px.value=H*dpr/810;
 cards.forEach(function(c){c.visible=p<1.9});forge.visible=em.visible=p>1.5&&p<3.9;orbit.visible=p<.95;moons.forEach(function(o){var u=o.userData,a=u.a+t*.16+q*4,rr=u.r*(1+q*1.6+Math.max(0,p-.05)*1.2);o.position.set(Math.cos(a)*rr,u.y+Math.sin(t*.7+u.a*3)*.18,Math.sin(a)*rr);o.rotation.y=-a+Math.PI/2+.5*Math.sin(a);var de=.5+.5*Math.sin(a);o.updateWorldMatrix(true,false);hit.setFromMatrixPosition(o.matrixWorld).project(cam);var fr=phone?Math.min(1,Math.max(0,(hit.y-safeY)/.12)):Math.min(1,Math.max(0,(hit.x-safeX)/.14));fr=fr*fr*(3-2*fr);o.scale.setScalar(Math.max(.001,fr));o.visible=fr>.01;o.material.color.setScalar(.45+.6*de)});
 streaks.material.opacity=Math.min(1,vel*1.5);streaks.visible=vel>.01;
 if(moved){nd.set(mx*2,-my*2);ray.setFromCamera(nd,cam);if(ray.ray.intersectPlane(gp,hit)&&hit.distanceTo(cam.position)<70){rip.m.value.x+=(hit.x-rip.m.value.x)*.14;rip.m.value.y+=(hit.z-rip.m.value.y)*.14;rip.m.value.z+=(1-rip.m.value.z)*.05}else rip.m.value.z*=.95}film.offset.x-=dt*(calm||still?0:(phone?.045:.0225)*(1+vel*9));halo.rotation.z=t*.12+q*3;halo.scale.setScalar(.4+.6*e);halo.visible=p<1;mC.uniforms.fl.value=q*q*.9;
 var si=Math.min(N-2,Math.floor(p)),sf=p-si;skyU.a.value.copy(SKY[si][0]).lerp(SKY[si+1][0],sf);skyU.b.value.copy(SKY[si][1]).lerp(SKY[si+1][1],sf);sky.position.copy(cam.position).setY(0);
 if(p>3.3&&p<4.7&&!calm)playReel(t);
 logo.rotation.y=-.42+Math.sin(t*.45)*.16+sx*.7-q*2.4;
 cards.forEach(function(c){var u=c.userData;c.position.y=u.y+Math.sin(t*.8+u.k)*.1;c.position.z=u.z+(u.pick?2.6*Math.max(0,1-Math.abs(p-1)*1.6):0)});
 gates.forEach(function(g,i){g.material.emissiveIntensity=.25+1.5*Math.pow(Math.max(0,Math.sin(t*1.7-i*.7)),6)});
 for(var i=0;i<120;i++){var x=i/119,a=.12+2.1*Math.abs(Math.sin(x*31+t*2.3)*Math.sin(x*11-t*1.3))*Math.sin(x*Math.PI);V.set(i%2?2.5:-2.5,1.2+a/2,-74-x*24);S.set(1,a,1);M.compose(V,Q,S);bm.setMatrixAt(i,M)}bm.instanceMatrix.needsUpdate=true;
 wheel.rotation.y=t*.22;rings[0].rotation.y=t*.7;rings[1].rotation.y=-t*.5;core.scale.setScalar(1+Math.sin(t*3)*.03);
 for(i=0;i<ne;i++){var e=es[i],l=(e[2]+t*e[3])%1,r=e[1]*(.25+l);ep[i*3]=Math.cos(e[0]+l*2)*r;ep[i*3+1]=1.5+l*13;ep[i*3+2]=Math.sin(e[0]+l*2)*r}eg.attributes.position.needsUpdate=true;
 var ap=approved?calm?1:Math.min(1,(now-approvedAt)/600):0;edgeM.color.copy(blue).lerp(green,ap);if(sent)edgeM.color.set(0xff8a3c);phG.material.color.copy(edgeM.color);edgeM.color.multiplyScalar(2.6+2.5*Math.max(0,1-Math.abs(ap-.5)*2));gates.forEach(function(g){g.visible=p>.55});bm.visible=p>.55;ph.visible=p>3.25;gone.forEach(function(o){o.visible=p>3.6});logo.visible=p<1.2;ph.rotation.y=-.1+Math.sin(t*.5)*.05;ph.position.y=5.9+Math.sin(t*.7)*.08;
 gone.forEach(function(o){var u=o.userData;if(u.z===undefined){u.z=o.position.z;u.x=o.position.x;u.r=o.rotation.y}var w0=u.x<0?-206:-193,f=((w0-u.z)/92.4+t*.022)%1,l=f*f,nr=u.x<0&&!phone?Math.max(0,Math.min(1,(f-.09)*9)):1;o.position.set((u.x<0&&!phone?Math.max(u.x,-8)*.62:u.x)*(1-l*.45),2.6+Math.sin(t*.8+u.k)*.14+l*13,w0-f*92.4);o.rotation.y=u.r*(1-l);o.scale.setScalar(Math.max(.001,Math.min(1,f*14)*nr))});
 dust.position.y=Math.sin(t*.15)*.6;
 /* mirror pass, then a dark see-through floor, then the real pass */
 if(lite)trailLite();cam.updateProjectionMatrix();R.setRenderTarget(main);R.clear();root.scale.y=-1;floor.visible=false;sky.visible=true;scene.background=BG;R.render(scene,cam);
 R.clearDepth();scene.background=null;root.scale.y=1;floor.visible=true;sky.visible=false;R.render(scene,cam);post();
 if(!calm&&(!still||np<1||vel>.004)||Math.abs(goal-p)>.001||(now-approvedAt<700))go()
}
function go(){if(!run){run=true;requestAnimationFrame(frame)}}
addEventListener("scroll",go,{passive:true});$("#ok").addEventListener("click",go);$("#back").addEventListener("click",go);addEventListener("wake",go);document.addEventListener("visibilitychange",function(){last=0;go()});
window.__mock={pause:function(v){stop=v;go()},ready:Math.round(performance.now()),gpu:function(){var g=R.getContext(),e=g.getExtension('WEBGL_debug_renderer_info');return e?g.getParameter(e.UNMASKED_RENDERER_WEBGL):''},info:function(){return{p:p,dpr:dpr,p5:slow}}};go();
}
})();
