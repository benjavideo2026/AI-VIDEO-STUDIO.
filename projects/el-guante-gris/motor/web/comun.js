// Ayudas y utilería de las historias 6 a 9
import {THREE,scene,mat,glow,V,mesh,box,cyl,ball,grp,ctex,H,soft,cl,ss,lerp,back,rbox,mergeGeometries} from './kit.js';import {SET} from './mundo.js';import {M2,GE} from './robots.js';import {AV,pmat} from './coraza.js';
import {C,env,clima,piso,luz,put,cam,tag,hud,flash,halo,humo,bit,burst,polvo,motas,hand,S} from './motor.js';import {vent,luces} from './ciudad.js';
const PI=Math.PI,M=Math,sn=M.sin,cs=M.cos;
export const S3=x=>{x=cl(x);return x*x*(3-2*x)},E=x=>1-M.pow(1-cl(x),3),I=x=>cl(x)**2;
export const VE=[...Array(8)].map((_,i)=>M2['ve'+i]),pana=GE[5],VEC=[GE[1],GE[2],GE[3],GE[4],...VE];
const G={T:0};export const setT=T=>G.T=T;
const cr=(P,t)=>{t=cl(t);const n=P.length-1,u=M.min(t*n,n-1e-4),i=M.floor(u),k=u-i,g=j=>P[cl(j,0,n)];return P[0].map((_,q)=>{const a=g(i-1)[q],b=g(i)[q],c=g(i+1)[q],d=g(i+2)[q];return .5*(2*b+(c-a)*k+(2*a-5*b+4*c-d)*k*k+(3*b-a-3*c+d)*k*k*k)})};
export const via=(P,t,f=46,sh=0)=>cam(...cr(P,t),f,sh),orb=(x,y,z,R,a,h,f=44,sh=0)=>cam(x+R*sn(a),h,z+R*cs(a),x,y,z,f,sh),ladeo=r=>{C.rotateZ(r);C.updateMatrixWorld()};
export const fotos=(t,P,v=5)=>P.forEach(([x,y,z],i)=>{const u=(t*v+H(i)*7)%3.2;if(u<.35)halo(x,y,z,5*(1-u/.35),'#ffffff',.9)});
export const estr=(x,y,z,t,n=34,c=['#ffd93a','#ffffff','#ff9ad0'])=>burst(x,y,z,t,n,c,13,.34,7);
export const papel=(x0,y0,z0,w,d,n=46)=>{for(let i=0;i<n;i++){const t=(G.T*.34+H(i))%1;bit(x0+(H(i+1)-.5)*w+sn(t*9+i)*1.4,y0+26-t*26,z0+(H(i+2)-.5)*d,.42,['#ffd93a','#ff6a8a','#5ae6ff','#8aff6a','#ffffff'][i%5],G.T*4+i,1)}};
export const DIA=(t,n,l2,c='#3f7ad8',pop=9,l1='DÍA')=>hud({k:'tab',t,n:''+n,l1,l2,c,pop});
// multitud de copias
let MU=null;export const gente=(n,f,v=1)=>{if(!MU){MU=[];for(let i=0;i<46;i++){const a=VEC[i%12];put(a,0,0,0,i%3?'laugh':'happy',['cheer','wave','cheer','up'][i%4]);a.g.updateMatrixWorld(true);const g=a.g.clone(true);scene.add(g);MU.push(g)}VEC.forEach(a=>a.g.visible=false)}MU.forEach((g,i)=>{g.visible=i<n;if(i<n){const[x,z,r,y=0]=f(i);g.position.set(x,y+M.abs(sn(G.T*(6+H(i)*2.5)+i))*.75*v,z);g.rotation.set(0,r+(v>.9?sn(G.T*3+i)*.25:0),sn(G.T*5+i)*.06*v)}})};
// utilería: aparece solo si se la pide
const PR=[];export const prop=f=>{const g=grp();f(g);g.visible=false;PR.push(g);return g};
export const pon=(g,x,y,z,r=0,s=1,rx=0,rz=0)=>{g.visible=true;g.position.set(x,y,z);g.rotation.set(rx,r,rz);g.scale.setScalar(s);return g};
// objeto en la mano
export const mano=(g,a,k='ra',y=-1.35,d=[0,0,0],r=0,s=1,rx=0,rz=0)=>{const p=hand(a,k,y);return pon(g,p.x+d[0],p.y+d[1],p.z+d[2],r,s,rx,rz)};
// oro
export const ORO=new THREE.MeshPhysicalMaterial({color:'#ffb92e',metalness:.92,roughness:.2,clearcoat:.6,emissive:'#8a4a00',emissiveIntensity:.32});
export const dorar=(g,k)=>g.traverse(o=>{if(o.isMesh){o.userData.m0??=o.material;o.material=k?ORO:o.userData.m0}});
export const brillos=(x,y,z,w,h,n=12)=>{for(let i=0;i<n;i++){const u=(G.T*.9+H(i+.3))%1,k=M.floor(G.T*.9+H(i+.3))*7+i;halo(x+(H(k)-.5)*w,y+(H(k+1)-.5)*h,z+(H(k+2)-.5)*w,1.3*sn(u*PI),'#fff2b8',.95)}};
const cartel=(w,h,f,cw=1024)=>new THREE.MeshPhysicalMaterial({roughness:.6,map:ctex(cw,Math.round(cw*h/w),f)});
const txt=(g,t,x,y,z,mx,c,b)=>{g.font=z+'px Lil';z*=M.min(1,mx/g.measureText(t).width);g.font=z+'px Lil';g.textAlign='center';g.textBaseline='middle';if(b){g.lineJoin='round';g.strokeStyle=b;g.lineWidth=z*.18;g.strokeText(t,x,y)}g.fillStyle=c;g.fillText(t,x,y)};
export const letrero=(L,bg,fg,w=6,h=3.6,alto=3.4)=>prop(g=>{const wd=mat('#7a4e34',{roughness:.85});for(const s of[-1,1])box(.34,alto+h*.6,.34,wd,s*w*.36,(alto+h*.6)/2,-.15,g);box(w+.4,h+.4,.3,wd,0,alto+h/2,0,g,.1);const m=mesh(new THREE.PlaneGeometry(w,h),cartel(w,h,(c,W,Q)=>{c.fillStyle=bg;c.fillRect(0,0,W,Q);c.strokeStyle=fg;c.lineWidth=18;c.strokeRect(22,22,W-44,Q-44);L.forEach((t,i)=>txt(c,t,W/2,Q*(i+.5+.18*(L.length>1))/(L.length+.36*(L.length>1)),Q/(L.length+.5)*.92,W*.86,i?'#c8322c':fg))}),0,alto+h/2,.17,g);m.castShadow=false});
// ---------- lluvia y nieve ----------
const NL=1500,LLU=new THREE.InstancedMesh(new THREE.PlaneGeometry(1,1),new THREE.MeshBasicMaterial({color:'#dcebff',transparent:true,opacity:.3,depthWrite:false,fog:false,side:2}),NL);LLU.frustumCulled=false;scene.add(LLU);
export const lluvia=(k=1)=>{if(k<=0)return;LLU.visible=true;LLU.count=M.round(NL*k);const T=G.T,d=C.getWorldDirection(V(0,0,0)),cx=C.position.x+d.x*20,cz=C.position.z+d.z*20,up=V(0,-1,0),q=new THREE.Matrix4(),L=46,f=(a,b)=>((a%b)+b)%b;for(let i=0;i<LLU.count;i++){const s=62*(.85+H(i+.9)*.3),y=f(H(i)*36-T*s,36),x=cx-L/2+f(H(i+.2)*L-cx,L),z=cz-L/2+f(H(i+.6)*L-cz,L);if((C.position.x-x)**2+(C.position.z-z)**2<64||window.SECO&&(x-SECO[0])**2+(z-SECO[1])**2<SECO[2]**2){q.makeScale(0,0,0);LLU.setMatrixAt(i,q);continue}const n=V(C.position.x-x,0,C.position.z-z).normalize(),r=V(0,0,0).crossVectors(up,n).normalize(),l=1.5+H(i+.4)*1.5;q.makeBasis(r.multiplyScalar(.035+.02*H(i+.7)),V(0,-l,0),n).setPosition(x,y,z);LLU.setMatrixAt(i,q)}LLU.instanceMatrix.needsUpdate=true};
const NV=new THREE.InstancedMesh(new THREE.IcosahedronGeometry(.13,1),new THREE.MeshBasicMaterial({color:'#ffffff',fog:false}),900);NV.frustumCulled=false;scene.add(NV);
const MANTO=mesh(new THREE.PlaneGeometry(1500,1500),new THREE.MeshPhysicalMaterial({color:'#eef4ff',roughness:.95,bumpScale:3,bumpMap:ctex(512,512,g=>{g.fillStyle='#888';g.fillRect(0,0,512,512);for(let i=0;i<900;i++){const q=g.createRadialGradient(H(i)*512,H(i+.5)*512,0,H(i)*512,H(i+.5)*512,10+H(i+1)*40);q.addColorStop(0,i%2?'rgba(255,255,255,.14)':'rgba(0,0,0,.12)');q.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=q;g.fillRect(0,0,512,512)}},[70,70])}),0,.19,0);MANTO.rotation.x=-PI/2;MANTO.castShadow=false;
export const nieve=(k=1,suelo=1)=>{if(k>0){NV.visible=true;NV.count=M.round(900*k);const T=G.T,d=C.getWorldDirection(V(0,0,0)),cx=C.position.x+d.x*22,cz=C.position.z+d.z*22,q=new THREE.Matrix4(),L=54,f=(a,b)=>((a%b)+b)%b;for(let i=0;i<NV.count;i++){const y=C.position.y-16+f(H(i)*34-T*(4+H(i+.8)*3),34),x=cx-L/2+f(H(i+.2)*L+sn(T+i)*1.2-cx,L),z=cz-L/2+f(H(i+.6)*L-cz,L),s=(C.position.x-x)**2+(C.position.z-z)**2<36?0:.6+H(i+.4)*.9;q.makeScale(s,s,s).setPosition(x,y,z);NV.setMatrixAt(i,q)}NV.instanceMatrix.needsUpdate=true}MANTO.visible=!!suelo};
export const apagon=(v=0,l=0)=>{vent.emissiveIntensity=v;luces.color.setScalar(l)};
// seguimiento para el desenfoque de velocidad
export const sigue=(...L)=>window.COCHES=L.map(([g,r=3.2])=>({g,r}));
export const resetQ=()=>{PR.forEach(g=>{g.visible=false;g.rotation.set(0,0,0);g.rotation.order='XYZ';g.scale.setScalar(1)});LLU.visible=NV.visible=MANTO.visible=false;if(!MU)gente(0,()=>0);MU.forEach(g=>g.visible=false);piso(0)};
export const armarESC=(E0,pre)=>Object.fromEntries(Object.entries(E0).map(([k,f])=>[k,c=>{c.tl=window.TL.find(o=>o.id==k);c.W=r=>c.tl.w.filter(k=>r.test(k[0])).map(k=>k[1]-c.tl.t);G.T=c.T;resetQ();pre?.();f(c)}]));
// globos y guirnaldas
export const globos=(x,y,z,n,w,ph=0)=>{for(let i=0;i<n;i++){const m=GL[(i+ph)%GL.length];if(m.visible)continue;pon(m,x+(H(i+ph)-.5)*w,y+H(i+ph+1)*4+sn(G.T*1.3+i)*.5,z+(H(i+ph+2)-.5)*w,0,1+H(i+ph+3)*.4,0,sn(G.T+i)*.12)}};
const GL=[...Array(18)].map((_,i)=>prop(g=>{const q=ball(1.1,mat(['#ff5a7a','#ffd23a','#4ac8f0','#8ade5a','#c87aff','#ff9a3a'][i%6],{roughness:.15,clearcoat:1}),0,0,0,g,18);q.scale.y=1.2;cyl(.02,.02,4,mat('#ffffff'),0,-3.2,0,g,5)}));
