// node fuente/capturar-tarjeta-a.js -> tarjeta-A1..A4.png (letra i + mensaje i)
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=4;i++){await p.goto('file://'+path.resolve(__dirname,'tarjeta-a.html')+`?f=${i}&m=${i}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
 await p.locator('#pz').screenshot({path:path.resolve(__dirname,'..',`tarjeta-A${i}.png`)});}
await b.close();})();
