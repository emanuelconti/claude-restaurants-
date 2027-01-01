// A salon, foam, a sleepy nerve under the skin, and hands.
/* eslint-disable no-undef, no-unused-vars */
const GOLD = ['#FFF3B8', '#FFC93A', '#E08A12', '#7A3F06'], UNIF = '#2E2B4F', PINK = '#E0267F';

// Foam on a head: many small spheres that breathe. grow 0 to 1.
function foam(t, o = {}) {
  const { grow = 1, seed = 4 } = o; let back = '', front = '';
  for (let i = 0; i < 62; i++) { const a = Math.PI * (1.06 + 0.88 * h1(i, seed)) , r = 214 + 116 * h1(i, seed + 1) ** 0.8, x = Math.cos(a) * r * 1.12, y = Math.sin(a) * r * 1.16 - 30, q = (40 + 52 * h1(i, seed + 2)) * grow * (1 + 0.05 * Math.sin(t * 3 + i)); back += puff(x, y, q, 1, ['#FFFFFF', '#F2FBFF', '#BFDDF2']); }
  for (let i = 0; i < 26; i++) { const u = i / 25, a = Math.PI * (1.04 + 0.92 * u), x = Math.cos(a) * 236, y = Math.sin(a) * 226 - 6 + 10 * Math.sin(i * 2), q = (30 + 26 * h1(i, seed + 5)) * grow * (1 + 0.06 * Math.sin(t * 3.4 + i * 2)); front += puff(x, y, q, 1, ['#FFFFFF', '#F4FCFF', '#C6E2F4']); }
  return back + front;
}
const suds = (t, n = 16, seed = 3) => drops(t, n, seed, (tt, i, a, b, c, d) => { const u = (tt * (0.1 + 0.1 * c) + b) % 1, r = 16 + 46 * d, x = 1080 * a + 40 * Math.sin(tt + i), y = 1980 - 2100 * u; return G(P(circ(0, 0, r), rg([[0, '#FFFFFF', 0.04], [0.7, '#FFFFFF', 0.12], [0.92, '#FFFFFF', 0.6], [1, '#E6D9FF', 0.8]])) + P(S([[-r * 0.62, -r * 0.16], [-r * 0.4, -r * 0.62], [-r * 0.08, -r * 0.72], [-r * 0.34, -r * 0.4]]), '#fff', { opacity: 0.95 }) + P(circ(r * 0.4, r * 0.44, r * 0.1), '#fff'), T(x, y)); });

// A hand that comes from above into the hair, fingers spread and moving. side -1 is the left.
function washHand(t, side, o = {}) {
  const { k = SKINS.brown, sleeve = UNIF, rate = 1.6, ph = 0, press = 1 } = o, look = { sh: k.dark, so: 0.45, sx: -8, sy: -14, sw: 30, sb: 11, lo: 0.5, lw: 12, lb: 5 }, f = lg([k.lite, k.base, mix(k.base, k.deep, 0.4)], 0, 0, 0.4, 1), m = Math.sin(t * rate * TAU + ph);
  const finger = (i) => { const a = (62 + i * 22 + 5 * m * (1 - i * 0.2)) / 57.3, x0 = -52 + i * 38, y0 = 84 - Math.abs(i - 1.5) * 8, l = 128 - Math.abs(i - 1.4) * 14, x1 = x0 + Math.cos(a) * l * 0.55, y1 = y0 + Math.sin(a) * l * 0.55, x2 = x1 + Math.cos(a + 0.34) * l * 0.5, y2 = y1 + Math.sin(a + 0.34) * l * 0.5; return solid(limb(x1, y1, 24, x2, y2, 19), f, look) + solid(limb(x0, y0, 28, x1, y1, 24), f, look) + P(circ(x2 + 3, y2 + 6, 11, 12), mix(k.lite, '#FFC4C4', 0.5), { opacity: 0.8 }); };
  const inner = solid(limb(-150, -560, 92, -14, -50, 60), f, look) + solid(S([[-330, -900, 0.3], [-20, -930, 0.3], [40, -430, 0.5], [-60, -372], [-196, -396, 0.5]]), lg([mix(sleeve, '#ffffff', 0.28), sleeve, mix(sleeve, '#000010', 0.4)]), { so: 0.4, sw: 50, sb: 18, li: '#B9B4FF', lo: 0.4 }) + L('M-190 -412Q-70 -360 36 -440', mix(sleeve, '#ffffff', 0.35), 22) + finger(3) + finger(2) + finger(1) + finger(0) + solid(S([[-86, -70], [28, -76], [88, 0], [92, 78], [20, 110], [-64, 92], [-92, 20]]), f, look) + solid(limb(-62, 10, 32, -104, 108 + 6 * m, 23), f, look);
  return G(inner, `translate(${f1(m * 13 * press)} ${f1(Math.cos(t * rate * TAU + ph) * 9 * press)}) scale(${side} 1)`);
}
// An open hand that points to the right, and a whole arm: shoulder, elbow, hand. side flips the thumb.
function openHand(t, k, m = 0, side = 1) { const look = { sh: k.dark, so: 0.45, sx: -8, sy: -14, sw: 30, sb: 11, lo: 0.5, lw: 12, lb: 5 }, f = lg([k.lite, k.base], 0, 0, 0, 1); return G(solid(limb(34, 52, 32, 112 + 4 * m, 122, 24), f, look) + [0, 1, 2, 3].map((i) => solid(limb(96, -66 + i * 40, 26, 214 + 20 * Math.sin((i + 0.6) * 1.3) + 9 * m * (i % 2 ? 1 : -1), -92 + i * 50 + 8 * m, 21), f, look)).join('') + solid(S([[-40, -56], [60, -88], [122, -66], [132, 20], [96, 82], [10, 76], [-46, 56]]), f, look), `scale(1 ${side})`); }
function arm3(t, p, o = {}) {
  const { k = SKINS.brown, sleeve = null, side = 1, rate = 1.6, ph = 0, r = [82, 64, 46], turn = 0, z = 0.9 } = o, m = Math.sin(t * rate * TAU + ph), look = { sh: sleeve ? '#000010' : k.dark, so: 0.45, sx: -14, sy: -16, sw: 40, sb: 15, lo: 0.5, lw: 16, lb: 7 }, [a, b, c0] = p, c = [c0[0] + 11 * m, c0[1] + 8 * Math.cos(t * rate * TAU + ph)], g = Math.atan2(c[1] - b[1], c[0] - b[0]) * 57.3, skinF = lg([k.lite, k.base]);
  return solid(limb(a[0], a[1], r[0], b[0], b[1], r[1]), sleeve ? lg([mix(sleeve, '#ffffff', 0.25), sleeve]) : skinF, look) + solid(limb(b[0], b[1], r[1] * 0.94, c[0], c[1], r[2]), skinF, { ...look, sh: k.dark }) + (sleeve ? solid(limb(b[0], b[1], r[1], lerp(b[0], c[0], 0.3), lerp(b[1], c[1], 0.3), r[1] * 0.96), lg([mix(sleeve, '#ffffff', 0.25), sleeve]), look) : '') + G(openHand(t, k, m, side), T(c[0], c[1], z, g + turn));
}
// The client: eyes closed, smile, foam, the white basin under her neck.
function client(t, o = {}) {
  const { bliss = 1, foamy = 1, k = SKINS.tan, face = {} } = o;
  const basin = solid(S(sym([[0, 250], [240, 236], [420, 190], [560, 220], [590, 330], [500, 520], [260, 640], [0, 660]])), lg(['#FFFFFF', '#EAF2F8', '#B7CBDD']), { sh: '#3E6A8E', so: 0.45, sw: 70, sb: 26, lo: 1 }) + solid(S(sym([[0, 300], [150, 292], [214, 330], [170, 420], [0, 452]])), lg(['#C3D7E6', '#8FB0C8']), { sh: '#2F5F86', so: 0.5, sw: 30, sb: 12, lo: 0 });
  const towel = solid(S(sym([[0, 420, 0.4], [170, 396], [330, 470], [520, 600], [640, 900], [660, 1400, 0]])), lg(['#FF9CC6', '#EE5C9E', '#B62C74']), { sh: '#5E0E3C', so: 0.45, sw: 80, sb: 30, lo: 0.6, inner: [0, 1, 2, 3].map((i) => L(`M${-620 + i * 20} ${620 + i * 92}Q0 ${760 + i * 96} ${620 - i * 20} ${620 + i * 92}`, '#fff', 8, { opacity: 0.16 })).join('') });
  return basin + head(t, { skin: k, ink: '#3A1E16', open: 0, lashes: 1, rings: 1, blush: 0.55 + 0.35 * bliss, br: 0.5 * bliss, tilt: -0.2, m: { w: 64, o: 0, smile: 0.2 + 1.0 * bliss }, ...face }) + towel + (foamy ? foam(t) : '');
}
function tiles(t, c = ['#36C7CF', '#1496AE', '#0A5F80']) { let s = bg(c); for (let i = 0; i < 9; i++) for (let j = 0; j < 14; j++) { const q = h1(i * 31 + j, 5); s += P(box(-90 + i * 146 + 5, -90 + j * 146 + 5, 136, 136, 20), q > 0.5 ? '#FFFFFF' : '#053B5A', { opacity: (0.03 + 0.07 * Math.abs(q - 0.5)).toFixed(3) }); } return s + glow(540, 420, 860, '#D8FFF6', 0.4); }

// Under the skin. Hair above, layers below, the golden sleepy one hugs a root. stroke: x of the finger, wake 0 to 1.
function skin(t, o = {}) {
  const { finger = null, wake = 0, press = 0, vx = 0 } = o, top = 800;
  const surf = (x) => top + 12 * Math.sin(x / 130) + (finger === null ? 0 : 34 * press * Math.exp(-(((x - finger) / 120) ** 2)));
  const line = (dy) => [...Array(15)].map((_, i) => { const x = -140 + i * 100; return [x, surf(x) + dy]; });
  const close = (p, y = 2300) => S([...p, [1400, y, 0], [-300, y, 0]].map((q, i, a) => (i === 0 || i === p.length - 1 ? [q[0], q[1], 0.5] : q)));
  let s = bg(['#FFD9C2', '#FFB7A0', '#FF9FA0']) + glow(540, 300, 700, '#FFFFFF', 0.5);
  const hair = (x, i, thick) => { const y = surf(x), d = finger === null ? 9 : x - finger, near = Math.exp(-((d / 210) ** 2)), bend = near * (vx > 0 ? 1 : -1) * 150 * press + 18 * wob(t, 0.8, i), h = 560 + 90 * h1(i, 3); return P(tube(curve([[x, y + 30], [x + 10 + bend * 0.2, y - h * 0.32], [x + 34 + bend * 0.7, y - h * 0.68], [x + 80 + bend * 1.25, y - h]], 14), [...Array(15)].map((_, j) => thick * (1 - j / 16))), lg(['#8A5238', '#4A2418'], 0, 0, 1, 0)); };
  const xs = [-30, 150, 330, 540, 740, 930, 1110];
  s += xs.map((x, i) => hair(x + 46, i + 20, 13)).join('') + P(close(line(0)), lg([[0, '#FFC7A6'], [0.05, '#F6A483'], [0.1, '#EE8F85'], [0.35, '#D9657C'], [1, '#7E2450']])) + L(S(line(0), false), '#FFE6D2', 13, { opacity: 0.9 }) + P(close(line(96)), '#E77A86', { opacity: 0.6 }) + P(close(line(520)), '#A93A66', { opacity: 0.55 });
  for (let i = 0; i < 40; i++) s += P(blob(1200 * h1(i, 6) - 60, 1000 + 860 * h1(i, 7), 20 + 40 * h1(i, 8), i, 0.2, 8, t * 0.4), i % 2 ? '#FFB3A8' : '#B23E68', { opacity: 0.2 });
  s += xs.map((x, i) => { const y = surf(x); return P(tube([[x - 4, y + 10], [x - 8, y + 200], [x - 4, y + 420], [x, y + 470]], [46, 44, 56, 30]), '#FFD0BE', { opacity: 0.55 }) + P(tube([[x, y + 4], [x - 4, y + 200], [x, y + 420]], [15, 16, 26]), lg(['#6A3624', '#3A1A12'])) + P(circ(x, y + 436, 36, 30), '#5A2A1C'); }).join('') + xs.map((x, i) => hair(x, i, 17)).join('');
  // the nerve: a golden thread around the root in the middle, that runs down to the brain
  const y0 = surf(540), path = curve([[600, y0 + 250], [470, y0 + 290], [610, y0 + 335], [476, y0 + 380], [650, y0 + 440], [780, y0 + 640], [700, y0 + 860], [860, 2100]], 90), on = clamp(wake);
  s += L(poly(path, false), '#7A2A40', 30, { opacity: 0.5, transform: 'translate(4 10)' }) + (on ? L(poly(path, false), '#FFE27A', 60, { opacity: 0.4 * on }).replace('/>', ` ${blur(16)}/>`) : '') + L(poly(path, false), mix('#C98A6A', '#FFC93A', on), 24) + L(poly(path, false), mix('#E8B79C', '#FFF6C8', on), 7, { opacity: 0.85 });
  if (on > 0.2) for (let i = 0; i < 7; i++) { const [x, y] = along(path, ((t * 0.9 + i / 7) % 1)); s += glow(x, y, 62, '#FFF3A0', on) + P(circ(x, y, 13), '#fff', { opacity: on }); }
  return { s, surf, y0 };
}
// The sleepy one. wake 0 to 1; peek opens one eye.
function nerve(t, o = {}) {
  const { wake = 0, peek = 0 } = o, b = wake > 0.5 ? -26 * Math.abs(Math.sin(t * 9)) * wake : 6 * Math.sin(t * 2.2), body = S(sym([[0, -112], [84, -100], [124, -20], [116, 66], [66, 112], [0, 120]]));
  const lid = (s) => (wake > 0.5 ? P(circ(s * 44, -24, 31), '#fff') + P(circ(s * 44, -22, 21), GOLD[3]) + P(circ(s * 44 - 7, -31, 8), '#fff') + P(circ(s * 44 + 8, -13, 4), '#fff') : peek > 0.4 && s > 0 ? P(circ(44, -24, 27, 17), '#fff') + P(circ(48, -22, 11), GOLD[3]) + L('M16 -38L74 -44', GOLD[3], 9) : L(`M${s * 44 - 26} -26Q${s * 44} -6 ${s * 44 + 26} -26`, GOLD[3], 9));
  const cap = wake > 0.5 ? '' : solid(S([[-104, -72], [-60, -130], [40, -150], [136, -110], [176, -30 + 6 * Math.sin(t * 2)], [140, -56], [104, -70], [0, -84]]), lg(['#8FA8FF', '#5A62D8', '#33358F']), { so: 0.35, sw: 26, sb: 9, lo: 0.6, lw: 14 }) + solid(circ(178, -18 + 6 * Math.sin(t * 2), 25), '#FFFFFF', { so: 0.25, sw: 12, sb: 5 }) + L('M-108 -66Q0 -98 112 -64', '#E6EBFF', 26);
  const z = wake > 0.5 || peek > 0.4 ? '' : [0, 1, 2].map((i) => { const u = (t * 0.45 + i / 3) % 1; return G(`<text x="0" y="0" font-family="IT" font-weight="900" font-size="${f1(46 + 50 * u)}" fill="#fff" opacity="${(Math.sin(Math.PI * u)).toFixed(2)}">z</text>`, T(150 + 60 * u + 14 * Math.sin(t * 2 + i), -120 - 190 * u, 1, -8)); }).join('');
  const love = wake > 0.5 ? [0, 1, 2, 3].map((i) => { const u = (t * 0.8 + i / 4) % 1; return G(P(HEART, i % 2 ? '#FF4F93' : '#FF86B4'), T((i - 1.5) * 96 + 20 * Math.sin(t * 3 + i), -130 - 220 * u, (0.34 + 0.2 * h1(i, 4)) * Math.sin(Math.PI * u) + 0.02), { opacity: (1 - u * 0.6).toFixed(2) }); }).join('') : '';
  return G((wake > 0.1 ? glow(0, 0, 330, '#FFE27A', 0.85 * wake) : '') + solid(body, lg([GOLD[0], GOLD[1], GOLD[2]]), { sh: GOLD[3], so: 0.42, sx: -20, sy: -20, sw: 54, sb: 19, lo: 0.85 }) + lid(-1) + lid(1) + (wake > 0.5 ? P('M-38 22Q0 82 38 22Z', '#8E1F3C') + P(circ(0, 52, 15, 9), '#FF8FA0') : L('M-14 34Q0 42 14 34', GOLD[3], 8)) + [-1, 1].map((s) => soft(circ(s * 78, 18, 24, 15), '#FF7A6A', 8, 0.6)).join('') + cap + z + love, `translate(0 ${f1(b)}) scale(1 ${(1 + 0.03 * Math.sin(t * (wake > 0.5 ? 18 : 2.2))).toFixed(3)})`);
}
const HEART = S([[0, -34, 0.5], [44, -74], [96, -56], [100, 4], [52, 62], [0, 104, 0.3], [-52, 62], [-100, 4], [-96, -56], [-44, -74]]);
// One big fingertip that touches the skin at (x, y).
const fingertip = (x, y, k = SKINS.brown, a = 0) => { const look = { sh: k.dark, so: 0.45, sx: -20, sy: -10, sw: 50, sb: 18, lo: 0.6, lx: 16, ly: 6, lw: 22, lb: 9 }; return G(solid(S([[-86, -900, 0], [-92, -260], [-88, -90], [-56, -18], [0, 0], [56, -18], [88, -90], [92, -260], [86, -900, 0]]), lg([k.base, k.base, k.lite]), look) + solid(S([[-50, -150], [-34, -200], [0, -212], [34, -200], [50, -150], [44, -70], [0, -40], [-44, -70]]), lg([mix(k.lite, '#FFC4D6', 0.6), mix(k.lite, '#FF9CC0', 0.6)]), { so: 0.25, sw: 14, sb: 5, lo: 0.8, lw: 10, lb: 4 }) + [0, 1, 2].map((i) => L(`M-58 ${-330 - i * 18}Q0 ${-316 - i * 18} 58 ${-330 - i * 18}`, k.deep, 6, { opacity: 0.45 })).join(''), T(x, y, 1, a)); };

// The hairdresser, from the front: apron, hands down to the client.
function dresser(t, o = {}) {
  const { smile = 0.8, k = SKINS.brown } = o;
  const body = solid(S(sym([[0, 380, 0.4], [130, 372], [290, 420], [400, 520], [450, 760], [470, 1300, 0]])), lg([mix(UNIF, '#ffffff', 0.22), UNIF, '#17152C']), { sh: '#000010', so: 0.4, sw: 70, sb: 26, li: '#B9B4FF', lo: 0.5 }) + solid(S(sym([[0, 560], [150, 552], [210, 640], [230, 1300, 0]])), lg(['#FF7FB5', PINK, '#9A1458']), { so: 0.35, sw: 50, sb: 18, lo: 0.5 }) + L('M-150 560Q-130 470 -96 400M150 560Q130 470 96 400', PINK, 26);
  return body + head(t, { skin: k, ink: '#1E1218', hair: 'bun', iris: '#3B2414', gy: 0.6, br: 0.5, blush: 0.4, m: { w: 60, o: 0.12, smile, tongue: 0 } });
}
// A small round face for the crowd of friends.
const friend = (x, y, r, i, pop = 1, t = 0) => { const k = [SKINS.tan, SKINS.brown, SKINS.fair][i % 3], c = ['#3A1E16', '#7E3B2C', '#1E1218', '#D9A45A', '#5A2A6A', '#B2442E'][i % 6]; return pop <= 0.01 ? '' : G(P(circ(0, 0, 112), '#fff') + P(circ(0, 0, 104), ['#5FD3D8', '#FFB65C', '#FF8FBF', '#9A8CF0', '#7FD69A'][i % 5]) + clipTo(circ(0, 0, 104), G(head(t + i, { skin: k, ink: c, hair: ['short', 'long', 'bun'][(i * 7 + 1) % 3], blush: 0.5, open: ((t * 0.6 + h1(i, 3)) % 1) < 0.06 ? 0.1 : 1, br: 0.4, m: { w: 66, o: 0.3, smile: 1, tongue: 0 } }), T(0, 22, 0.29))), T(x, y, r / 112 * pop)); };
// She tells one friend, then three, then everybody: every face pulls a golden line to the next.
function crowd(t, l, a, b) {
  const pts = [[540, 960, 210]], ring = (n, r, q, o) => { for (let i = 0; i < n; i++) { const g = (i + o) / n * TAU; pts.push([540 + Math.cos(g) * r, 960 + Math.sin(g) * r * 1.22, q]); } };
  ring(5, 350, 108, 0.25); ring(10, 640, 100, 0.1); ring(15, 960, 96, 0.4); ring(20, 1290, 92, 0.2);
  const at_ = (i) => a + (i === 0 ? -0.2 : 0.12 + 0.4 * ([0, 5, 15, 30, 50].findIndex((n) => i <= n) - 1) + 0.03 * ((i * 7) % 11)), grown = (i) => tw(t, at_(i), at_(i) + 0.34, 'back');
  const parent = (i) => (i <= 5 ? 0 : i <= 15 ? 1 + Math.floor((i - 6) / 2) : i <= 30 ? 6 + Math.floor((i - 16) / 1.5) : 16 + Math.floor((i - 31) * 0.75));
  const last = t > b ? tw(t, b, b + 1.2, 'sine') : 0, z = kf(t, [a, 1.55], [a + 0.5, 1.3, 'out3'], [b, 0.82, 'sine'], [b + 1.6, 0.62, 'sine']);
  let s = `<rect x="-2600" y="-2600" width="6400" height="7200" fill="${rg([[0, '#FF7FB5'], [0.35, '#D61F78'], [1, '#5A0A4A']])}"/>` + [...Array(16)].map((_, i) => { const g = i / 16 * TAU + t * 0.08; return P(poly([[540, 960], [540 + Math.cos(g) * 3000, 960 + Math.sin(g) * 3000], [540 + Math.cos(g + 0.19) * 3000, 960 + Math.sin(g + 0.19) * 3000]]), '#fff', { opacity: 0.05 }); }).join('');
  for (let i = 1; i < pts.length; i++) { const q = tw(t, at_(i) - 0.12, at_(i) + 0.12, 'out2'); if (q <= 0) continue; const [x0, y0] = pts[parent(i)], [x1, y1] = pts[i]; s += L(`M${f1(x0)} ${f1(y0)}L${f1(lerp(x0, x1, q))} ${f1(lerp(y0, y1, q))}`, '#FFE27A', 13, { opacity: 0.9 }); if (q >= 1) { const u = (t * 1.3 + i * 0.37) % 1; s += P(circ(lerp(x0, x1, u), lerp(y0, y1, u), 12), '#fff'); } }
  for (let i = pts.length - 1; i > 0; i--) s += friend(pts[i][0], pts[i][1], pts[i][2], i, grown(i), t);
  s += glow(540, 960, 420, '#FFF1B8', 0.8) + P(circ(540, 960, 222), '#fff') + P(circ(540, 960, 208), lg(['#FFE3C2', '#FFB6CE'])) + clipTo(circ(540, 960, 208), G(head(t, { skin: SKINS.tan, ink: '#5A2A1C', hair: 'long', blush: 0.6, br: 0.6, open: t % 1.7 < 0.1 ? 0.1 : 1, m: { w: 72, o: 0.42 + 0.2 * Math.sin(t * 13), smile: 1, tongue: 0.4 } }), T(540, 990, 0.56)));
  return cam(540, 960, z, 3 * Math.sin(t * 0.5) * (1 - last), s) + vignette(0.4, '#3A0430');
}
