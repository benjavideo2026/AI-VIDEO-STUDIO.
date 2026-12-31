// node render.cjs <carpeta> <ancho> <cuadros: a-b | planos> [parte/total]
const {chromium}=require('playwright'),fs=require('fs'),path=require('path'),http=require('http');
(async()=>{const[,,out,w='1080',sel='todo',pt='0/1']=process.argv;fs.mkdirSync(out,{recursive:true});const tipo={'.js':'text/javascript','.html':'text/html','.json':'application/json'};
const srv=http.createServer((q,s)=>{const f=path.join(__dirname,path.normalize(q.url.split('?')[0]));fs.readFile(f,(e,d)=>{if(e){s.statusCode=404;return s.end()}s.setHeader('content-type',tipo[path.extname(f)]||'application/octet-stream');s.end(d)})}).listen(0);
const b=await chromium.launch({args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}),p=await b.newPage();let err=0;
p.on('console',m=>{if(m.type()=='error'){err++;if(err<6)console.log(m.text().slice(0,1500))}});p.on('pageerror',e=>{console.log('ERROR',e.stack);process.exit(1)});
await p.goto(`http://localhost:${srv.address().port}/index.html?w=${w}${sel=='foto'?'&foto=1':''}`);await p.waitForFunction('window.LISTO',null,{timeout:60000});
const N=await p.evaluate('TOTAL'),PL=await p.evaluate('PLANOS');let L=[];
if(sel=='foto')L=[0];else if(sel=='todo')L=[...Array(N).keys()];else if(/^\d+-\d+$/.test(sel)){const[a,z]=sel.split('-').map(Number);for(let i=a;i<=z&&i<N;i++)L.push(i)}else if(sel.startsWith('muestra'))for(const x of PL)for(const k of (sel.split(':')[1]||'.6').split(','))L.push(Math.round((x.a+x.d*k)*24));else for(const x of sel.split(',')){const[i,k='.6']=x.split('@'),q=PL.find(z=>z.id==i);L.push(Math.round((q.a+q.d*k)*24))}
const[a,z]=pt.split('/').map(Number);L=L.filter((_,i)=>i%z==a);const t=Date.now();let n=0;
for(const f of L){const o=path.join(out,String(f).padStart(5,'0')+'.jpg');if(sel=='todo'&&fs.existsSync(o))continue;const d=await p.evaluate(`cuadro(${f})`);fs.writeFileSync(o+'.tmp',Buffer.from(d.split(',')[1],'base64'));fs.renameSync(o+'.tmp',o);n++}
console.log('cuadros',n,'de',N,'seg/cuadro',((Date.now()-t)/1000/Math.max(n,1)).toFixed(2));await b.close();srv.close()})().catch(e=>{console.error(e);process.exit(1)})
