// node fuente/capturar-carrusel.js -> carrusel/lamina-1.png (post aprobado, copia), lamina-2.png, lamina-3.png (variación A)
const {chromium}=require('playwright');const path=require('path');const fs=require('fs');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
const out=path.resolve(__dirname,'..','carrusel');fs.mkdirSync(out,{recursive:true});fs.copyFileSync(path.resolve(__dirname,'..','A','post.png'),path.join(out,'lamina-1.png'));
for(const [k,n] of [['car2','lamina-2'],['car3','lamina-3']]){await p.goto('file://'+path.resolve(__dirname,'piezas.html')+'?v=A&p='+k);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#pz').screenshot({path:path.join(out,n+'.png')});}
await b.close();})();
