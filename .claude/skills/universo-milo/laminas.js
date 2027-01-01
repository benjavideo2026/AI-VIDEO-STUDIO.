// node laminas.js personaje carpeta : lámina de frente, 3/4, perfil y espalda (con el servidor prendido)
const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const [n,out]=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('http://127.0.0.1:8125/web/index.html?w=540');await p.waitForFunction('window.ready',null,{timeout:60000});
const A={milo:'blanca',sofi:'violeta',ramiro:'roja',nona:null};
for(const [i,r] of [0,.75,1.571,3.1416].entries()){const j=await p.evaluate(([n,r,mk])=>prueba(()=>{const{env,cam,put}=M,{M2,MK,usar,RB,RM,poseR,poseM,SET}=K;env('pueblo');SET.fuente.visible=false;
 if(M2[n]){const ra=n=='ramiro';put(M2[n],0,8,r,ra?'smug':'happy','idle');if(mk)usar(mk,M2[n]);cam(0,4.4,24.5,0,ra?3.75:3.2,8,ra?32:27)}
 else if(n=='pulga'){poseR(RB.pulga,1.3,{x:0,z:8,r,s:1});cam(0,4,24,0,2.9,8,20)}
 else{poseM(RM[n],1.3,{x:0,z:0,r,s:1.4});cam(0,9,36,0,8.2,0,32)}}),[n,r,A[n]]);fs.writeFileSync(`${out}/${n}-${i}.jpg`,Buffer.from(j,'base64'))}
await b.close()})()
