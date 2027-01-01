// node laminas-ninja.js carpeta ancho [puerto] : vestuario ninja (con el servidor prendido). Personajes de web/ninja.js
const {chromium}=require('playwright');const fs=require('fs');const {execSync}=require('child_process');
(async()=>{const [out,W,port='8125']=process.argv.slice(2);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://127.0.0.1:${port}/web/index.html?w=${W}`);await p.waitForFunction('window.ready',null,{timeout:60000});
for(const n of ['milo','milooro','sofi','ramiro','pan','milos']){for(const [i,r] of [0,.75,1.571,3.1416].entries()){const j=await p.evaluate(([n,r])=>prueba(()=>{const{env,cam,put}=M,{N,colas}=K;env('villa');cam.ap=.3;put(N[n],0,8,r,n=='ramiro'||n=='milos'?'smug':'happy','idle');colas(N[n],1.3);cam(0,4.4,24.5,0,3.6,8,n=='milo'||n=='milooro'||n=='milos'?29:33)}),[n,r]);fs.writeFileSync(`${out}/${n}-${i}.jpg`,Buffer.from(j,'base64'))}
execSync(`ffmpeg -v error -y -i ${out}/${n}-%d.jpg -vf tile=4x1 -frames:v 1 ${out}/ninja-${n}.jpg`)}
await b.close()})()
