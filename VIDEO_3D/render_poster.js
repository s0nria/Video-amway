// Render poster sapaan pagi & penutup malam: node VIDEO_3D/render_poster.js [kunci...]
// Data: poster_data.js (dijana oleh KALENDAR_PENULISAN/bina.py). Hasil: poster/<kunci>-9x16.jpg (1080x1920, TikTok) & poster/<kunci>-ig.jpg (1080x1350, Instagram 4:5)
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
global.window = {}; eval(fs.readFileSync(path.join(__dirname, 'poster_data.js'), 'utf8'));
const keys = process.argv.slice(2).length ? process.argv.slice(2) : Object.keys(window.POSTER);
const out = path.join(__dirname, '..', 'poster'); fs.mkdirSync(out, { recursive: true });
(async () => {
  const b = await chromium.launch();
  for (const [suf, h, s] of [['-9x16', 1920, '&s=9x16'], ['-ig', 1350, '&s=ig']]) {   // 9:16 (TikTok) & 4:5 (Instagram, kad dalam grid 3:4)
    const p = await b.newPage({ viewport: { width: 1080, height: h } });
    for (const k of keys) {
      await p.goto('file://' + path.join(__dirname, 'poster.html') + '?k=' + k + s);
      await p.waitForFunction(() => window.READY === true);
      await p.screenshot({ path: path.join(out, k + suf + '.jpg'), type: 'jpeg', quality: 86 });
      console.log(k + suf);
    }
    await p.close();
  }
  await b.close();
})();
