// node fuente/capturar-recordatorios.js -> recordatorios/historia-viernes-11.png y historia-sabado-12.png (variación A)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const out=path.resolve(__dirname,'..','recordatorios');fs.mkdirSync(out,{recursive:true});
for(const [k,n] of [['rec2','historia-viernes-11'],['hoy','historia-sabado-12']]){await p.goto('file://'+path.resolve(__dirname,'piezas.html')+'?v=A&p='+k);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#pz').screenshot({path:path.join(out,n+'.png')});}
await b.close();})();
