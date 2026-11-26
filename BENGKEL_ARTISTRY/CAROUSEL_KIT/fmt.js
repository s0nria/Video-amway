// Format 3 saiz untuk carousel Momyizz. Reka sekali dalam 4:5 (1080x1350), kemudian:
// ?fmt=sq -> 1:1 (1080x1080) · ?fmt=tt -> TikTok 9:16 (1080x1920, kawasan selamat diukur 26 Nov 2026)
// Elemen latar penuh (gambar cover, lapisan gelap) diberi class 'bgfull' (lapisan gelap: 'bgfull ov').
const FMT=new URLSearchParams(location.search).get('fmt');
// Format 1:1 (?fmt=sq): reka letak 4:5 dikecilkan 0.8 dan diletak di tengah segi empat 1080x1080
if(FMT==='sq'){
 const K=.8,X=(1080-1080*K)/2,Y=0;
 document.querySelectorAll('section.s').forEach(sec=>{
  sec.style.height='1080px';
  const inner=document.createElement('div');
  inner.style.cssText=`position:absolute;left:0;top:0;width:1080px;height:1350px;transform-origin:0 0;transform:translate(${X}px,${Y}px) scale(${K})`;
  [...sec.children].filter(c=>!c.classList.contains('bgfull')).forEach(c=>inner.appendChild(c));
  sec.appendChild(inner);
  const img=sec.querySelector('img.bgfull');
  if(img){img.style.top='0';img.style.height='760px';img.style.objectPosition='50% 30%';}
  const ov=sec.querySelector('.ov');
  if(ov){ov.style.background='linear-gradient(180deg,rgba(45,32,85,0) 0%,rgba(45,32,85,0) 40%,rgba(60,42,110,.92) 58%,#4A3A7E 72%,#4A3A7E 100%)';}
 });
}
if(FMT==='tt'){
 // Kawasan selamat diukur dari screenshot TikTok sebenar (26 Nov 2026): x 60–890, y 420–1400.
 // TikTok besarkan ~0.89x, potong ~180 px atas, bar carian ~y 300–400, butang kanan x>900, titik/chip & panel caption dari ~y 1420.
 const K=.78,X=475-K*540,Y=420-K*52;
 document.querySelectorAll('section.s').forEach(sec=>{
  sec.style.height='1920px';
  const inner=document.createElement('div');
  inner.style.cssText=`position:absolute;left:0;top:0;width:1080px;height:1350px;transform-origin:0 0;transform:translate(${X}px,${Y}px) scale(${K})`;
  [...sec.children].filter(c=>!c.classList.contains('bgfull')).forEach(c=>inner.appendChild(c));
  sec.appendChild(inner);
  const img=sec.querySelector('img.bgfull');
  if(img){img.style.top='0';img.style.height='1240px';img.style.objectPosition='50% 38%';}
  inner.querySelectorAll('*').forEach(el=>{const f=parseFloat(getComputedStyle(el).fontSize);if(el.childElementCount===0&&f<26)el.style.fontSize='26px';});
  const ov=sec.querySelector('.ov');
  if(ov){ov.style.background='linear-gradient(180deg,rgba(45,32,85,.35) 0%,rgba(45,32,85,0) 10%,rgba(45,32,85,0) 40%,rgba(60,42,110,.92) 56%,#4A3A7E 70%,#4A3A7E 100%)';}
 });
}
Promise.all([...document.images].map(i=>i.decode().catch(()=>{}))).then(()=>document.fonts.ready).then(()=>{window.READY=true});
