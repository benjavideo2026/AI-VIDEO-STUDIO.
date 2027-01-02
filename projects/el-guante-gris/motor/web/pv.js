// Piso mojado con reflejos y desenfoque de velocidad. Los dos se apagan solos si no hacen falta.
import * as THREE from 'three';import {Pass,FullScreenQuad} from 'three/addons/postprocessing/Pass.js';
const vs='varying vec2 v;void main(){v=uv;gl_Position=vec4(position.xy,0.,1.);}',NC=10;
export class PV extends Pass{constructor(cam,w,h,ao){super();this.cam=cam;this.ao=ao;const o={type:THREE.HalfFloatType,depthBuffer:false};this.a=new THREE.WebGLRenderTarget(w,h,o);this.b=new THREE.WebGLRenderTarget(w,h,o);this.mojado=0;this.lluvia=0;this.mueve=0;this.cielo=new THREE.Color();
 const U={t:{value:null},d:{value:null},VP:{value:new THREE.Matrix4()},IV:{value:new THREE.Matrix4()}};
 this.w=new THREE.ShaderMaterial({uniforms:{...U,ojo:{value:new THREE.Vector3()},m:{value:0},ll:{value:0},T:{value:0},ci:{value:new THREE.Color()},td:{value:window.URBE?1:0}},vertexShader:vs,fragmentShader:`varying vec2 v;uniform sampler2D t,d;uniform mat4 VP,IV;uniform vec3 ojo,ci;uniform float m,ll,T,td;
 vec3 W(vec2 u,float z){vec4 c=IV*vec4(u*2.-1.,z*2.-1.,1.);return c.xyz/c.w;}
 float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}
 float no(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h1(i),h1(i+vec2(1,0)),f.x),mix(h1(i+vec2(0,1)),h1(i+1.),f.x),f.y);}
 void main(){vec4 c=texture2D(t,v);c.rgb=min(c.rgb,vec3(4.));float z=texture2D(d,v).x;vec3 p=W(v,z);vec3 n=normalize(cross(dFdx(p),dFdy(p)));if(n.y<0.)n=-n;gl_FragColor=c;if(z>.99999)return;
 float u=clamp(1.-abs(p.z-182.)/21.,0.,1.),g=abs(p.x)<9.?3.4*u*u*(3.-2.*u):0.;
 float r=length(p.xz),pi=max(max(step(abs(p.x),8.5)*step(30.,p.z),step(abs(p.z),8.5)*step(30.,abs(p.x))),step(r,47.)*step(9.,r));
 if(td>.5){pi=1.;g=.12;}
 if(pi<.5||n.y<.93||p.y>g+.5)return;
 float ch=smoothstep(.42,.62,no(p.xz*.22)*.65+no(p.xz*.6)*.35),q=m*mix(.3,1.,ch);if(q<.01)return;
 vec2 on=vec2(0.);float ro=0.;if(ll>.01)for(int k=0;k<2;k++){vec2 s=p.xz*(k==0?.75:1.3)+float(k)*7.3,i=floor(s),f=fract(s)-.5;float e=h1(i+float(k)),a=fract(T*1.5+e),l=length(f-(vec2(h1(i+3.1),h1(i+5.7))-.5)*.4);float w=smoothstep(.07,.0,abs(l-a*.42))*(1.-a)*step(.35,e);on+=normalize(f+.001)*w*.16;ro+=w;}
 vec3 N=normalize(vec3(on.x+(no(p.xz*1.7+T*.4)-.5)*.035,1.,on.y+(no(p.zx*1.7-T*.4)-.5)*.035)),V=normalize(p-ojo),R=reflect(V,N);
 vec3 s=p+vec3(0.,.05,0.),co=ci;float st=.45,ok=0.;float di=fract(52.98*fract(dot(floor(gl_FragCoord.xy),vec2(.0671,.00584))));s+=R*st*di;
 for(int i=0;i<30;i++){s+=R*st;vec4 k=VP*vec4(s,1.);vec2 b=k.xy/k.w*.5+.5;if(b.x<0.||b.x>1.||b.y>1.||b.y<0.||k.w<0.)break;float zz=texture2D(d,b).x;if(zz>.99999){st*=1.16;if(i==29){co=texture2D(t,b).rgb;}continue;}vec3 o=W(b,zz);float a=length(s-ojo)-length(o-ojo);if(a>0.&&a<st*2.2+.4){vec3 l=texture2D(t,b).rgb;ok=smoothstep(0.,.06,b.x)*smoothstep(1.,.94,b.x)*smoothstep(1.,.9,b.y);co=mix(ci,min(l,vec3(3.)),ok);break;}st*=1.16;}
 float F=.10+.9*pow(1.-max(0.,dot(-V,N)),3.);vec3 b=c.rgb*mix(1.,.55,q);gl_FragColor=vec4(mix(b,co,clamp(F*q*1.35,0.,.82))+ro*q*.16*ll,c.a);}`});
 const M=()=>Array.from({length:NC},()=>new THREE.Vector4());
 this.m=new THREE.ShaderMaterial({uniforms:{...U,PP:{value:new THREE.Matrix4()},C:{value:M()},D:{value:M()},n:{value:0},k:{value:1},as:{value:w/h}},vertexShader:vs,fragmentShader:`varying vec2 v;uniform sampler2D t,d;uniform mat4 IV,PP;uniform vec4 C[${NC}],D[${NC}];uniform int n;uniform float k,as;
 void main(){vec4 c=texture2D(t,v);float z=texture2D(d,v).x;vec4 w=IV*vec4(v*2.-1.,z*2.-1.,1.);vec3 p=w.xyz/w.w;
 for(int i=0;i<${NC};i++){if(i>=n)break;vec3 q=p-C[i].xyz;if(q.y>.22&&q.y<7.5&&length(q.xz)<C[i].w){float s=sin(D[i].w),o=cos(D[i].w);p=D[i].xyz+vec3(q.x*o+q.z*s,q.y,-q.x*s+q.z*o);break;}}
 vec4 a=PP*vec4(p,1.);vec2 b=a.xy/max(.01,a.w)*.5+.5,e=(v-b)*k;if(a.w<.01)e=vec2(0.);float l=length(vec2(e.x*as,e.y));if(l<.0012){gl_FragColor=c;return;}e*=min(1.,.05/l);
 float j=fract(52.9829*fract(dot(floor(gl_FragCoord.xy),vec2(.06711,.005837))));vec3 s=c.rgb;float W=1.;for(int i=0;i<14;i++){vec2 u=v+e*((float(i)+j)/14.-.5);float zz=texture2D(d,u).x;float g=(1.-zz)>(1.-z)*1.35?.06:1.;s+=min(texture2D(t,u).rgb,vec3(5.))*g;W+=g;}gl_FragColor=vec4(s/W,c.a);}`});
 this.c=new THREE.ShaderMaterial({uniforms:{t:{value:null}},vertexShader:vs,fragmentShader:'varying vec2 v;uniform sampler2D t;void main(){gl_FragColor=texture2D(t,v);}'});
 for(const m of[this.w,this.m,this.c])m.depthTest=m.depthWrite=false;this.q=new FullScreenQuad(this.w)}
 render(r,w,rd){const vp=new THREE.Matrix4().multiplyMatrices(this.cam.projectionMatrix,this.cam.matrixWorldInverse),iv=vp.clone().invert(),d=this.ao.c.uniforms.d.value;let x=rd.texture;
  if(this.mojado>.01){const u=this.w.uniforms;u.t.value=x;u.d.value=d;u.VP.value.copy(vp);u.IV.value.copy(iv);u.ojo.value.copy(this.cam.position);u.td.value=window.URBE?1:0;u.m.value=this.mojado;u.ll.value=this.lluvia;u.ci.value.copy(this.cielo);this.q.material=this.w;r.setRenderTarget(this.a);this.q.render(r);x=this.a.texture}
  if(this.mueve>0){const u=this.m.uniforms;u.t.value=x;u.d.value=d;u.IV.value.copy(iv);u.k.value=this.mueve;this.q.material=this.m;r.setRenderTarget(this.b);this.q.render(r);x=this.b.texture}
  this.c.uniforms.t.value=x;this.q.material=this.c;r.setRenderTarget(this.renderToScreen?null:w);this.q.render(r)}}
