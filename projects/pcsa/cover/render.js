const { chromium } = require('playwright'); const path = require('path');
(async () => { const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
  for (const [v, w, h] of [['34', 1080, 1440], ['916', 1080, 1920]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: 1 });
    await p.goto('file://' + path.resolve(__dirname, 'cover.html') + '?v=' + v);
    await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(600);
    await p.screenshot({ path: path.resolve(__dirname, `cover_${v}.png`), clip: { x: 0, y: 0, width: w, height: h } }); }
  await b.close(); })();
