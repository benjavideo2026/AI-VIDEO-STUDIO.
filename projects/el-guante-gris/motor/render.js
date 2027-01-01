const {chromium}=require('playwright');const {spawn}=require('child_process');const fs=require('fs');
// node render.js gw trabajador total segundos_limite
(async()=>{const [gw,k,n,lim]=process.argv.slice(2).map(Number);const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto(`http://127.0.0.1:8125/web/index.html?h=${process.env.H||''}&w=1080&gw=${gw}`,{timeout:180000});await p.waitForFunction('window.ready',null,{timeout:180000});
const TL=await p.evaluate('TL'),L=TL.at(-1),F=Math.round((L.t+L.dur)*30),SZ=90,t0=Date.now();fs.mkdirSync('seg'+(process.env.H||''),{recursive:true});let done=0;
for(let s=0;s*SZ<F;s++){if(process.env.L?process.env.L.split(',').map(Number).filter((_,i)=>i%n==k).indexOf(s)<0:s%n!=k)continue;const out=`seg${process.env.H||''}/${String(s).padStart(3,'0')}.mp4`;if(fs.existsSync(out))continue;if(lim&&Date.now()-t0>lim*1000)break;
 const ff=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-preset','fast','-crf',process.env.CRF||'18','-pix_fmt','yuv420p','-threads','2','-r','30',out+'.tmp.mp4'],{stdio:['pipe','inherit','inherit']});
 for(let f=s*SZ;f<Math.min(F,(s+1)*SZ);f++){const j=await p.evaluate(T=>jpg(T,.95),f/30+1e-5);if(!ff.stdin.write(Buffer.from(j,'base64')))await new Promise(r=>ff.stdin.once('drain',r));done++}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));fs.renameSync(out+'.tmp.mp4',out);console.log(k,s,((Date.now()-t0)/done).toFixed(0)+'ms')}
await b.close();console.log('fin',k)})()
