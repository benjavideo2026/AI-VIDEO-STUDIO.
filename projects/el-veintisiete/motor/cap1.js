import {T,V,ss,mix,clamp,rnd,U,NICO,RUBEN,mat,mesh,caja,esf,Tubo} from './lib.js';
import {Auto,Lona} from './auto.js';import {Galpon,Calle,Mate,Llave} from './lugares.js';
const PI=Math.PI;
export function crear(){
  const S=new T.Scene(),cam=new T.PerspectiveCamera(42,9/16,.05,90);
  const sol=new T.DirectionalLight(0xffffff,3.2);sol.castShadow=true;sol.shadow.mapSize.set(3072,3072);Object.assign(sol.shadow.camera,{left:-9,right:9,top:9,bottom:-9,near:1,far:40});sol.shadow.bias=-.0006;sol.shadow.normalBias=.02;S.add(sol,sol.target);
  const lam=new T.PointLight(0xffffff,0,0,1.1);lam.castShadow=true;lam.shadow.mapSize.set(1024,1024);lam.shadow.bias=-.004;lam.shadow.normalBias=.05;S.add(lam);
  const G=Galpon(),C=Calle(),A=Auto(),L=Lona(),N=NICO(),R=RUBEN();S.add(G,C,A,L,N.root,R.root);
  const caj=new T.Group();S.add(caj);mesh(caja(.46,.30,.34),mat('#b98a52',{sucio:.3}),null,caj);mesh(caja(.47,.02,.07),mat('#8d6334'),[0,.151,0],caj);
  const llave=Llave(),mate=Mate(),carnet=new T.Group();S.add(llave,mate,carnet);mesh(caja(.088,.056,.003),mat('#dfe6dc'),null,carnet);mesh(caja(.088,.012,.004),mat('#6fa0b8'),[0,.021,0],carnet);mesh(caja(.022,.028,.004),mat('#6a5a50'),[-.028,-.006,0],carnet);for(let i=0;i<3;i++)mesh(caja(.042,.004,.004),mat('#55605a'),[.014,.002-.010*i,0],carnet);
  // tela enganchada, tela que cae y bollo en el piso
  const tm=mat('#66785a',{doble:1,sucio:.22,id:600});const tira=mesh(new T.PlaneGeometry(1,1,24,30),tm);const cae=mesh(new T.PlaneGeometry(1,1,60,60),tm);S.add(tira,cae);
  const bollo=new T.Group();S.add(bollo);{const g=esf(1,70,40),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),n=1+.16*Math.sin(x*7+z*4)+.13*Math.sin(z*11-x*5+y*6)+.08*Math.sin(x*19+z*17);p.setXYZ(i,x*n*.95,Math.max(0,y)*n*.27,z*n*.55)}g.computeVertexNormals();mesh(g,tm,null,bollo)}
  const todo=[G,C,A,L,N.root,R.root,caj,llave,mate,carnet,tira,cae,bollo];
  const st={fx:{rayos:0,polvo:0},hud:0,cartas:null,negro:0,fin:0,cielo:'#cfd8c8'};
  const ver=(...o)=>{todo.forEach(x=>x.visible=o.includes(x))};
  const camara=(p,l,f=42,roll=0)=>{cam.fov=f;cam.position.set(...p);cam.up.set(Math.sin(roll),Math.cos(roll),0);cam.lookAt(...l);cam.updateProjectionMatrix()};
  const M3=(a,b,k)=>a.map((x,i)=>mix(x,b[i],k));
  const luz=m=>{lam.intensity=0;sol.intensity=3.2;G.foco.material.emissive.set(0);G.bomb.position.set(.9,3.05,0);U.uTrama.value=1;U.uCorte.value=0;
    if(m==1){sol.position.set(12,4.6,-2.4);sol.target.position.set(.3,.2,.2);U.uLuz.value.setRGB(1.16,1.04,.82);U.uSombra.value.setRGB(.50,.55,.56);st.cielo='#cfe0dc'}
    if(m==2){sol.position.set(-5,9,8);sol.target.position.set(0,0,-3);U.uLuz.value.setRGB(1.0,1.0,.95);U.uSombra.value.setRGB(.50,.55,.58);st.cielo='#c3cdc9'}
    if(m==3){sol.intensity=0;lam.intensity=7;G.bomb.position.set(1.62,3.05,.62);lam.position.set(1.62,2.17,.62);G.foco.material.emissive.set('#ffe2a0');U.uLuz.value.setRGB(1.10,.80,.46);U.uSombra.value.setRGB(.10,.13,.19);st.cielo='#0c1118'}
    sol.target.updateMatrixWorld()};
  const pon=(P,x,z,th)=>{P.root.position.set(x,0,z);P.root.rotation.y=th;P.root.updateMatrixWorld(true)};
  const loc=(P,v)=>P.root.worldToLocal(v.clone()).toArray();
  const pest=(t,s=0)=>{const c=(t+s)%2.7;return c<.14?Math.sin(c/.14*PI):0};
  const enMano=(P,i,o,dy=.05,dz=.03,r)=>{const m=P.br[i].m.pz;m.updateWorldMatrix(true,false);m.matrixWorld.decompose(o.position,o.quaternion,o.scale);o.position.copy(m.localToWorld(V(0,dy,dz)));o.scale.setScalar(1);if(r)o.quaternion.multiply(new T.Quaternion().setFromEuler(new T.Euler(...r)))};
  const correr=(P,ph,o={})=>{const k=s=>{const a=ph+(s<0?0:PI),c=Math.cos(a),sn=Math.sin(a);return{p:[s*.075,.03+.30*Math.max(0,sn)*(.6+.4*-c),.02+.40*c],rx:sn>0?.75*sn:-.15*c}};
    P.pose({cad:[0,.84+.045*Math.abs(Math.sin(ph)),0],inc:.20,giro:.10*Math.sin(ph),pd:k(-1),pi:k(1),...o})};
  const caminar=(P,ph,o={})=>{const k=s=>{const a=ph+(s<0?0:PI);return{p:[s*.10*P.f,.0+.10*Math.max(0,Math.sin(a)),.24*Math.cos(a)],rx:.35*Math.max(0,Math.sin(a))}};
    P.pose({cad:[0,.875+.015*Math.abs(Math.sin(ph)),0],pd:k(-1),pi:k(1),...o})};
  const agach={cad:[0,.50,-.05],pd:{p:[-.13,0,.18]},pi:{p:[.15,.0,-.08],rx:.5}};

  const solo=(P,i)=>{P.root.children.forEach(o=>o.visible=false);P.br[i].t.o.visible=P.br[i].ab.o.visible=P.br[i].m.g.visible=true};const entero=P=>P.root.children.forEach(o=>o.visible=true);
  const F={
  'E01-P01'(t,d){luz(1);ver(G,L,A);A.capo.rotation.z=0;U.uCorte.value=1;L.viento(t);sol.position.set(11,4.6,-3.4);const k=t/d;camara(M3([6.7,.95,.75],[5.3,.92,.70],k),[.2,.78,.12],41);st.fx={rayos:1,polvo:1}},
  'E01-P02'(t){luz(1);ver(G,L,A);A.capo.rotation.z=0;U.uCorte.value=1;L.viento(t*1.6);sol.position.set(11,4.6,-3.4);camara(M3([3.9,1.02,1.45],[3.55,.98,1.30],t/2.6),[1.35,.66,.30],38);st.fx={rayos:.5,polvo:1}},
  'E02-P01'(t,d){luz(2);ver(C,N.root);const b=.9+.55*t+.62*t*t;C.bus.position.set(b+2.6,-.12,-3.0);const x=-1.5+1.55*t-.10*t*t;pon(N,x,-.35,PI/2);
    correr(N,t*11.5,{cab:[-.10,0,0],ojo:1.15,ceja:[.6,.2],boca:t>1&&t<3?.55:.15,md:{p:[-.24,1.68+.03*Math.sin(t*23),.30],dir:[-.05,1,.25],puno:.05,giro:.3,codo:[-1,-.3,.2]},mi:{p:[.24,.98+.12*Math.sin(t*11.5),.16*Math.sin(t*11.5)+.06],puno:.9}});
    camara([mix(-1.0,2.2,ss(0,d,t)),1.35,4.5],[mix(-.6,3.2,ss(0,d,t)),1.22,-1.8],46)},
  'E02-P02'(t){luz(2);ver(C,N.root,carnet);C.bus.position.set(60,0,0);pon(N,2.2,.1,.10);const b=ss(.5,1.2,t),re=Math.sin(t*6)*(1-ss(0,2.4,t));
    N.pose({cad:[0,.90+.008*re,0],inc:.10+.03*re,cab:[.05+.30*b,-.12*b,.04],mira:[-.35*b,-.9*b],parp:pest(t,1.5),ceja:[.3-.2*b,.45],boca:.30*(1-ss(0,1,t))+0,sonrisa:-.7*b,
      md:{p:[-.075,1.17+.004*re,.31],dir:[.30,.92,.10],puno:.45,giro:.15,codo:[-.9,-.6,-.2]},mi:{p:[.25,.80,.06]}});enMano(N,0,carnet,.108,.026,[0,0,.12]);
    camara([2.10,1.45,1.95],[2.2,1.33,.1],40)},
  'E03-P01'(t){luz(1);ver(G,L,N.root);L.viento(0);pon(N,-1.15,-2.42,PI*1.0);const a=Math.sin(t*4.2),b=Math.sin(t*4.2+1.6);
    N.pose({cad:[.02*a,.88,0],inc:.16,giro:.12*a,cab:[.10,-.45+.25*b,0],mira:[-.4,0],ceja:[-.2,-.3],parp:pest(t),md:{p:[-.20+.10*a,1.10+.06*b,.48],puno:.5},mi:{p:[.18+.10*b,1.22-.06*a,.46],puno:.5}});
    camara([2.4,1.55,-1.95],[-1.2,1.08,-2.42],42);st.fx={rayos:.7,polvo:.7}},
  'E03-P02'(t){luz(1);ver(G,L,N.root,caj,tira);const k=ss(.25,1.5,t),z=mix(-1.32,-1.72,k)+.012*Math.sin(t*30)*ss(.2,.4,t)*(1-ss(1.3,1.6,t));pon(N,.95,-2.28,0);caj.position.set(.95,.98,z);caj.rotation.set(-.10*k,0,.06*Math.sin(t*14)*k);
    N.pose({cad:[0,.86,-.06*k],inc:.25-.42*k,cab:[.2,0,0],md:{p:[-.255,1.0,z+2.28],dir:[.25,.1,1],puno:.45,giro:1.5},mi:{p:[.255,1.0,z+2.28],dir:[-.25,.1,1],puno:.45,giro:-1.5}});
    const p=tira.geometry.attributes.position;for(let i=0;i<p.count;i++){const u=(i%25)/24-.5,w=Math.floor(i/25)/30;const q=mix(.75,.16,w);p.setXYZ(i,.95+u*q*1.2+.02*Math.sin(w*9),mix(1.0,1.06,w)-.22*(1-k)*Math.sin(w*PI)+.03*Math.sin(u*22)*(1-w*.5),mix(-.66,z+.10,w))}p.needsUpdate=true;tira.geometry.computeVertexNormals();tira.position.set(0,0,0);tira.scale.setScalar(1);
    camara([3.05,1.42,-1.95],[.95,1.10,-1.78],42);st.fx={rayos:0,polvo:1}},
  'E03-P03'(t,d){luz(1);ver(G,N.root,cae);pon(N,2.3,-1.0,PI/2);const s=ss(.1,.4,t);
    N.pose({cad:[0,.88-.06*s,-.05*s],inc:-.12*s,cab:[-.28*s,0,0],mira:[0,.9*s],ojo:1+.25*s,ceja:[1.2*s,.3*s],boca:.95*s,md:{p:[-.30,1.25+.25*s,.30],dir:[-.1,1,.2],puno:.05,giro:.2},mi:{p:[.30,1.25+.25*s,.30],dir:[.1,1,.2],puno:.05,giro:-.2}});
    const k=ss(.25,1.35,t),p=cae.geometry.attributes.position;for(let i=0;i<p.count;i++){const u=(i%61)/60-.5,w=Math.floor(i/61)/60;const y=3.6-w*2.9*ss(.0,1,k*1.25)-.35*k;const f=.07*Math.sin(u*19+w*5+t*5)+.05*Math.sin(u*41+t*7)+.10*Math.sin(w*7-t*9);p.setXYZ(i,mix(2.0,3.75,ss(0,.9,k))+f+.25*Math.sin(w*3.1),y,-1.0+u*3.2)}p.needsUpdate=true;cae.geometry.computeVertexNormals();
    camara([4.35,1.42,-1.0],[2.3,1.32,-1.0],42);st.negro=ss(1.45,1.7,t);st.fx={rayos:0,polvo:1}},
  'E04-P01'(t,d){luz(1);ver(G,A,bollo);A.capo.rotation.z=0;A.limpiar(0,0);bollo.position.set(2.05,0,-1.35);bollo.rotation.y=.4;const k=ss(0,1,t/d);camara(M3([5.2,1.0,.55],[6.9,1.12,.45],k),[.4,.74,0],41);st.fx={rayos:1,polvo:1.6*(1-.5*k)};st.negro=1-ss(0,.35,t);st.hud=ss(2.7,3.2,t)},
  'E05-P01'(t){luz(1);ver(G,A,bollo);camara([2.85,1.0,1.22],[1.50,.62,.42],34);st.hud=1;st.fx={rayos:.3,polvo:.8}},
  'E05-P02'(t){luz(1);ver(G,A,bollo);A.capo.rotation.z=1.32;camara([2.30,2.12,-.30],[1.30,.50,-.10],40);st.hud=1;st.fx={rayos:0,polvo:1}},
  'E05-P03'(t){luz(1);ver(G,A,bollo);A.capo.rotation.z=0;camara([4.55,1.35,2.15],[.72,.66,.05],38);st.hud=1;st.fx={rayos:.6,polvo:1}},
  'E06-P01'(t,d,b){luz(1);ver(G,A,R.root,mate);pon(R,5.75,-.45,-PI/2);const k=ss(.9,1.9,t);
    R.pose({cab:[.06*k,.10,0],parp:pest(t),ceja:[-.4,-.35],boca:b.R,mi:{p:[mix(.10,.27,k),mix(1.36,1.02,k),mix(.30,.26,k)],dir:[-.35,.55,.7],puno:.62,giro:-1.4},md:{p:[-.33,.80,.04]}});enMano(R,1,mate,.045,.050);mate.quaternion.identity();mate.position.y-=.05;
    camara([2.35,1.32,-1.62],[5.75,1.12,-.50],36);st.hud=1;st.fx={rayos:.4,polvo:1}},
  'E06-P02'(t,d,b){luz(1);ver(G,A,N.root);const k=ss(0,.45,t);pon(N,2.35,-1.45,mix(PI*1.02,PI*.76,k));
    N.pose({cab:[.12*(1-k),-.25*(1-k)-.10*k,.03],mira:[-.35*k,0],ojo:1+.12*k,ceja:[.8*k,.35],parp:pest(t,.9),boca:b.N,md:{p:[-.25,.82,.06]},mi:{p:[.24,.84,.08]}});
    camara([2.75,1.48,-3.05],[2.38,1.36,-1.45],41);st.hud=1;st.fx={rayos:0,polvo:.7}},
  'E06-P03'(t,d,b){luz(1);ver(G,A,R.root);pon(R,5.75,-.45,-PI*.70);const k=ss(2.3,3.0,t);
    R.pose({cab:[.04+.26*k,.06+.30*k,-.03],mira:[.35+.4*k,-.75*k],parp:Math.max(pest(t,1.9),.25*k),ceja:[-.35-.2*k,-.35+.75*k],boca:b.R,sonrisa:-.6});
    camara(M3([5.22,1.62,-1.72],[5.30,1.64,-1.56],t/d),[5.72,1.60,-.45],33);st.hud=1;st.fx={rayos:0,polvo:.5}},
  'E07-P01'(t,d){luz(1);ver(G,A,N.root);const k=ss(.35,2.7,t);A.limpiar(k,1);const h=A.puertaPunto(k);h.z-=.045;pon(N,h.x-.34,-1.20,.25);solo(N,1);
    N.pose({cad:[0,-.14,0],inc:.1,mi:{p:loc(N,h.clone().add(V(-.055,0,-.012))),dir:[.55,.12,.42],puno:.95,giro:-1.35,codo:[-.3,-1,-.6]}});
    camara([.42,.98,-2.62],[.17,.70,-.80],31);st.hud=1;st.fx={rayos:0,polvo:1}},
  'E07-P02'(t,d,b){luz(1);ver(G,A,N.root);A.limpiar(1,1);pon(N,-.42,-1.36,PI*.30);
    N.pose({...agach,inc:.16,cab:[.04,.02,.05],mira:[.35,-.25],ceja:[.7,.1],ojo:1.08,parp:pest(t,1.3),boca:b.N,mi:{p:loc(N,V(.05,.72,-.83)),dir:[.3,.3,1],puno:.10,giro:-.3},md:{p:[-.16,.56,.26]}});
    camara([1.45,1.12,-2.75],[.02,.86,-1.10],45);st.hud=1;st.fx={rayos:0,polvo:.7}},
  'E07-P03'(t,d){luz(1);ver(G,A,N.root,R.root);A.limpiar(1,1);const g=ss(.10,.36,t),j=ss(.36,.55,t),m=V(mix(.30,.20,j),.68,mix(-.825,-.93,j)+.006*Math.sin(t*40)*j*(1-ss(.6,1,t)));
    pon(N,-.22,-1.34,.30);solo(N,1);N.pose({cad:[0,.42,0],inc:.25,mi:{p:loc(N,m),dir:[.6,.25,.35],puno:mix(.15,.5,j),giro:-1.2,codo:[.2,-1,-.3]}});
    const w=m.clone().add(V(.005,.075,-.045));pon(R,.86,-1.36,-PI*.40);solo(R,0);R.pose({cad:[0,.76,0],inc:.45,md:{p:loc(R,V(.72,1.15,-1.10).lerp(w,g)),dir:[-.25,-.75,.55],puno:mix(.1,.62,j),giro:-.3,codo:[-.4,.5,-.8]}});
    camara([.50,1.06,-2.55],[.22,.74,-.92],33);st.hud=1;st.fx={rayos:0,polvo:.6}},
  'E08-P01'(t,d,b){luz(1);ver(G,A,R.root,llave);const w=ss(0,1.9,t);pon(R,mix(3.75,4.8,w),-.75,PI/2);const c=ss(2.1,2.5,t),l=ss(2.5,2.72,t);
    const md=t<2.1?{p:[-.33,.84,.05+.10*Math.sin(t*5.2)*(1-ss(1.6,2,t))],puno:.6}:{p:[mix(-.33,-.30,c),mix(.84,1.16,c)+.42*l,mix(.05,.26,c)-.36*l],dir:l>.4?[0,.8,-.6]:[0,.7,.7],puno:mix(.6,.05,l),giro:.3,codo:[-1,-.2,.3]};
    caminar(R,t<1.9?t*5.2:1.9*5.2,{cab:[0,0,0],md,mi:{p:[.33,.82,.05]}});
    if(t<2.68){enMano(R,0,llave,.07,.03)}else{const u=(t-2.68)/.62,a=V(4.48,1.66,-.42),e=V(3.02,1.20,-1.02);llave.position.lerpVectors(a,e,u);llave.position.y+=.17*4*u*(1-u);llave.rotation.set(.4,PI/2+.4,u*9)}
    camara([2.15,1.42,-1.35],[4.6,1.22,-.72],40);st.hud=1;st.fx={rayos:.4,polvo:.8}},
  'E08-P02'(t){luz(1);ver(G,A,N.root,llave);pon(N,2.2,-1.75,PI/2);const c=ss(.30,.52,t),z=ss(.52,.75,t),tm=Math.sin(t*30)*(1-ss(.5,.95,t))*c;
    N.pose({cad:[.02*tm,.89-.05*c+.03*z,0],inc:-.05*c+.10*z,cab:[-.12*(1-c)+.30*z,0,.05*tm],mira:[0,mix(.6,-.8,c)],ojo:1.25,ceja:[1.1,.2],boca:.55*(1-z*.7),md:{p:[-.075,mix(1.05,1.22,c),mix(.36,.215,c)],dir:[.75,.55,-.1],puno:mix(.05,.5,c),giro:.9,codo:[-1,-.4,0]},mi:{p:[.075,mix(1.02,1.17,c),mix(.36,.225,c)],dir:[-.75,.55,-.1],puno:mix(.05,.5,c),giro:-.9,codo:[1,-.4,0]}});
    const u=clamp(t/.46);if(u<1){llave.position.lerpVectors(V(3.5,2.25,-1.62),V(2.40,1.24,-1.75),u);llave.position.y+=.25*u*(1-u);llave.rotation.set(u*12,u*5,2)}else{llave.position.set(2.425,1.245-.005*tm,-1.75);llave.rotation.set(.2,PI/2,2.5)}
    camara([4.05,1.45,-1.68],[2.2,1.30,-1.75],40);st.hud=1;st.fx={rayos:0,polvo:.6}},
  'E08-P03'(t,d){luz(1);ver(G,A,N.root,llave);pon(N,2.2,-1.75,PI/2);const s=ss(1.0,2.3,t);
    N.pose({cab:[.20-.10*s,-.10,.04],mira:[-.15,-.85],parp:pest(t,2.1),ceja:[.2+.4*s,.1],sonrisa:-.15+1.35*s,md:{p:[-.185,1.20,.25],dir:[.12,.95,.22],puno:.72,giro:PI*.9,codo:[-1,-.7,0]},mi:{p:[.24,.82,.06]}});
    enMano(N,0,llave,.125,-.004);llave.quaternion.setFromEuler(new T.Euler(0,PI/2,-.25,'YXZ'));llave.scale.setScalar(1.15);
    camara(M3([3.75,1.60,-1.62],[3.52,1.58,-1.64],t/d),[2.2,1.47,-1.74],33);st.hud=1;st.fx={rayos:0,polvo:.6}},
  'E09-P01'(t,d,b){luz(1);ver(G,A,N.root);A.limpiar(1,1);pon(N,2.35,-.80,PI*.40);N.pose({cad:[0,.90,0],inc:.03,lado:-.03,cab:[.10,-.95,.12],mira:[-.5,-.3],ceja:[.4,.3],boca:b.N,mi:{p:[.215,1.66+.012*Math.sin(t*16),.02],dir:[-.6,.6,-.1],puno:.4,giro:0,codo:[1,.1,.1]},md:{p:[-.20,.93,.10],puno:.6}});
    A.capo.rotation.z=0;camara([6.5,1.32,-.15],[.7,.98,-.24],42);st.hud=1;st.fx={rayos:.8,polvo:.9}},
  'E09-P02'(t,d,b){luz(1);ver(G,A,N.root);A.capo.rotation.z=1.08;pon(N,3.05,-.30,PI/2);const a=ss(.35,.65,t)*(1-ss(1.15,1.45,t)),c=ss(1.25,1.55,t)*(1-ss(2.5,2.9,t)),f=ss(3.0,3.4,t);
    N.pose({cad:[.02*(a-c),.90,0],lado:.03*(c-a),cab:[-.02,.0+.12*(c-a),.05*Math.sin(t*2)],mira:[.2*(c-a),0],parp:pest(t,.6),ceja:[.35+.3*f,.05],boca:b.N,sonrisa:.55,
      md:{p:[mix(-.26,-.31,a),mix(.86,1.13,a)+.05*f,mix(.10,.27,a)+.05*f],dir:a>.2?[-.45,.75,.4]:null,puno:.18,giro:a>.2?2.4:-1.2,codo:[-.7,-.9,-.3]},mi:{p:[mix(.26,.31,Math.max(c,f)),mix(.86,1.13,Math.max(c,f)),mix(.10,.27,Math.max(c,f))],dir:Math.max(c,f)>.2?[.45,.75,.4]:null,puno:.18,giro:Math.max(c,f)>.2?-2.4:1.2,codo:[.7,-.9,-.3]}});
    camara([5.45,1.36,-.26],[3.05,1.02,-.28],42);st.hud=1;st.cartas=[ss(.45,.75,t),ss(1.35,1.65,t),ss(3.0,3.4,t)];st.fx={rayos:.5,polvo:.7}},
  'E10-P01'(t){luz(3);ver(G,A,R.root);A.limpiar(1,1);A.capo.rotation.z=0;pon(R,1.72,1.22,-PI*.80);const k=ss(.2,1.2,t);
    R.pose({cad:[0,.88,0],inc:.20,cab:[.34,.10,.05],mira:[0,-.8],ceja:[-.3,.7],parp:.30,sonrisa:-.7,md:{p:loc(R,V(1.32,mix(1.18,.955,k),mix(.84,.64,k))),dir:[-.1,-.25,1],puno:.06,giro:PI,codo:[-.8,-.1,-.5]},mi:{p:[.33,.8,.05]}});
    camara([4.05,1.55,.30],[1.45,1.16,.92],37);st.fx={rayos:0,polvo:.35}},
  'E10-P02'(t){luz(3);ver(G,A,R.root);A.capo.rotation.z=0;pon(R,1.62,1.18,-PI*.93);const k=ss(.35,1.15,t),off=t>1.45;
    R.pose({cab:[.30-.55*k,0,0],mira:[0,-.4],parp:.25,ceja:[-.3,.6],mi:{p:[mix(.33,.06,k),mix(.8,2.07,k)-.04*ss(1.3,1.45,t),mix(.05,.42,k)],dir:k>.5?[0,1,.1]:null,puno:.5,giro:0,codo:[1,-.2,0]},md:{p:[-.33,.8,.05]}});
    camara([6.3,1.35,.55],[.7,1.12,.48],42);st.negro=off?1:0;st.fin=ss(1.95,2.4,t);st.fx={rayos:0,polvo:off?0:.35}},
  };
  return{S,cam,st,poner(id,t,d,boca){entero(N);entero(R);st.hud=0;st.cartas=null;st.negro=0;st.fin=0;st.fx={rayos:0,polvo:0};F[id](t,d,boca);S.updateMatrixWorld(true)}}}
