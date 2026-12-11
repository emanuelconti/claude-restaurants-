// Carousel slides from a voiced story (owner, 11 December 2026: carousels alternate with voiced Reels).
// Run voicestory.py with VS_PREVIEW=1 first (writes <cache>/vs_<name>/cfg.json), give each beat ONE caption,
// serve the cache folder, then: node voicestory_carousel.js <port> vs_<name>
// Writes still-1..N.png (one per beat, plus the end card); crop each to 1080x1350 at y=300 with ffmpeg.
const { chromium } = require('playwright');
const fs = require('fs');
const [,, port, dir] = process.argv;
const cfg = JSON.parse(fs.readFileSync(`${dir}/cfg.json`));
const ts = cfg.beats.map(b => +((b.t0 + b.t1) / 2 + 0.3).toFixed(2)).concat([+(cfg.endStart + 2.5).toFixed(2)]);
(async () => {
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] });
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on('pageerror', e => console.log('ERR', e.message));
  await p.goto(`http://localhost:${port}/voicestory3d.html?cfg=${dir}/cfg.json`, { waitUntil: 'networkidle' });
  await p.waitForFunction(() => window.ready === true, null, { timeout: 180000 });
  await p.evaluate(async () => { await document.fonts.load('850 112px Tight'); await document.fonts.load('800 46px Body'); });
  for (const [i, t] of ts.entries()) {
    await p.evaluate(t => window.render(t), t);
    if (i === ts.length - 1) await p.evaluate(() => { document.getElementById('fade').style.opacity = 0; const l = document.getElementById('logo'); if (!l.getAttribute('src')) l.style.display = 'none'; });
    await p.waitForTimeout(300);
    await p.screenshot({ path: `${dir}/still-${i + 1}.png` });
  }
  await b.close();
})();
