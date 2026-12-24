// node fuente/capturar-tarjeta.js -> tarjeta-A/B/C.png
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const v of ['A','B','C']){await p.goto('file://'+path.resolve(__dirname,'tarjeta.html')+`?v=${v}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#pz').screenshot({path:path.resolve(__dirname,'..',`tarjeta-${v}.png`)});}
await b.close();})();
