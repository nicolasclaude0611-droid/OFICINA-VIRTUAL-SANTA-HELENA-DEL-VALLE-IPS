// node fuente/capturar.js -> post-discapacidad.png y post-dia-del-medico.png
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [k,nm] of [[1,'post-discapacidad'],[2,'post-dia-del-medico']]){await p.goto('file://'+path.resolve(__dirname,'posts.html')+'?p='+k);await p.waitForFunction(()=>document.body.dataset.listo);await p.waitForTimeout(150);
 await p.locator('#p').screenshot({path:path.resolve(__dirname,'..',nm+'.png')});}
await b.close();})();
