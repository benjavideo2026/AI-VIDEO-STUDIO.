const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const ids=process.argv[2].split(','),W=+process.argv[3]||360,out=process.argv[4]||'st';const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));p.on('console',m=>m.type()=='error'&&console.log(m.text()));
await p.goto('http://127.0.0.1:8125/web/index.html?h='+(process.env.H||'')+'&w='+W);await p.waitForFunction('window.ready',null,{timeout:70000});fs.mkdirSync(out,{recursive:true});
const TL=await p.evaluate('TL');const list=ids[0]=='all'?TL.flatMap(o=>[[o,.3],[o,.85]]):ids.flatMap(i=>{const o=TL.find(o=>o.id==i);return[[o,.15],[o,.5],[o,.85]]});let n=0;const t0=Date.now();
const part=process.argv[5]?process.argv[5].split('/').map(Number):[0,1];
for(const [o,f] of list){const i=n++;if(i%part[1]!=part[0])continue;const j=await p.evaluate(T=>{try{return jpg(T)}catch(e){return 'E'+e.stack.slice(0,300)}},o.t+o.dur*f).catch(e=>'E'+e);if(j[0]=='E')console.log(o.id,j);else fs.writeFileSync(`${out}/${String(i).padStart(3,0)}.jpg`,Buffer.from(j,'base64'))}
console.log('ms/cuadro',(Date.now()-t0)/(n/part[1]));await b.close()})()
