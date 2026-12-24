// node render.js v1.html outdir [fps] [t1,t2,...]  -> PNG telus setiap bingkai (atau masa tertentu sahaja)
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [,,page,out,fpsA,list]=process.argv;const fps=+(fpsA||30);fs.mkdirSync(out,{recursive:true});
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+path.resolve(page));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 const T=await p.evaluate(()=>T);
 const times=list?list.split(',').map(Number):[...Array(Math.round(T*fps)).keys()].map(i=>i/fps);
 for(let i=0;i<times.length;i++){await p.evaluate(t=>window.seek(t),times[i]);
  await p.screenshot({path:`${out}/${String(i).padStart(4,'0')}.png`,omitBackground:true});}
 await b.close();})();
