// Render overlay.html (lutsinar) atas base.mp4 -> MP4 akhir 1080x1920, 30 fps, tanpa audio.
// VER=1 atau VER=2 -> part 1 / part 2.
// Guna (dari akar repo): node BENGKEL_ARTISTRY/VIDEO_MAKEUP_ALLYSON/render_overlay.js <base.mp4> <output.mp4> [saat]
//   SNAP=0,8,21,25 ... -> simpan bingkai semakan sahaja (snap_<t>.png dalam SNAPDIR)
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const [base, out = 'makeup_part.mp4', dur = '60.4'] = process.argv.slice(2);
const ROOT = path.resolve(__dirname, '../..');
const PORT = 8769;
(async () => {
  const FPS = 30, N = Math.round(FPS * Number(dur));
  const srv = spawn('python3', ['-m', 'http.server', String(PORT)], { cwd: ROOT, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1000));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(`http://localhost:${PORT}/BENGKEL_ARTISTRY/VIDEO_MAKEUP_ALLYSON/overlay.html${process.env.VER ? '?p=' + process.env.VER : ''}`);
  await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  const ffArgs = ['-y', '-i', path.resolve(base), '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'png', '-i', '-',
    '-filter_complex', '[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]', '-map', '[v]', '-t', String(dur),
    '-c:v', 'libx264', '-preset', 'medium', '-b:v', '8M', '-maxrate', '10M', '-bufsize', '16M', '-r', String(FPS), '-movflags', '+faststart'];
  if (process.env.SNAP) {
    for (const t of process.env.SNAP.split(',')) {
      await p.evaluate(t => renderAt(t), Number(t));
      const png = path.join(process.env.SNAPDIR || __dirname, `ov_${t}.png`);
      await p.screenshot({ path: png, omitBackground: true });
    }
    await b.close(); srv.kill(); return;
  }
  const ff = spawn('ffmpeg', [...ffArgs, path.resolve(out)], { stdio: ['pipe', 'ignore', 'ignore'] });
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => renderAt(t), i / FPS);
    const buf = await p.screenshot({ type: 'png', omitBackground: true });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 150 === 0) console.log(`bingkai ${i}/${N}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); srv.kill();
  console.log('siap:', path.resolve(out));
})();
