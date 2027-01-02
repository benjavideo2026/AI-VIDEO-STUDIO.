// Ayudas comunes de las historias de terror con Leo (11 a 15)
import {THREE,V,H,cl,lerp,back,mat,glow,mesh,box,cyl,ball,grp,ctex,scene,soft} from './kit.js';
import {C,S,clima,piso,luz,cam,hud,flash,halo,humo,bit,hand,brillo,motas,put,polvo} from './motor.js';
import {S3,E,I,via,orb,ladeo,pon,lluvia,sigue,armarESC} from './comun.js';import * as U from './urbe.js';import {LEO,LEO2} from './leo.js';
export {U,LEO,LEO2};const M=Math,sn=M.sin,cs=M.cos,PI=M.PI;export const IX=2000,AZ='#3f7f86',VI='#5a4a7a';
const LUG=[];export const lugar=(z=0)=>{const g=grp(scene,IX,0,z);g.visible=false;LUG.push(g);return g};
export const entrar=(g,cl_)=>{clima(cl_);U.SET_A(false);U.INT.visible=U.GAR.visible=false;LUG.forEach(q=>q.visible=q==g);cam.ap=.35};
export const noche=(k=0,fl=U.farN,ne=1)=>{clima('urbe','urbell',k);U.faroles(fl);U.neones(ne);U.ventT(1);U.rojas();cam.ap=.3;piso(.75+.25*k,k);if(k>.9)lluvia(1)};
export const mcam=(t,a=.05,v=1)=>ladeo(sn(t*1.3*v)*a*.25);
export const fpv=(x,y,z,lx,ly,lz_,t,f=62,pa=0,am=.25)=>{const b=sn(t*13);cam(x+b*am*pa,y+M.abs(cs(t*13))*am*1.3*pa,z,lx+b*am*pa*2,ly+sn(t*26)*am*pa,lz_,f);ladeo(b*.014*pa+sn(t*1.1)*.006)};
export const fono=(t,o={})=>{const u=E(t*(o.v??3.2)),b=sn(S.t*1.9)*.04,sh=(o.sh??0)*(H(S.t*30|0)-.5)*.05;U.encam(U.TEL,.12+sh,lerp(-6,-.42,u)+b,-(o.d??6.6),lerp(-1.1,-.1,u),.06+sn(S.t*.8)*.02,.03,1);U.brilloTel(o.br??1.05);cam.foco=o.d??6.6;cam.ap=.55};
export const corre=(t,v=1)=>{const w=sn(t*13*v);U.encam(U.BZ[0],.95,-1.75+w*.5,-3.9+w*.5,.55+w*.3,.3,0);U.encam(U.BZ[1],-.95,-1.75-w*.5,-3.9-w*.5,.55-w*.3,-.3,0)};
export const toca=(t,T0)=>T0.reduce((a,q)=>{const u=t-q;return u>0&&u<.3?a+M.exp(-u*16)*sn(u*95):a},0);
export const tiembla=(t,T0,f=6)=>T0.reduce((a,q)=>{const u=t-q;return u>0?a+M.exp(-u*f):a},0);
export const negro=(t,a,b)=>{if(t>=a&&t<b)flash('#000',1)};
// plano que mira hacia adentro: la cámara puede ponerse afuera sin que tape
export const pared=(w,h,m,x,y,z,ry,g,rx=0)=>{const q=mesh(new THREE.PlaneGeometry(w,h),m,x,y,z,g);q.rotation.order='YXZ';q.rotation.set(rx,ry,0);q.castShadow=false;return q};
export const letra=(w,h,f,o={})=>new THREE.MeshBasicMaterial({map:ctex(w,h,f),fog:false,...o});
export const tx=(g,t,x,y,z,mx,c,al='center')=>{g.font=z+'px Lil';z*=M.min(1,mx/g.measureText(t).width);g.font=z+'px Lil';g.textAlign=al;g.textBaseline='middle';g.fillStyle=c;g.fillText(t,x,y)};
// pasillo de edificio: puertas a los lados y tubos en el techo. z de 0 a L
export const pasillo=(g,L,w=12,h=10.5,c='#6c7a74')=>{const q=grp(g),pw=new THREE.MeshPhysicalMaterial({roughness:.85,map:ctex(512,512,x=>{x.fillStyle=c;x.fillRect(0,0,512,512);x.fillStyle='rgba(20,30,28,.4)';x.fillRect(0,300,512,212);x.fillStyle='rgba(230,225,200,.5)';x.fillRect(0,290,512,12);for(let i=0;i<2600;i++){x.fillStyle=i%2?'rgba(255,255,255,.04)':'rgba(0,0,0,.07)';x.fillRect(H(i)*512,H(i+.5)*512,4,4)}for(let i=0;i<5;i++){const d=x.createLinearGradient(0,0,0,340);d.addColorStop(0,'rgba(20,24,20,.35)');d.addColorStop(1,'rgba(20,24,20,0)');x.fillStyle=d;x.fillRect(H(i+2)*480,0,14+H(i)*34,340)}},[L/12,1])}),
 fl=new THREE.MeshPhysicalMaterial({roughness:.7,clearcoat:.15,map:ctex(512,512,x=>{for(let a=0;a<8;a++)for(let b=0;b<8;b++){x.fillStyle=(a+b)%2?'#3a423e':'#59625c';x.fillRect(a*64,b*64,64,64)}for(let i=0;i<1600;i++){x.fillStyle='rgba(0,0,0,.08)';x.fillRect(H(i)*512,H(i+.5)*512,5,5)}},[w/8,L/8])});
 pared(w,L,fl,0,0,L/2,0,q,-PI/2);pared(w,L,mat('#4a5250',{roughness:1}),0,h,L/2,0,q,PI/2);pared(L,h,pw,-w/2,h/2,L/2,PI/2,q);pared(L,h,pw,w/2,h/2,L/2,-PI/2,q);pared(w,h,pw,0,h/2,L,PI,q);
 for(let z=9;z<L-4;z+=13)for(const s of[-1,1]){box(.3,8.1,5,mat('#3c3430'),s*(w/2-.1),4,z,q);box(.4,7.5,4.2,mat(['#6a3c2c','#3c4c5c','#5a5230'][(z+s|0)%3]),s*(w/2-.15),3.8,z,q);ball(.2,mat('#d9a441',{metalness:.8,roughness:.25}),s*(w/2-.5),3.7,z+1.5,q,12)}
 box(w+6,.4,L+2,mat('#333'),0,h+1,L/2,q,0);q.tu=[];for(let z=6;z<L;z+=13){const m=new THREE.MeshBasicMaterial({fog:false}),b=box(4.4,.25,1,m,0,h-.2,z,q,.05);b.castShadow=false;q.tu.push([m,z])}
 q.luz=f=>q.tu.forEach(([m,z],i)=>m.color.set('#dff5ea').multiplyScalar(.05+1.6*f(z,i)));return q};
export const titila=(t,i=0)=>sn(t*23+i)*sn(t*7.1+i*3)>-.15?1:.15;
// fotos ya sacadas con el mismo motor
const ld=new THREE.ImageLoader();export const imagen=u=>new Promise(r=>ld.load(u,r,undefined,()=>r(null)));
// Leo y su ropa al reiniciar
export const armar=(E0,pre)=>armarESC(E0,()=>{U.resetU();LUG.forEach(g=>g.visible=false);U.TEL.m.visible=true;U.masa(0,()=>0);for(const a of[LEO,LEO2,U.MAMA,U.JUL]){U.ojos(a,0);a.cap&&(a.cap.rotation.set(0,0,0),a.cap.position.set(0,1.98,-.5))}pre?.()});
