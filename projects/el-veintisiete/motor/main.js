import {T,V,ss,clamp,rnd,mix} from './lib.js';import {crear} from './cap1.js';
const q=new URLSearchParams(location.search),W=+(q.get('w')||1080),H=Math.round(W*16/9),E=W/1080;
await Promise.all(['900 40px Barlow','700 40px Barlow','40px Marca'].map(f=>document.fonts.load(f,'27áñ¿')));
const cap=await(await fetch('capitulo1.json')).json(),voz=await(await fetch('voces.json')).json();
const r=new T.WebGLRenderer({antialias:false,preserveDrawingBuffer:true});r.setSize(W,H,false);r.shadowMap.enabled=true;r.shadowMap.type=T.PCFShadowMap;r.outputColorSpace=T.LinearSRGBColorSpace;
const rt=new T.WebGLRenderTarget(W,H,{count:2,type:T.HalfFloatType,samples:4});rt.textures.forEach(t=>{t.minFilter=t.magFilter=T.LinearFilter});rt.textures[1].minFilter=rt.textures[1].magFilter=T.NearestFilter;
const MF=q.has('foto');const X=crear(MF?null:await new T.TextureLoader().loadAsync('foto.jpg').then(t=>{t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;return t}));
const fs=new T.Mesh(new T.PlaneGeometry(2,2),new T.ShaderMaterial({depthTest:false,depthWrite:false,uniforms:{c:{value:rt.textures[0]},g:{value:rt.textures[1]},r:{value:new T.Vector2(W,H)},e:{value:E},neg:{value:0},sem:{value:0}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=vec4(position.xy,0.,1.);}',
fragmentShader:`varying vec2 u;uniform sampler2D c,g;uniform vec2 r;uniform float e,neg,sem;
float h(vec2 p){return fract(sin(dot(p,vec2(12.98,78.23)))*43758.5);}float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i),h(i+vec2(1,0)),f.x),mix(h(i+vec2(0,1)),h(i+vec2(1,1)),f.x),f.y);}
float borde(vec2 p,float R){vec4 a=texture2D(g,p);float s=0.;for(int i=0;i<8;i++){float t=float(i)*.7854;vec2 o=vec2(cos(t),sin(t))*R/r;vec4 b=texture2D(g,p+o);float z=min(a.w,b.w);
 s+=step(.0012,abs(a.z-b.z))*.9+smoothstep(.35,.62,distance(a.xy,b.xy))*.55+smoothstep(.05,.11,abs(a.w-b.w)/max(z,.2))*.7;}return s/8.;}
void main(){vec2 px=u*r/e;vec2 q=u+(vec2(n(px*.045+sem),n(px*.045+40.+sem))-.5)*2.4*e/r;
 vec3 k=texture2D(c,u).rgb;float gr=2.1+1.5*n(px*.02+7.);float b=borde(q,gr*e)*.6+borde(q,gr*.5*e)*.6;float t=smoothstep(.13,.42,b);
 k=mix(k,vec3(.013,.010,.009),t*.95);k=pow(max(k,0.),vec3(1./2.2));k=(k-.5)*1.06+.5;
 k*=.965+.07*n(px*.9)*.6+.03*n(px*.15);float v=length((u-.5)*vec2(.95,1.));k*=1.-.42*smoothstep(.36,.78,v);
 gl_FragColor=vec4(k*(1.-neg),1.);}`}));
const sp=new T.Scene();sp.add(fs);const co=new T.OrthographicCamera(-1,1,1,-1,0,1);
// polvo y rayos
const fx=new T.Scene(),NP=170,pg=new T.BufferGeometry(),pp=new Float32Array(NP*3);pg.setAttribute('position',new T.BufferAttribute(pp,3));
const cv0=document.createElement('canvas');cv0.width=cv0.height=32;{const c=cv0.getContext('2d'),g=c.createRadialGradient(16,16,0,16,16,16);g.addColorStop(0,'#fff');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,32,32)}
const pm=new T.PointsMaterial({size:.020,map:new T.CanvasTexture(cv0),color:'#ffe9b8',transparent:true,blending:T.AdditiveBlending,depthTest:false,depthWrite:false});const pts=new T.Points(pg,pm);pts.frustumCulled=false;fx.add(pts);
const rm=new T.ShaderMaterial({transparent:true,blending:T.AdditiveBlending,depthTest:false,depthWrite:false,side:T.DoubleSide,uniforms:{a:{value:1}},vertexShader:'varying vec2 u;void main(){u=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 u;uniform float a;void main(){float x=1.-abs(u.x-.5)*2.;gl_FragColor=vec4(vec3(1.,.84,.52)*a*.17*smoothstep(0.,.35,x)*smoothstep(0.,.5,u.y)*(1.),1.);}'});
const rs=new T.Group();fx.add(rs);for(let i=0;i<7;i++){const m=new T.Mesh(new T.PlaneGeometry(.05+.09*rnd(i),3.7),rm);m.position.set(-2.8+.55*i,1.7,-1.9+3.8*rnd(i+3));m.rotation.set(.18*(rnd(i+9)-.5),Math.PI/2,-.0,'YXZ');m.rotation.z=.34+.05*rnd(i);rs.add(m)}
const cv=document.createElement('canvas');cv.width=W;cv.height=H;const c=cv.getContext('2d');
// ---- graficos ----
const TINTA='#17120f',CREMA='#f3e8cf',OCRE='#f0b03f',OXI='#b04a28';
const rr=(x,y,w,h,k)=>{c.beginPath();c.roundRect(x,y,w,h,k)};
function hud(k){if(k<=0)return;c.save();c.translate(-430*(1-k),0);
  // patente
  c.save();c.translate(64,150);c.rotate(-.018);c.fillStyle=TINTA;rr(0,0,330,116,14);c.fill();c.strokeStyle=CREMA;c.lineWidth=5;rr(9,9,312,98,9);c.stroke();c.fillStyle=CREMA;c.textAlign='center';c.font='700 28px Barlow';c.letterSpacing='5px';c.fillText('GASTADO',167,42);c.letterSpacing='2px';c.font='900 64px Barlow';c.fillText('$ 0',166,97);c.restore();
  // etiqueta de taller
  c.save();c.translate(70,288);c.rotate(.012);c.fillStyle='#d8b87a';c.strokeStyle=TINTA;c.lineWidth=5;c.beginPath();c.moveTo(26,0);c.lineTo(318,0);c.lineTo(318,86);c.lineTo(26,86);c.lineTo(0,60);c.lineTo(0,26);c.closePath();c.fill();c.stroke();c.fillStyle=TINTA;c.beginPath();c.arc(24,43,8,0,7);c.fill();c.textAlign='left';c.font='700 32px Barlow';c.letterSpacing='1px';c.fillText('ESTADO DEL AUTO',48,36);c.fillStyle='#8a7046';c.fillRect(48,50,190,20);c.fillStyle=OXI;c.fillRect(48,50,8+190*.03,20);c.strokeRect(48,50,190,20);c.fillStyle=TINTA;c.font='900 34px Barlow';c.fillText('3 %',250,72);c.restore();c.restore()}
function carta(x,k,l,t1,t2,col,pul){if(k<=0)return;c.save();const s=k*(1+.03*pul);c.translate(x+228,1270);c.rotate((l=='A'?-.022:.02));c.scale(s,s);c.fillStyle='rgba(20,14,10,.55)';rr(-216,-88,448,196,20);c.fill();c.fillStyle=CREMA;c.strokeStyle=TINTA;c.lineWidth=8;rr(-226,-100,448,196,20);c.fill();c.stroke();c.fillStyle=col;c.beginPath();c.arc(-152,-2,56,0,7);c.fill();c.stroke();c.fillStyle=CREMA;c.textAlign='center';c.font='900 84px Barlow';c.fillText(l,-152,27);c.fillStyle=TINTA;c.textAlign='left';c.font='900 60px Barlow';c.font=`900 ${Math.min(60,60*284/Math.max(c.measureText(t1).width,c.measureText(t2).width))}px Barlow`;c.fillText(t1,-78,-14);c.fillText(t2,-78,48);c.restore()}
function subs(T0){for(const v of LIN){if(T0<v.a||T0>v.b+.22)continue;const ps=v.texto.split(' '),tot=ps.reduce((s,p)=>s+p.length+1.5,0);
    // bloques de hasta 5 palabras, cortando en puntuacion
    let bl=[[]],ac=0;ps.forEach((p,i)=>{bl.at(-1).push({p,a:v.a+(v.b-v.a)*ac/tot});ac+=p.length+1.5;bl.at(-1).f=v.a+(v.b-v.a)*ac/tot;if(i<ps.length-1&&(/[.,?!]$/.test(p)||(bl.at(-1).length>=4&&ps.length-i-1>1)))bl.push([])});
    const b=bl.find((x,i)=>T0<x.f||i==bl.length-1);c.font='900 92px Barlow';c.letterSpacing='1px';c.textAlign='left';const w=b.map(o=>c.measureText(o.p.toUpperCase()).width),es=26;let fil=[[]],an=0;b.forEach((o,i)=>{if(an+w[i]>860&&fil.at(-1).length){fil.push([]);an=0}fil.at(-1).push(i);an+=w[i]+es});
    fil.forEach((f,j)=>{const t=f.reduce((s,i)=>s+w[i]+es,-es);let x=540-t/2;const y=1478+j*100-(fil.length-1)*0;f.forEach(i=>{const o=b[i],n=b[i+1]?b[i+1].a:b.f+9,on=T0>=o.a&&T0<n;c.lineJoin='round';c.strokeStyle=TINTA;c.lineWidth=20;c.strokeText(o.p.toUpperCase(),x,y);c.fillStyle=on?OCRE:(v.quien=='R'?'#cfe0d2':CREMA);c.fillText(o.p.toUpperCase(),x,y);x+=w[i]+es})});return}}
function fin(k){if(k<=0)return;c.save();c.globalAlpha=k;c.textAlign='center';c.fillStyle=CREMA;c.font='150px Marca';c.save();c.translate(540,880);c.rotate(-.03);c.fillText('El 27',0,0);c.restore();c.fillStyle=OCRE;c.font='900 74px Barlow';c.fillText('EL CAPÍTULO 2 LO DECIDÍS VOS',540,1010);c.fillStyle=CREMA;c.font='700 50px Barlow';c.fillText('A · PRENDERLO A ESCONDIDAS     B · PEDIRLE AYUDA A RUBÉN',540,1090,960);c.restore()}
// ---- linea de tiempo ----
if(MF)cap.planos=[['FOTO',1,[]]];const LIN=[],PL=[];let t0=0;for(const[id,d,vo]of cap.planos){PL.push({id,d,a:t0});for(const[k,o]of vo)LIN.push({...voz[k],k,a:t0+o,b:t0+o+voz[k].dur});t0+=d}
window.TOTAL=Math.round(t0*cap.fps);window.PLANOS=PL;
const boca=(T0,w)=>{const v=LIN.find(v=>v.quien==w&&T0>=v.a&&T0<v.b);if(!v)return 0;const i=(T0-v.a)*24,e=v.env;return clamp(mix(e[Math.floor(i)]||0,e[Math.ceil(i)]||0,i%1))};
window.cuadro=(f,cal=.94)=>{const T0=(f+.01)/cap.fps,P=PL.findLast(p=>p.a<=T0+1e-6),t=T0-P.a;
  X.poner(P.id,t,P.d,{N:boca(T0,'N'),R:boca(T0,'R')});const s=X.st;X.S.background=new T.Color(s.cielo);
  r.setRenderTarget(rt);r.setClearColor(0,1);r.clear();r.render(X.S,X.cam);r.setRenderTarget(null);
  fs.material.uniforms.neg.value=s.negro;fs.material.uniforms.sem.value=Math.floor(T0*8)*3.7;r.autoClear=true;r.render(sp,co);
  if(s.negro<.98&&(s.fx.polvo||s.fx.rayos)){r.autoClear=false;r.clearDepth();const C=X.cam,dir=V();C.getWorldDirection(dir);const o=C.position;for(let i=0;i<NP;i++){const z=.7+3.2*rnd(i),a=.42*z;const v=V((rnd(i+50)-.5)*2*a+.05*Math.sin(T0*.5+i),(((rnd(i+90)+T0*.012*(1+rnd(i)))%1)-.5)*3*a,-z).applyMatrix4(C.matrixWorld);pp.set([v.x,v.y,v.z],i*3)}pg.attributes.position.needsUpdate=true;pm.opacity=clamp(.5*s.fx.polvo)*(1-s.negro);pts.visible=s.fx.polvo>0;rm.uniforms.a.value=s.fx.rayos*(1-s.negro);rs.visible=s.fx.rayos>0;r.render(fx,C);r.autoClear=true}
  c.setTransform(1,0,0,1,0,0);c.drawImage(r.domElement,0,0);c.setTransform(E,0,0,E,0,0);c.letterSpacing='0px';
  hud(s.hud);if(s.cartas){carta(56,s.cartas[0],'A','PRENDERLO','A ESCONDIDAS',OXI,s.cartas[2]*Math.sin(T0*9));carta(562,s.cartas[1],'B','PEDIRLE AYUDA','A RUBÉN','#2F6A4A',-s.cartas[2]*Math.sin(T0*9))}
  fin(s.fin);subs(T0);return cv.toDataURL('image/jpeg',cal)};
window.LISTO=1;
