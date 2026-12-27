// Draws the frames of a scene with Chromium.  node shoot.js <job.json>
// job: {scene, kit, fonts: {name: file}, pics: {name: file}, times, frames: [seconds...], out, scale, quality, workers}
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');
const { pathToFileURL } = require('url');
const job = JSON.parse(fs.readFileSync(process.argv[2]));
const url = (f) => pathToFileURL(path.resolve(f)).href;
const faces = Object.entries(job.fonts).map(([n, f]) => `@font-face{font-family:"${n}";src:url("${url(f)}");font-weight:100 900}`).join('');
const html = `<!doctype html><meta charset="utf-8"><style>${faces}html,body{margin:0;background:#000}svg{display:block}</style>
<svg id="s" xmlns="http://www.w3.org/2000/svg" width="1080" height="1920" viewBox="0 0 1080 1920"></svg>
${Object.keys(job.fonts).map((n) => `<span style="font-family:'${n}';position:absolute;top:-999px">a0</span>`).join('')}`;
(async () => {
  fs.mkdirSync(job.out, { recursive: true });
  const page0 = path.join(job.out, 'page.html');
  fs.writeFileSync(page0, html);
  const n = Math.min(job.workers || 4, job.frames.length), errs = [];
  await Promise.all([...Array(n)].map(async (_, w) => {
    const b = await chromium.launch({ args: ['--allow-file-access-from-files'] });
    const p = await b.newPage({ viewport: { width: 1080, height: 1920 }, deviceScaleFactor: job.scale || 1 });
    p.on('pageerror', (e) => errs.push(e.message)); p.on('console', (m) => m.type() === 'error' && errs.push(m.text()));
    await p.goto(url(page0));
    await p.evaluate(({ times, pics }) => { window.TIMES = times; window.PICS = pics; }, { times: job.times, pics: Object.fromEntries(Object.entries(job.pics || {}).map(([k, f]) => [k, url(f)])) });
    await p.addScriptTag({ path: job.kit });
    for (const s of [].concat(job.scene)) await p.addScriptTag({ path: s });
    await p.evaluate(async (pics) => { await document.fonts.ready; await Promise.all(pics.map((u) => { const i = new Image(); i.src = u; return i.decode(); })); }, Object.values(job.pics || {}).map(url));
    for (let k = w; k < job.frames.length; k += n) {
      try { await p.evaluate((t) => window.render(t), job.frames[k]); } catch (e) { errs.push(`t=${job.frames[k]}: ${e.message.split('\n').slice(0, 3).join(' ')}`); break; }
      await p.screenshot({ path: path.join(job.out, `f${String(k).padStart(5, '0')}.jpg`), type: 'jpeg', quality: job.quality || 95 });
    }
    await b.close();
  }));
  if (errs.length) { console.error([...new Set(errs)].slice(0, 8).join('\n')); process.exit(1); }
})();
