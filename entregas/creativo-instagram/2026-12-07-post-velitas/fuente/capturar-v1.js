// node fuente/capturar.js -> post-velitas-v1-lista.png
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto('file://'+path.resolve(__dirname,'post-v1-lista.html'));await p.waitForFunction(()=>document.body.dataset.listo);await p.waitForTimeout(200);
await p.locator('#p').screenshot({path:path.resolve(__dirname,'..','post-velitas-v1-lista.png')});await b.close();})();
