// Eksport setiap slaid carousel ke PNG 1080x1350.
// Guna (dari akar repo): node BENGKEL_ARTISTRY/CAROUSEL_KENING/render_carousel.js [ig|tiktok] [folder_output]
// ig = 1080x1350 (4:5) · tiktok = 1080x1920 (9:16, isi dalam safe zone TikTok)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const ROOT = path.resolve(__dirname, '../..');
const FMT = process.argv[2] === 'tiktok' ? 'tiktok' : 'ig';
const OUT = path.resolve(process.argv[3] || path.join(__dirname, FMT === 'tiktok' ? 'slaid_tiktok' : 'slaid_ig'));
const H = FMT === 'tiktok' ? 1920 : 1350;
const PORT = 8767;
(async () => {
  require('fs').mkdirSync(OUT, { recursive: true });
  const srv = spawn('python3', ['-m', 'http.server', String(PORT)], { cwd: ROOT, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1000));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: H } });
  await p.goto(`http://localhost:${PORT}/BENGKEL_ARTISTRY/CAROUSEL_KENING/carousel.html${FMT === 'tiktok' ? '?fmt=tt' : ''}`);
  await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  const slides = await p.$$('section.s');
  for (let i = 0; i < slides.length; i++) {
    await slides[i].screenshot({ path: path.join(OUT, `kening_${FMT}_${i + 1}.png`) });
  }
  console.log(`${slides.length} slaid -> ${OUT}`);
  await b.close(); srv.kill();
})();
