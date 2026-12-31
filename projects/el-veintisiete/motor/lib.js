import * as T from 'three';
export {T};
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)};
export const mix=(a,b,k)=>a+(b-a)*k;
export const rnd=s=>{const x=Math.sin(s*127.1+311.7)*43758.5453;return x-Math.floor(x)};
// luz global de dos tonos
export const U={uLuz:{value:new T.Color(1.12,1.02,.84)},uSombra:{value:new T.Color(.40,.45,.47)},uTrama:{value:1},uCorte:{value:0}};
let nid=1;
export function mat(color,o={}){
  const m=new T.MeshLambertMaterial({color,side:o.doble?T.DoubleSide:T.FrontSide,map:o.map||null,flatShading:!!o.flat});
  const id=o.id??(nid++), sucio=o.sucio??0, oxido=o.oxido??0, brillo=o.brillo??0,lona=o.lona??0;
  m.onBeforeCompile=s=>{
    Object.assign(s.uniforms,U,{uId:{value:rnd(id)*.9+.05},uSucio:{value:sucio},uOxido:{value:oxido},uBrillo:{value:brillo},uLona:{value:lona}});
    s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vOP;').replace('#include <begin_vertex>','#include <begin_vertex>\nvOP=position;');
    s.fragmentShader=s.fragmentShader.replace('#include <common>',`#include <common>
      layout(location=1) out highp vec4 gId; varying vec3 vOP;
      uniform vec3 uLuz,uSombra;uniform float uId,uSucio,uOxido,uBrillo,uTrama,uLona,uCorte;
      float h3(vec3 p){return fract(sin(dot(p,vec3(127.1,311.7,74.7)))*43758.5453);}
      float n3(vec3 p){vec3 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);
        return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z);}`)
    .replace('#include <opaque_fragment>',`
      if(uLona*uCorte>0.){float bz=smoothstep(-.42,.05,vOP.z)*smoothstep(.75,1.15,vOP.x);if(vOP.y<.80*bz+.03*sin(vOP.z*15.+vOP.x*9.)&&bz>.02)discard;}
      float li=dot(reflectedLight.directDiffuse,vec3(.3333))/max(dot(diffuseColor.rgb,vec3(.3333)),.002)*3.14159;
      vec3 b=diffuseColor.rgb;
      if(uSucio>0.){float q=n3(vOP*5.)*.6+n3(vOP*17.)*.4; b=mix(b,vec3(.30,.21,.11),uSucio*smoothstep(.38,.62,q+ (0.55-vOP.y)*.25)*.75);}
      if(uOxido>0.){float q=n3(vOP*9.+3.)*.55+n3(vOP*31.)*.45; b=mix(b,vec3(.27,.07,.02),smoothstep(1.-uOxido*.62,1.03-uOxido*.62,q));}
      float k=smoothstep(.50,.60,li),k2=smoothstep(1.9,2.0,li);
      vec3 c=b*mix(uSombra,uLuz,k)*(1.+.10*k2);
      vec2 fc=gl_FragCoord.xy; float w=n3(vec3(fc*.02,1.))*5.;
      float tr=smoothstep(.62,.80,abs(fract((fc.x+fc.y+w)/13.)-.5)*2.);
      c*=1.-(1.-k)*tr*.17*uTrama*step(li,.45);
      if(uBrillo>0.){vec3 r=reflect(-normalize(vViewPosition),normal);c+=uBrillo*smoothstep(.60,.64,sin(r.x*5.+r.y*9.))*vec3(.16,.19,.2);}
      outgoingLight=c+totalEmissiveRadiance;
      gId=vec4(normal.xy*.5+.5,uId,vViewPosition.z);
      #include <opaque_fragment>`);
  };
  m.customProgramCacheKey=()=>'tinta';
  if(o.luz)m.emissive=new T.Color(o.luz);
  return m;
}
export function mesh(g,m,p,padre,r,s){const o=new T.Mesh(g,m.isMaterial?m:mat(m));if(p)o.position.set(...p);if(r)o.rotation.set(...r);if(s)o.scale.set(...s);o.castShadow=o.receiveShadow=true;if(padre)padre.add(o);return o}
export const caja=(w,h,d,sx=1,sy=1,sz=1)=>new T.BoxGeometry(w,h,d,sx,sy,sz);
export const cil=(r1,r2,h,n=24)=>new T.CylinderGeometry(r1,r2,h,n);
export const esf=(r=1,a=28,b=20)=>new T.SphereGeometry(r,a,b);
export const caps=(r,l)=>new T.CapsuleGeometry(r,l,6,14);
export function pol(pts){ // poligono 3D convexo
  const g=new T.BufferGeometry(),v=[];for(let i=1;i<pts.length-1;i++)v.push(...pts[0],...pts[i],...pts[i+1]);
  g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.computeVertexNormals();return g}
// tubo de topologia fija que se puede reposar en cada cuadro
export class Tubo{
  constructor(m,padre,n=22,k=14){this.n=n;this.k=k;const g=new T.BufferGeometry(),ix=[];
    this.p=new Float32Array((n+1)*(k+1)*3);g.setAttribute('position',new T.BufferAttribute(this.p,3));
    for(let i=0;i<n;i++)for(let j=0;j<k;j++){const a=i*(k+1)+j,b=a+k+1;ix.push(a,a+1,b,b,a+1,b+1)}
    g.setIndex(ix);this.o=new T.Mesh(g,m);this.o.castShadow=this.o.receiveShadow=true;this.o.frustumCulled=false;padre&&padre.add(this.o)}
  poner(pts,rad){const c=new T.CatmullRomCurve3(pts,false,'centripetal');let N=null;let q=0;
    for(let i=0;i<=this.n;i++){const u=i/this.n,P=c.getPoint(u),t=c.getTangent(u);
      if(!N){N=Math.abs(t.y)<.9?V(0,1,0):V(1,0,0)}N=N.clone().addScaledVector(t,-N.dot(t)).normalize();const B=t.clone().cross(N);
      const x=u*(rad.length-1),a=Math.min(rad.length-2,Math.floor(x)),r=mix(rad[a],rad[a+1],ss(0,1,x-a));
      for(let j=0;j<=this.k;j++){const h=j/this.k*Math.PI*2,cs=Math.cos(h)*r,sn=Math.sin(h)*r;
        this.p[q++]=P.x+N.x*cs+B.x*sn;this.p[q++]=P.y+N.y*cs+B.y*sn;this.p[q++]=P.z+N.z*cs+B.z*sn}}
    const g=this.o.geometry;g.attributes.position.needsUpdate=true;g.computeVertexNormals();return this}
}
export function ik(S,H,a,b,polo){const d=H.clone().sub(S);let L=d.length();const D=d.clone().normalize();L=Math.min(L,(a+b)*.998);
  const x=(a*a-b*b+L*L)/(2*L),h=Math.sqrt(Math.max(0,a*a-x*x));const q=polo.clone().addScaledVector(D,-polo.dot(D)).normalize();
  return [S.clone().addScaledVector(D,x).addScaledVector(q,h),S.clone().addScaledVector(D,L)]}

/* ---------- personajes: miran a +Z, pies en y=0 ---------- */
export class Persona{
  constructor(c){this.c=c;const r=this.root=new T.Group();
    const piel=mat(c.piel),ropa=mat(c.ropa,{sucio:c.sucio||0}),pan=c.mameluco?ropa:mat(c.pantalon,{sucio:c.sucio||0}),pelo=mat(c.pelo,{id:900+c.id}),tinta=mat('#17120f',{id:950});
    this.E=c.escala||1;const f=c.ancho||1;this.f=f;
    this.torso=new T.Group();r.add(this.torso);
    // torso por anillos: [y,rx,rz,z]
    const A=[[-.13,.172,.132,0],[-.08,.180,.138,0],[-.02,.170,.128,0],[.10,.150,.114,.004],[.24,.168,.124,.010],[.36,.186,.126,.008],[.44,.176,.112,0],[.49,.118,.088,-.006],[.52,.062,.062,-.004]];
    const g=new T.BufferGeometry(),v=[],ix=[],K=28,c3=new T.CatmullRomCurve3(A.map(a=>V(a[0],a[1],a[2]))),cz=new T.CatmullRomCurve3(A.map(a=>V(a[3],0,0))),M=30;
    for(let i=0;i<=M;i++){const a=c3.getPoint(i/M),z=cz.getPoint(i/M).x,pz=c.panza?c.panza*Math.exp(-(((a.x-.08)/.14)**2)):0;
      for(let j=0;j<=K;j++){const h=j/K*Math.PI*2,sn=Math.sin(h),cs=Math.cos(h);const e=a.x<.02?mix(.62,1,ss(-.09,.02,a.x)):1,pw=v=>Math.sign(v)*Math.pow(Math.abs(v),e);v.push(pw(sn)*a.y*f,a.x,pw(cs)*(a.z*f+(cs>0?pz:0))+z)}}
    for(let i=0;i<M;i++)for(let j=0;j<K;j++){const a=i*(K+1)+j,b=a+K+1;ix.push(a,a+1,b,b,a+1,b+1)}
    g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);g.computeVertexNormals();mesh(g,ropa,null,this.torso);
    mesh(cil(.052*f,.058*f,.14,18),piel,[0,.55,0],this.torso);
    if(c.cierre){const z=new Tubo(mat('#efe9da'),this.torso,16,8);z.poner([V(0,-.125,.133*f),V(0,-.06,.139*f),V(0,.10,.119*f),V(0,.24,.136*f),V(0,.36,.136*f),V(0,.46,.105*f)],[.010,.010,.010,.010,.012]);
      mesh(new T.TorusGeometry(.078,.030,10,22),ropa,[0,.505,.004],this.torso,[Math.PI/2-.18,0,0]);
      for(const s of[-1,1]){const l=new Tubo(mat('#efe9da'),this.torso,10,6);l.poner([V(s*.10,.485,.055),V(s*.155,.44,.07),V(s*.178,.36,.075)],[.007,.007,.007])}}
    if(c.mameluco){for(const s of[-1,1])mesh(pol([[s*.012,.50,.088],[s*.085,.505,.062],[s*.075,.38,.139]].map(p=>[p[0]*f,p[1],p[2]*f])),mat(c.ropa2,{doble:1}),null,this.torso);
      mesh(pol([[-.045,.50,.084],[0,.36,.134],[.045,.50,.084]].map(p=>[p[0]*f,p[1],p[2]*f])),mat('#1d1d1f',{doble:1}),null,this.torso);
      mesh(caja(.09,.075,.012),mat(c.ropa2),[.085*f,.27,.133*f],this.torso,[-.05,.25,0]);}
    // cabeza
    const H=this.cab=new T.Group();H.position.set(0,.553,.014);this.torso.add(H);
    const forma=(x,y,z,e=0)=>{const m=c.mandibula;let w=.108+e,q=y<0?1-(1-m)*Math.pow(-y,1.5):1-.06*y*y;return[x*w*q,y*(.150+e)+.11,z*(.122+e)*(y<-.2?1-.13*(-y-.2):1)+(y<0?.012*-y:0)]};
    const cg=esf(1,40,30),p=cg.attributes.position;for(let i=0;i<p.count;i++)p.setXYZ(i,...forma(p.getX(i),p.getY(i),p.getZ(i)));cg.computeVertexNormals();mesh(cg,piel,null,H);
    if(c.barba){const b=esf(1,48,36),q=b.attributes.position,del=[];for(let i=0;i<q.count;i++){const x=q.getX(i),y=q.getY(i),z=q.getZ(i);const lim=z<-.12?-2:-.26-.20*Math.max(0,z)*(1-Math.min(1,Math.abs(x)*1.35))-.25*ss(.62,.95,Math.abs(x))*(z<.35?1:0);const e=y<lim?.013:-.02;q.setXYZ(i,...forma(x,y,z,e))}b.computeVertexNormals();mesh(b,mat(c.pelo,{id:900+c.id}),null,H)}
    // nariz y orejas
    {const t=new Tubo(tinta,H,12,6),k=c.nariz;t.poner([V(-.021*k,.092,.137),V(-.018*k,.076,.146),V(0,.066,.150+.006*k),V(.018*k,.076,.146),V(.021*k,.092,.137)],[.0008,.0024,.0028,.0024,.0008])}
    mesh(esf(1),piel,[0,.088,.128],H,[-.12,0,0],[.023*c.nariz,.034*c.nariz,.027*c.nariz]);
    mesh(caps(.0125*c.nariz,.05),piel,[0,.122,.119],H,[-.16,0,0]);
    for(const s of[-1,1])mesh(esf(1),piel,[s*.110,.105,-.004],H,[0,s*.3,0],[.016,.034,.024]);
    // ojos
    this.ojos=[];for(const s of[-1,1]){const o=new T.Group();o.position.set(s*.043,.138,.108);o.rotation.y=s*.22;H.add(o);
      mesh(esf(1),mat('#fbf6ea'),null,o,null,[.0205,.0185,.012]);const pu=mesh(esf(1),tinta,[0,0,.009],o,null,[.0098,.0112,.006]);
      const pa=mesh(new T.SphereGeometry(1,20,10,0,Math.PI*2,0,Math.PI*.34),piel,[0,.0005,.0005],o,[.02,0,0],[.0228,.0208,.0150]);const ce=mesh(caps(c.ceja,.034),pelo,[0,.034,.010],o,[0,0,Math.PI/2]);this.ojos.push({o,pu,ce,s,pa})}
    if(c.cicatriz)mesh(caps(.0028,.036),mat('#e8b8a0'),[-.050,.170,.116],H,[0,0,.25]); // ceja derecha del personaje (-X)
    // boca
    this.boca=new Tubo(tinta,H,14,8);this.hueco=mesh(esf(1),mat('#4a1512',{id:951}),[0,.030,.112],H);this.dientes=mesh(caja(.034,.007,.006),mat('#f4eede'),[0,.036,.124],H);
    // pelo
    if(c.rulos){let k=0;for(let i=0;i<150;i++){const y=1-1.25*(i/150),a=i*2.39996,rr=Math.sqrt(Math.max(0,1-y*y)),x=Math.cos(a)*rr,z=Math.sin(a)*rr;
        if(z>.25&&y<.52)continue;if(y<.12&&z>-.05)continue;const q=forma(x,y,z,.010),s=.030+.011*rnd(i);mesh(esf(1,14,10),pelo,[q[0],q[1]+.012,q[2]-.004],H,[0,0,0],[s,s*.95,s])}}
    else{const b=esf(1,44,34),q=b.attributes.position;for(let i=0;i<q.count;i++){const x=q.getX(i),y=q.getY(i),z=q.getZ(i);const lim=z>.1?.46+.12*z-.12*Math.abs(x):z>-.30?.30:-.42;q.setXYZ(i,...forma(x,y,z,y>lim?.013+.004*Math.sin(x*26+z*9):-.02))}b.computeVertexNormals();mesh(b,pelo,null,H)}
    // miembros
    this.br=[-1,1].map(s=>({s,t:new Tubo(ropa,r),ab:new Tubo(piel,r,12,12),m:this.mano(s,piel)}));
    this.pi=[-1,1].map(s=>{const z=new T.Group();r.add(z);const zm=mat(c.zapato);
      mesh(esf(1),zm,[0,.050,.055],z,null,[.050,.047,.125]);mesh(caja(.088,.026,.232),mat(c.suela),[0,.014,.050],z);mesh(cil(.042,.046,.09,16),zm,[0,.085,-.015],z);return{s,t:new Tubo(pan,r),z}});
    if(c.trapo)mesh(caja(.07,.16,.02),mat('#a83226'),[-.09*f,-.04,-.125*f],this.torso,[.12,0,.1]);
    r.scale.setScalar(this.E);this.pose({});
  }
  mano(s,piel){const g=new T.Group();this.root.add(g);const pz=new T.Group();g.add(pz);
    mesh(esf(1,20,16),piel,[0,.045,0],pz,null,[.040,.052,.020]);const d=[];
    for(let i=0;i<4;i++){const a=new T.Group();a.position.set((i-1.5)*.0195,.082-(i==0||i==3?.008:0),0);pz.add(a);const L=[.034,.040,.038,.030][i];
      mesh(caps(.0098,L*.8),piel,[0,L*.5,0],a);const b=new T.Group();b.position.y=L;a.add(b);mesh(caps(.0092,L*.75),piel,[0,L*.45,0],b);d.push([a,b])}
    const p=new T.Group();p.position.set(-s*.030,.028,.004);p.rotation.z=s*.75;pz.add(p);mesh(caps(.0115,.036),piel,[0,.030,0],p);
    if(this.c.grasa)for(let i=0;i<4;i++)mesh(esf(1,10,8),mat('#3a3430',{id:970}),[(rnd(i+3)-.5)*.05,.03+.045*rnd(i+9),-.0165],pz,null,[.010,.007,.005]);
    return{g,pz,d,p}}
  /* pose en espacio del personaje. manos: {p:[x,y,z], dir:[..], giro, puno} */
  pose(q){const c=this.c,f=this.f,r=this.root;const cad=V(...(q.cad||[0,.90,0]));this.torso.position.copy(cad);
    this.torso.rotation.set(q.inc||0,q.giro||0,q.lado||0);const cb=q.cab||[0,0,0];this.cab.rotation.set(cb[0],cb[1],cb[2]);r.updateMatrixWorld(true);
    const inv=r.matrixWorld.clone().invert(),aR=(o,v)=>o.localToWorld(v.clone()).applyMatrix4(inv);
    this.br.forEach((b,i)=>{const s=b.s,S=aR(this.torso,V(s*.165*f,.425,0)),S0=aR(this.torso,V(s*.10*f,.43,0));
      const h=(s<0?q.md:q.mi)||{p:[s*(.235*f),.80,.05]};const H0=V(...h.p);
      const polo=V(...(h.codo||[s*.5,-.55,-.7]));const[E,H]=ik(S,H0,.285,.265,polo);
      const dir=h.dir?V(...h.dir).normalize():H.clone().sub(E).normalize();
      const m1=E.clone().lerp(H,.5),pu=H.clone().addScaledVector(H.clone().sub(E).normalize(),-.01);
      const ar=c.arremangado;if(ar){b.t.poner([S0,S,S.clone().lerp(E,.5),E,E.clone().lerp(H,.22)],[.062*f,.066*f,.056*f,.050*f,.056*f]);b.ab.o.visible=true;b.ab.poner([E,m1,pu],[.040*f,.040*f,.029*f])}
      else{b.ab.o.visible=true;b.t.poner([S0,S,S.clone().lerp(E,.5),E,m1,pu],[.058*f,.061*f,.050*f,.046*f,.043*f,.041*f]);b.ab.poner([pu,H.clone().addScaledVector(dir,.02)],[.026,.026])}
      const g=b.m.g;g.position.copy(H);g.quaternion.setFromUnitVectors(V(0,1,0),dir);b.m.pz.rotation.y=h.giro??(s*-1.2);
      const pn=h.puno??.35;b.m.d.forEach(([a,bb],k)=>{a.rotation.x=pn*1.45+.06*k*pn;bb.rotation.x=pn*1.6});b.m.p.rotation.x=pn*.7});
    this.pi.forEach(b=>{const s=b.s,h=(s<0?q.pd:q.pi)||{p:[s*.105*f,0,0]};const C=cad.clone().add(V(s*.078*f,-.05,0).applyAxisAngle(V(0,1,0),q.giro||0));
      const P=V(...h.p),an=P.clone().add(V(0,.09,-.015));const[K,An]=ik(C,an,.415,.42,V(s*.12,.05,1));
      b.t.poner([C.clone().add(V(0,.05,0)),C.clone().lerp(K,.35),K,K.clone().lerp(An,.55),An],[.060*f,.076*f,.062*f,.056*f,.057*f]);
      b.z.position.copy(An).add(V(0,-.09,.015));b.z.rotation.set(h.rx||0,h.ry??s*.16,0)});
    // cara
    const pa=q.parp||0,mi=q.mira||[0,0],ce=q.ceja||[0,0];
    this.ojos.forEach(o=>{o.o.scale.y=1;o.o.children[0].scale.y=.0185*(1-.88*pa)*(q.ojo||1);o.pu.scale.y=.0112*(1-.88*pa);o.pu.position.set(mi[0]*.009,mi[1]*.007,.009-Math.abs(mi[0])*.0015);
      o.pa.rotation.x=.02-Math.max(0,(q.ojo||1)-1)*4+pa*1.1;o.ce.position.y=.034+ce[0]*.012-pa*.003;o.ce.rotation.z=Math.PI/2+o.s*ce[1]*.45});
    const ab=clamp(q.boca||0),so=q.sonrisa||0,w=.030*(1-.18*ab)+Math.max(0,so)*.010;
    const zf=x=>.122-Math.abs(x)*x*0-7*x*x,by=.030;
    this.boca.poner([-1,-.5,0,.5,1].map(k=>V(k*w,by+so*.016*(k*k-.35),zf(k*w)+(c.barba?.013:0))),[.0018,.0036,.0040,.0036,.0018]);
    this.boca.o.visible=ab<.12;this.hueco.visible=ab>=.12;this.dientes.visible=ab>.3;
    this.hueco.position.set(0,by-.004*ab,.113+(c.barba?.012:0));this.hueco.scale.set(w*.92,.004+.019*ab,.012);this.dientes.position.set(0,by+.010*ab,.121+(c.barba?.012:0));
  }
}
export const NICO=()=>new Persona({id:1,piel:'#d99a6c',ropa:'#2E7D4F',pantalon:'#7fa3bf',pelo:'#4a2a18',zapato:'#1c1b1d',suela:'#efe6d2',cierre:1,rulos:1,mandibula:.60,nariz:1.12,ceja:.0068,escala:1.0});
export const RUBEN=()=>new Persona({id:2,piel:'#c98a62',ropa:'#6B7075',ropa2:'#565b60',pantalon:'#6B7075',pelo:'#a7a39b',zapato:'#5a3a22',suela:'#2a1c12',mameluco:1,arremangado:1,barba:1,cicatriz:1,grasa:1,trapo:1,mandibula:.82,nariz:1.3,ceja:.0085,ancho:1.22,panza:.035,escala:1.03,sucio:.45});
