// Eksport setiap slaid carousel ke PNG 1080x1350.
// Guna (dari akar repo): node BENGKEL_ARTISTRY/CAROUSEL_KENING/render_carousel.js [ig|1x1|tiktok] [folder_output]
// ig = 1080x1350 (4:5) · 1x1 = 1080x1080 · tiktok = 1080x1920 (9:16, isi dalam safe zone TikTok)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const FMT = ['tiktok', '1x1'].includes(process.argv[2]) ? process.argv[2] : 'ig';
const OUT = path.resolve(process.argv[3] || path.join(__dirname, 'slaid_' + FMT));
const H = { ig: 1350, tiktok: 1920, '1x1': 1080 }[FMT];
const PORT = 8767;
(async () => {
  require('fs').mkdirSync(OUT, { recursive: true });
  const srv = spawn('python3', ['-m', 'http.server', String(PORT)], { cwd: ROOT, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1000));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: H } });
  await p.goto(`http://localhost:${PORT}/BENGKEL_ARTISTRY/CAROUSEL_KENING/carousel.html${{ ig: '', tiktok: '?fmt=tt', '1x1': '?fmt=sq' }[FMT]}`);
  await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  const slides = await p.$$('section.s');
  for (let i = 0; i < slides.length; i++) {
    await slides[i].screenshot({ path: path.join(OUT, `kening_${FMT}_${i + 1}.png`) });
  }
  console.log(`${slides.length} slaid -> ${OUT}`);
  await b.close(); srv.kill();
})();
