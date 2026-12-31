// Motor V8 de picadas montado atras. Cigueñal a lo largo de X; la polea mira hacia -X (hacia el baul)
import {T,V,mat,mesh,caja,cil,esf,Tubo,rnd,mix,ss,clamp} from './lib.js';
export function V8(){const G=new T.Group(),PI=Math.PI,hi=mat('#5d5f5e',{sucio:.55,oxido:.28,id:600+20}),al=mat('#b4b3a8',{sucio:.45,id:621}),ro=mat('#c0301f',{sucio:.30,id:622,brillo:.8}),cr=mat('#d9d6c8',{sucio:.18,brillo:1.6,id:623}),n=mat('#191817',{id:624}),ca=mat('#8a4a2a',{oxido:.45,id:625}),m=(g,a,p,r,s)=>mesh(g,a,p,G,r,s);
  m(caja(.58,.20,.26),hi,[0,-.12,0]);m(caja(.50,.10,.20),n,[0,-.26,0]);m(caja(.50,.10,.22),al,[0,.13,0]);
  for(const s of[-1,1]){const b=new T.Group();b.rotation.x=s*.785;G.add(b);const k=(g,a,p,r)=>mesh(g,a,p,b,r);k(caja(.56,.26,.17),hi,[0,.08,0]);k(caja(.57,.09,.19),al,[0,.245,0]);k(caja(.54,.075,.155),ro,[0,.325,0]);k(caja(.50,.02,.10),ro,[0,.37,0]);for(let i=0;i<5;i++)k(caja(.012,.012,.10),cr,[-.2+.1*i,.383,0]);k(cil(.026,.026,.035,16),n,[.19,.39,0]);
    for(let i=0;i<4;i++){const x=-.195+.13*i;const z=s*.40;
      new Tubo(ca,G,14,9).poner([V(x,.10,s*.245),V(x,.09,s*.34),V(x+.03,-.02,s*.38),V(x+.06+.02*(3-i),-.20,s*.35)],[.026,.026,.025]);
      new Tubo(n,G,10,6).poner([V(x+.01,.20,s*.27),V(x+.02,.30,s*.30),V(x+.01,.335,s*.20)],[.0085,.0085])}
    new Tubo(ca,G,12,10).poner([V(-.12,-.20,s*.35),V(.10,-.22,s*.355),V(.34,-.22,s*.34)],[.040,.045])}
  // ocho trompetas de admision
  m(caja(.52,.05,.20),al,[0,.20,0]);for(let i=0;i<4;i++)for(const s of[-1,1]){const x=-.195+.13*i,z=s*.052;m(cil(.030,.034,.10,18),al,[x,.265,z],[s*.10,0,0]);m(cil(.043,.027,.12,22),cr,[x,.365,z*1.2],[s*.10,0,0]);m(cil(.036,.036,.004,18),n,[x,.4245,z*1.32],[s*.10,0,0])}
  // frente: poleas y correa
  m(caja(.04,.30,.24),al,[-.31,.0,0]);const po=(y,z,r,a=cr)=>{m(cil(r,r,.045,28),a,[-.355,y,z],[0,0,PI/2]);m(cil(r*.55,r*.55,.05,20),n,[-.36,y,z],[0,0,PI/2]);m(cil(r*.22,r*.22,.06,12),cr,[-.365,y,z],[0,0,PI/2])};po(-.15,0,.092,hi);po(.05,0,.070);po(.12,.205,.050);po(.10,-.205,.055);
  {const c=[[-.245,.0],[-.17,.085],[.08,.258],[.168,.21],[.122,.06],[.122,-.06],[.155,-.215],[.08,-.262],[-.17,-.085]],p=new T.CatmullRomCurve3(c.map(q=>V(-.352,q[0],q[1])),true,'centripetal');mesh(new T.TubeGeometry(p,60,.010,6,true),n,null,G)}
  m(cil(.062,.062,.12,20),al,[-.27,.12,.205],[0,0,PI/2]);m(caja(.10,.08,.09),al,[-.27,.10,-.205]);
  // nido de telaraña y soportes
  for(const s of[-1,1])for(const x of[-.18,.18])m(caja(.05,.05,.22),n,[x,-.22,s*.24]);
  return G}
// frazada escocesa apoyada sobre el motor. k=0 puesta, k=1 afuera
export function Frazada(){const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d');x.fillStyle='#8f2f28';x.fillRect(0,0,512,512);for(let i=0;i<4;i++){const a=i*128;x.fillStyle='rgba(28,44,40,.62)';x.fillRect(a+20,0,46,512);x.fillRect(0,a+20,512,46);x.fillStyle='rgba(240,222,180,.85)';x.fillRect(a+92,0,7,512);x.fillRect(0,a+92,512,7)}
  const tx=new T.CanvasTexture(c);tx.colorSpace=T.SRGBColorSpace;const N=64,M=64,g=new T.PlaneGeometry(1,1,N,M),p=g.attributes.position,m=mesh(g,mat('#ffffff',{map:tx,doble:1,sucio:.35,id:640}));
  m.poner=(k,t=0)=>{for(let i=0;i<p.count;i++){const u=(i%(N+1))/N-.5,w=Math.floor(i/(N+1))/M-.5,X=u*1.02,Z=w*1.04;const d=Math.max(Math.abs(X)/.40,Math.abs(Z)/.44),pl=Math.sin(X*24+Z*9)*.5+Math.sin(Z*27-X*6)*.5;let y=.44+.018*Math.sin(X*22)*Math.cos(Z*30)-.40*Math.pow(clamp((d-.72)/.55),1.4)+.012*pl;
      const kk=clamp(k*1.7-(X+.5)*.6);const e=kk*kk*(3-2*kk);p.setXYZ(i,X*(1-.25*e)-1.35*e+.05*Math.sin(Z*9+t*6)*e,y*(1-.35*e)+.42*Math.sin(e*3.1416)*.7-.95*e*e+.05*pl*e,Z*(1-.35*e)+.05*Math.sin(X*8+t*5)*e)}p.needsUpdate=true;g.computeVertexNormals()};m.poner(0);return m}
