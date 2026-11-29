// node fuente/capturar-fondo.js -> fondo-navideno/ (fondo completo y capas, variación A, 1080x1920)
const {chromium}=require('playwright');const path=require('path');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
const out=n=>path.resolve(__dirname,'..','fondo-navideno',n);
await p.goto('file://'+path.resolve(__dirname,'piezas.html')+'?v=A&p=h1');await p.waitForTimeout(300);
const modo=async(m)=>p.evaluate((m)=>{const pz=document.getElementById('pz');const d=document.createElement('div');d.innerHTML=deco();const svg=d.firstElementChild;
 const kids=[...svg.children];const nieve=kids.slice(0,110);const adornos=kids.slice(110);
 if(m==='nieve') adornos.forEach(e=>e.remove()); if(m==='adornos') nieve.forEach(e=>e.remove()); if(m==='degradado') svg.remove();
 pz.innerHTML=d.innerHTML; pz.style.background=(m==='nieve'||m==='adornos')?'transparent':''; document.body.style.background=(m==='nieve'||m==='adornos')?'transparent':'';},m);
for(const [m,n,t] of [['todo','fondo-completo.png',false],['degradado','capa-1-degradado.png',false],['nieve','capa-2-nieve.png',true],['adornos','capa-3-esferas-estrellas.png',true]]){
 await modo(m);await p.locator('#pz').screenshot({path:out(n),omitBackground:t});
 await p.goto('file://'+path.resolve(__dirname,'piezas.html')+'?v=A&p=h1');await p.waitForTimeout(300);}
await b.close();})();
