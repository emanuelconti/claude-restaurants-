// The four behaviours of getsowld.com (#models): slip, tip, deform, break. One fixed camera, the same hand from above.
// Objects, arm, light and studio are the film's (private repository, docs/sowld/video/src); what moves the objects is
// arithmetic (body.js, props.js), not keyframes. render.cjs runs this file inside that scene, encode.py does the rest.
import * as THREE from 'three';
import { makeCylinder, makeBox, makePouch, makeTile, makeDebris } from './props.js';
import { mulberry } from './tex.js';
import { keys, remap, clamp, lerp, sstep, minJerk, easeInOut } from './anim.js';
import { outline, loose, fall, foot } from './body.js';

const PI = Math.PI, G = 9.81, TIP = 0.167; // TIP: how far the fingertips reach along the tool
let W, P, robot, cam, TCP;
const o = {};
const PAPER = [1.6, 1.55, 1.45], RED = [2.6, 0.72, 0.48];
function leds(red) { const n = robot.ledMats.length; robot.setLeds((i) => i >= n - 2 && red > 0 ? PAPER.map((v, k) => lerp(v, RED[k], red)) : PAPER); }
function pads(fn, inten) { for (const f of robot.fingers) { if (fn) f.tax.update((u, v) => fn(u, v, f.side)); f.padMat.emissiveIntensity = fn ? inten : 0; } }
function hand(x, y, z, w, psi = 0) { robot.setQ(robot.solve(new THREE.Vector3(x, y, z), PI, psi)); robot.setGrip(w); }
function only(list) { for (const k of ['cyl', 'box', 'pouch', 'tile', 'shards', 'debris']) { const q = o[k].root || o[k].group || o[k].points; q.visible = list.includes(k); } }

// ---------------------------------------------------------------- slip: a light grip, and the box slides out
const SLIP = { at: [0, 0, 0.12], m: 0.14, top: 0.182 };
SLIP.path = (() => { // integrate once at 1/4800 s: hand lifts, the friction of the pads is a little less than the weight
  const dt = 1 / 4800, out = [], s = outline(0.088, 0.031, 0.031); s.hc = 0.044; s.k2 = (0.088 ** 2 + 0.062 ** 2) / 12; for (const p of s.pts) p[2] = 0.0012;
  const lift = (t) => minJerk(t / 0.85) * (SLIP.top - 0.044); let b = null, held = 0;
  for (let i = 0; i * dt < 3.2; i++) { const t = i * dt, h = 0.044 + lift(t), v = (lift(t + dt) - lift(t - dt)) / (2 * dt);
    if (!b && t > 0.60) { b = loose(s, h - 0.044, v, 0); b.z = 0; }
    if (b) fall(b, { m: SLIP.m, pull: 0.84 * SLIP.m * G, hand: h, off: 0.0044, rise: v }, dt);
    if (i % 20 === 0) { const f = b ? foot(b) : [h - 0.044, 0]; out.push({ t, h, y: f[0], z: f[1], a: b ? b.a : 0, gone: !!(b && b.gone), rel: b ? Math.max(0, h - 0.044 - f[0]) : 0 }); } }
  return out; })();
SLIP.exit = SLIP.path.find((p) => p.gone).t; SLIP.land = SLIP.path.find((p) => p.gone && p.y < 0.002)?.t || 1.3;
function slipAt(t) { const p = SLIP.path, i = clamp(t * 240, 0, p.length - 1.001), k = Math.floor(i), f = i - k, a = p[k], b = p[k + 1]; const q = {}; for (const n of ['h', 'y', 'z', 'a', 'rel']) q[n] = lerp(a[n], b[n], f); q.gone = b.gone; return q; }
function slip(s) {
  only(['box']); const p = slipAt(s), after = Math.max(0, s - SLIP.exit);
  hand(SLIP.at[0], p.h, SLIP.at[2], lerp(0.0618, 0.036, minJerk(after / 0.3)));
  o.box.root.position.set(SLIP.at[0], p.y, SLIP.at[2] + p.z); o.box.root.rotation.set(0, 0, 0); o.box.inner.rotation.set(p.a, 0, 0);
  const grip = p.gone ? 0 : sstep(0, 0.2, s + 0.2); leds(s > 0.62 ? Math.exp(-Math.max(0, s - SLIP.exit - 0.5) * 2.5) * sstep(0.62, 0.8, s) : 0);
  pads(grip > 0.02 ? (x, y) => Math.exp(-((x - 0.5) ** 2 * 5 + (y - 0.5 + p.rel * 14) ** 2 * 5)) * grip : null, 1.3);
}
// ---------------------------------------------------------------- tip: pushed near the top, past its balance
const TIPP = { at: [-0.068, 0, 0.12], y: 0.112, go: 0.42, tr: 1.5 };
function tip(s) {
  only(['cyl']); const c = o.cyl, R = c.R, px = TIPP.at[0] + R, thR = c.crit + 0.03;
  const push = (x) => 0.35 * x + 0.65 * x * x * x, rate = thR * (0.35 + 1.95) / (TIPP.tr - TIPP.go);
  const th = s < TIPP.go ? 0 : s < TIPP.tr ? thR * push((s - TIPP.go) / (TIPP.tr - TIPP.go)) : c.fall(thR, rate, s - TIPP.tr);
  const face = (a) => px - 2 * R * Math.cos(a) + (TIPP.y - 2 * R * Math.sin(a)) / Math.cos(a) * Math.sin(a);      // where the side of the cylinder is, at the height of the fingertip
  const w = 0.012, off = w / 2 + 0.011 + 0.007; let x = face(Math.min(th, thR)) - off;
  if (s < TIPP.go) x = lerp(face(0) - off - 0.05, face(0) - off, minJerk((s + 0.25) / (TIPP.go + 0.25)));
  else if (s > TIPP.tr) { const d = s - TIPP.tr, v = 0.16; x += v * 0.16 * (1 - Math.exp(-d / 0.16)); }              // the hand goes on a little, then stops
  hand(x, TIPP.y + TIP - TCP, TIPP.at[2], w);
  c.root.position.set(px, 0, TIPP.at[2]); c.root.rotation.y = PI / 2; c.tilt(th);
  leds(s > TIPP.tr ? Math.exp(-Math.max(0, s - TIPP.tr - 0.7) * 2.5) * sstep(0, 0.12, s - TIPP.tr) : 0); pads(null);
}
// ---------------------------------------------------------------- deform: squeezed, let go, squeezed again
const DEF = { at: [0, 0, 0.12], y: 0.078, K: [{ t: 0, w: 0.104 }, { t: 0.35, w: 0.086 }, { t: 1.15, w: 0.046, ease: easeInOut }, { t: 1.5, w: 0.046 }, { t: 1.95, w: 0.083 }, { t: 2.15, w: 0.083 }, { t: 2.95, w: 0.040, ease: easeInOut }] };
function deform(s) {
  only(['pouch']); const w = keys(DEF.K, s, 'w'), dent = s > 1.15 ? 0.5 * sstep(1.5, 1.95, s) : 0; hand(DEF.at[0], DEF.y, DEF.at[2], w);
  const free = 1 - 0.10 * dent, sq = Math.min(free, w / 0.086); o.pouch.root.position.set(...DEF.at); o.pouch.root.rotation.y = 0;
  o.pouch.deform({ s: sq, y: DEF.y, wr: 0.75, dent }); const F = clamp((1 - sq) / 0.5), on = w < 0.0865;
  leds(sstep(0.35, 1, F)); pads(on && F > 0.02 ? (x, y) => Math.exp(-((x - 0.5) ** 2 * 3 + (y - 0.55) ** 2 * 3)) * F * (0.85 + 0.15 * Math.sin(x * 20 + y * 17)) : null, 1.4);
}
// ---------------------------------------------------------------- break: let go, and it does not survive the table
const BRK = { at: [0, 0.252, 0.12], rel: 0.35, yaw: 1.2 };
function tileAt(s) { const d = Math.max(0, s - BRK.rel); return { c: new THREE.Vector3(BRK.at[0], BRK.at[1] - 0.045 - 0.5 * G * d * d, BRK.at[2]), q: new THREE.Quaternion().setFromEuler(new THREE.Euler(0.9 * d, BRK.yaw, 0, 'YXZ')) }; }
function low(st) { let m = 1; for (const y of [-0.06, 0.06]) for (const z of [-0.06, 0.06]) m = Math.min(m, st.c.y + new THREE.Vector3(0, y, z).applyQuaternion(st.q).y); return m; }
function brkInit() { let a = BRK.rel, b = BRK.rel + 0.5; for (let i = 0; i < 40; i++) { const m = (a + b) / 2; if (low(tileAt(m)) > 0) a = m; else b = m; } BRK.hit = a; }
function shards(tile, impact, dt) {
  const rnd = mulberry(101), X = new THREE.Vector3(), up = new THREE.Vector3(), a = new THREE.Quaternion(), b = new THREE.Quaternion(), h = 1 / 960, H0 = 0.0043;
  for (const s of tile.shards) {
    const r = [0, 0, 0, 0, 0, 0].map(rnd), p = s.local.clone().applyQuaternion(impact.q).add(impact.p), q = impact.q.clone();
    const near = Math.max(0, 1 - s.dist / 0.11), side = s.local.clone(); side.x = 0; side.y = 0; side.applyQuaternion(impact.q).normalize();
    const nrm = new THREE.Vector3(1, 0, 0).applyQuaternion(impact.q), lean = r[2] < 0.42 ? -1 : 1;                      // the pieces fall to either side of the plane of the tile
    const v = side.multiplyScalar((0.10 + 0.42 * near) * (0.5 + r[0])).addScaledVector(nrm, lean * (0.10 + 0.30 * near + 0.16 * r[3])); v.y = (0.10 + 0.95 * near * near) * (0.4 + r[1]) - 0.35 * (1 - near);
    const w = new THREE.Vector3().crossVectors(new THREE.Vector3(0, 1, 0), nrm).multiplyScalar(lean * (3 + 9 * near * r[4])).add(new THREE.Vector3(r[4] - 0.5, r[5] - 0.5, r[3] - 0.5).multiplyScalar(7 * near));
    let hit = 0; for (let t = 0; t < dt; t += h) {
      v.y -= G * h; p.addScaledVector(v, h); const wl = w.length(); if (wl > 1e-5) { a.setFromAxisAngle(X.copy(w).divideScalar(wl), wl * h); q.premultiply(a); }
      X.set(1, 0, 0).applyQuaternion(q); const reach = s.rr * 0.62 * Math.sqrt(Math.max(0, 1 - X.y * X.y)), floor = H0 + reach;          // how low its edge hangs while it is not flat yet
      if (p.y < floor) { p.y = floor; if (v.y < 0) { v.y = hit ? 0 : -v.y * 0.14; v.x *= 0.7; v.z *= 0.7; w.multiplyScalar(0.6); hit++; } }
      if (hit) { const hs = Math.hypot(v.x, v.z), dec = Math.min(hs, 3.2 * h); if (hs > 1e-6) { v.x -= v.x / hs * dec; v.z -= v.z / hs * dec; } w.multiplyScalar(1 - 9 * h);
        up.set(0, Math.sign(X.y) || 1, 0); b.setFromUnitVectors(X, up).multiply(q); q.slerp(b, Math.min(1, 11 * h)); } }
    s.mesh.position.copy(p); s.mesh.quaternion.copy(q);
  }
}
function brk(s) {
  const gone = s >= BRK.hit; only(gone ? ['shards', 'debris'] : ['tile']); const open = minJerk((s - BRK.rel + 0.02) / 0.14);
  hand(BRK.at[0], BRK.at[1] + 0.012 * minJerk((s - BRK.rel - 0.05) / 0.5), BRK.at[2], lerp(0.0084, 0.034, open), BRK.yaw);
  if (!gone) { const st = tileAt(s); o.tile.root.position.copy(st.c); o.tile.root.quaternion.copy(st.q); }
  else { const st = tileAt(BRK.hit); shards(o.tile, { p: st.c, q: st.q }, s - BRK.hit); o.debris.update(st.c, s - BRK.hit); }
  leds(gone ? Math.exp(-Math.max(0, s - BRK.hit - 0.6) * 2.2) : 0);
  pads(s < BRK.rel ? (x, y) => Math.exp(-((x - 0.5) ** 2 * 4 + (y - 0.62) ** 2 * 6)) * 0.55 : null, 1.1);
}

// slow: [clip second, speed of the movement]; dur: seconds of the clip, which ends at rest
export const MOVES = {
  slip: { at: slip, slow: [[0, 1], [0.5, 1], [0.75, 0.36], [1.8, 0.36], [2.05, 0.7], [2.4, 1]], dur: 3.1 },
  tip: { at: tip, slow: [[0, 1], [1.25, 1], [1.45, 0.4], [2.75, 0.4], [3.0, 1]], dur: 3.3 },
  deform: { at: deform, slow: [[0, 1]], dur: 3.5 },
  break: { at: brk, slow: [[0, 1], [0.3, 1], [0.4, 0.32], [0.9, 0.32], [1.0, 0.2], [2.5, 0.2], [2.9, 1]], dur: 3.3 },
};
// what the still keeps of the movement: second of the movement, how strong.
export const TRACES = {
  slip: [[0.74, 0.34], [0.90, 0.40], [0.985, 0.48], [1.03, 0.58]],
  tip: [[0.3, 0.26], [1.28, 0.3], [1.62, 0.36], [1.74, 0.42], [1.80, 0.5]],
  deform: [[0, 0.55]],
  break: [[0.2, 0.3], [0.44, 0.36], [0.49, 0.46]],
};
// azimuth, height and distance around the point looked at, lens
export const CAM = { az: 0.26, h: 0.330, r: 1.02, mm: 102, look: [0.0, 0.124, 0.12] };
export function init(world, renderer, post) {
  W = world; P = post; robot = world.robot; cam = world.camera; robot.root.updateMatrixWorld(true); TCP = robot.tcp.position.y;
  o.cyl = makeCylinder(); o.box = makeBox(); o.pouch = makePouch(); o.tile = makeTile(); o.debris = makeDebris(); o.shards = { group: o.tile.group };
  const J = robot.J; for (const g of [robot.root, J.j1 || J[0], J.j2 || J[1]]) for (const q of [...g.children]) if (q.isMesh) q.visible = false;
  W.scene.add(o.cyl.root, o.box.root, o.pouch.root, o.tile.root, o.tile.group, o.debris.points); brkInit();
  const L = W.lights; L.key.intensity = 10; L.key.position.set(-1.1, 1.0, 1.9); L.key.target.position.set(0, 0.1, 0.12); L.ring.intensity = 6.5; L.rim.intensity = 1.6; L.rim2.intensity = 1.1;
}
function camera(c) { const l = c.look; cam.position.set(l[0] + Math.sin(c.az) * c.r, c.h, l[2] + Math.cos(c.az) * c.r); cam.lookAt(l[0], l[1], l[2]); cam.setFocalLength(c.mm); cam.updateProjectionMatrix(); }
/* one picture of a move at second t of its clip (or at second s of the movement itself) */
export function draw(name, { t = null, s = null, K = 4, fps = 30, c = {}, seed = 1, dof = 0, ao = 1, shutter = 0.5 }) {
  const m = MOVES[name], C = { ...CAM, ...(m.cam || {}), ...c }; camera(C); W.bg.visible = true; W.frame.visible = C.frame ?? false;
  const time = (x) => s != null ? s : remap(m.slow, x); const px = P.H / 1080;
  const focus = new THREE.Vector3(C.look[0], 0.1, C.look[2] + 0.02).sub(cam.position).dot(cam.getWorldDirection(new THREE.Vector3()));
  P.render({ K, setSub: (i, KK) => m.at(time(i < 0 || s != null ? (t ?? 0) : Math.max(0, t + ((i + 0.5) / KK - 0.5) * shutter / fps))),
    dof: dof ? { focus, k: 9 * px * dof, max: 15 * px } : null, bloom: 0.2, ao, grade: { seed, grain: C.grain ?? 0, vig: 0.6, ca: 0 } });
}
/* the object alone, white on black, as the camera sees it: for the traces left on the still */
export function matte(name, { t = null, s = null, c = {}, also = [], who = 'object' }) {
  const m = MOVES[name]; if (s == null) s = remap(m.slow, t); const C = { ...CAM, ...(m.cam || {}), ...c }; camera(C); m.at(s);
  const keep = new Set(); for (const k of ['cyl', 'box', 'pouch', 'tile', 'shards']) (o[k].root || o[k].group).traverse((x) => keep.add(x)); if (also.includes('fingers')) for (const f of robot.fingers) f.group.traverse((x) => keep.add(x));
  if (who === 'hand') { keep.clear(); robot.root.traverse((x) => keep.add(x)); }
  const was = [], on = new THREE.MeshBasicMaterial({ color: 0xffffff, side: THREE.DoubleSide, fog: false, toneMapped: false }), off = new THREE.MeshBasicMaterial({ color: 0, fog: false, toneMapped: false });
  W.scene.traverse((x) => { if (x.isMesh) { was.push([x, x.material, x.visible]); if (x.material.transparent) x.visible = false; x.material = keep.has(x) ? on : off; } else if (x.isPoints || x.isSprite) { was.push([x, x.material, x.visible]); x.visible = false; } });
  const bgc = W.scene.background, f = W.scene.fog; W.scene.background = new THREE.Color(0); W.scene.fog = null; const r = P.r, tm = r.toneMapping; r.toneMapping = THREE.NoToneMapping;
  r.setRenderTarget(null); r.clear(); r.render(W.scene, cam); r.toneMapping = tm; W.scene.background = bgc; W.scene.fog = f; for (const [x, mat, v] of was) { x.material = mat; x.visible = v; }
}
