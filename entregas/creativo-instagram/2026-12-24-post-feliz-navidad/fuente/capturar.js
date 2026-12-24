// node fuente/capturar.js [img] [modo] -> post.png
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const img=process.argv[2]||'img/helenita-navidad.png',modo=process.argv[3]||'libre';
await p.goto('file://'+path.resolve(__dirname,'post.html')+`?img=${encodeURIComponent(img)}&modo=${modo}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.locator('#pz').screenshot({path:path.resolve(__dirname,'..',process.argv[4]||'post.png')});await b.close();})();
