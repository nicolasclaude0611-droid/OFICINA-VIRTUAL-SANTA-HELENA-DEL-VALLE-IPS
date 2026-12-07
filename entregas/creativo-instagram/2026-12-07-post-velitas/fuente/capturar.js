// node fuente/capturar.js -> post-velitas.png (tarjeta de saludo)
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.resolve(__dirname,'post.html'));await p.waitForFunction(()=>document.body.dataset.listo);await p.waitForTimeout(200);
await p.locator('#p').screenshot({path:path.resolve(__dirname,'..','post-velitas.png')});await b.close();})();
