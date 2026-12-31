import {T,V,mat,mesh,caja,cil,esf,caps,pol,Tubo,rnd,mix} from './lib.js';import {arbolCopa,Animal} from './ciudad.js';
const chapa=(w,h,m,padre,p,r)=>{const g=new T.PlaneGeometry(w,h,Math.round(w/.022),2),q=g.attributes.position;for(let i=0;i<q.count;i++)q.setZ(i,.020*Math.sin(q.getX(i)/.15*Math.PI*2));g.computeVertexNormals();return mesh(g,m,p,padre,r)};
export function Galpon(){const G=new T.Group(),ch=mat('#6d7a68',{doble:1,oxido:.42,sucio:.35,id:700}),mad=mat('#7a5634',{sucio:.4,id:701}),mad2=mat('#5d4027',{sucio:.4,id:702});
  mesh(new T.PlaneGeometry(9.2,7),mat('#9a8d76',{id:705,sucio:0}),[.45,0,0],G,[-Math.PI/2,0,0]);
  for(let i=0;i<9;i++)mesh(new T.CircleGeometry(.12+.3*rnd(i),22),mat('#6f6350',{id:705}),[-2.6+6.8*rnd(i+20),.003,-2.6+5.2*rnd(i+50)],G,[-Math.PI/2,0,0],[1,.6,1]).castShadow=false;
  chapa(6.9,3.3,ch,G,[-4,1.65,0],[0,Math.PI/2,0]);chapa(9,3.3,ch,G,[.5,1.65,-3.4],[0,0,0]);chapa(9,3.3,ch,G,[.5,1.65,3.4],[0,Math.PI,0]);
  const te=chapa(6.9,9.1,ch,G,[.5,3.25,0],[Math.PI/2,0,Math.PI/2]);
  for(const s of[-1,1])chapa(1.72,3.3,ch,G,[5,1.65,s*2.56],[0,-Math.PI/2,0]);chapa(3.4,.62,ch,G,[5,2.96,0],[0,-Math.PI/2,0]);
  for(let x=-3;x<5;x+=1.9)mesh(caja(.10,.16,6.8),mad2,[x,3.08,0],G);for(const z of[-3.32,3.32])for(let x=-3;x<5;x+=1.9)mesh(caja(.10,3.1,.10),mad2,[x,1.55,z],G);
  for(const s of[-1,1]){mesh(caja(.12,2.7,.12),mad2,[5,1.35,s*1.72],G);const h=new T.Group();h.position.set(5.08,0,s*1.72);h.rotation.y=s*-.38;G.add(h);for(let i=0;i<6;i++)mesh(caja(.26,2.5,.035),mat('#7a5634',{sucio:.4,id:710+i%2}),[.14+.27*i,1.3,0],h);for(const y of[.5,2.1])mesh(caja(1.6,.14,.03),mad2,[.8,y,-s*.03],h);mesh(caja(2.0,.12,.03),mad2,[.8,1.3,-s*.03],h,[0,0,.78])}
  // estantes al fondo y a la izquierda
  const col=['#8a4a2c','#c08a3e','#3f5a48','#8c8468','#5d6d70','#a86a3a'];const est=(px,pz,ry,n)=>{const e=new T.Group();e.position.set(px,0,pz);e.rotation.y=ry;G.add(e);for(const s of[-1,1])mesh(caja(.06,2.0,.36),mad2,[s*.82,1,0],e);for(const y of[.35,.95,1.55]){mesh(caja(1.7,.04,.38),mad,[0,y,0],e);let x=-.72;let k=n+y*10;while(x<.6){const w=.13+.2*rnd(k),h=.12+.26*rnd(k+3),m=mat(col[Math.floor(rnd(k+7)*6)],{sucio:.5});if(rnd(k+9)>.4)mesh(caja(w,h,.26),m,[x+w/2,y+.02+h/2,0],e);else mesh(cil(w*.42,w*.42,h,18),m,[x+w/2,y+.02+h/2,0],e);x+=w+.03;k++}}return e};
  est(-3.7,-1.7,Math.PI/2,1);est(-3.7,1.9,Math.PI/2,30);est(-1.2,-3.1,0,60);est(2.6,3.12,Math.PI,90);
  // tablero
  mesh(caja(.03,1.0,1.5),mad,[-3.90,1.75,.1],G);const fe=mat('#2b2a28',{oxido:.5});for(let i=0;i<7;i++){const z=-.52+.2*i,l=.22+.2*rnd(i+4);mesh(caja(.02,l,.032),fe,[-3.86,1.78,z],G);mesh(i%2?cil(.045,.045,.022,14):caja(.022,.07,.11),fe,[-3.85,1.78+l/2,z],G,i%2?[0,0,Math.PI/2]:null)}
  // banco con pava y mate
  const b=new T.Group();b.position.set(1.1,0,-2.95);G.add(b);mesh(caja(1.7,.07,.6),mad,[0,.86,0],b);for(const x of[-.75,.75])for(const z of[-.22,.22])mesh(caja(.08,.86,.08),mad2,[x,.43,z],b);
  mesh(esf(1),mat('#a9aca6',{brillo:1}),[.35,.98,0],b,null,[.11,.095,.11]);mesh(cil(.045,.05,.03,16),mat('#a9aca6'),[.35,1.08,0],b);new Tubo(mat('#a9aca6'),b,10,8).poner([V(.44,.97,0),V(.51,1.0,0),V(.55,1.07,0)],[.02,.012]);new Tubo(mat('#1d1c1b'),b,12,8).poner([V(.26,1.05,0),V(.28,1.17,0),V(.42,1.17,0),V(.44,1.05,0)],[.009,.009]);const ma=Mate();ma.position.set(.05,.90,.1);b.add(ma);
  // gomas, tacho, escalera
  for(let i=0;i<3;i++)mesh(new T.TorusGeometry(.24,.085,12,34),mat('#201f1e',{sucio:.6}),[-2.4,.09+.17*i,2.6],G,[Math.PI/2,0,0]);mesh(cil(.28,.28,.85,28),mat('#3f5a48',{oxido:.6}),[-2.9,.43,-2.7],G);
  const es=new T.Group();es.position.set(-3.6,0,-.65);es.rotation.z=.12;G.add(es);for(const z of[-.2,.2])mesh(caja(.05,2.6,.05),mad,[0,1.3,z],es);for(let y=.3;y<2.5;y+=.34)mesh(caja(.04,.04,.42),mad,[0,y,0],es);
  // bombita
  G.bomb=new T.Group();G.bomb.position.set(.9,3.05,0);G.add(G.bomb);new Tubo(mat('#151413'),G.bomb,4,6).poner([V(0,0,0),V(0,-.35,0),V(0,-.72,0)],[.008,.008]);mesh(cil(.022,.026,.07,14),mat('#2a2622'),[0,-.74,0],G.bomb);G.foco=mesh(esf(.055),mat('#d8cfae'),[0,-.82,0],G.bomb);G.foco.castShadow=false;
  // afuera
  const A=new T.Group();G.add(A);mesh(new T.PlaneGeometry(30,40),mat('#75794f',{id:720}),[20,-.02,0],A,[-Math.PI/2,0,0]);mesh(caja(.2,2.0,24),mat('#b77a50',{sucio:.3}),[13,1,0],A);mesh(caja(5,3.6,7),mat('#d9c79a'),[17,1.8,-4],A);mesh(caja(5.4,.25,7.4),mat('#8a4a2c'),[17,3.7,-4],A);mesh(caja(.1,1.1,1.0),mat('#38484a'),[14.45,2.7,-3.6],A);arbolCopa(A,11.3,3.6,{hojas:'#7d9a48',h:5});arbolCopa(A,10.2,-6.4,{hojas:'#5f8a45',h:4.4});return G}
export function Mate(){const g=new T.Group();mesh(esf(1),mat('#6e3d1f',{brillo:.6}),[0,.045,0],g,null,[.040,.048,.040]);mesh(cil(.030,.032,.022,18),mat('#b9b6aa'),[0,.085,0],g);mesh(cil(.026,.026,.006,16),mat('#6b7a34'),[0,.096,0],g);mesh(cil(.0045,.0045,.13,8),mat('#d0cdc0'),[.018,.125,0],g,[0,0,-.35]);return g}
export function Llave(){const g=new T.Group(),m=mat('#c9c6ba',{brillo:1});mesh(cil(.024,.024,.008,20),mat('#1c1b1b'),null,g,[Math.PI/2,0,0]);mesh(caja(.010,.062,.005),m,[0,.052,0],g);for(let i=0;i<3;i++)mesh(caja(.008,.008,.005),m,[.007,.048+.014*i,0],g);mesh(new T.TorusGeometry(.017,.0025,6,20),m,[0,-.036,0],g);mesh(caja(.026,.045,.007),mat('#9C4A2B'),[0,-.074,0],g);return g}
export function Bondi(){const B=new T.Group(),v=mat('#2f5a4a',{sucio:.25,brillo:.4}),cr=mat('#e9ddc3',{sucio:.3}),n=mat('#1b1a19'),vi=mat('#36494c',{brillo:1.4});
  mesh(caja(7.6,1.15,2.3),v,[0,.95,0],B);mesh(caja(7.6,1.25,2.24),cr,[0,2.1,0],B);mesh(caja(7.4,.20,2.1),cr,[0,2.8,0],B);mesh(caja(7.62,.12,2.34),mat('#c08a3e'),[0,1.45,0],B);
  for(const s of[-1,1]){for(let i=0;i<6;i++)mesh(caja(.92,.80,.05),vi,[-3.0+1.05*i,2.08,s*1.12],B);mesh(caja(.80,1.9,.05),vi,[3.25,1.55,s*1.14],B);for(const x of[-2.3,2.35]){mesh(cil(.52,.52,.05,30),n,[x,.52,s*1.14],B,[Math.PI/2,0,0]);mesh(cil(.44,.44,.2,30),n,[x,.45,s*1.10],B,[Math.PI/2,0,0]);mesh(cil(.2,.2,.05,20),mat('#a9a598',{oxido:.3}),[x,.45,s*1.22],B,[Math.PI/2,0,0])}}
  mesh(caja(.05,1.0,1.9),vi,[-3.82,2.05,0],B);for(const s of[-1,1])mesh(caja(.05,.22,.22),mat('#a82a1e'),[-3.82,1.0,s*.95],B);mesh(caja(.14,.26,2.3),n,[-3.82,.5,0],B);return B}
