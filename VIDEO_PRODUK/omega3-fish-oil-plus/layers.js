const {chromium}=require('playwright');const fs=require('fs');
const D=JSON.parse(fs.readFileSync('data.json'));const path=require('path');const R=path.resolve(__dirname,'../..');const F=R+'/VIDEO_3D/fonts',S=R+'/AMWAY_BRAND/STICKERS';
const css=`@font-face{font-family:Fredoka;font-weight:700;src:url(file://${F}/Fredoka-700.woff2)}
@font-face{font-family:Fredoka;font-weight:600;src:url(file://${F}/Fredoka-600.woff2)}
@font-face{font-family:Nunito;font-weight:800;src:url(file://${F}/Nunito-800.woff2)}
@font-face{font-family:Caveat;font-weight:700;src:url(file://${F}/Caveat-700.woff2)}
html,body{margin:0;width:1080px;height:1920px;background:transparent;overflow:hidden}
*{box-sizing:border-box}.a{position:absolute}
.card{background:#FBF9F4;border-radius:36px;box-shadow:0 10px 30px rgba(53,54,47,.25)}
.pill{display:inline-block;background:#556A4C;color:#FBF9F4;font:600 54px Fredoka;padding:12px 36px;border-radius:999px;box-shadow:0 6px 18px rgba(0,0,0,.2)}
.st{position:absolute;filter:drop-shadow(0 8px 14px rgba(0,0,0,.25))}
.k{color:#A3876A}.g{color:#556A4C}`;
const st=(n,x,y,w)=>`<img class="st" src="file://${S}/${n}.png" style="left:${x}px;top:${y}px;width:${w}px">`;
function hookBox(lines,top,size){return `<div class="a card" style="left:60px;width:880px;top:${top}px;padding:44px 40px;text-align:center;border:6px solid #556A4C">${lines.map((l,i)=>`<div style="font:700 ${size}px/1.08 Fredoka;color:${i==lines.length-1?'#556A4C':'#35362F'}">${l}</div>`).join('')}</div>`}
function L(v,k){
 if(k=='wm')return `<div class="a" style="right:150px;top:182px;background:rgba(251,249,244,.85);color:#556A4C;font:800 28px Nunito;padding:8px 20px;border-radius:999px">@empayarbiz_momyizz</div>`;
 if(k=='cover'){const words=v.cover;return `<img class="a" src="file://${process.cwd()}/bg/${v.id}_cover.jpg" style="left:0;top:0;width:1080px;height:1920px;object-fit:cover">
  <div class="a" style="inset:0;background:linear-gradient(180deg,rgba(53,54,47,.55) 0%,rgba(53,54,47,.1) 45%,rgba(53,54,47,0) 70%)"></div>
  <div class="a card" style="left:60px;width:880px;top:330px;padding:56px 44px;text-align:center;border:8px solid #A3876A;transform:rotate(-2deg)">
   <div style="font:700 112px/1.05 Fredoka;color:#35362F">${words}</div>
   ${v.coverSub?`<div style="font:700 64px Caveat;color:#556A4C;margin-top:12px">${v.coverSub}</div>`:''}</div>
  ${st('11-kartun-berdiri-penuh',600,960,330)}`+L(v,'wm');}
 if(k=='hook')return hookBox(v.hook,240,100)+st(v.hookSticker,90,1000,300);
 if(k=='prob')return `<div class="a" style="left:60px;top:240px"><span class="pill" style="background:#A65B4B">${v.probT}</span></div>
  ${v.prob.map((p,i)=>`<div class="a card" style="left:60px;width:880px;top:${360+i*150}px;padding:26px 34px;display:flex;align-items:center;gap:24px">
   <div style="flex:none;width:66px;height:66px;border-radius:50%;background:#A65B4B;color:#fff;font:700 48px/66px Fredoka;text-align:center">✕</div>
   <div style="font:800 52px/1.15 Nunito;color:#35362F">${p}</div></div>`).join('')}`+st('14-blazer-tutup-mulut',90,1000,300);
 if(k=='sol1'||k=='sol2'){const s=v.sol[k=='sol1'?0:1];return `<div class="a" style="left:60px;top:240px"><span class="pill">${v.solT}</span></div>
  <div class="a card" style="left:60px;width:880px;top:360px;padding:50px 40px;text-align:center;border:6px solid #7F9373">
   <div style="font:700 ${s[0].length>14?84:110}px/1.05 Fredoka;color:#556A4C">${s[0]}</div>
   <div style="font:800 56px/1.2 Nunito;color:#35362F;margin-top:14px">${s[1]}</div></div>`+(k=='sol2'?'':st('19-blazer-thumbs-up',90,1010,280));}
 if(k=='cta')return `<div class="a card" style="left:60px;width:880px;top:1120px;padding:34px 30px;text-align:center;border:7px solid #556A4C">
   <div style="font:600 60px Fredoka;color:#35362F">Nak dapatkan produk?</div>
   <div style="font:700 92px/1.05 Fredoka;color:#556A4C">Klik LINK di Bio</div></div>`+st('02-blazer-tunjuk-bawah',640,640,300);
 if(k=='disc')return `<div class="a" style="left:0;width:1080px;top:1392px;text-align:center"><span style="background:rgba(251,249,244,.9);color:#35362F;font:800 30px Nunito;padding:8px 22px;border-radius:999px">Perkongsian ilmu umum. Bukan nasihat perubatan.</span></div>`;
}
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 const only=process.argv[2];
 for(const v of D){ if(only&&v.id!=only)continue; fs.mkdirSync('L/'+v.id,{recursive:true});
  for(const k of ['wm','cover','hook','prob','sol1','sol2','cta','disc']){
   fs.writeFileSync('tmp.html',`<html><head><style>${css}</style></head><body>${L(v,k)}</body></html>`);await p.goto('file://'+process.cwd()+'/tmp.html');
   await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(80);
   await p.screenshot({path:`L/${v.id}/${k}.png`,omitBackground:k!='cover',type:'png'});}
 }await b.close();})();
