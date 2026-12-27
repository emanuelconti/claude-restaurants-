// drawkit: everything a drawn Reel is made of. A scene is a pure function of time that returns SVG,
// so any frame can be drawn alone, in any order, on any machine.
/* eslint-disable no-unused-vars */
const W = 1080, H = 1920;

// ---------- numbers and time ----------
const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
const lerp = (a, b, t) => a + (b - a) * t;
const inv = (a, b, x) => clamp((x - a) / ((b - a) || 1e-6));
const E = {
  lin: (t) => t, in2: (t) => t * t, out2: (t) => 1 - (1 - t) ** 2, io2: (t) => (t < 0.5 ? 2 * t * t : 1 - (2 - 2 * t) ** 2 / 2),
  in3: (t) => t ** 3, out3: (t) => 1 - (1 - t) ** 3, io3: (t) => (t < 0.5 ? 4 * t ** 3 : 1 - (2 - 2 * t) ** 3 / 2),
  out5: (t) => 1 - (1 - t) ** 5, in5: (t) => t ** 5, io5: (t) => (t < 0.5 ? 16 * t ** 5 : 1 - (2 - 2 * t) ** 5 / 2),
  back: (t) => 1 + 2.7 * (t - 1) ** 3 + 1.7 * (t - 1) ** 2,
  elastic: (t) => (t <= 0 ? 0 : t >= 1 ? 1 : 2 ** (-9 * t) * Math.sin((t * 8 - 0.75) * (2 * Math.PI) / 3) + 1),
  sine: (t) => 0.5 - Math.cos(Math.PI * t) / 2,
};
const tw = (t, a, b, e = 'io3') => E[e](inv(a, b, t));                       // 0 to 1 between second a and second b
function kf(t, ...k) {                                                        // [[time, value, ease of the way there], ...]
  if (t <= k[0][0]) return k[0][1];
  for (let i = 1; i < k.length; i++) if (t < k[i][0]) return lerp(k[i - 1][1], k[i][1], E[k[i][2] || 'io3'](inv(k[i - 1][0], k[i][0], t)));
  return k[k.length - 1][1];
}
const spring = (t, f = 2.4, d = 7) => (t <= 0 ? 0 : 1 - Math.exp(-d * t) * Math.cos(2 * Math.PI * f * t));
const pulse = (t, at, d = 0.4) => (t < at ? 0 : Math.exp(-(t - at) / d * 3));   // a hit that fades
const rnd = (s) => { let a = (s * 2654435761) >>> 0; return () => { a = (a + 0x6d2b79f5) >>> 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296; }; };
const h1 = (i, s = 0) => rnd(i * 7919 + s * 104729 + 17)();
const noise = (x, s = 0) => { const i = Math.floor(x), f = x - i; return lerp(h1(i, s), h1(i + 1, s), f * f * (3 - 2 * f)) * 2 - 1; };
const wob = (t, f = 1, s = 0) => 0.6 * noise(t * f, s) + 0.4 * noise(t * f * 2.13 + 9, s + 5);
const TAU = Math.PI * 2;

// ---------- colour ----------
const hex = (c) => { c = c.replace('#', ''); if (c.length === 3) c = [...c].map((x) => x + x).join(''); return [0, 2, 4].map((i) => parseInt(c.slice(i, i + 2), 16)); };
const mix = (a, b, t) => { const x = hex(a), y = hex(b); return '#' + x.map((v, i) => Math.round(Math.sqrt(lerp(v * v, y[i] * y[i], clamp(t)))).toString(16).padStart(2, '0')).join(''); };

// ---------- definitions of the frame being drawn ----------
let DEFS = [], UID = 0, BLURS = {};
const uid = () => 'u' + (UID++);
const stops = (s) => s.map((x, i) => (Array.isArray(x) ? x : [i / (s.length - 1), x])).map(([o, c, a = 1]) => `<stop offset="${o}" stop-color="${c}" stop-opacity="${a}"/>`).join('');
const lg = (s, x1 = 0, y1 = 0, x2 = 0, y2 = 1, px = false) => { const i = uid(); DEFS.push(`<linearGradient id="${i}" x1="${x1}" y1="${y1}" x2="${x2}" y2="${y2}"${px ? ' gradientUnits="userSpaceOnUse"' : ''}>${stops(s)}</linearGradient>`); return `url(#${i})`; };
const rg = (s, cx = 0.5, cy = 0.5, r = 0.5, px = false, fx = cx, fy = cy) => { const i = uid(); DEFS.push(`<radialGradient id="${i}" cx="${cx}" cy="${cy}" r="${r}" fx="${fx}" fy="${fy}"${px ? ' gradientUnits="userSpaceOnUse"' : ''}>${stops(s)}</radialGradient>`); return `url(#${i})`; };
const blur = (s) => { s = Math.round(s * 2) / 2; if (s <= 0) return ''; if (!BLURS[s]) { BLURS[s] = uid(); DEFS.push(`<filter id="${BLURS[s]}" x="-60%" y="-60%" width="220%" height="220%" color-interpolation-filters="sRGB"><feGaussianBlur stdDeviation="${s}"/></filter>`); } return `filter="url(#${BLURS[s]})"`; };
const clipTo = (d, inner) => { const i = uid(); DEFS.push(`<clipPath id="${i}"><path d="${d}"/></clipPath>`); return `<g clip-path="url(#${i})">${inner}</g>`; };
const maskBy = (m, inner) => { const i = uid(); DEFS.push(`<mask id="${i}" maskUnits="userSpaceOnUse" x="-2000" y="-2000" width="6000" height="6000">${m}</mask>`); return `<g mask="url(#${i})">${inner}</g>`; };

// ---------- shapes ----------
const f1 = (x) => Math.round(x * 10) / 10;
function S(p, closed = true, k = 1) {                                         // a smooth line through the points
  const n = p.length, at = (i) => (closed ? p[(i + n) % n] : p[clamp(i, 0, n - 1)]);
  let d = `M${f1(p[0][0])} ${f1(p[0][1])}`;
  for (let i = 0; i < (closed ? n : n - 1); i++) {
    const a = at(i - 1), b = at(i), c = at(i + 1), e = at(i + 2), s1 = (b[2] ?? k) / 6, s2 = (c[2] ?? k) / 6;   // a third number on a point: 0 is a corner
    d += `C${f1(b[0] + (c[0] - a[0]) * s1)} ${f1(b[1] + (c[1] - a[1]) * s1)} ${f1(c[0] - (e[0] - b[0]) * s2)} ${f1(c[1] - (e[1] - b[1]) * s2)} ${f1(c[0])} ${f1(c[1])}`;
  }
  return d + (closed ? 'Z' : '');
}
const sym = (p, cx = 0) => [...p, ...p.slice().reverse().filter((q) => Math.abs(q[0] - cx) > 0.01).map((q) => [2 * cx - q[0], q[1], ...(q.length > 2 ? [q[2]] : [])])];
const poly = (p, closed = true) => 'M' + p.map((q) => `${f1(q[0])} ${f1(q[1])}`).join('L') + (closed ? 'Z' : '');
const circ = (x, y, r, ry = r) => `M${f1(x - r)} ${f1(y)}a${f1(r)} ${f1(ry)} 0 1 0 ${f1(2 * r)} 0a${f1(r)} ${f1(ry)} 0 1 0 ${f1(-2 * r)} 0Z`;
const box = (x, y, w, h, r = 0) => { r = Math.min(r, w / 2, h / 2); return `M${f1(x + r)} ${f1(y)}h${f1(w - 2 * r)}a${r} ${r} 0 0 1 ${r} ${r}v${f1(h - 2 * r)}a${r} ${r} 0 0 1 ${-r} ${r}h${f1(-(w - 2 * r))}a${r} ${r} 0 0 1 ${-r} ${-r}v${f1(-(h - 2 * r))}a${r} ${r} 0 0 1 ${r} ${-r}Z`; };
const blob = (x, y, r, s = 1, w = 0.12, n = 9, t = 0) => S([...Array(n)].map((_, i) => { const a = i / n * TAU, q = r * (1 + w * (h1(i, s) * 2 - 1) + (t ? w * 0.6 * noise(t + i * 3.1, s) : 0)); return [x + Math.cos(a) * q, y + Math.sin(a) * q]; }));
function limb(x1, y1, r1, x2, y2, r2) {                                        // a round-ended bone, thicker at one end if wanted
  const a = Math.atan2(y2 - y1, x2 - x1), d = Math.hypot(x2 - x1, y2 - y1) || 1, q = Math.acos(clamp((r1 - r2) / d, -1, 1));
  const p = (x, y, r, g) => `${f1(x + Math.cos(g) * r)} ${f1(y + Math.sin(g) * r)}`;
  return `M${p(x1, y1, r1, a + q)}A${r1} ${r1} 0 ${q < Math.PI / 2 ? 1 : 1} 1 ${p(x1, y1, r1, a - q)}L${p(x2, y2, r2, a - q)}A${r2} ${r2} 0 0 1 ${p(x2, y2, r2, a + q)}Z`;
}
function tube(p, r) {                                                         // a soft tube along points; r may be a list
  const n = p.length, L = [], Rr = [];
  for (let i = 0; i < n; i++) { const a = p[Math.max(0, i - 1)], b = p[Math.min(n - 1, i + 1)], g = Math.atan2(b[1] - a[1], b[0] - a[0]) + Math.PI / 2, q = Array.isArray(r) ? r[i] : r; L.push([p[i][0] + Math.cos(g) * q, p[i][1] + Math.sin(g) * q]); Rr.unshift([p[i][0] - Math.cos(g) * q, p[i][1] - Math.sin(g) * q]); }
  return S([...L, ...Rr]);
}
const along = (p, u) => { const L = [0]; for (let i = 1; i < p.length; i++) L.push(L[i - 1] + Math.hypot(p[i][0] - p[i - 1][0], p[i][1] - p[i - 1][1])); const q = clamp(u) * L[L.length - 1]; let i = 1; while (i < L.length - 1 && L[i] < q) i++; const f = (q - L[i - 1]) / ((L[i] - L[i - 1]) || 1); return [lerp(p[i - 1][0], p[i][0], f), lerp(p[i - 1][1], p[i][1], f), Math.atan2(p[i][1] - p[i - 1][1], p[i][0] - p[i - 1][0])]; };
const curve = (p, m = 60) => { const out = []; for (let j = 0; j <= m; j++) { const u = j / m * (p.length - 1), i = Math.min(p.length - 2, Math.floor(u)), f = u - i, a = p[Math.max(0, i - 1)], b = p[i], c = p[i + 1], d = p[Math.min(p.length - 1, i + 2)]; out.push([0, 1].map((k) => 0.5 * (2 * b[k] + (c[k] - a[k]) * f + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * f * f + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * f ** 3))); } return out; };

// ---------- drawing ----------
const at = (a) => Object.entries(a).filter(([, v]) => v !== undefined && v !== null).map(([k, v]) => `${k.replace(/[A-Z]/g, (m) => '-' + m.toLowerCase())}="${v}"`).join(' ');
const P = (d, fill, a = {}) => `<path d="${d}" fill="${fill}" ${at(a)}/>`;
const L = (d, stroke, w, a = {}) => `<path d="${d}" fill="none" stroke="${stroke}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" ${at(a)}/>`;
const G = (inner, tr = '', a = {}) => `<g ${tr ? `transform="${tr}"` : ''} ${at(a)}>${inner}</g>`;
const T = (x, y, s = 1, r = 0, sy = s) => `translate(${f1(x)} ${f1(y)}) rotate(${f1(r * 10) / 10}) scale(${s.toFixed(4)} ${sy.toFixed(4)})`;
const op = (o, inner) => (o <= 0.003 ? '' : o >= 0.997 ? inner : `<g opacity="${o.toFixed(3)}">${inner}</g>`);
const soft = (d, c, b, o = 1, a = {}) => `<path d="${d}" fill="${c}" opacity="${o}" ${blur(b)} ${at(a)}/>`;
const glow = (x, y, r, c, o = 1) => `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${rg([[0, c, 1], [0.35, c, 0.45], [1, c, 0]])}" opacity="${o.toFixed(3)}"/>`;
// A body with volume: its colour, a shade that comes from one side and a light from the other, both inside its edge.
function solid(d, fill, o = {}) {
  const { sh = '#1b0f2b', so = 0.34, sx = -26, sy = -30, sw = 60, sb = 22, li = '#fff', lo = 0.5, lx = 14, ly = 16, lw = 26, lb = 11, inner = '', edge } = o;
  return P(d, fill) + clipTo(d, inner + (so ? L(d, sh, sw, { opacity: so, transform: `translate(${sx} ${sy})` }).replace('/>', ` ${blur(sb)}/>`) : '') + (lo ? L(d, li, lw, { opacity: lo, transform: `translate(${lx} ${ly})` }).replace('/>', ` ${blur(lb)}/>`) : '')) + (edge ? L(d, edge, 3, { opacity: 0.5 }) : '');
}
const bg = (stopsList, x1 = 0, y1 = 0, x2 = 0, y2 = 1) => `<rect x="-600" y="-600" width="${W + 1200}" height="${H + 1200}" fill="${lg(stopsList, x1, y1, x2, y2)}"/>`;
const vignette = (o = 0.5, c = '#000', cy = 0.48) => `<rect width="${W}" height="${H}" fill="${rg([[0, c, 0], [0.55, c, 0], [1, c, 1]], 0.5, cy, 0.78)}" opacity="${o}"/>`;
const cam = (x, y, z, r, inner) => G(inner, `translate(${W / 2} ${H / 2}) rotate(${r.toFixed(3)}) scale(${z.toFixed(4)}) translate(${f1(-x)} ${f1(-y)})`);
const img = (name, x, y, w, h, a = {}) => `<image href="${window.PICS[name]}" x="${f1(x)}" y="${f1(y)}" width="${f1(w)}" height="${f1(h)}" preserveAspectRatio="none" ${at(a)}/>`;
const grain = (name, o, blend = 'soft-light', x = 0, y = 0, z = 1) => `<image href="${window.PICS[name]}" x="${x}" y="${y}" width="${W * z}" height="${H * z}" preserveAspectRatio="xMidYMid slice" style="mix-blend-mode:${blend}" opacity="${o}"/>`;
const words = (s, x, y, size, o = {}) => { const { w = 700, fill = '#fff', anchor = 'middle', ls = -0.02, fo = 1, fam = 'IT', sd = 0.5 } = o; const a = `x="${f1(x)}" y="${f1(y)}" font-family="${fam}" font-size="${size}" font-weight="${w}" text-anchor="${anchor}" letter-spacing="${(ls * size).toFixed(2)}" style="font-variant-numeric:tabular-nums"`; return (sd ? `<text ${a} fill="#000" opacity="${sd * fo}" ${blur(16)}>${s}</text>` : '') + `<text ${a} fill="${fill}" opacity="${fo}">${s}</text>`; };
// Up to three words that matter: each comes in from below on the beat the voice says it.
const rise = (t, a, b, inner, dy = 60) => { const q = tw(t, a, a + 0.32, 'back'), z = 1 - tw(t, b - 0.2, b, 'in2'); return t < a || t > b ? '' : G(inner, `translate(0 ${f1((1 - q) * dy)})`, { opacity: (clamp((t - a) / 0.12) * z).toFixed(3) }); };
function drops(t, n, seed, o) { let s = ''; const r = rnd(seed); for (let i = 0; i < n; i++) s += o(t, i, r(), r(), r(), r()); return s; }

// ---------- the page ----------
window.render = (t) => {
  DEFS = []; UID = 0; BLURS = {};
  const body = window.SCENE(t, window.TIMES);
  document.getElementById('s').innerHTML = `<defs>${DEFS.join('')}</defs>${body}`;
};
