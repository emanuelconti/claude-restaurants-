/* The pictures behind the four clips of #models. They come out of the film's own scene, so this needs the private
   repository, and a folder where three is installed (npm i three@0.170):

     node getsowld-src/moves/render.cjs PRIVATE_REPO FOLDER_WITH_THREE OUT [slip tip deform break]
     python3 getsowld-src/moves/encode.py OUT

   One browser for each movement, side by side: about ten minutes on four processors. */
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path');
const [,, repo, deps, out, ...only] = process.argv, W = 1088, H = 1360, FPS = 30;
const film = path.resolve(repo, 'docs/sowld/video');
const where = (u) => u === '/src/moves.js' ? path.join(__dirname, 'scene.js') : u === '/src/body.js' ? path.resolve(repo, 'docs/sowld/site-next/stage/body.js')
  : u.startsWith('/node_modules/') ? path.join(path.resolve(deps), u) : path.join(film, u);
const PAGE = `<!doctype html><meta charset="utf-8"><style>
@font-face{font-family:"Jost";src:url(/fonts/jost.woff2) format("woff2");font-weight:100 900}
@font-face{font-family:"LB";src:url(/fonts/libre-baskerville.woff2) format("woff2");font-weight:400 700}
@font-face{font-family:"GM";src:url(/fonts/geist-mono.woff2) format("woff2");font-weight:400 600}
html,body{margin:0;overflow:hidden;background:#04070d}canvas{display:block;width:${W}px;height:${H}px}span{position:absolute;opacity:0}</style>
<script type="importmap">{"imports":{"three":"/node_modules/three/build/three.module.js","three/addons/":"/node_modules/three/examples/jsm/"}}</script>
<canvas id="gl"></canvas><span style="font-family:Jost">a</span><span style="font-family:LB">a</span><span style="font-family:GM">a</span>
<script type="module">
import * as THREE from 'three'; import { buildWorld } from '/src/world.js'; import { Post } from '/src/post.js';
const r = new THREE.WebGLRenderer({ canvas: document.getElementById('gl'), antialias: false, preserveDrawingBuffer: true, powerPreference: 'high-performance' });
r.setPixelRatio(1); r.setSize(${W}, ${H}, false); r.shadowMap.enabled = true; r.shadowMap.type = THREE.VSMShadowMap; r.shadowMap.autoUpdate = false;
r.toneMapping = THREE.AgXToneMapping; r.toneMappingExposure = 1;
const world = await buildWorld(r); world.camera.aspect = ${W} / ${H}; world.camera.updateProjectionMatrix();
const post = new Post(r, world.scene, world.camera, ${W}, ${H}), m = await import('/src/moves.js'); m.init(world, r, post);
window.plan = Object.fromEntries(Object.keys(m.MOVES).map((n) => [n, { dur: m.MOVES[n].dur, traces: m.TRACES[n] }]));
window.pic = (kind, n, q) => { m[kind](n, q); r.getContext().finish(); };
await document.fonts.ready; window.ready = true;
</script>`;
const TYPE = { '.js': 'text/javascript', '.woff2': 'font/woff2', '.css': 'text/css', '.json': 'application/json' };
(async () => {
  const srv = http.createServer((q, a) => { const u = decodeURIComponent(q.url.split('?')[0]);
    if (u === '/') return a.writeHead(200, { 'content-type': 'text/html' }).end(PAGE);
    fs.readFile(where(path.posix.normalize(u)), (e, d) => e ? a.writeHead(404).end() : a.writeHead(200, { 'content-type': TYPE[path.extname(u)] || 'application/octet-stream' }).end(d)); });
  await new Promise((ok) => srv.listen(0, '127.0.0.1', ok)); fs.mkdirSync(out, { recursive: true });
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--disable-gpu-sandbox'] });
  const one = async (name) => {
    const p = await b.newPage({ viewport: { width: W, height: H }, deviceScaleFactor: 1 }); p.on('pageerror', (e) => console.log('ERROR', name, e.message));
    await p.goto('http://127.0.0.1:' + srv.address().port + '/'); await p.waitForFunction(() => window.ready === true, null, { timeout: 120000 });
    const plan = await p.evaluate(() => window.plan); fs.writeFileSync(path.join(out, 'plan.json'), JSON.stringify(plan));
    const shot = async (file, kind, q) => { await p.evaluate((a) => window.pic(...a), [kind, name, q]); await p.screenshot({ path: path.join(out, file) }); }, { dur, traces } = plan[name];
    await shot(name + '-end.png', 'draw', { t: dur, K: 8 }); await shot(name + '-end-m.png', 'matte', { t: dur }); await shot(name + '-end-h.png', 'matte', { t: dur, who: 'hand' });
    for (const [i, [s]] of traces.entries()) { await shot(`${name}-t${i}.png`, 'draw', { s, K: 8 }); await shot(`${name}-t${i}-m.png`, 'matte', { s, also: name === 'deform' ? ['fingers'] : [] }); }
    for (let f = 0; !process.env.STILLS && f < Math.round(dur * FPS); f++) await shot(`${name}-${String(f).padStart(3, '0')}.png`, 'draw', { t: f / FPS, K: 3 });
    console.log(name, 'done'); await p.close(); };
  await Promise.all((only.length ? only : ['slip', 'tip', 'deform', 'break']).map(one)); await b.close(); srv.close();
})().catch((e) => { console.error(e); process.exit(1); });
