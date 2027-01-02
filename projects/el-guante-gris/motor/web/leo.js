// Leo: rubio de pelo corto, buzo rojo con capucha, pantalón corto, medias 3/4 blancas y zapatillas negras
import {THREE,mat,mesh,soft,ctex,H,grp,cyl} from './kit.js';import {AV} from './coraza.js';import {ALL} from './motor.js';
const RO='#d3222e',BU=new THREE.MeshPhysicalMaterial({roughness:.9,clearcoat:0,polygonOffset:true,polygonOffsetFactor:-1,map:ctex(512,512,g=>{g.fillStyle=RO;g.fillRect(0,0,512,512);for(let i=0;i<7000;i++){g.fillStyle=i%2?'rgba(255,255,255,.045)':'rgba(0,0,0,.05)';g.fillRect(H(i)*512,H(i+.5)*512,2,4)}
 // cuello de la capucha
 g.fillStyle='#f4f4f6';g.beginPath();g.moveTo(196,0);g.quadraticCurveTo(256,62,316,0);g.fill();g.strokeStyle='#a3141f';g.lineWidth=22;g.beginPath();g.moveTo(150,0);g.quadraticCurveTo(256,140,362,0);g.stroke();g.strokeStyle='rgba(0,0,0,.25)';g.lineWidth=4;g.beginPath();g.moveTo(136,0);g.quadraticCurveTo(256,164,376,0);g.stroke();
 for(const s of[-1,1]){g.strokeStyle='#fff';g.lineWidth=9;g.lineCap='round';g.beginPath();g.moveTo(256+s*44,76);g.quadraticCurveTo(256+s*56,150,256+s*40,212);g.stroke();g.fillStyle='#d8d8de';g.fillRect(256+s*40-7,204,14,26)}
 // bolsillo canguro
 g.fillStyle='#bd1a26';g.strokeStyle='rgba(0,0,0,.35)';g.lineWidth=6;g.beginPath();g.moveTo(176,300);g.lineTo(336,300);g.lineTo(390,372);g.lineTo(390,452);g.lineTo(122,452);g.lineTo(122,372);g.closePath();g.fill();g.stroke();g.fillStyle='#9c1420';g.fillRect(0,478,512,34)})});
const soc=soft(1.0,.74,1.04,5,(x,y,z)=>[x,y-.46,z]),can=soft(1.03,.14,1.07,5,(x,y,z)=>[x,y-.12,z]),sue=soft(1.0,.1,1.26,5,(x,y,z)=>[x,y-1.06,z+.1]),zap=soft(1.06,.5,1.3,4.5,(x,y,z)=>[x,y-.82,z+.12]);
export const hacer=()=>{const a=AV('#f3c9a5','rapado','#f0c24a',[RO,'#a3141f','#ffffff'],'#39415a',{brow:'#b88a34',iris:'#3f78b8'},0,{extra:null,shoes:'#15151b',scale:1});ALL.push(a);a.b.children[1].material=BU;
 for(const k of['ll','rl']){const f=a[k].f,p=f.children[0];p.material=mat('#f3c9a5',{roughness:.48,sheen:.4,sheenColor:new THREE.Color('#ff9a7a'),sheenRoughness:.5});mesh(soc,mat('#fafafc',{roughness:.95,clearcoat:0}),0,0,0,f);mesh(can,mat('#ffffff',{roughness:.95,clearcoat:0}),0,0,0,f);mesh(zap,mat('#15151b',{roughness:.35,clearcoat:.5}),0,0,0,f);mesh(sue,mat('#f2f2f4',{roughness:.5}),0,0,0,f);const r=mesh(soft(1.04,.22,1.1,5),mat('#2e354a',{roughness:.85,clearcoat:0}),0,-.82,0,a[k])}
 a.cap=grp(a.b,0,1.98,-.5);mesh(soft(1.75,.72,1.0,3,(x,y,z)=>[x,y+(z<0?-.08:.1),z]),mat(RO,{roughness:.9,clearcoat:0}),0,0,-.1,a.cap);mesh(soft(1.25,.3,.6,2.6),mat('#8d111b',{roughness:.95,clearcoat:0}),0,.3,-.02,a.cap);return a};
export const LEO=hacer(),LEO2=hacer();
