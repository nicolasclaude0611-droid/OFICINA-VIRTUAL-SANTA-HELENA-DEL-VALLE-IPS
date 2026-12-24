// node fuente/capturar-v4.js -> post-v4.png (con la línea de arriba) y post-v4-sin-linea.png
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
for(const [qs,n] of [['','post-v4'],['&sinlinea=1','post-v4-sin-linea']]){await p.goto('file://'+path.resolve(__dirname,'post-v4.html')+'?img=img/arbol-margarita.png'+qs);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#pz').screenshot({path:path.resolve(__dirname,'..',n+'.png')});}
await b.close();})();
