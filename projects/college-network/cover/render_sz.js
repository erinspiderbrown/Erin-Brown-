const { chromium } = require('playwright');
(async () => { const [, , html, out, w, h] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage({ viewport: { width: +w, height: +h } });
  await p.goto('file://' + html); await p.waitForTimeout(500);
  await p.screenshot({ path: out, type: 'jpeg', quality: 95 }); await b.close(); })();
