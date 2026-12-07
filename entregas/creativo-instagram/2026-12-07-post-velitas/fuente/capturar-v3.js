// node fuente/capturar-v3.js -> post-velitas-v3-A.png y post-velitas-v3-B.png
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const v of ['A','B']){await p.goto('file://'+path.resolve(__dirname,'post-v3.html')+'?v='+v);await p.waitForFunction(()=>document.body.dataset.listo);await p.waitForTimeout(200);
 await p.locator('#p').screenshot({path:path.resolve(__dirname,'..','post-velitas-v3-'+v+'.png')});}
await b.close();})();
