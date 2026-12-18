// node fuente/capturar.js -> lamina-1..8.png (1080x1350)
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let n=1;n<=8;n++){await p.goto('file://'+path.resolve(__dirname,'carrusel.html')+`?n=${n}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
 await p.locator('#pz').screenshot({path:path.resolve(__dirname,'..',`lamina-${n}.png`)});}
await b.close();})();
