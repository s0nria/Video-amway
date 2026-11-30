// Render poster sapaan pagi & penutup malam: node VIDEO_3D/render_poster.js [kunci...]
// Data: poster_data.js (dijana oleh KALENDAR_PENULISAN/bina.py). Hasil: poster/<kunci>.jpg (1080x1350)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
global.window = {}; eval(fs.readFileSync(path.join(__dirname, 'poster_data.js'), 'utf8'));
const keys = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(window.POSTER);
const out = path.join(__dirname, '..', 'poster'); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  for (const k of keys) {
    await p.goto('file://' + path.join(__dirname, 'poster.html') + '?k=' + k);
    await p.waitForFunction(() => window.READY === true);
    await p.screenshot({ path: path.join(out, k + '.jpg'), type: 'jpeg', quality: 86 });
    console.log(k);
  }
  await b.close();
})();
