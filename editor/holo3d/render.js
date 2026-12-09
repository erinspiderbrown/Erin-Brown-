// usage: node render.js '{"scene":"orbit","w":1080,"h":1920,"dur":8}' out.mp4 [stillAt]
const { chromium } = require('playwright'); const { spawn } = require('child_process');
(async () => {
  const o = JSON.parse(process.argv[2]); const out = process.argv[3]; const still = process.argv[4];
  const b = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const p = await b.newPage({ viewport: { width: o.w, height: o.h } });
  p.on('console', m => { if (m.type() === 'error') console.error('page:', m.text()); }); p.on('pageerror', e => console.error('pageerr', e.message));
  await p.goto('http://127.0.0.1:8765/r3d/index.html'); await p.waitForFunction(() => window.init);
  await p.evaluate(o => window.init(o), o);
  const clip = { x: 0, y: 0, width: o.w, height: o.h };
  if (still) { for (const s of still.split(',')) { await p.evaluate(t => window.frame(t), +s); await p.screenshot({ path: out.replace('.png', '') + '_' + s + '.png', clip }); } await b.close(); return; }
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'png', '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'medium', '-pix_fmt', 'yuv420p',
    '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', out], { stdio: ['pipe', 'inherit', 'inherit'] });
  const N = Math.round(o.dur * 30); const t0 = Date.now();
  for (let i = 0; i < N; i++) {
    await p.evaluate(t => window.frame(t), i / 30);
    const buf = await p.screenshot({ type: 'png', clip }); if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0) console.error(o.scene, i, '/', N, ((Date.now() - t0) / (i + 1)).toFixed(0) + 'ms/f');
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r)); await b.close(); console.error('done', out);
})();
