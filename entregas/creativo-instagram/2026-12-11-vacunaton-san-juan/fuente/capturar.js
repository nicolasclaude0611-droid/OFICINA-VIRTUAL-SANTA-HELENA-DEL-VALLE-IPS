// node fuente/capturar.js -> post, historia, historia-es-hoy y historia-ambas-sedes (variación C, verde pino)
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [k,n] of [['post','post'],['sj','historia'],['hoysj','historia-es-hoy'],['ambas','historia-ambas-sedes']]){
 await p.goto('file://'+path.resolve(__dirname,'piezas.html')+`?v=C&p=${k}`);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 await p.locator('#pz').screenshot({path:path.resolve(__dirname,'..',n+'.png')});}
await b.close();})();
