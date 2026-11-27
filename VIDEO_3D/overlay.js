// Render lapisan grafik lutsinar (PNG) dari HTML berasaskan renderAt(t), untuk ditindih atas rakaman sebenar.
// Guna: node VIDEO_3D/overlay.js <fail.html> <saat> <folder_output>   (SNAP=1,5 untuk semak bingkai sahaja)
const {chromium}=require('playwright');const {spawn}=require('child_process');const path=require('path');const fs=require('fs');
const [file,dur,out]=process.argv.slice(2);const ROOT=path.resolve(__dirname,'..');
(async()=>{const FPS=30,N=Math.round(FPS*Number(dur));fs.mkdirSync(out,{recursive:true});
const srv=spawn('python3',['-m','http.server','8766'],{cwd:ROOT,stdio:'ignore'});await new Promise(r=>setTimeout(r,1000));
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
await p.goto(`http://localhost:8766/VIDEO_3D/${file}`);await p.waitForFunction(()=>window.READY===true,null,{timeout:60000});
const ts=process.env.SNAP?process.env.SNAP.split(',').map(Number):[...Array(N).keys()].map(i=>i/FPS);
for(let i=0;i<ts.length;i++){await p.evaluate(t=>renderAt(t),ts[i]);
 await p.screenshot({path:path.join(out,process.env.SNAP?`snap_${ts[i]}.png`:`f${String(i).padStart(4,'0')}.png`),omitBackground:true});}
await b.close();srv.kill();console.log('siap',ts.length);})();
