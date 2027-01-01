import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
export {THREE};
export const scene=new THREE.Scene();
const mats={};
export const mat=(c,o={})=>{const k=c+JSON.stringify(o);return mats[k]??=new THREE.MeshStandardMaterial({color:c,roughness:.55,metalness:0,...o})};
export const glow=(c,op=1)=>mats['g'+c+op]??=new THREE.MeshBasicMaterial({color:c,transparent:op<1,opacity:op,depthWrite:op>=1,toneMapped:false});
const geos={};
export function box(w,h,d,c,x=0,y=0,z=0,p=scene,r=.08){
  const k=[w,h,d,r].join();const g=geos[k]??=(r?new RoundedBoxGeometry(w,h,d,2,Math.min(r,w/2.1,h/2.1,d/2.1)):new THREE.BoxGeometry(w,h,d));
  const m=new THREE.Mesh(g,typeof c=='object'?c:mat(c));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
export function cyl(r1,r2,h,c,x,y,z,p=scene,s=24){const m=new THREE.Mesh(geos['c'+[r1,r2,h,s]]??=new THREE.CylinderGeometry(r1,r2,h,s),typeof c=='object'?c:mat(c));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
export function ball(r,c,x,y,z,p=scene,d=1){const m=new THREE.Mesh(geos['b'+r+d]??=new THREE.IcosahedronGeometry(r,d),typeof c=='object'?c:mat(c,{flatShading:true}));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
export const grp=(p=scene,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
export function ctex(w,h,f){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=4;return t}
// ---------- caras ----------
const faces={};
export function face(e,open){const k=e+(open?1:0);return faces[k]??=new THREE.MeshBasicMaterial({transparent:true,toneMapped:true,polygonOffset:true,polygonOffsetFactor:-2,map:ctex(256,256,(g)=>{
  g.lineCap='round';g.lineJoin='round';g.fillStyle='#161616';g.strokeStyle='#161616';g.lineWidth=11;
  const eye=(x,y,a,b)=>{g.fillStyle='#161616';g.beginPath();g.ellipse(x,y,a,b,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(x+a*.3,y-b*.42,a*.34,b*.28,0,0,7);g.fill()};
  const L=(...p)=>{g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)g.lineTo(p[i],p[i+1]);g.stroke()};
  const arc=(x,y,r,a,b)=>{g.beginPath();g.arc(x,y,r,a,b);g.stroke()};
  const mouth=(w,h,y=180)=>{g.fillStyle='#7a1420';g.beginPath();g.ellipse(128,y,w,h,0,0,7);g.fill();g.lineWidth=8;g.stroke();g.fillStyle='#ff7d8b';g.beginPath();g.ellipse(128,y+h*.5,w*.6,h*.35,0,0,7);g.fill()};
  const grin=(t=158,d=46)=>{g.fillStyle='#7a1420';g.beginPath();g.moveTo(70,t);g.quadraticCurveTo(128,t+14,186,t);g.quadraticCurveTo(176,t+d+18,128,t+d+18);g.quadraticCurveTo(80,t+d+18,70,t);g.fill();g.save();g.clip();g.fillStyle='#fff';g.fillRect(60,t-10,140,26);g.fillStyle='#ff7d8b';g.beginPath();g.ellipse(128,t+d+16,34,16,0,0,7);g.fill();g.restore();g.lineWidth=8;g.stroke()};
  if(e=='happy'){eye(84,104,16,25);eye(172,104,16,25);L(62,62,84,54,102,58);L(154,58,172,54,194,62);open?grin():arc(128,140,46,.35,Math.PI-.35)}
  else if(e=='blink'){L(66,106,102,106);L(154,106,190,106);arc(128,140,46,.35,Math.PI-.35)}
  else if(e=='laugh'){L(64,112,84,92,104,112);L(152,112,172,92,192,112);grin(144,open?62:44)}
  else if(e=='smug'){eye(84,108,16,18);eye(172,108,16,18);g.lineWidth=14;L(58,78,106,88);L(150,88,198,70);open?mouth(26,16):(g.beginPath(),g.moveTo(88,176),g.quadraticCurveTo(140,196,182,160),g.stroke())}
  else if(e=='sad'){eye(84,112,16,23);eye(172,112,16,23);L(58,84,102,66);L(154,66,198,84);open?mouth(18,13):arc(128,212,36,Math.PI+.5,-.5);g.fillStyle='#59c3ff';g.beginPath();g.ellipse(64,150,8,14,0,0,7);g.fill()}
  else if(e=='shock'){for(const x of[82,174]){g.fillStyle='#fff';g.beginPath();g.ellipse(x,104,30,36,0,0,7);g.fill();g.lineWidth=7;g.stroke();g.fillStyle='#161616';g.beginPath();g.arc(x,106,11,0,7);g.fill()}g.lineWidth=11;L(52,50,104,40);L(152,40,204,50);mouth(22,open?34:28,192)}
  else if(e=='angry'){eye(84,112,16,20);eye(172,112,16,20);g.lineWidth=15;L(54,70,108,94);L(148,94,202,70);open?mouth(30,18):L(94,182,162,182)}
  else if(e=='think'){eye(84,104,16,24);eye(180,100,16,24);g.lineWidth=14;L(58,70,104,66);L(154,46,204,56);L(106,186,154,176)}
  else if(e=='scared'){for(const x of[84,172]){g.fillStyle='#fff';g.beginPath();g.ellipse(x,106,26,32,0,0,7);g.fill();g.lineWidth=7;g.stroke();g.fillStyle='#161616';g.beginPath();g.arc(x,108,8,0,7);g.fill()}g.lineWidth=11;L(56,66,100,46);L(156,46,200,66);L(82,186,98,174,114,188,130,174,146,188,162,174,176,186)}
 })})}
// ---------- avatar clasico de bloques ----------
const headGeo=new THREE.CylinderGeometry(.64,.64,1.24,32);
{ // cilindro con bordes redondeados
 const p=[];for(let i=0;i<=6;i++){const a=i/6*Math.PI/2;p.push(new THREE.Vector2(.5+.16*Math.sin(a),-.62+.16*(1-Math.cos(a))))}for(let i=0;i<=6;i++){const a=i/6*Math.PI/2;p.push(new THREE.Vector2(.5+.16*Math.cos(a),.46+.16*Math.sin(a)))}
 p.unshift(new THREE.Vector2(0,-.62));p.push(new THREE.Vector2(0,.62));headGeo.copy(new THREE.LatheGeometry(p,32))}
const faceGeo=new THREE.CylinderGeometry(.668,.668,1.14,24,1,true,-.84,1.68);
export function avatar(o){const g=grp(),b=grp(g,0,2,0);
 const sk=o.skin??'#f2c79b',sh=o.shirt,pt=o.pants;
 const a={g,b,o,S:o.scale??1};
 box(2,2,1,sh,0,1,0,b,.1);a.torso=b.children[0];
 a.head=grp(b,0,2.62,0);const hm=new THREE.Mesh(headGeo,mat(sk));hm.castShadow=hm.receiveShadow=true;a.head.add(hm);
 a.face=new THREE.Mesh(faceGeo,face('happy'));a.head.add(a.face);
 const limb=(x,y,c1,c2,par,len)=>{const p=grp(par,x,y,0);box(.96,len,.96,c1,0,-len/2+.1,0,p,.1);box(.97,.62,.97,c2,0,-2+.41,0,p,.1);return p};
 a.la=limb(1.5,1.9,sh,sk,b,1.5);a.ra=limb(-1.5,1.9,sh,sk,b,1.5);
 a.ll=limb(.5,0,pt,o.shoes??'#333',g,1.5);a.rl=limb(-.5,0,pt,o.shoes??'#333',g,1.5);a.ll.position.y=a.rl.position.y=1.95;
 a.ll.children.forEach(m=>m.position.y-=.0);
 o.extra?.(a);g.scale.setScalar(a.S);return a}
export const hair={
 messy:(h,c)=>{box(1.44,.42,1.44,c,0,.6,0,h,.14);box(1.44,.8,.4,c,0,.3,-.56,h,.12);for(const[x,y,z,r]of[[-.45,.8,.5,.4],[.1,.86,.56,-.2],[.5,.78,.48,-.5],[-.1,.95,0,.3],[.45,.92,-.2,-.4],[-.5,.9,-.2,.5]]){const m=box(.5,.42,.5,c,x,y,z,h,.1);m.rotation.z=r;m.rotation.y=r*2}box(.2,.5,.7,c,.66,.34,-.1,h,.08);box(.2,.5,.7,c,-.66,.34,-.1,h,.08)},
 long:(h,c)=>{box(1.5,.44,1.5,c,0,.6,0,h,.16);box(1.5,2,.42,c,0,-.3,-.58,h,.14);box(.3,1.7,.7,c,.7,-.2,-.2,h,.1);box(.3,1.7,.7,c,-.7,-.2,-.2,h,.1);const m=box(1.1,.34,.3,c,.15,.5,.6,h,.1);m.rotation.z=-.16},
 spike:(h,c)=>{box(1.4,.36,1.4,c,0,.56,0,h,.12);for(let i=0;i<9;i++){const m=new THREE.Mesh(new THREE.ConeGeometry(.3,.9,4),mat(c));m.position.set((i%3-1)*.45,1,(Math.floor(i/3)-1)*.45);m.rotation.set(-(Math.floor(i/3)-1)*-.3,0,-(i%3-1)*.35);m.castShadow=true;h.add(m)}},
 bun:(h,c)=>{box(1.46,.44,1.46,c,0,.58,0,h,.16);box(1.46,.9,.4,c,0,.25,-.56,h,.12);ball(.46,c,0,1.05,-.2,h,2)},
 short:(h,c)=>{box(1.44,.4,1.44,c,0,.6,0,h,.14);box(1.44,.6,.4,c,0,.35,-.56,h,.1)},
 chef:(h)=>{cyl(.7,.66,.5,'#ffffff',0,.75,0,h);ball(.62,mat('#ffffff'),.3,1.2,0,h,2);ball(.62,mat('#ffffff'),-.3,1.2,.1,h,2);ball(.6,mat('#ffffff'),0,1.3,-.2,h,2)},
 cap:(h,c)=>{cyl(.68,.7,.5,c,0,.6,0,h);box(1,.12,.8,c,0,.42,.8,h,.05)},
};
export const H=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const lerp=(a,b,t)=>a+(b-a)*t;
export const back=x=>{x=cl(x);const c=2.2;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
