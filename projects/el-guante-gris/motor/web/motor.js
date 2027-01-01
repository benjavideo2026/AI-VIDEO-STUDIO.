import {THREE,scene,mat,glow,V,rbox,mesh,box,ball,grp,ctex,H,cl,ss,lerp,back,face} from './kit.js';
import {DR,poseD,AM,SET,P,EX} from './mundo.js';
import {RB,MK,M2,RM} from './robots.js';import {N,AN,resetN} from './coraza.js';import {resetX} from './extra.js';
import {EffectComposer} from 'three/addons/postprocessing/EffectComposer.js';import {RenderPass} from 'three/addons/postprocessing/RenderPass.js';import {AO} from './ao.js';import {UnrealBloomPass} from 'three/addons/postprocessing/UnrealBloomPass.js';import {OutputPass} from 'three/addons/postprocessing/OutputPass.js';import {RoomEnvironment} from 'three/addons/environments/RoomEnvironment.js';
export const Q=new URLSearchParams(location.search),W=+(Q.get('w')??1080),HH=W*16/9,GW=+(Q.get('gw')??W),GH=Math.round(GW*16/9);
export const R=new THREE.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});R.setSize(GW,GH,false);R.shadowMap.enabled=true;R.shadowMap.type=THREE.PCFSoftShadowMap;R.toneMapping=THREE.ACESFilmicToneMapping;R.toneMappingExposure=1;
export const C=new THREE.PerspectiveCamera(40,9/16,.8,900);
const pm=new THREE.PMREMGenerator(R);scene.environment=pm.fromScene(new RoomEnvironment(),.04).texture;
const sun=new THREE.DirectionalLight('#fff',3),hemi=new THREE.HemisphereLight('#fff','#888',1);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0004;sun.shadow.normalBias=.04;sun.shadow.radius=4;scene.add(sun,sun.target,hemi);
const spot=new THREE.PointLight('#fff',0,70,1.6),fill=new THREE.PointLight('#fff',0,70,1.4);scene.add(spot,fill);const contra=new THREE.DirectionalLight('#ffe6ff',1.3);scene.add(contra,contra.target);scene.fog=new THREE.Fog('#cfe6ff',90,420);
const sky=(...c)=>ctex(16,512,(x,w,h)=>{const q=x.createLinearGradient(0,0,0,h);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));x.fillStyle=q;x.fillRect(0,0,w,h)});
const estrellas=(...c)=>ctex(1024,1820,(x,w,h)=>{const q=x.createLinearGradient(0,0,0,h);c.forEach((k,i)=>q.addColorStop(i/(c.length-1),k));x.fillStyle=q;x.fillRect(0,0,w,h);for(let i=0;i<420;i++){x.fillStyle=`rgba(255,255,255,${.25+H(i)*.75})`;x.beginPath();x.arc(H(i+.2)*w,H(i+.6)*h*.7,.8+H(i+.9)**4*3.4,0,7);x.fill()}});
const ENV={
 coraza:{set:'coraza',bg:sky('#2f86dc','#8fd0f6','#ffeccb'),sun:['#ffe2b0',4.9,[-30,46,40]],h:['#d4e6ff','#a88a64',1],env:.5,fog:['#dfe6e4',120,420],exp:.95,bl:.16},
 corazatarde:{set:'coraza',bg:sky('#3a3a86','#d8708a','#ffbe74'),sun:['#ffab62',5,[-40,26,34]],h:['#c8b8ff','#8a5f50',.95],env:.42,fog:['#d08a82',100,360],exp:1,bl:.24},
 coliseo:{set:'coliseo',bg:sky('#2a7ad6','#86c8f4','#ffeecb'),sun:['#ffe6b4',5,[-34,52,38]],h:['#d8e6ff','#c89a64',1.05],env:.5,fog:['#ecdcc0',90,300],exp:.92,bl:.18},
 duelo:{set:'coliseo',bg:sky('#3a2a6a','#d8605a','#ffb25a'),sun:['#ffa45a',4.9,[-40,30,34]],h:['#d0b0ff','#9a6040',.95],env:.4,fog:['#d88a68',80,270],exp:.96,bl:.2},
 umbral:{set:'coliseo',bg:sky('#0a0820','#2f1f5a','#7a3f7a'),sun:['#a890ff',2.4,[-30,44,40]],h:['#9a8ae8','#3a2a40',.8],env:.24,fog:['#2c2048',50,190],exp:1.1,bl:.4},
 mina:{set:'mina',bg:sky('#0a0820','#1a1230','#2a1a3a'),sun:['#c8b8ff',1.5,[14,40,46]],h:['#8a90d8','#4a3428',.7],env:.22,fill:['#ffb060',190,[-2,9,13]],fog:['#1c1830',34,110],exp:1.12,bl:.42},
 fiesta:{set:'coraza',bg:sky('#0a0e30','#3a2a78','#a04a8a'),sun:['#a8a8ff',2.1,[-30,46,36]],h:['#9a90f0','#5a3a50',.8],env:.26,fill:['#ffb060',170,[0,9,12]],fog:['#3a2f6a',80,330],exp:1.12,bl:.42},
 lluvia:{set:'coraza',bg:sky('#3a4658','#6a7a8e','#9aa6b0'),sun:['#c8d8f0',2.2,[-20,50,40]],h:['#b8c8e0','#5a5a60',.95],env:.36,fog:['#8a98a8',40,190],exp:.95,bl:.16},
 nieve:{set:'coraza',bg:sky('#8aa8cc','#c8d8e8','#eef4fa'),sun:['#e8f0ff',3.2,[-20,50,40]],h:['#e0ecff','#a8b0c0',1],env:.46,fog:['#d8e4f0',30,170],exp:.96,bl:.2},
 sombra:{set:'coliseo',bg:sky('#1a1430','#5a2a4a','#b0503a'),sun:['#ff9a70',2.5,[-40,30,34]],h:['#a890d8','#6a4038',.8],env:.3,fog:['#7a4450',70,240],exp:1.02,bl:.3},
 noche:{set:'pueblo',bg:sky('#070a24','#1c2a66','#4a4a8a'),sun:['#8fa8ff',2.2,[-30,50,34]],h:['#8a98e8','#3a2a40',.75],env:.22,fill:['#ffb45a',150,[0,8,6]],fog:['#28336e',80,360],exp:1.12,bl:.4},
 basural:{set:'basural',bg:sky('#3a3a72','#c97a6a','#ffc98a'),sun:['#ffb878',4.6,[-34,30,34]],h:['#c8b8f0','#7a5a44',.95],env:.42,fog:['#d89a7e',55,190],exp:1,bl:.2},
 valle:{set:'valle',bg:sky('#2f6fd0','#8fc4f2','#ffe6c4'),sun:['#ffdca8',4.7,[-60,70,70]],h:['#cfe2ff','#8a9a6a',.95],env:.48,fog:['#dce4e4',170,620],exp:.94,bl:.13},
 vallerojo:{set:'valle',bg:sky('#160f2e','#7a2a4a','#ff7a3a'),sun:['#ff9a60',3.4,[40,40,60]],h:['#a890e0','#5a4040',.8],env:.3,fog:['#a84a4a',130,520],exp:1.02,bl:.3},
 pueblo:{set:'pueblo',bg:sky('#3b7fd0','#9fcdf0','#ffe3bd'),sun:['#ffd9a4',4.6,[-34,46,44]],h:['#cfe0ff','#a8806a',.9],env:.5,fog:['#dfe0dc',110,480],exp:.9,bl:.13},
 pueblotarde:{set:'pueblo',bg:sky('#2c2f6e','#c9688a','#ffb36a'),sun:['#ffa860',5,[-46,26,30]],h:['#c0b4ff','#8a5a50',.9],env:.4,fog:['#c87a7a',90,420],exp:.98,bl:.18},
 aula:{set:'aula',bg:sky('#3d8fe0','#a8d8ff','#eaf6ff'),sun:['#ffe9c8',5.2,[-30,20,8]],h:['#f1efff','#6a6486',1.0],env:.42,fill:['#fff4e4',60,[7,9,9]],fog:['#d8ecff',60,300],exp:1,bl:.16},
 patio:{set:'patio',bg:sky('#2f7fdc','#7fc0f5','#dff1ff'),sun:['#fff0d2',4.3,[34,56,42]],h:['#d6e9ff','#a89a90',1.35],env:.5,fog:['#d3e8fb',110,520],exp:.98,bl:.22},
 atardecer:{set:'patio',bg:sky('#4b3a86','#e0758a','#ffc27a'),sun:['#ffb06a',4.6,[-40,26,34]],h:['#ffd0c0','#70587a',1.1],env:.4,fog:['#f0a08c',90,460],exp:1,bl:.34},
 tormenta:{set:'patio',bg:sky('#1a1830','#4a3a62','#b06a5a'),sun:['#ffd9b0',2.9,[30,50,40]],h:['#b9b0e0','#5a4a60',1.05],env:.34,fog:['#5f4a68',80,400],exp:1.05,bl:.4},
 oro:{set:'patio',bg:sky('#1b2a78','#6d48a8','#ff9d5a'),sun:['#ffdca0',4.6,[14,44,52]],h:['#d8c4ff','#7a5a50',.95],env:.5,fog:['#c98aa0',110,520],exp:.98,bl:.16},
 abuelo:{set:'abuelo',bg:sky('#7fb8ea','#ffe4b8'),sun:['#ffcf8a',5,[-34,20,10]],h:['#ffe6c4','#6a4630',.85],env:.34,fill:['#ffd9a0',110,[2,9.5,6]],fog:['#ffe4c0',60,300],exp:1,bl:.3},
 abuelonoche:{set:'abuelo',bg:sky('#050818','#16204a'),sun:['#7f9cff',1.5,[-34,22,10]],h:['#6a78d0','#14101c',.3],env:.05,fill:['#ffb060',26,[-2.9,7,-4.8]],fog:['#0c1024',40,200],exp:1.05,bl:.45},
 pieza:{set:'pieza',bg:sky('#070b24','#22306e'),sun:['#8fa8ff',1.9,[-34,22,10]],h:['#98a8f0','#2a2440',.6],env:.16,fill:['#ffc980',80,[2.9,6.6,-5]],fog:['#141c40',60,300],exp:1.1,bl:.42}};
export let E;export function env(k){E=ENV[k];const esc=!['aula','abuelo','pieza'].includes(E.set)?.56:E.set=='aula'?.5:.6;for(const s in SET)if(SET[s].isGroup&&['aula','patio','abuelo','pieza','pueblo','basural','valle','coraza','coliseo','mina'].includes(s))SET[s].visible=s==E.set;scene.background=E.bg;scene.environmentIntensity=E.env*.6;sun.color.set(E.sun[0]);sun.intensity=E.sun[1]*esc;hemi.color.set(E.h[0]);hemi.groundColor.set(E.h[1]);hemi.intensity=E.h[2]*esc*.9;scene.fog.color.set(E.fog[0]);scene.fog.near=E.fog[1];scene.fog.far=E.fog[2];fill.intensity=0;if(E.fill){fill.color.set(E.fill[0]);fill.intensity=E.fill[1]*.3;fill.position.set(...E.fill[2])}R.toneMappingExposure=E.exp;bloom.strength=E.bl;}
export const brillo=k=>{fill.intensity*=k;hemi.intensity*=lerp(.42,1,k);sun.intensity*=lerp(.5,1,k);scene.environmentIntensity*=lerp(.3,1,k)};
export const luz=(x,y,z,c,i)=>{spot.position.set(x,y,z);spot.color.set(c);spot.intensity=i};
const rt=new THREE.WebGLRenderTarget(GW,GH,{type:THREE.HalfFloatType,samples:4,depthTexture:new THREE.DepthTexture(GW,GH,THREE.UnsignedIntType)});const comp=new EffectComposer(R,rt);comp.addPass(new RenderPass(scene,C));
const ao=new AO(C,GW,GH);if(!Q.has('noao'))comp.addPass(ao);
const bloom=new UnrealBloomPass(new THREE.Vector2(GW/2,GH/2),.3,.5,1.15);comp.addPass(bloom);comp.addPass(new OutputPass());
const cv=document.createElement('canvas');cv.width=W;cv.height=HH;const g=cv.getContext('2d');document.body.innerHTML='';document.body.append(cv);
// ---- estado ----
export const ALL=[...Object.values(P),...EX,...Object.values(M2),...Object.values(N)];export const S={t:0,hud:[]};
export function reset(T){S.t=T;S.hud=[];ALL.forEach(a=>{a.g.visible=false;a.g.rotation.set(0,0,0);a.g.scale.setScalar(a.S);for(const k of['la','ra','ll','rl']){a[k].rotation.set(0,0,0);a[k].f.rotation.set(0,0,0)}a.head.rotation.set(0,0,0);a.b.rotation.set(0,0,0);a.b.position.set(0,2.05,0);a.b.scale.set(1,1,1)});for(const k in DR){DR[k].g.visible=false}SET.pueblo.position.set(0,0,0);SET.pueblo.scale.setScalar(1);SET.pueblo.rotation.set(0,0,0);SET.campo.forEach(m=>m.visible=true);SET.disco.visible=SET.luzh.visible=false;SET.fuente.visible=true;SET.hueco.visible=false;SET.nubesP.position.set(0,0,0);SET.nubesP.visible=true;SET.tierra.scale.setScalar(1);SET.eng.forEach((e,i)=>e.rotation.z=T*(i%2?-.5:.4));SET.torre.position.y=0;contra.castShadow=false;cam.ap=.6;cam.foco=undefined;for(const k in AN)AN[k].g.visible=false;resetN(T);resetX(T);for(const k in RB)RB[k].g.visible=false;for(const k in RM)RM[k].g.visible=false;for(const k in MK)MK[k].visible=false;for(const k in AM){AM[k].visible=false;AM[k].rotation.set(0,0,0);AM[k].scale.setScalar(1)}AM.oxido.crown.visible=AM.oxido.marca.visible=false;SET.comoda.cajon.position.z=1.3;SET.carta.visible=SET.vela.visible=SET.torta.visible=SET.auto.visible=false;SET.auto.scale.set(1,1,1);SET.carta.rotation.set(0,.15,0);SET.carta.position.set(1.2,4.97,-6.3);spot.intensity=0;for(const k in pool)pool[k].forEach(m=>m.visible=false);fxn={}}
// poses: cada brazo [hombroX, hombroZ, codo]
export function put(a,x,z,r=0,ex='happy',an='idle',o={}){const t=S.t+(a.ph??=H(ALL.indexOf(a)+2)*9),s=Math.sin;a.g.visible=true;a.g.position.set(x,o.y??0,z);a.g.rotation.y=r;
 const arm=(p,q,x,z,c)=>{p.rotation.set(x,0,q*z);p.f.rotation.x=c};const A=(x,z,c)=>{arm(a.la,1,x,z,c);arm(a.ra,-1,x,z,c)};
 a.b.position.y=2.05+s(t*2.2)*.022;a.head.rotation.set(s(t*1.3)*.03,s(t*.8)*.09,s(t*.6)*.03);A(.04+s(t*1.1)*.03,.09,-.16);
 if(an=='walk'||an=='run'){const f=an=='run'?14:8.5,K=an=='run'?1.05:.6,w=s(t*f);a.ll.rotation.x=w*K;a.rl.rotation.x=-w*K;a.ll.f.rotation.x=Math.max(0,-s(t*f-.9))*K*1.3;a.rl.f.rotation.x=Math.max(0,s(t*f-.9))*K*1.3;arm(a.la,1,-w*K,.08,an=='run'?-1.5:-.45);arm(a.ra,-1,w*K,.08,an=='run'?-1.5:-.45);a.g.position.y+=Math.abs(Math.cos(t*f))*(an=='run'?.3:.12);a.b.rotation.x=an=='run'?.24:.05;a.b.rotation.y=w*.1}
 if(an=='sit'||an=='sitwrite'||an=='sitlaugh'){a.ll.rotation.x=a.rl.rotation.x=-1.5;a.ll.f.rotation.x=a.rl.f.rotation.x=1.45;a.g.position.y+=-.1*a.S;A(-.85,.1,-.75);if(an=='sitlaugh'){const w=Math.abs(s(t*8));a.b.rotation.x=-.06+w*.1;a.head.rotation.x=-.15+w*.1;arm(a.ra,-1,-1.5+w*.08,-.1,-.3)}}
 if(an=='laugh'){const w=Math.abs(s(t*8.5));a.b.position.y+=w*.08;a.b.rotation.x=.1+w*.1;a.head.rotation.x=-.25+w*.1;A(-.7,-.32,-1.35)}
 if(an=='point'){const w=Math.abs(s(t*8.5));a.b.position.y+=w*.07;a.head.rotation.x=-.08;arm(a.ra,-1,-1.45+s(t*8)*.05,.02,-.08);arm(a.la,1,-.5,-.28,-1.5)}
 if(an=='cheer'){const w=Math.abs(s(t*7));a.g.position.y+=w*.55;A(-2.8+w*.25,.18,-.35)}
 if(an=='hips'){A(.35,.75,-1.25);a.la.rotation.y=-.5;a.ra.rotation.y=.5}
 if(an=='cross'){arm(a.la,1,-.75,-.55,-1.35);arm(a.ra,-1,-.85,-.5,-1.3)}
 if(an=='hold'){A(-.72,-.24,-.95)}
 if(an=='golpe'){const k=o.k??0;arm(a.ra,-1,lerp(-2.9,-.75,k),.02,lerp(-.7,-.35,k));arm(a.la,1,lerp(-2.7,-.7,k),-.3,lerp(-.8,-.5,k));a.b.rotation.x=lerp(-.18,.32,k)}
 if(an=='guardia'){arm(a.ra,-1,-1.2,.05,-.55);arm(a.la,1,-.9,-.3,-1.1);a.ll.rotation.x=-.45;a.ll.f.rotation.x=.5;a.rl.rotation.x=.45;a.rl.f.rotation.x=.25;a.g.position.y-=.12;a.b.rotation.y=.35}
 if(an=='medita'){a.ll.rotation.set(-1.45,.55,0);a.rl.rotation.set(-1.45,-.55,0);a.ll.f.rotation.x=a.rl.f.rotation.x=2.1;a.g.position.y-=1.55;A(-.55,.12,-.85)}
 if(an=='salto'){a.ll.rotation.x=-1.3;a.ll.f.rotation.x=1.7;a.rl.rotation.x=.35;a.rl.f.rotation.x=1.1;arm(a.ra,-1,-2.4,.3,-.4);arm(a.la,1,-.3,.9,-.5);a.b.rotation.x=.2}
 if(an=='tirado'){a.g.rotation.x=-1.5;a.g.position.y+=.75;A(-.2,1.1,-.3);a.ll.rotation.z=.3;a.rl.rotation.z=-.3}
 if(an=='give'){arm(a.ra,-1,-1.15,-.12,-.3);arm(a.la,1,-.2,.1,-.3)}
 if(an=='up'){arm(a.ra,-1,-2.75,.05,-.2);arm(a.la,1,.1,.2,-.2)}
 if(an=='rub'){const w=s(t*16);arm(a.la,1,-.75,-.25,-.95);arm(a.ra,-1,-.85+w*.1,-.34,-.95+w*.16);a.head.rotation.x=.25}
 if(an=='think'){arm(a.ra,-1,-.95,-.32,-1.75);arm(a.la,1,-.55,-.42,-1.35);a.head.rotation.z=.1}
 if(an=='down'){a.head.rotation.x=.2;a.b.rotation.x=.07;A(.05,.03,-.08)}
 if(an=='gasp'){A(-1.15,.12,-1.65);a.b.rotation.x=-.07;a.head.rotation.x=-.08}
 if(an=='shield'){A(-1.5,-.1,-1.2);a.b.rotation.x=-.18;a.ll.rotation.x=.3;a.rl.rotation.x=-.3}
 if(an=='tremble'){a.g.position.x+=s(t*57)*.04;A(-.9,-.3,-1.5);a.b.rotation.x=.06}
 if(an=='wave'){arm(a.ra,-1,-2.6,.25+s(t*9)*.25,-.4)}
 if(an=='ride'){a.ll.rotation.x=a.rl.rotation.x=-1.2;a.ll.rotation.z=.5;a.rl.rotation.z=-.5;a.ll.f.rotation.x=a.rl.f.rotation.x=1;arm(a.ra,-1,-2.7+s(t*5)*.1,.1,-.2);arm(a.la,1,-1,0,-.5)}
 if(o.hx)a.head.rotation.x+=o.hx;if(o.hy)a.head.rotation.y+=o.hy;if(o.bx)a.b.rotation.x+=o.bx;
 const bl=(t%3.3)<.12&&(ex=='happy'||ex=='think');a.face.material=face(bl?'blink':ex,o.talk&&s(t*19)+s(t*11.3)>-.1,a.o.f);return a}
export const hand=(a,k='ra',y=-1.25)=>{a.g.updateMatrixWorld(true);return a[k].f.localToWorld(V(0,y,0))};
export const hp=(a,y=1.9)=>{a.g.updateMatrixWorld(true);return a.head.localToWorld(V(0,y,0))};
export const am=(k,p,s=.5,rx=0,ry=0)=>{const m=AM[k];m.visible=true;m.position.copy(p);m.scale.setScalar(s);m.rotation.set(rx,ry,0);return m};
export function cam(px,py,pz,lx,ly,lz,f=40,sh=0){const t=S.t;C.fov=f;C.position.set(px+(H(t*30)-.5)*sh,py+(H(t*30+.4)-.5)*sh,pz);C.lookAt(lx+(H(t*30+.7)-.5)*sh*.5,ly,lz);C.updateProjectionMatrix();C.updateMatrixWorld();const d=C.position.distanceTo(V(lx,ly,lz)),s=!['aula','abuelo','pieza'].includes(E.set)?cl(d*.75,14,75):20;sun.target.position.set(!['aula','abuelo','pieza'].includes(E.set)?lx:0,0,!['aula','abuelo','pieza'].includes(E.set)?lz:0);const k=!['aula','abuelo','pieza'].includes(E.set)?Math.max(1,s/30):1;sun.position.copy(sun.target.position).add(V(...E.sun[2]).multiplyScalar(k));contra.target.position.set(lx,ly,lz);contra.position.set(lx+(lx-px)*.5+9,ly+13,lz-(pz-lz)*.9);contra.intensity=E.set=='pueblo'||E.set=='valle'||E.set=='basural'?1.1:.8;ao.foco.value=cam.foco??d;ao.ap.value=cam.ap??.9;const q=sun.shadow.camera;q.left=q.bottom=-s;q.right=q.top=s;q.near=1;q.far=260;q.updateProjectionMatrix()}
export const mv=(a,b,t,f,sh)=>{t=cl(t);cam(...a.map((v,i)=>lerp(v,b[i],t)),f,sh)};
export const tag=(p,t,c='#fff',s=1)=>S.hud.push({k:'tag',p,t,c,s}),panel=(title,lines,c,t,y=.12)=>{if(t>0)S.hud.push({k:'panel',title,lines,c,t,y})},flash=(c,o)=>{if(o>.01)S.hud.push({k:'flash',c,o})},hud=o=>S.hud.push(o);
// ---- efectos ----
const fxg=grp();let fxn={};const pool={};
export const fx=(k,mk)=>{pool[k]??=[];fxn[k]??=0;const i=fxn[k]++;if(!pool[k][i]){pool[k][i]=mk();fxg.add(pool[k][i])}const o=pool[k][i];o.visible=true;return o};
const glT=ctex(128,128,x=>{const q=x.createRadialGradient(64,64,0,64,64,64);q.addColorStop(0,'rgba(255,255,255,1)');q.addColorStop(.25,'rgba(255,255,255,.5)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(0,0,128,128)}),smT=ctex(128,128,x=>{for(let i=0;i<14;i++){const a=i*.9,X=64+Math.cos(a)*22*H(i),Y=64+Math.sin(a)*22*H(i+2),q=x.createRadialGradient(X,Y,0,X,Y,38);q.addColorStop(0,'rgba(255,255,255,.34)');q.addColorStop(1,'rgba(255,255,255,0)');x.fillStyle=q;x.fillRect(0,0,128,128)}});
const spr=(k,T,add)=>fx(k,()=>new THREE.Sprite(new THREE.SpriteMaterial({map:T,blending:add?THREE.AdditiveBlending:THREE.NormalBlending,depthWrite:false,transparent:true,fog:false})));
export const halo=(x,y,z,s,c,o=1)=>{if(s>9)o*=.4;else if(s>5)o*=.65;const m=spr('halo',glT,1);m.position.set(x,y,z);m.scale.setScalar(Math.max(.01,s));m.material.color.set(c);m.material.opacity=cl(o)};
export const humo=(x,y,z,s,c,o=1,r=0)=>{const m=spr('humo',smT,0);m.position.set(x,y,z);m.scale.setScalar(Math.max(.01,s));m.material.color.set(c);m.material.opacity=cl(o);m.material.rotation=r};
export const bit=(x,y,z,s,c,r=0,lit)=>{const m=fx((lit?'bl':'bg')+c,()=>{const q=new THREE.Mesh(rbox(1,1,1,.12,1),lit?mat(c,{roughness:.7}):glow(c));q.castShadow=!!lit;return q});m.position.set(x,y,z);m.scale.setScalar(Math.max(.001,s));m.rotation.set(r,r*1.3,r*.7)};
export const burst=(x,y,z,t,n,c,v=9,s=.3,gv=9,lit)=>{if(t<0)return;for(let i=0;i<n;i++){const a=H(i+.1)*6.283,e=H(i+.7)*2-1,q=Math.sqrt(1-e*e),sp=v*(.35+.65*H(i+.3)),L=.6+H(i+.9)*.9;if(t>L)continue;bit(x+Math.cos(a)*q*sp*t,Math.max(.1,y+e*sp*t-gv*t*t/2+(gv?v*.3*t:0)),z+Math.sin(a)*q*sp*t,s*(1-t/L),Array.isArray(c)?c[i%c.length]:c,t*6+i,lit)}};
export const fuego=(a,b,t,r=1,n=46,cols=['#fff3b0','#ffb52e','#ff5a1a','#b3261a'])=>{for(let i=0;i<n;i++){const L=(t*1.7+H(i))%1,w=r*(.12+L*.9),s=r*(.5+L*1.5)*(L>.8?(1-L)*5:1);const p=a.clone().lerp(b,L);const j=(q)=>(H(i*3+q)-.5)*2*w;const k=L<.25?0:L<.5?1:L<.8?2:3;humo(p.x+j(1),p.y+j(2)+L*L*r*.6,p.z+j(3),s*1.7,cols[k],.85,i+t*3);if(i%3==0)halo(p.x+j(4)*.6,p.y+j(5)*.6,p.z,s*2.6,cols[Math.min(k,2)],.55)}};
const fT=ctex(512,256,x=>{x.fillStyle='#ff8a1a';x.fillRect(0,0,512,256);for(let i=0;i<420;i++){const X=H(i)*512,Y=H(i+.3)*256,R=8+H(i+.6)*26;for(const d of[-512,0,512]){const q=x.createRadialGradient(X+d,Y,0,X+d,Y,R);const c=['255,235,120','255,90,10','200,30,5','255,190,50'][i%4];q.addColorStop(0,`rgba(${c},.75)`);q.addColorStop(1,`rgba(${c},0)`);x.fillStyle=q;x.fillRect(X+d-R,Y-R,R*2,R*2)}}});
export const bola=(x,y,z,r,t)=>{const m=fx('bola',()=>new THREE.Mesh(new THREE.IcosahedronGeometry(1,5),new THREE.MeshBasicMaterial({map:fT,color:new THREE.Color(1.25,1.15,1.05)})));const P=m.geometry.attributes.position;m.userData.b??=P.array.slice();const B=m.userData.b;for(let i=0;i<P.count;i++){const a=B[i*3],b=B[i*3+1],c=B[i*3+2],k=1+.07*Math.sin(a*5+t*9)*Math.sin(b*6-t*7)+.05*Math.sin(c*9+t*11);P.setXYZ(i,a*k,b*k,c*k)}P.needsUpdate=true;m.position.set(x,y,z);m.scale.setScalar(r*.85);m.rotation.set(t*1.2,t*2.6,0);for(let i=0;i<26;i++){const a=H(i)*6.28,L=(t*1.6+H(i+.5))%1,R=r*(.85+L*.55);humo(x+Math.cos(a)*R,y+Math.sin(a)*R+L*r*.35,z-.25*r,r*.75*(1-L*.7),['#ff6a10','#ffae2a','#e0300a'][i%3],.85*(1-L),a+t)}halo(x,y,z-r*.5,r*4.6,'#ff7a1a',1)};
export const polvo=(x,y,z,t,n=10,s=1,c='#d8cfc4')=>{if(t<0||t>1.3)return;for(let i=0;i<n;i++){const a=i/n*6.283+H(i),r=(1-Math.exp(-t*3.5))*3.2*s*(.6+H(i+.4)*.6);humo(x+Math.cos(a)*r,y+.5*s+H(i+.2)*t*1.6*s,z+Math.sin(a)*r,(1.4+t*2)*s,c,.75*(1-t/1.3),i+t)}};
export const aro=(x,y,z,r,c,o=1,rx=Math.PI/2)=>{if(o<=0)return;const m=fx('aro'+c,()=>new THREE.Mesh(new THREE.TorusGeometry(1,.045,10,64),new THREE.MeshBasicMaterial({color:new THREE.Color(c).multiplyScalar(1.6),transparent:true,depthWrite:false})));m.rotation.x=rx;m.position.set(x,y,z);m.scale.setScalar(Math.max(.01,r));m.material.opacity=cl(o)};
export const motas=(x,y,z,d,c='#ffeebb',n=22,o=.5)=>{for(let i=0;i<n;i++){const a=S.t*.25+i*1.7;halo(x+(H(i)-.5)*d*2+Math.sin(a)*.6,y+(H(i+.3)-.5)*d*1.4+Math.sin(a*1.3)*.5,z+(H(i+.6)-.5)*d,.13+H(i)*.14,c,o*(.4+.6*Math.abs(Math.sin(a*2+i))))}};
// ---- interfaz ----
const u=W/1080;const rr=(x,y,w,h,r)=>{g.beginPath();g.roundRect(x,y,w,h,r)};
const txt=(t,x,y,s,f,o=.2,st='#17131f',font='Lil')=>{g.font=(font=='Pop'?'800 ':'')+s+'px '+font;g.textAlign='center';g.textBaseline='middle';g.lineJoin='round';if(o){g.strokeStyle=st;g.lineWidth=s*o;g.strokeText(t,x,y)}g.fillStyle=f;g.fillText(t,x,y)};
function drawHud(){for(const h of S.hud){g.save();
 if(h.k=='flash'){g.globalAlpha=cl(h.o);g.fillStyle=h.c;g.fillRect(0,0,W,HH)}
 if(h.k=='tag'&&h.s>0){const p=h.p.clone().project(C);if(p.z<1){const d=C.position.distanceTo(h.p),s=cl(1250/d,40,74)*u*Math.min(1.1,h.s);g.font=s+'px Lil';const w=g.measureText(h.t).width+s*.9,x=cl((p.x+1)/2*W,w/2+14*u,W-w/2-14*u),y=(1-p.y)/2*HH;g.fillStyle='rgba(18,16,30,.78)';rr(x-w/2,y-s*.72,w,s*1.44,s*.4);g.fill();g.lineWidth=s*.09;g.strokeStyle=h.c;g.stroke();txt(h.t,x,y+s*.05,s,h.c,.12)}}
 if(h.k=='let'){const p=h.p.clone().project(C);txt(h.t,(p.x+1)/2*W,(1-p.y)/2*HH,h.z*u,h.c,.16)}
 if(h.k=='panel'){const fit=(t,z)=>{g.font=z*u+'px Lil';const q=g.measureText(t).width;return Math.min(z*u,z*u*720*u/q)};const s=back(h.t*4.5);g.translate(W/2,HH*h.y+70*u);g.scale(s,s);const two=h.lines.length>1,H1=two?300:232,w=800;g.shadowColor='rgba(0,0,0,.5)';g.shadowBlur=34*u;g.shadowOffsetY=12*u;const q=g.createLinearGradient(0,-H1/2*u,0,H1/2*u);q.addColorStop(0,'rgba(42,34,62,.96)');q.addColorStop(1,'rgba(18,14,30,.96)');g.fillStyle=q;rr(-w/2*u,-H1/2*u,w*u,H1*u,46*u);g.fill();g.shadowColor='transparent';g.lineWidth=12*u;g.strokeStyle=h.c;g.stroke();g.lineWidth=3*u;g.strokeStyle='rgba(255,255,255,.35)';rr((-w/2+12)*u,(-H1/2+12)*u,(w-24)*u,(H1-24)*u,36*u);g.stroke();
  g.fillStyle=h.c;const tw=Math.min(w-90,(()=>{g.font=56*u+'px Lil';return g.measureText(h.title).width/u+90})());rr(-tw/2*u,(-H1/2-38)*u,tw*u,82*u,41*u);g.fill();txt(h.title,0,(-H1/2+5)*u,56*u,'#fff',.16);txt(h.lines[0],0,(two?-26:18)*u,fit(h.lines[0],two?100:112),'#fff',.13);if(two)txt(h.lines[1],0,82*u,fit(h.lines[1],70),'#ffd93a',.13)}
 if(h.k=='ja')for(let i=0;i<7;i++){const t=h.t-i*.15;if(t<0)continue;g.save();g.translate([.2,.78,.48,.17,.84,.38,.64][i]*W,[.2,.16,.1,.32,.3,.25,.34][i]*HH-t*40*u);g.rotate((H(i)-.5)*.6);txt('¡JA!',0,0,(90+H(i)*50)*u*back(t*5),['#ffd93a','#fff','#ff9ac8'][i%3]);g.restore()}
 if(h.k=='num'){const s=back(h.t*5);txt(h.v,W/2,HH*(h.y??.17),h.z*u*s,h.c,.14)}
 g.restore()}}
function caption(o,T){if(!o.cap){o.cap=[];let c=[];const fl=()=>{if(c.length){o.cap.push(c);c=[]}};let on=0;const w=o.w.map(([k,t])=>{const n=(k.match(/\*/g)||[]).length,st=/^[¡¿]?\*/.test(k);const y=on||st?1:0;if(n==1)on=st?1:0;return[k.replace(/\*/g,''),t,y]});w.forEach(k=>{const n=c.reduce((a,b)=>a+b[0].length,0);if(c.length&&(n+k[0].length>13||c.length>=3))fl();c.push(k);if(/[.,:;!?…]$/.test(k[0]))fl()});fl()}
 let i=o.cap.findIndex((c,j)=>T>=c[0][1]-.04&&(j==o.cap.length-1||T<o.cap[j+1][0][1]-.04));if(i<0)i=0;const c=o.cap[i];if(i==o.cap.length-1&&T>o.t+o.voice+.35&&o.dur-o.voice>.45)return;const k=.82+.18*back((T-c[0][1]+.04)*9),s=100*u*k;g.font='800 '+s+'px Pop';const sp=s*.28,ws=c.map(w=>g.measureText(w[0]).width),tot=ws.reduce((a,b)=>a+b+sp,-sp),f=Math.min(1,960*u/tot);let x=W/2-tot*f/2;const y=HH*.765;c.forEach((w,j)=>{g.save();g.shadowColor='rgba(0,0,0,.55)';g.shadowOffsetY=7*u;g.shadowBlur=8*u;txt(w[0],x+ws[j]*f/2,y,s*f,w[2]?'#ffd92e':'#fff',.2,'#17131f','Pop');g.restore();txt(w[0],x+ws[j]*f/2,y,s*f,w[2]?'#ffd92e':'#fff',0,0,'Pop');x+=(ws[j]+sp)*f})}
let TL=[],ESC={};
export async function iniciar(){await document.fonts.load('40px Lil');await document.fonts.load('800 40px Pop');
 const pinta=()=>{comp.render();g.setTransform(1,0,0,1,0,0);g.imageSmoothingQuality='high';g.filter='none';g.drawImage(R.domElement,0,0,W,HH);const q=g.createRadialGradient(W/2,HH/2,HH*.32,W/2,HH/2,HH*.64);q.addColorStop(0,'rgba(0,0,0,0)');q.addColorStop(1,'rgba(12,4,24,.34)');g.fillStyle=q;g.fillRect(0,0,W,HH);drawHud()};
 window.prueba=(f)=>{reset(1.3);f();pinta();return cv.toDataURL('image/jpeg',.92).split(',')[1]};
 try{TL=await(await fetch('/timeline'+(Q.get('h')||'1')+'.json')).json();ESC=(await import('./escenas'+(Q.get('h')||'1')+'.js')).ESC}catch(e){console.log('sin escenas',e.message)}
 const N=s=>s.replace(/[*.,:;!?¡¿]/g,'').toLowerCase();
 window.draw=T=>{const o=TL.findLast(o=>T>=o.t-1e-4)??TL[0];reset(T);const t=T-o.t,w=s=>{const q=o.w.find(k=>N(k[0])==N(s));if(!q)throw Error(o.id+': falta '+s);return q[1]-o.t};ESC[o.id]({t,T,p:cl(t/o.dur),dur:o.dur,voice:o.voice,w});pinta();caption(o,T)};
 window.jpg=(T,q=.93)=>{draw(T);return cv.toDataURL('image/jpeg',q).split(',')[1]};window.TL=TL;window.M={burst,polvo,aro,hud,mv,put,cam,env,am,hand,hp,halo,fuego,bola,motas,luz,panel,tag};window.ready=1}
