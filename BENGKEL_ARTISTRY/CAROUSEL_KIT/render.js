// Eksport slaid carousel ke PNG dalam 3 saiz.
// Guna (dari akar repo): node BENGKEL_ARTISTRY/CAROUSEL_KIT/render.js <folder_carousel> <awalan> [ig|1x1|tiktok|all]
// Contoh: node BENGKEL_ARTISTRY/CAROUSEL_KIT/render.js BENGKEL_ARTISTRY/CAROUSEL_TON_KULIT tonkulit all
// Hasil: <folder>/slaid_<saiz>/<awalan>_<saiz>_<n>.png  (ig = 4:5 1080x1350 · 1x1 = 1080x1080 · tiktok = 1080x1920)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const fs = require('fs');
const ROOT = path.resolve(__dirname, '../..');
const [dirArg, prefix = 'slaid', which = 'all'] = process.argv.slice(2);
const DIR = path.resolve(dirArg);
const REL = path.relative(ROOT, DIR).split(path.sep).join('/');
const FMTS = which === 'all' ? ['1x1', 'ig', 'tiktok'] : [which];
const H = { ig: 1350, tiktok: 1920, '1x1': 1080 };
const Q = { ig: '', tiktok: '?fmt=tt', '1x1': '?fmt=sq' };
const PORT = 8768;
(async () => {
  const srv = spawn('python3', ['-m', 'http.server', String(PORT)], { cwd: ROOT, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1000));
  const b = await chromium.launch();
  for (const f of FMTS) {
    const out = path.join(DIR, 'slaid_' + f);
    fs.mkdirSync(out, { recursive: true });
    const p = await b.newPage({ viewport: { width: 1080, height: H[f] } });
    await p.goto(`http://localhost:${PORT}/${REL}/carousel.html${Q[f]}`);
    await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
    const slides = await p.$$('section.s');
    for (let i = 0; i < slides.length; i++) {
      await slides[i].screenshot({ path: path.join(out, `${prefix}_${f}_${i + 1}.png`) });
    }
    console.log(`${f}: ${slides.length} slaid -> ${out}`);
    await p.close();
  }
  await b.close();
  srv.kill();
})();
