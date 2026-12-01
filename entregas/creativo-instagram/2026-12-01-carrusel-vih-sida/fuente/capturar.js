// node fuente/capturar.js -> lamina-01.png ... lamina-10.png
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(let i=1;i<=10;i++){await p.goto('file://'+path.resolve(__dirname,'carrusel.html')+'?l='+i);await p.waitForFunction(()=>document.body.dataset.listo);await p.waitForTimeout(150);
 await p.locator('#l').screenshot({path:path.resolve(__dirname,'..','lamina-'+String(i).padStart(2,'0')+'.png')});}
await b.close();})();
