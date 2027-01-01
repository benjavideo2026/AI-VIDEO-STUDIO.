// node exportar.js <carpeta motor> <salida.glb> "<codigo de escena>"
// Guarda lo visible como GLB, la camara como .json y la captura del motor actual como .jpg
const {chromium}=require('playwright'),fs=require('fs'),http=require('http'),path=require('path'),os=require('os');
(async()=>{const [motor,out,code]=process.argv.slice(2);if(!code)return console.log('uso: node exportar.js motor salida.glb "codigo"');
const D=process.env.ESTUDIO_3D||path.join(os.homedir(),'.cache/ai-video-3d'),T={'.js':'text/javascript','.html':'text/html','.json':'application/json','.woff2':'font/woff2'};
const srv=http.createServer((q,r)=>{const u=decodeURIComponent(q.url.split('?')[0]),base=u.startsWith('/node_modules/')?D:motor,f=path.join(base,path.normalize(u));fs.readFile(f,(e,b)=>{if(e){r.writeHead(404);return r.end()}r.writeHead(200,{'Content-Type':T[path.extname(f)]||'application/octet-stream'});r.end(b)})}).listen(0,'127.0.0.1');
await new Promise(r=>srv.once('listening',r));
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
try{const p=await b.newPage();p.on('pageerror',e=>console.log('ERR',e.message));await p.goto(`http://127.0.0.1:${srv.address().port}/web/index.html?w=540`);await p.waitForFunction('window.ready',null,{timeout:30000});
const r=await p.evaluate(async code=>{const img=prueba(new Function('with(K)with(M){'+code+'}'));const {GLTFExporter}=await import('three/addons/exporters/GLTFExporter.js'),{C,S}=await import('/web/motor.js'),{scene,THREE}=K;scene.updateMatrixWorld(true);const g=new THREE.Group(),vis=o=>{while(o){if(!o.visible)return false;o=o.parent}return true};
scene.traverse(o=>{if(o.isMesh&&vis(o)){const m=new THREE.Mesh(o.geometry,o.material);m.name=o.name||'m';o.matrixWorld.decompose(m.position,m.quaternion,m.scale);g.add(m)}});
const u=new Uint8Array(await new GLTFExporter().parseAsync(g,{binary:true}));let s='';for(let i=0;i<u.length;i+=32768)s+=String.fromCharCode(...u.subarray(i,i+32768));const d=C.getWorldDirection(new THREE.Vector3());return{img,glb:btoa(s),n:g.children.length,cam:{pos:C.position.toArray(),dir:d.toArray(),fov:C.fov}}},code);
fs.writeFileSync(out,Buffer.from(r.glb,'base64'));fs.writeFileSync(out.replace(/\.glb$/,'.json'),JSON.stringify(r.cam));fs.writeFileSync(out.replace(/\.glb$/,'.jpg'),Buffer.from(r.img,'base64'));console.log('mallas',r.n,'KB',fs.statSync(out).size>>10)}finally{await b.close();srv.close()}})()
