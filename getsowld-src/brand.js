// Renders the link preview and the icons as large PNGs; brand.py then encodes them into getsowld-site.
// From the repository root:
//   python3 -m http.server 8766 &                 (serves the repository root, as for poster.js)
//   node getsowld-src/brand.js /tmp/brand         (writes og.png, icon-full.png, icon-round.png and mark.svg)
//   python3 getsowld-src/brand.py /tmp/brand
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

// The Sowld mark in its blue, as in build.py (viewBox 0 0 100 90). Its drawn box is x 9.7 to 84.3, y 12.2 to 77.8.
const MARK = '<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1f6bff"/><stop offset="1" stop-color="#5a2df0"/></linearGradient></defs><g fill="none" stroke="url(#g)" stroke-width="10.5" stroke-linecap="round"><path d="M66 17.5H35a18.5 18.5 0 0 0 0 37h20"/><path d="M39 36h19a18 18 0 0 1 0 36H28"/></g><circle cx="79" cy="17.5" r="5.3" fill="#2a63ff"/><circle cx="15" cy="72.5" r="5.3" fill="#5a2df0"/>';
// The mark centred on a square. bg white, full bleed: iPhone home screen and Google (iOS rounds the corners, Google crops a circle).
// No bg: browser tab icon, on whatever colour the tab bar has.
function icon(bg, k) {
  const tx = (50 - 47 * k).toFixed(2), ty = (50 - 45 * k).toFixed(2);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">${bg ? `<rect width="100" height="100" fill="${bg}"/>` : ''}<g transform="translate(${tx} ${ty}) scale(${k})">${MARK}</g></svg>`;
}

(async () => {
  const out = process.argv[2];
  if (!out) { console.log('usage: node brand.js <outdir>'); process.exit(2); }
  fs.mkdirSync(out, { recursive: true });
  const base = process.env.BRAND_URL || 'http://localhost:8766/getsowld-src/og.html';
  const b = await chromium.launch();

  // Link preview, drawn at 2x and scaled down by brand.py for clean edges.
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, deviceScaleFactor: 2 });
  p.on('pageerror', (e) => console.log('pageerror', e.message));
  await p.goto(base);
  await p.waitForFunction(() => window.DONE === true, null, { timeout: 60000 });
  await p.screenshot({ path: path.join(out, 'og.png') });

  // Icons, drawn at 1024 px.
  const full = icon('#ffffff', 0.64), round = icon('', 1.2);
  fs.writeFileSync(path.join(out, 'mark.svg'), round);
  const q = await b.newPage({ viewport: { width: 1024, height: 1024 }, deviceScaleFactor: 1 });
  for (const [name, svg] of [['icon-full.png', full], ['icon-round.png', round]]) {
    await q.setContent(`<html><body style="margin:0;background:transparent">${svg.replace('<svg ', '<svg width="1024" height="1024" ')}</body></html>`);
    await q.screenshot({ path: path.join(out, name), omitBackground: true, clip: { x: 0, y: 0, width: 1024, height: 1024 } });
  }
  await b.close();
  console.log('written', fs.readdirSync(out).join(' '));
})();
