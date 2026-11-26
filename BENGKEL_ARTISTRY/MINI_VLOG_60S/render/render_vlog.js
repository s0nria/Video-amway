// Render mini vlog ke MP4 1080x1920, 30 fps, H.264 + voiceover AAC.
// Guna (dari akar repo):
//   node BENGKEL_ARTISTRY/MINI_VLOG_60S/render/render_vlog.js <audio.m4a> <output.mp4> [saat]
//   SNAP=2,14,33 node BENGKEL_ARTISTRY/MINI_VLOG_60S/render/render_vlog.js   # semak bingkai sahaja
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const path = require('path');
const [audio, out = 'vlog.mp4', dur = '60'] = process.argv.slice(2);
const ROOT = path.resolve(__dirname, '../../..');
const PORT = 8766;
(async () => {
  const FPS = 30, N = Math.round(FPS * Number(dur));
  const srv = spawn('python3', ['-m', 'http.server', String(PORT)], { cwd: ROOT, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 1000));
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  await p.goto(`http://localhost:${PORT}/BENGKEL_ARTISTRY/MINI_VLOG_60S/render/vlog.html`);
  await p.waitForFunction(() => window.READY === true, null, { timeout: 60000 });
  if (process.env.SNAP) {
    for (const t of process.env.SNAP.split(',')) {
      await p.evaluate(t => renderAt(t), Number(t));
      await p.screenshot({ path: path.join(process.env.SNAPDIR || __dirname, `snap_${t}.png`) });
    }
    await b.close(); srv.kill(); return;
  }
  const ff = spawn('ffmpeg', ['-y', '-f', 'image2pipe', '-framerate', String(FPS), '-c:v', 'mjpeg', '-i', '-',
    '-i', path.resolve(audio), '-map', '0:v', '-map', '1:a', '-t', String(dur),
    '-c:v', 'libx264', '-preset', 'medium', '-b:v', '8M', '-maxrate', '10M', '-bufsize', '24M', '-pix_fmt', 'yuv420p', '-r', String(FPS),
    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', path.resolve(out)], { stdio: ['pipe', 'ignore', 'ignore'] });
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => renderAt(t), i / FPS);
    const buf = await p.screenshot({ type: 'jpeg', quality: 92 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 300 === 0) console.log(`bingkai ${i}/${N}`);
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); srv.kill();
  console.log('siap:', path.resolve(out));
})();
