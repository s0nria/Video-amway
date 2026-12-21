// Render poster carousel Omega-3: IG 1080x1350 + TikTok 1080x1440, semak ayat/kad dalam frame selamat
// (x 100–920, y 165–1060 / 1140). Guna: node render_semak.js  (perlu folder a/: fon + botol.png). Keluar 1 jika GAGAL.
const {chromium}=require('playwright');const fs=require('fs');
const N=['kenali-omega3','3-jenis-omega3','kandungan-produk','cara-amalan'];
(async()=>{fs.mkdirSync('out',{recursive:true});let gagal=0;const b=await chromium.launch();
 for(const [k,h,lim] of [['IG',1350,1060],['TikTok',1440,1140]]){const g=await b.newPage({viewport:{width:1080,height:h}});
  for(let i=0;i<N.length;i++){await g.goto(`file://${process.cwd()}/poster.html?n=${i}&h=${h}`);await g.evaluate(()=>document.fonts.ready);
   await g.evaluate(()=>Promise.all([...document.images].map(i=>i.decode())));await g.waitForTimeout(150);
   const q=await g.evaluate(()=>{let o=[9999,9999,0,0];const ad=r=>{if(r.width)o=[Math.min(o[0],r.left),Math.min(o[1],r.top),Math.max(o[2],r.right),Math.max(o[3],r.bottom)]};
    const R=document.createRange(),tw=document.createTreeWalker(document.getElementById('S'),4);while(tw.nextNode()){R.selectNodeContents(tw.currentNode);for(const r of R.getClientRects())ad(r)}
    document.querySelectorAll('#S .card,#S .pill,#S .next,#S .cta,#S .ck,#S .num,#S .stk').forEach(e=>ad(e.getBoundingClientRect()));
    const hit=(a,b)=>a.left<b.right-2&&b.left<a.right-2&&a.top<b.bottom-2&&b.top<a.bottom-2;let ov=[];
    document.querySelectorAll('#S .stk').forEach(st=>{const a=st.getBoundingClientRect();document.querySelectorAll('#S .card,#S .cta,#S .pill,#S .next,#S h1,#S .sub,#S .src,#S .foot,#S .ilus,#S img.botol').forEach(e=>{if(hit(a,e.getBoundingClientRect()))ov.push(e.className||e.tagName);});});
    return o.map(Math.round).concat([ov.join('|')])});
   const ok=!q[4]&&q[0]>=100&&q[1]>=165&&q[2]<=920&&q[3]<=lim;gagal+=!ok;console.log(k,i+1,ok?'LULUS':'GAGAL',q);
   await g.screenshot({path:`out/${k}-${String(i+1).padStart(2,'0')}-${N[i]}.png`});}}
 await b.close();process.exit(gagal?1:0);})();
