import * as THREE from 'three';
import {RoundedBoxGeometry} from 'three/addons/geometries/RoundedBoxGeometry.js';
import {mergeGeometries} from 'three/addons/utils/BufferGeometryUtils.js';
export {THREE,mergeGeometries};
export const scene=new THREE.Scene();
const mats={};
export const mat=(c,o={})=>{const k=c+JSON.stringify(o);return mats[k]??=new THREE.MeshPhysicalMaterial({color:c,roughness:.5,metalness:0,clearcoat:.12,clearcoatRoughness:.5,...o})};
export const glow=(c,op=1)=>mats['g'+c+op]??=new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(1.5),transparent:op<1,opacity:op,depthWrite:op>=1});
const geos={};const M4=(p,r,s)=>new THREE.Matrix4().compose(p,new THREE.Quaternion().setFromEuler(r??new THREE.Euler()),s??new THREE.Vector3(1,1,1));
export const V=(x,y,z)=>new THREE.Vector3(x,y,z);
export const rbox=(w,h,d,r=.1,s=3)=>geos[['r',w,h,d,r,s].join()]??=new RoundedBoxGeometry(w,h,d,s,Math.min(r,w/2.05,h/2.05,d/2.05));
export function mesh(g,c,x=0,y=0,z=0,p=scene){const m=new THREE.Mesh(g,typeof c=='object'?c:mat(c));m.position.set(x,y,z);m.castShadow=m.receiveShadow=true;p.add(m);return m}
export const box=(w,h,d,c,x=0,y=0,z=0,p=scene,r=.06)=>mesh(r?rbox(w,h,d,r,2):(geos['b'+[w,h,d]]??=new THREE.BoxGeometry(w,h,d)),c,x,y,z,p);
export const cyl=(a,b,h,c,x=0,y=0,z=0,p=scene,s=32)=>mesh(geos['c'+[a,b,h,s]]??=new THREE.CylinderGeometry(a,b,h,s),c,x,y,z,p);
export const ball=(r,c,x=0,y=0,z=0,p=scene,s=20)=>mesh(geos['s'+[r,s]]??=new THREE.SphereGeometry(r,s,s*.7|0),c,x,y,z,p);
export const grp=(p=scene,x=0,y=0,z=0)=>{const g=new THREE.Group();g.position.set(x,y,z);p.add(g);return g};
export function ctex(w,h,f,rep){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new THREE.CanvasTexture(c);t.colorSpace=THREE.SRGBColorSpace;t.anisotropy=8;if(rep){t.wrapS=t.wrapT=THREE.RepeatWrapping;t.repeat.set(...rep)}return t}
export const H=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const lerp=(a,b,t)=>a+(b-a)*t;
export const back=x=>{x=cl(x);const c=2;return 1+(c+1)*(x-1)**3+c*(x-1)**2};
// superelipsoide: cubo blando. f(x,y,z) deforma
export function soft(w,h,d,n=4,f,seg=28){const g=new THREE.SphereGeometry(1,seg,seg*.75|0);const P=g.attributes.position;for(let i=0;i<P.count;i++){let x=P.getX(i),y=P.getY(i),z=P.getZ(i);const k=(Math.abs(x)**n+Math.abs(y)**n+Math.abs(z)**n)**(-1/n);let v=[x*k*w/2,y*k*h/2,z*k*d/2];if(f)v=f(...v);P.setXYZ(i,...v)}g.computeVertexNormals();
 // costura
 const N=g.attributes.normal;const W=seg,Hh=seg*.75|0;for(let j=0;j<=Hh;j++){const a=j*(W+1),b=a+W;const n=[0,1,2].map(q=>N.array[a*3+q]+N.array[b*3+q]);const l=Math.hypot(...n)||1;[a,b].forEach(i=>N.setXYZ(i,...n.map(q=>q/l)))}return g}
export const planarUV=(g,w,h,cy=0)=>{const P=g.attributes.position,u=g.attributes.uv;for(let i=0;i<P.count;i++)u.setXY(i,P.getX(i)/w+.5,(P.getY(i)-cy)/h+.5);return g};
export const frontOnly=(g,zmin)=>{const P=g.attributes.position,I=g.index.array,o=[];for(let i=0;i<I.length;i+=3)if([0,1,2].every(k=>P.getZ(I[i+k])>zmin))o.push(I[i],I[i+1],I[i+2]);g.setIndex(o);return g};
// ---------- cara ----------
const HW=1.26,HHt=1.26,HD=1.2;const headF=(x,y,z)=>{const t=(y/HHt+.5);const k=.86+.14*ss(0,.5,t);return[x*k,y,z*k+(z>0?.02*(1-t):0)]};
const headG=soft(HW,HHt,HD,3.3,headF,36);const faceG=frontOnly(planarUV(soft(HW*1.008,HHt*1.006,HD*1.012,3.3,headF,48),HW*1.02,HHt*1.02),.18);
const faces={};
export function face(e,open,o={}){const br=o.brow??'#3a2416',iris=o.iris??'#3b2a20',gl=o.glasses?1:0,fem=o.fem?1:0,old=o.old?1:0;const k=[e,open?1:0,br,iris,gl,fem,old].join();return faces[k]??=new THREE.MeshPhysicalMaterial({transparent:true,roughness:.45,polygonOffset:true,polygonOffsetFactor:-2,map:ctex(512,512,g=>{
 g.lineCap='round';g.lineJoin='round';const K='#1a1214';
 // rubor y luz
 for(const x of[112,400]){const q=g.createRadialGradient(x,318,4,x,318,58);q.addColorStop(0,'rgba(255,110,90,.28)');q.addColorStop(1,'rgba(255,110,90,0)');g.fillStyle=q;g.fillRect(x-60,258,120,120)}
 const L=(c,w,...p)=>{g.strokeStyle=c;g.lineWidth=w;g.beginPath();g.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=4)g.quadraticCurveTo(p[i],p[i+1],p[i+2],p[i+3]);g.stroke()};
 const X=[168,344];
 const eye=(rx=29,ry=40,y=246,dx=0)=>X.forEach((x,i)=>{g.fillStyle='#fff';g.beginPath();g.ellipse(x,y,rx+9,ry+5,0,0,7);g.fill();g.fillStyle=iris;g.beginPath();g.ellipse(x+dx,y+2,rx-1,ry-2,0,0,7);g.fill();g.fillStyle=K;g.beginPath();g.ellipse(x+dx,y+4,rx*.68,ry*.72,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.ellipse(x+dx+9,y-ry*.4,9,12,.3,0,7);g.fill();g.globalAlpha=.55;g.beginPath();g.arc(x+dx-9,y+ry*.45,5,0,7);g.fill();g.globalAlpha=1;
  L(K,fem?12:9,x-rx-10,y-ry*.35,x,y-ry-19,x+rx+10,y-ry*.35);if(fem){const s=i?1:-1;L(K,8,x+s*(rx+8),y-ry*.4,x+s*(rx+18),y-ry*.7,x+s*(rx+24),y-ry*.95)}});
 const brow=(a,b,y=168,w=17)=>{L(br,w,X[0]-44,y+a,X[0],y+Math.min(a,b)-13,X[0]+40,y+b);L(br,w,X[1]-40,y+b,X[1],y+Math.min(a,b)-13,X[1]+44,y+a)};
 const smile=(w=52,y=366,d=26)=>L(K,10,256-w,y,256,y+d*2,256+w,y);
 const grin=(w,t,d,teeth=1)=>{const p=()=>{g.beginPath();g.moveTo(256-w,t);g.quadraticCurveTo(256,t+12,256+w,t);g.bezierCurveTo(256+w*.9,t+d*1.3,256-w*.9,t+d*1.3,256-w,t);g.closePath()};g.fillStyle='#6b1420';p();g.fill();g.save();p();g.clip();g.fillStyle='#f0727f';g.beginPath();g.ellipse(256,t+d*1.02,w*.6,d*.42,0,0,7);g.fill();if(teeth){g.fillStyle='#fff';g.fillRect(256-w,t-6,w*2,d*.36)}g.restore();g.strokeStyle=K;g.lineWidth=8;p();g.stroke()};
 const oval=(w,h,y=378)=>{g.fillStyle='#6b1420';g.beginPath();g.ellipse(256,y,w,h,0,0,7);g.fill();g.fillStyle='#f0727f';g.beginPath();g.ellipse(256,y+h*.5,w*.62,h*.36,0,0,7);g.fill();g.strokeStyle=K;g.lineWidth=8;g.beginPath();g.ellipse(256,y,w,h,0,0,7);g.stroke()};
 if(e=='happy'){eye();brow(6,2,166);open?grin(54,352,50):smile()}
 if(e=='blink'){X.forEach(x=>L(K,11,x-36,248,x,268,x+36,248));brow(6,2,172);smile()}
 if(e=='zen'){X.forEach(x=>L(K,11,x-36,240,x,262,x+36,240));brow(-4,8,172);L(K,10,226,376,256,380,286,376)}
 if(e=='laugh'){X.forEach(x=>L(K,13,x-38,258,x,206,x+38,258));brow(8,0,160);grin(70,336,open?92:76)}
 if(e=='smug'){eye(28,30,254);g.fillStyle=o.skin;X.forEach(x=>g.fillRect(x-44,200,88,26));X.forEach(x=>L(K,12,x-40,230,x,222,x+40,230));brow(-14,16,178,19);open?grin(48,358,42):L(K,10,206,378,262,404,316,354)}
 if(e=='sad'){eye(28,38,252);brow(16,-16,172);open?oval(24,16,386):L(K,10,214,394,256,362,298,394);g.fillStyle='#7fd4ff';g.beginPath();g.ellipse(128,312,10,18,0,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(125,306,3,0,7);g.fill()}
 if(e=='shock'){X.forEach(x=>{g.fillStyle='#fff';g.beginPath();g.ellipse(x,242,46,54,0,0,7);g.fill();g.strokeStyle=K;g.lineWidth=8;g.stroke();g.fillStyle=iris;g.beginPath();g.arc(x,246,21,0,7);g.fill();g.fillStyle=K;g.beginPath();g.arc(x,246,13,0,7);g.fill();g.fillStyle='#fff';g.beginPath();g.arc(x+7,238,6,0,7);g.fill()});brow(4,-8,150);oval(28,open?44:36,388)}
 if(e=='angry'){eye(28,33,254);g.lineWidth=1;brow(-20,24,178,22);open?grin(58,350,54):L(K,11,206,386,256,372,306,386)}
 if(e=='think'){eye(28,38,248,10);L(br,17,124,174,168,155,208,168);L(br,17,304,140,344,118,390,146);L(K,10,222,386,262,370,300,380)}
 if(e=='scared'){X.forEach(x=>{g.fillStyle='#fff';g.beginPath();g.ellipse(x,246,42,50,0,0,7);g.fill();g.strokeStyle=K;g.lineWidth=8;g.stroke();g.fillStyle=K;g.beginPath();g.arc(x,250,11,0,7);g.fill()});brow(18,-18,158);L(K,10,196,388,216,362,236,388,256,410,276,388,296,362,316,388)}
 if(gl){g.strokeStyle='#20202c';g.lineWidth=12;X.forEach(x=>{g.beginPath();g.roundRect(x-64,186,128,120,42);g.stroke();g.fillStyle='rgba(200,230,255,.16)';g.fill()});L('#20202c',10,232,232,256,222,280,232)}
 if(old){g.globalAlpha=.35;for(const s of[-1,1]){L('#8a4b32',7,256+s*150,272,256+s*166,282,256+s*176,300);L('#8a4b32',7,256+s*86,322,256+s*104,350,256+s*98,380)}L('#8a4b32',6,190,96,256,84,322,96);g.globalAlpha=1}
 })})}
// ---------- pelo por mechones ----------
function lock(pts,w,th,seg=7,rad=6){const c=new THREE.CatmullRomCurve3(pts),pos=[],idx=[];let pn=null;for(let i=0;i<=seg;i++){const t=i/seg,p=c.getPoint(t),T=c.getTangent(t);const out=p.clone().setY(p.y*.55).normalize();let s=new THREE.Vector3().crossVectors(T,out).normalize();const n=new THREE.Vector3().crossVectors(s,T).normalize();const k=Math.sin(Math.PI*Math.min(1,.28+t*.34))*(t>.55?Math.sqrt(cl(1-(t-.55)/.45))*.98+.02:1);for(let j=0;j<rad;j++){const a=j/rad*6.2832;const q=p.clone().addScaledVector(s,Math.cos(a)*w*k).addScaledVector(n,Math.sin(a)*th*k);pos.push(q.x,q.y,q.z)}}
 for(let i=0;i<seg;i++)for(let j=0;j<rad;j++){const a=i*rad+j,b=i*rad+(j+1)%rad;idx.push(a,b,a+rad,b,b+rad,a+rad)}const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3));g.setIndex(idx);g.computeVertexNormals();return g}
const surf=(az,ph,r=1)=>{const n=3.2,sx=Math.sin(ph)*Math.sin(az),sy=Math.cos(ph),sz=Math.sin(ph)*Math.cos(az);const k=(Math.abs(sx)**n+Math.abs(sy)**n+Math.abs(sz)**n)**(-1/n);return V(sx*k*.64*r,sy*k*.66*r,sz*k*.62*r)};
const styles={
 // endY por azimut (0=frente): devuelve {phi final, caida extra, vuelo}
 teo:{n:26,w:.2,f:a=>Math.abs(a)<.9?{e:1.02+.22*Math.sin(a*5),d:0,o:.13}:Math.abs(a)<1.7?{e:1.55,d:.05,o:.06}:{e:1.95,d:.12,o:.07},vol:1.13,j:.5,top:5},
 corto:{n:24,w:.19,f:a=>Math.abs(a)<1?{e:.93+.1*Math.sin(a*4),d:0,o:.1}:Math.abs(a)<1.8?{e:1.5,d:0,o:.03}:{e:1.9,d:.05,o:.04},vol:1.09,j:.25,top:3},
 rapado:{n:30,w:.17,f:a=>Math.abs(a)<1?{e:.78+.07*Math.sin(a*5),d:0,o:.12}:Math.abs(a)<1.9?{e:1.12,d:0,o:.02}:{e:1.42,d:0,o:.02},vol:1.05,j:.3,top:7},
 jopo:{n:26,w:.22,f:a=>Math.abs(a)<1?{e:.6,d:-.2-.16*Math.cos(a*1.5),o:.3}:Math.abs(a)<1.8?{e:1.35,d:0,o:.02}:{e:1.85,d:0,o:.03},vol:1.12,j:.18,top:6},
 largo:{n:34,w:.21,f:a=>Math.abs(a)<.62?{e:1.0-.18*a,d:0,o:.07}:Math.abs(a)<1.15?{e:1.55,d:.75,o:.05}:{e:1.75,d:1.5,o:.1},vol:1.1,j:.14,top:0},
 bob:{n:30,w:.2,f:a=>Math.abs(a)<.75?{e:1.02+.1*a,d:0,o:.08}:Math.abs(a)<1.2?{e:1.6,d:.35,o:.08}:{e:1.8,d:.5,o:.12},vol:1.12,j:.12,top:0},
 rulos:{n:30,w:.2,f:a=>Math.abs(a)<1?{e:.95,d:.02,o:.16}:{e:1.75,d:.1,o:.18},vol:1.2,j:.9,top:7},
 abuelo:{n:20,w:.17,f:a=>Math.abs(a)<1.15?{e:.0,d:0,o:0,skip:1}:{e:1.75,d:.06,o:.08},vol:1.06,j:.3,top:0,start:1.0}};
const hairG={};
export function hairGeo(st){return hairG[st]??=(()=>{const S=styles[st],G=[];for(let lay=0;lay<2;lay++)for(let i=0;i<S.n;i++){const az=((i+lay*.5)/S.n)*6.2832-Math.PI,c=S.f(az);if(c.skip)continue;const j=(H(i*3.1+lay*17)-.5)*S.j,s0=S.start??(.12+lay*.2),e=c.e*(1-lay*.1)+j*.14,v=S.vol-lay*.0+lay*.045;const az2=az+j*.3;
   const p=[surf(az-.25,s0,v*.98),surf(az-.08,lerp(s0,e,.45),v*1.02),surf(az2,lerp(s0,e,.8),v*1.015)];const end=surf(az2+j*.25,e,v);const o=end.clone().setY(0).normalize();end.addScaledVector(o,c.o*(.7+H(i+lay*9)*.6));end.y-=c.d<0?c.d:0;if(c.d>0){p.push(end.clone());const q=end.clone();q.y-=c.d*(.85+.3*H(i*1.7+lay));q.addScaledVector(o,-c.o*.3+j*.06);G.push(lock([...p,q],S.w*(1.05-lay*.15),.085,9))}else G.push(lock([...p,end],S.w*(1.05-lay*.15),.09,7))}
  for(let i=0;i<S.top;i++){const a=i/S.top*6.28+.4,h=.22+H(i+4)*.2;G.push(lock([surf(a,.15,1.1),surf(a+.15,.4,1.17+h*.12),surf(a+.35,.72+H(i)*.15,1.15+h*.25)],.2,.1,6))}
  if(st!='abuelo'){const cap=soft(1.38,1.0,1.34,3.2,(x,y,z)=>[x,y+.2,z-.05],20);const P=cap.attributes.position;for(let i=0;i<P.count;i++){if(P.getY(i)<.28&&P.getZ(i)>.12){P.setY(i,.3);P.setZ(i,Math.min(P.getZ(i),.5))}}cap.deleteAttribute('uv');cap.computeVertexNormals();G.push(cap)}
  const g=mergeGeometries(G.map(q=>{q.deleteAttribute('uv');return q}));return g})()}
// ---------- avatar articulado ----------
const torsoF=(x,y,z)=>{const t=(y/2+.5);return[x*(.86+.14*ss(0,.85,t)),y,z*(.92+.08*t)]};
const torsoG=soft(1.95,2,1.02,5,torsoF,30),chestG=frontOnly(planarUV(soft(1.965,2.01,1.045,5,torsoF,40),1.97,2.02),.12);
const upA=soft(.94,1.16,.98,5,(x,y,z)=>[x,y-.44,z]),loA=soft(.98,1.0,1.0,5,(x,y,z)=>[x*(1-.05*(y+.5)),y-.42,z]),hnd=soft(.8,.5,.84,4.5,(x,y,z)=>[x,y-1.04,z]);
const upL=soft(.92,1.16,.98,5,(x,y,z)=>[x,y-.45,z]),loL=soft(.9,1.05,.96,5,(x,y,z)=>[x,y-.42,z]),shoe=soft(.96,.42,1.22,4.5,(x,y,z)=>[x,y-1.0,z+.1]);
const neckG=new THREE.CylinderGeometry(.34,.36,.3,20);const hemG=soft(1.0,.14,1.03,5);
const uniforme=(o)=>{const k='u'+[o.coat,o.tie,o.lapel].join();return faces[k]??=new THREE.MeshPhysicalMaterial({roughness:.75,clearcoat:0,polygonOffset:true,polygonOffsetFactor:-1,map:ctex(512,512,g=>{
 g.fillStyle=o.coat;g.fillRect(0,0,512,512);for(let i=0;i<5200;i++){g.fillStyle=i%2?'rgba(255,255,255,.035)':'rgba(0,0,0,.05)';g.fillRect(H(i)*512,H(i+.5)*512,2,5)}
 g.fillStyle='#f6f7fb';g.beginPath();g.moveTo(150,0);g.lineTo(256,300);g.lineTo(362,0);g.fill();
 g.save();g.beginPath();g.moveTo(232,14);g.lineTo(280,14);g.lineTo(272,62);g.lineTo(294,262);g.lineTo(256,300);g.lineTo(218,262);g.lineTo(240,62);g.closePath();g.fillStyle=o.tie;g.fill();g.clip();g.strokeStyle='rgba(255,255,255,.55)';g.lineWidth=8;for(let y=-20;y<330;y+=36){g.beginPath();g.moveTo(200,y+50);g.lineTo(310,y);g.stroke()}g.restore();
 for(const s of[-1,1]){g.fillStyle='#fff';g.strokeStyle='rgba(40,50,80,.35)';g.lineWidth=3;g.beginPath();g.moveTo(256+s*18,8);g.lineTo(256+s*106,0);g.lineTo(256+s*74,74);g.closePath();g.fill();g.stroke();
  g.fillStyle=o.coat;g.strokeStyle=o.lapel;g.lineWidth=6;g.beginPath();g.moveTo(256+s*112,0);g.lineTo(256+s*168,40);g.lineTo(256+s*120,112);g.lineTo(256+s*146,128);g.lineTo(256+s*4,304);g.closePath();g.fill();g.stroke()}
 g.strokeStyle='rgba(0,0,0,.4)';g.lineWidth=5;g.beginPath();g.moveTo(256,304);g.lineTo(262,512);g.stroke();for(const y of[345,425]){g.fillStyle='#d9b85a';g.beginPath();g.arc(282,y,11,0,7);g.fill();g.fillStyle='rgba(0,0,0,.35)';g.beginPath();g.arc(282,y,4,0,7);g.fill()}
 g.fillStyle='#d9b85a';g.beginPath();g.moveTo(372,150);g.lineTo(418,150);g.lineTo(418,188);g.quadraticCurveTo(414,212,395,222);g.quadraticCurveTo(376,212,372,188);g.fill();g.fillStyle=o.tie;g.beginPath();g.arc(395,180,14,0,7);g.fill();
 g.strokeStyle='rgba(0,0,0,.3)';g.lineWidth=5;for(const s of[-1,1]){g.strokeRect(256+s*150-44,400,88,70)}})})};
const cardigan=()=>faces.card??=new THREE.MeshPhysicalMaterial({roughness:.9,clearcoat:0,polygonOffset:true,polygonOffsetFactor:-1,map:ctex(512,512,g=>{g.fillStyle='#8a4a34';g.fillRect(0,0,512,512);g.strokeStyle='rgba(0,0,0,.16)';g.lineWidth=5;for(let x=8;x<512;x+=16){g.beginPath();g.moveTo(x,0);g.lineTo(x,512);g.stroke()}g.fillStyle='#e9e2d0';g.beginPath();g.moveTo(166,0);g.lineTo(256,330);g.lineTo(346,0);g.fill();g.strokeStyle='#c9bfa6';g.lineWidth=4;for(let k=-2;k<3;k++){g.beginPath();g.moveTo(256+k*40,0);g.lineTo(256+k*6,330);g.stroke()}g.strokeStyle='#6d3625';g.lineWidth=20;g.beginPath();g.moveTo(160,0);g.lineTo(254,336);g.lineTo(254,512);g.moveTo(352,0);g.lineTo(258,336);g.stroke();for(const y of[370,440]){g.fillStyle='#f0dcae';g.beginPath();g.arc(278,y,10,0,7);g.fill()}})});
const campera=o=>{const k='c'+o.ropa.join();return faces[k]??=new THREE.MeshPhysicalMaterial({roughness:.85,clearcoat:0,polygonOffset:true,polygonOffsetFactor:-1,map:ctex(512,512,g=>{const[a,b,c]=o.ropa;g.fillStyle=a;g.fillRect(0,0,512,512);for(let i=0;i<6500;i++){g.fillStyle=i%2?'rgba(255,255,255,.05)':'rgba(0,0,0,.05)';g.fillRect(H(i)*512,H(i+.5)*512,2,4)}
 g.fillStyle=b;g.beginPath();g.moveTo(168,0);g.lineTo(344,0);g.lineTo(312,120);g.lineTo(306,512);g.lineTo(206,512);g.lineTo(200,120);g.fill();g.fillStyle=c;for(let i=0;i<4;i++)g.fillRect(200,210+i*64,112,18);
 g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=6;for(const s of[-1,1]){g.beginPath();g.moveTo(256+s*88,0);g.lineTo(256+s*56,120);g.lineTo(256+s*50,512);g.stroke();g.setLineDash([12,9]);g.strokeStyle='rgba(255,255,255,.5)';g.lineWidth=4;g.beginPath();g.moveTo(256+s*68,125);g.lineTo(256+s*62,512);g.stroke();g.setLineDash([]);g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=6;
  g.fillStyle='rgba(0,0,0,.14)';g.beginPath();g.roundRect(256+s*142-50,330,100,104,12);g.fill();g.stroke();g.fillStyle='#d9a441';g.beginPath();g.arc(256+s*142,352,8,0,7);g.fill();g.fillStyle=b;g.beginPath();g.moveTo(256+s*92,0);g.lineTo(256+s*190,0);g.lineTo(256+s*130,92);g.lineTo(256+s*66,76);g.fill()}
 g.save();g.translate(398,218);g.fillStyle='#d9a441';g.beginPath();for(let i=0;i<32;i++){const t=i/32*6.283,R=i%4<2?34:26;g.lineTo(Math.cos(t)*R,Math.sin(t)*R)}g.fill();g.fillStyle=a;g.beginPath();g.arc(0,0,11,0,7);g.fill();g.restore()})})};
// traje ninja: [tela, solapa, detalle]; parche=1 agrega remiendos
const gi=o=>{const k='g'+o.gi.join()+(o.parche??0)+(o.placa??0);return faces[k]??=new THREE.MeshPhysicalMaterial({roughness:.82,clearcoat:0,polygonOffset:true,polygonOffsetFactor:-1,map:ctex(512,512,g=>{const[a,b,c]=o.gi;g.fillStyle=a;g.fillRect(0,0,512,512);for(let i=0;i<7000;i++){g.fillStyle=i%2?'rgba(255,255,255,.05)':'rgba(0,0,0,.06)';g.fillRect(H(i)*512,H(i+.5)*512,i%3?2:5,i%3?5:2)}
 g.fillStyle='#16151d';g.beginPath();g.moveTo(176,0);g.lineTo(336,0);g.lineTo(262,170);g.fill();g.strokeStyle='rgba(255,255,255,.13)';g.lineWidth=3;for(let i=0;i<9;i++){g.beginPath();g.moveTo(170+i*18,0);g.lineTo(200+i*18,150);g.stroke();g.beginPath();g.moveTo(350-i*18,0);g.lineTo(320-i*18,150);g.stroke()}
 const banda=(x0,x1,x2,w,col)=>{g.strokeStyle=col;g.lineWidth=w;g.lineJoin='round';g.beginPath();g.moveTo(x0,-20);g.lineTo(x1,200);g.lineTo(x2,520);g.stroke()};g.fillStyle=a;g.beginPath();g.moveTo(150,0);g.lineTo(196,0);g.lineTo(330,250);g.lineTo(380,512);g.lineTo(0,512);g.lineTo(0,0);g.fill();
 banda(352,256,120,58,'rgba(0,0,0,.3)');banda(352,256,120,46,b);banda(352,256,120,6,c);banda(160,268,392,58,'rgba(0,0,0,.35)');banda(160,268,392,46,b);banda(160,268,392,6,c);
 if(o.parche){for(const[x,y,r,q]of[[90,300,.1,'#b08a5a'],[420,190,-.2,'#8a9a6a'],[400,400,.15,'#a86a4a']]){g.save();g.translate(x,y);g.rotate(r);g.fillStyle=q;g.fillRect(-36,-32,72,64);g.setLineDash([9,7]);g.strokeStyle='#f4ead6';g.lineWidth=4;g.strokeRect(-30,-26,60,52);g.restore()}}})})};
export function avatar(o){const sk=mat(o.skin,{roughness:.48,sheen:.4,sheenColor:new THREE.Color('#ff9a7a'),sheenRoughness:.5});const coat=mat(o.coat,{roughness:.8,clearcoat:0}),pa=mat(o.pants,{roughness:.85,clearcoat:0}),sh=mat(o.shoes??'#1d1b22',{roughness:.3,clearcoat:.6});
 const g=grp(),b=grp(g,0,2.05,0),a={g,b,o,S:o.scale??1};
 mesh(torsoG,coat,0,1,0,b);const ch=mesh(chestG,o.gi?gi(o):o.ropa?campera(o):o.abuelo?cardigan():uniforme(o),0,1,0,b);ch.castShadow=false;
 const n=mesh(neckG,sk,0,2.02,0,b);a.head=grp(b,0,2.14,0);const hh=grp(a.head,0,.6,0);hh.scale.setScalar(o.hs??1.1);mesh(headG,sk,0,0,0,hh);a.face=mesh(faceG,face('happy',0,o.f),0,0,0,hh);a.face.castShadow=false;a.face.receiveShadow=true;
 const hr=mesh(hairGeo(o.hair),mat(o.hc,{roughness:.42,clearcoat:.3,clearcoatRoughness:.35,side:THREE.DoubleSide}),0,.02,0,hh);a.hh=hh;
 for(const s of[-1,1]){const e=mesh(soft(.16,.3,.24,3),sk,s*.62,-.02,-.03,hh)}
 const arm=s=>{const p=grp(b,s*1.43,1.86,0);mesh(upA,coat,0,0,0,p);const f=grp(p,0,-.92,0);mesh(loA,coat,0,0,0,f);mesh(hemG,mat(o.puno??'#f6f7fb',{roughness:.8}),0,-.86,0,f);mesh(soft(.72,.42,.76,4.5),sk,0,-1.02,0,f);for(let i=0;i<4;i++){const d=mesh(soft(.17,.36,.24,3,0,12),sk,s*.12,-1.27+(i==0||i==3?.03:0),(i-1.5)*.185,f);d.rotation.z=-s*.28}const th=mesh(soft(.2,.36,.22,3,0,12),sk,-s*.26,-1.12,.3,f);th.rotation.set(-.5,0,-s*.35);p.f=f;return p};
 const leg=s=>{const p=grp(g,s*.47,2.02,0);mesh(upL,pa,0,0,0,p);const f=grp(p,0,-.94,0);mesh(loL,o.skirt?sk:pa,0,0,0,f);mesh(shoe,sh,0,.13,0,f);if(o.skirt)mesh(soft(.94,.5,1.0,5),mat('#f6f7fb',{roughness:.9}),0,-.62,0,f);p.f=f;return p};
 a.la=arm(1);a.ra=arm(-1);a.ll=leg(1);a.rl=leg(-1);if(o.skirt){const q=mesh(soft(2.05,.95,1.2,4,(x,y,z)=>[x*(1.1-.2*(y+.45)),y,z*(1.15-.25*(y+.45))]),pa,0,-.16,0,b)}
 o.extra?.(a);g.scale.setScalar(a.S);return a}
