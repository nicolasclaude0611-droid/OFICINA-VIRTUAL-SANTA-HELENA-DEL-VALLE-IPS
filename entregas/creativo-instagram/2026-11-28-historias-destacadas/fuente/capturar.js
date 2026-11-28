// node fuente/capturar.js [id]  -> PNG en <destacada>/<id>.png
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const f='file://'+path.resolve(__dirname,'historias.html');await p.goto(f);const ids=process.argv[2]?[process.argv[2]]:await p.evaluate(()=>window.IDS);
for(const id of ids){await p.goto(f+'?id='+id);await p.evaluate(()=>document.fonts.ready);await p.waitForFunction(()=>document.body.dataset.listo);await p.waitForTimeout(100);
 const dir=path.resolve(__dirname,'..',id.split('-')[0]);fs.mkdirSync(dir,{recursive:true});await p.locator('#h').screenshot({path:path.join(dir,id+'.png')});}
await b.close();})();
