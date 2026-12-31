// El Veintisiete: Fiat 147. +X adelante, +Z lado derecho (acompañante), -Z lado izquierdo (conductor)
import {T,V,mat,mesh,caja,cil,esf,caps,pol,Tubo,ss,clamp,mix,rnd} from './lib.js';
import {V8,Frazada} from './v8.js';import {Animal} from './ciudad.js';
let ROTO=1;
export function choque(p){ // hundimiento del lado derecho de la trompa
  const a=ROTO*ss(.95,1.9,p.x)*ss(-.38,.62,p.z);if(a<=0)return p;
  const n=Math.sin(p.z*17+p.y*9)*.5+Math.sin(p.y*23-p.z*7+p.x*11)*.5;
  p.x-=a*(.40+.05*n);p.y+=a*(.035*n+.05*Math.sin(p.z*9));p.z-=a*(.13+.03*n);return p}
function abollar(g){const q=g.attributes.position,v=V();for(let i=0;i<q.count;i++){choque(v.fromBufferAttribute(q,i));q.setXYZ(i,v.x,v.y,v.z)}g.computeVertexNormals();return g}
export function Auto(sano=0){ROTO=sano?0:1;
  const R=new T.Group(),piel={sucio:sano?.08:.75,oxido:.0,brillo:.5},OX=sano?0:1;
  const blanco=mat('#ece4cb',{...piel,oxido:.30*OX,id:500}),negro=mat('#34332f',{sucio:.55,id:501}),osc=mat('#100f0e',{id:502}),vid=mat('#2b3d40',{sucio:.42,brillo:1.3,id:503}),cromo=mat('#b9b6aa',{sucio:.4}),plata=mat('#aeb0ab',{sucio:.55,oxido:.32,id:505}),goma=mat('#1d1c1b',{sucio:.5});
  const X0=-1.80,X1=1.82,yt=x=>x>.8?mix(.905,.765,ss(.8,1.85,x)):x<-1.4?mix(.925,.90,(-1.4-x)/.4):.918,W=x=>.768-(x>1.2?.075*Math.pow((x-1.2)/.62,2):0)-(x<-1.3?.05*Math.pow((-x-1.3)/.5,2):0);
  const sec=x=>{const w=W(x),t=yt(x),b=.21;return[[0,b],[w-.07,b],[w-.012,b+.07],[w,.42],[w+.004,.60],[w-.004,t-.10],[w-.028,t-.032],[w-.085,t],[w*.55,t+.012],[0,t+.016]]};
  const NX=84,sub=5;const g=new T.BufferGeometry(),v=[],ix=[];let cols=0;
  for(let i=0;i<=NX;i++){const x=mix(X0,X1,i/NX),s=sec(x),r=[];for(let j=0;j<s.length-1;j++)for(let k=0;k<sub;k++)r.push([mix(s[j][0],s[j+1][0],k/sub),mix(s[j][1],s[j+1][1],k/sub)]);r.push(s[s.length-1]);
    const full=[...r.map(p=>[p[0],p[1]]),...r.slice(0,-1).reverse().map(p=>[-p[0],p[1]])];cols=full.length;for(const p of full)v.push(x,p[1],p[0])}
  for(let i=0;i<NX;i++)for(let j=0;j<cols-1;j++){const a=i*cols+j,b=a+cols,x=v[a*3],y=v[a*3+1],z=v[a*3+2];if(x>.95&&x<1.70&&y>yt(x)-.04&&Math.abs(z)<.60)continue;if(x>-1.60&&x<-.35&&y>yt(x)-.03&&Math.abs(z)<.60)continue;ix.push(a,a+1,b,b,a+1,b+1)}
  g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setIndex(ix);abollar(g);blanco.side=T.DoubleSide;mesh(g,blanco,null,R);
  const tapa=(x,s)=>{const q=new T.PlaneGeometry(1,1,34,14),p=q.attributes.position;for(let i=0;i<p.count;i++){const u=p.getX(i)*2,w=p.getY(i)+.5;p.setXYZ(i,x+s*.02*(1-u*u),mix(.21,yt(x)+.004,w),u*(W(x)-.02)*(w<.08?.93:1))}const m=mesh(abollar(q),blanco,null,R);return m};tapa(X1,1);tapa(X0,-1);
  // vano motor
  const vano=new T.Group();R.add(vano);const am=(ge,m,p,r,s)=>{const o=mesh(ge,m,p,vano,r,s);return o};
  mesh(caja(.80,.02,1.2),osc,[1.31,.34,0],vano);mesh(caja(.02,.5,1.2),mat('#4b4a3f',{sucio:.9}),[.94,.6,0],vano);
  for(const s of[-1,1])mesh(caja(.76,.40,.02),mat('#8f8970',{sucio:.9,oxido:.5}),[1.31,.55,s*.60],vano);
  for(const z of[-.30,.34])am(caja(.16,.07,.10),mat('#4a4740',{sucio:.8,oxido:.6}),[1.22,.40,z]);am(new T.CircleGeometry(.2,20),mat('#2a211a',{id:565}),[1.25,.352,.12],[-Math.PI/2,0,0]);const gato=R.gato=Animal(1);gato.position.set(1.24,.56,.02);gato.rotation.y=-Math.PI*.12;R.add(gato);
  const ban=new T.Group();vano.add(ban);ban.position.set(1.36,.60,-.44);mesh(caja(.24,.015,.20),mat('#2c2b28',{oxido:.8}),null,ban);for(const s of[-1,1]){mesh(caja(.24,.05,.012),mat('#2c2b28',{oxido:.8}),[0,.025,s*.10],ban);mesh(caja(.012,.05,.20),mat('#2c2b28',{oxido:.8}),[s*.12,.025,0],ban)}
  const roj=mat('#a5321f',{id:560}),neg=mat('#191817');new Tubo(roj,vano,14,8).poner([V(1.05,.70,-.50),V(1.16,.80,-.48),V(1.27,.74,-.42),V(1.33,.655,-.40)],[.011,.011]);new Tubo(neg,vano,14,8).poner([V(1.10,.55,-.55),V(1.25,.72,-.54),V(1.38,.75,-.47),V(1.42,.665,-.44)],[.011,.011]);
  new Tubo(neg,vano,14,10).poner([V(1.28,.66,.2),V(1.42,.72,.14),V(1.56,.62,.12),V(1.60,.52,.16)],[.027,.027]); // manguera suelta al vacio
  // capó
  const capo=new T.Group();capo.position.set(.84,.925,0);R.add(capo);{const q=new T.PlaneGeometry(1,1,44,34),p=q.attributes.position,u=V();for(let i=0;i<p.count;i++){const a=p.getX(i)+.5,b=p.getY(i)*2,x=.84+a*.985,z=b*(W(x)-.075);u.set(x,yt(x)+.020-.012*b*b,z);
      const d=ROTO*ss(-.45,.5,z);u.y+=d*(.21*Math.exp(-(((x-1.30-.10*z)/.10)**2))-.05*ss(1.4,1.8,x)+.02*Math.sin(x*31+z*8)*ss(1,1.3,x));u.x-=d*.30*ss(1.05,1.85,x);u.z-=d*.05*ss(1.2,1.8,x);p.setXYZ(i,u.x-.84,u.y-.925,u.z)}q.computeVertexNormals();mesh(q,mat('#ece4cb',{...piel,oxido:.34*OX,doble:1,id:510}),null,capo)}
  // habitáculo
  const B=.705,Tz=.565,yb=.905,yr=1.325,zl=y=>mix(B,Tz,(y-yb)/(yr-yb)),P=(x,y,s,e=0)=>[x,y,s*(zl(y)+e)];
  const cor=[[.80,yb],[.20,yr],[-.98,yr],[-1.745,yb+.01]];
  const cab=mat('#ece4cb',{...piel,oxido:.12*OX,doble:1,id:511});
  for(const s of[-1,1])mesh(pol(cor.map(c=>P(c[0],c[1],s))),cab,null,R);
  mesh(pol([P(.80,yb,-1),P(.80,yb,1),P(.20,yr,1),P(.20,yr,-1)]),cab,null,R);const por=new T.Group();por.position.set(-.98,yr,0);R.add(por);const pin=new T.Group();pin.position.set(.98,-yr,0);por.add(pin);mesh(pol([P(-1.745,yb+.01,-1),P(-1.745,yb+.01,1),P(-.98,yr,1),P(-.98,yr,-1)]),cab,null,pin);
  // interior de atras: piso, laterales, respaldo delantero y V8
  {const it=mat('#2b2824',{sucio:.4,id:570});mesh(caja(1.30,.02,1.26),it,[-.98,.44,0],R);mesh(caja(.02,.75,1.26),it,[-.34,.80,0],R);for(const q of[-1,1])mesh(caja(1.28,.50,.02),it,[-.98,.68,q*.63],R);for(const q of[-1,1])mesh(caja(.10,.42,.44),mat('#5a4a3a',{sucio:.4,id:571}),[-.40,1.0,q*.32],R)}
  const mo=R.v8=V8();mo.position.set(-1.12,.78,0);R.add(mo);const fr=R.fraz=Frazada();fr.position.set(-1.12,.80,0);R.add(fr);R.porton=k=>{por.rotation.z=-1.25*k};
  {const q=new T.PlaneGeometry(1,1,20,16),p=q.attributes.position;for(let i=0;i<p.count;i++){const a=p.getX(i)*2,b=p.getY(i)*2;p.setXYZ(i,mix(-.98,.20,(a+1)/2),yr+.028*(1-a*a)*(1-b*b*.6)+.004,b*Tz)}q.computeVertexNormals();mesh(q,cab,null,R)}
  const goma2=mat('#1a1918',{sucio:.4,doble:1,id:520});vid.side=T.DoubleSide;
  const ven=(pts,e,pa=R)=>{const c=pts.reduce((a,p)=>[a[0]+p[0]/pts.length,a[1]+p[1]/pts.length,a[2]+p[2]/pts.length],[0,0,0]),N=V(...e);mesh(pol(pts.map(p=>V(...p).addScaledVector(N,.006).toArray())),goma2,null,pa);mesh(pol(pts.map(p=>V(...p).lerp(V(...c),.055).addScaledVector(N,.012).toArray())),vid,null,pa)};
  ven([P(.735,.955,-1,-.05),P(.735,.955,1,-.05),P(.255,1.29,1,-.05),P(.255,1.29,-1,-.05)],[.57,.82,0]);
  ven([P(-1.66,.965,-1,-.07),P(-1.66,.965,1,-.07),P(-1.05,1.29,1,-.06),P(-1.05,1.29,-1,-.06)],[-.48,.87,0],pin);
  for(const s of[-1,1]){const n=[0,.32,s*.95];ven([P(.65,.945,s),P(.20,1.27,s),P(-.20,1.285,s),P(-.20,.945,s)],n);ven([P(-.29,.945,s),P(-.29,1.285,s),P(-.93,1.28,s),P(-1.33,1.03,s),P(-1.25,.945,s)],n)}
  // costados
  for(const s of[-1,1]){const w=.7705;const L=(x1,y1,x2,y2,e=.006)=>{const l=Math.hypot(x2-x1,y2-y1);mesh(caja(l,e,.006),osc,[(x1+x2)/2,(y1+y2)/2,s*w],R,[0,0,Math.atan2(y2-y1,x2-x1)])};
    L(.66,.90,.70,.46);L(-.245,.90,-.245,.46);
    const z=caja(1.42,.13,.016,30,2,1);mesh(z,negro,[-.01,.385,s*.772],R);mesh(caja(.12,.034,.03),osc,[-.12,.83,s*.775],R);mesh(caja(.05,.034,.012),cromo,[-.02,.83,s*.777],R);
    const e=new T.Group();e.position.set(.58,.985,s*.77);R.add(e);mesh(caja(.09,.10,.15),negro,[0,.02,s*.05],e,[0,s*.25,0]);
    for(const[x,i]of[[1.10,0],[-1.125,1]]){
      const ch=s>0&&!i;const gr=new T.Group();R.add(gr);if(ch)gr.position.set(-.10,-.01,-.035);
      mesh(cil(.335,.335,.012,40),osc,[x,.31,s*(W(x)+.004)],gr,[Math.PI/2,0,0]);
      const fl=new T.TorusGeometry(.335,.032,10,34,Math.PI*1.08);mesh(fl,negro,[x,.31,s*(W(x)+.008)],gr,[0,0,-.04*Math.PI],[1,1,1.1]);
      const ru=new T.Group();ru.position.set(x,.285,s*.715);ru.scale.z=s;gr.add(ru);const baja=s<0&&i;
      const nt=new T.CylinderGeometry(.285,.285,.155,44,1),tm=mesh(nt,goma,null,ru,[Math.PI/2,0,0]);const to=mesh(new T.TorusGeometry(.245,.045,12,44),goma,[0,0,.066],ru);
      if(baja){ru.position.y=.225;for(const o of[tm,to]){const q=o.geometry.attributes.position;for(let k=0;k<q.count;k++){const yy=o===tm?-q.getZ(k):q.getY(k);if(yy<-.19){if(o===tm){q.setZ(k,.19+(-.19-yy)*.1);q.setX(k,q.getX(k)*1.22)}else{q.setY(k,-.19+(yy+.19)*.1);q.setX(k,q.getX(k)*1.2);q.setZ(k,q.getZ(k)*1.25)}}}o.geometry.computeVertexNormals()}}
      const dist=s<0&&!i;mesh(cil(.200,.200,.03,40),dist?mat('#6a5a3c',{sucio:.5,oxido:.75}):plata,[0,0,.066],ru,[Math.PI/2,0,0]);
      if(dist){for(let k=0;k<4;k++)mesh(caps(.035,.05),osc,[Math.cos(k*Math.PI/2+.4)*.115,Math.sin(k*Math.PI/2+.4)*.115,.080],ru,[0,0,k*Math.PI/2+.4],[1,1,.2])}
      else for(let k=0;k<14;k++){const a=k/14*Math.PI*2;mesh(caps(.011,.034),osc,[Math.cos(a)*.150,Math.sin(a)*.150,.082],ru,[0,0,a+Math.PI/2],[1,1,.3])}
      mesh(cil(.070,.080,.022,26),dist?mat('#6a5a3c',{oxido:.8}):plata,[0,0,.086],ru,[Math.PI/2,0,0]);mesh(cil(.028,.028,.02,16),osc,[0,0,.10],ru,[Math.PI/2,0,0]);
      for(let k=0;k<4;k++){const a=k*Math.PI/2+.78;mesh(cil(.009,.009,.012,8),mat('#7a3a1c'),[Math.cos(a)*.052,Math.sin(a)*.052,.099],ru,[Math.PI/2,0,0])}}}
  mesh(cil(.045,.045,.014,20),osc,[-1.42,.72,-.770],R,[Math.PI/2,0,0]);
  // frente
  const f=(ge,m,p,r)=>{const o=new T.Object3D();o.position.set(...p);if(r)o.rotation.set(...r);o.updateMatrix();ge.applyMatrix4(o.matrix);return mesh(abollar(ge),m,null,R)};
  f(caja(.13,.185,1.55,2,3,40),negro,[1.875,.435,0]);f(caja(.02,.05,1.0,1,1,24),osc,[1.945,.40,0]);for(const s of[-1,1])f(caja(.42,.17,.05,10,3,1),negro,[1.66,.435,s*.765]);
  f(caja(.05,.165,.86,1,3,24),osc,[1.825,.635,0]);for(let i=0;i<6;i++)f(caja(.022,.010,.84,1,1,26),mat('#4a4944',{sucio:.3,id:530}),[1.855,.568+.027*i,0]);
  for(let i=0;i<5;i++)f(caja(.018,.135,.017,1,4,1),cromo,[1.872,.635,-.075+.0375*i],[.27,0,0]);
  f(caja(.05,.155,.215,1,2,4),osc,[1.812,.638,-.545]);f(caja(.03,.130,.190,1,2,4),mat('#d8dccb',{sucio:.35,brillo:1.6}),[1.835,.638,-.545]);f(caja(.06,.140,.075,2,2,2),mat('#d9822b',{sucio:.3,brillo:.8}),[1.785,.638,-.700],[0,.28,0]);
  if(sano){f(caja(.03,.130,.190,1,2,4),mat('#e8ecdc',{brillo:1.6}),[1.835,.638,.545]);f(caja(.06,.140,.075,2,2,2),mat('#d9822b',{brillo:.8}),[1.785,.638,.700],[0,-.28,0])}else f(caja(.05,.17,.30,1,3,8),osc,[1.822,.638,.575]); // hueco del faro derecho
  const h=(y,z,x=1.86)=>choque(V(x,y,z));if(!sano)for(const[m,a,b,c]of[[roj,.67,.55,.50],[neg,.64,.60,.44],[mat('#c9a43a'),.66,.52,.47]]){const p0=h(a,b),p1=p0.clone().add(V(.10,-.02,.02)),p2=p0.clone().add(V(.13,-.16-(.6-c)*.5,(b-.55)*.8));new Tubo(m,R,16,8).poner([p0,p1,p2],[.0075,.0075]);mesh(esf(.014,10,8),mat('#c7a25a'),p2.toArray(),R)}
  f(caja(.012,.11,.36,1,3,14),mat('#1b1b1a',{sucio:.6}),[1.950,.45,-.02]);for(let i=0;i<6;i++)f(caja(.006,.045,.020+.012*(i%2)),mat('#77736a',{sucio:.8}),[1.958,.45,-.15+.052*i]);
  // cola
  mesh(caja(.13,.185,1.52),negro,[-1.86,.435,0],R);for(const s of[-1,1]){mesh(caja(.40,.17,.05),negro,[-1.68,.435,s*.755],R);mesh(caja(.04,.13,.14),mat('#cf7a24',{brillo:.6}),[-1.815,.65,s*.62],R);mesh(caja(.04,.13,.17),mat('#a82a1e',{brillo:.6}),[-1.815,.65,s*.46],R)}
  // panel de la puerta izquierda (27 + tierra que se limpia)
  const cv=document.createElement('canvas');cv.width=1024;cv.height=512;const tx=new T.CanvasTexture(cv);tx.colorSpace=T.SRGBColorSpace;
  const pm=mat('#ffffff',{map:tx,id:500});const pu=mesh(new T.PlaneGeometry(.80,.40),pm,[.215,.675,-.7745],R,[0,Math.PI,0]);
  const limpiar=(k,on=1)=>{pu.visible=!!on;if(!on)return;const c=cv.getContext('2d');c.fillStyle='#ece4cb';c.fillRect(0,0,1024,512);if(sano){c.font='900 440px Barlow';c.textAlign='center';c.textBaseline='middle';c.fillStyle='#b02a1c';c.fillText('27',500,275);tx.needsUpdate=true;return}
    c.save();c.font='900 400px Barlow';c.textAlign='center';c.textBaseline='middle';c.globalAlpha=.50;c.fillStyle='#8c3a26';c.fillText('27',500,268);c.globalAlpha=.55;c.strokeStyle='#5c2416';c.lineWidth=5;c.strokeText('27',500,268);c.restore();
    for(let i=0;i<260;i++){c.fillStyle='rgba(236,228,203,'+(.35+.5*rnd(i))+')';c.beginPath();c.ellipse(1024*rnd(i+500),512*rnd(i+900),8+34*rnd(i+40),2+7*rnd(i+70),-.5,0,7);c.fill()}
    const d=document.createElement('canvas');d.width=1024;d.height=512;const q=d.getContext('2d');q.fillStyle='#a3906a';q.fillRect(0,0,1024,512);for(let i=0;i<900;i++){q.fillStyle=['#8f7b55','#b5a27b','#7d6a48'][i%3];q.globalAlpha=.35;q.beginPath();q.arc(1024*rnd(i+11),512*rnd(i+77),4+22*rnd(i+5),0,7);q.fill()}
    q.globalAlpha=1;q.globalCompositeOperation='destination-out';q.lineCap='round';q.lineJoin='round';const pts=recorrido(k);q.lineWidth=150;q.beginPath();pts.forEach((p,i)=>i?q.lineTo(p[0],p[1]):q.moveTo(p[0],p[1]));if(k>0)q.stroke();q.lineWidth=30;for(let e=-1;e<2;e+=2){q.globalAlpha=.6;q.beginPath();pts.forEach((p,i)=>i?q.lineTo(p[0],p[1]+e*84):q.moveTo(p[0],p[1]+e*84));if(k>0)q.stroke()}
    c.drawImage(d,0,0);tx.needsUpdate=true};
  R.limpiar=limpiar;R.capo=capo;limpiar(0,0);R.puertaPunto=k=>{const p=recorrido(k).at(-1);return V(.215+(.5-p[0]/1024)*.80,.675+(.5-p[1]/512)*.40,-.7745)};
  return R}
function recorrido(k){const n=60,o=[];for(let i=0;i<=n*k;i++){const u=i/n;const f=u*3,s=Math.floor(Math.min(2.999,f)),w=f-s;const e=w*w*(3-2*w);o.push([s%2?mix(840,170,e):mix(170,840,e),mix(150,390,u)])}return o.length?o:[[170,150]]}
/* lona: altura de una tela apoyada sobre el auto roto */
export function Lona(viento=0){const NX=150,NZ=110,q=new T.PlaneGeometry(4.9,3.0,NX,NZ);q.rotateX(-Math.PI/2);const p=q.attributes.position,b=p.array.slice();
  const alt=(x,z)=>{const der=ss(-.35,.6,z);const nariz=1.99-.36*der;let t=x>.8?mix(.985,.84,ss(.8,1.9,x)):x>.2?mix(1.37,.985,(x-.2)/.6):x>-1?1.37:mix(1.37,.95,clamp((-1-x)/.76));
      t+=-.10*der*ss(1.4,1.7,x)+.21*der*Math.exp(-(((x-1.28)/.16)**2))-.05*(1-der)*ss(1.2,1.9,x);
      const w=.80-(t>1?.18*(t-1)/.37:0);const dz=Math.max(0,Math.abs(z)-w),dx=Math.max(0,x-nariz,-1.95-x),d=Math.hypot(dx,dz);
      const an=Math.atan2(z,x)*1;const pl=Math.sin((Math.abs(z)>w?x*11:z*13)+Math.sin(x*3+z*2)*1.3);
      const caida=clamp(d/(.20+.05*pl));return Math.max(.012+.02*Math.max(0,pl),mix(t,0,Math.pow(caida,.8))+.016*pl*(1-caida)+.030*pl*Math.sin(caida*3.14)+.006*Math.sin(x*9+z*7)*(1-caida))};
  const m=mesh(q,mat('#66785a',{doble:1,sucio:.22,id:600,lona:1}));m.viento=t=>{for(let i=0;i<p.count;i++){const x=b[i*3],z=b[i*3+2],h=alt(x,z);p.setXYZ(i,x+(h<.3?.02*Math.sin(t*2+z*6):0),h+.010*Math.sin(t*3.1+x*4+z*5)*(h>.05?1:0),z)}p.needsUpdate=true;q.computeVertexNormals()};m.viento(0);return m}
