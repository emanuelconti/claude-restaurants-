// Everybody who yawns: a girl in a pink hoodie, dogs, a stranger, a friend, and the phone that carries it.
/* eslint-disable no-undef, no-unused-vars */
const ROSE = ['#FFF0F4', '#FBC9D8', '#E793AE', '#8A3A58'];

// The shape of one yawn, from second a for d seconds: slow breath in, hold, let go. 0 to 1.
const yawnAt = (t, a, d = 2.6) => (t < a || t > a + d ? 0 : kf(t, [a, 0], [a + d * 0.42, 0.86, 'sine'], [a + d * 0.62, 1, 'sine'], [a + d, 0, 'io2']));
// What a yawn does to a face.
const yawnFace = (y, o = {}) => ({ jaw: y, open: Math.max(0, (o.open ?? 0.72) * (1 - 1.25 * y)), lashes: 1, br: 0.2 + 0.9 * y, tilt: -0.35 * y, blush: 0.45 + 0.35 * y, sweat: 0, m: y > 0.04 ? { w: 62 + 26 * y, o: 1.78 * y, round: 0.36 * y, smile: -0.1, teeth: 0.7, tongue: 0.9 } : { w: 50, o: 0, smile: o.smile ?? 0.1 }, ...o.more });
const tearsOf = (y, s = 1) => (y > 0.75 ? [-1, 1].map((k) => G(P(circ(k * 172 * s, 30 * s, 13 * s * (y - 0.75) * 4), '#E6FAFF') + P(circ(k * 172 * s - 3, 27 * s, 4 * s * (y - 0.75) * 4), '#fff'), '')).join('') : '');

function sleepy(t, y, o = {}) {                                               // the girl, from the front
  const { c = ROSE, ink = AUBURN, k = SKINS.fair, hair = 'bun', look = {}, iris = '#6B4A2A' } = o, h = hoodieFront(c);
  const neck = solid(S([[-98, 170], [-104, 330], [-124, 470], [-186, 560], [-60, 650], [60, 650], [186, 560], [124, 470], [104, 330], [98, 170]]), lg([k.deep, k.base, k.base]), { sh: k.dark, so: 0.45, sw: 40, sb: 16, lo: 0.2 });
  return hoodBehind(c) + h.body + neck + h.front + G(head(t, { skin: k, ink, hair, neck: 0, iris, wet: 0.5 * y, ...yawnFace(y, look) }) + tearsOf(y), `translate(0 ${f1(-26 * y)}) rotate(${f1(-3 * y)})`);
}
// Night in a bedroom: a window with the moon, a warm lamp, little lights.
function bedroom(t) {
  let s = bg(['#2A2566', '#3B2F86', '#54398F', '#2B1D5C']) + G(solid(box(610, 120, 400, 560, 30), lg(['#101A4A', '#27398C', '#5A62C8']), { so: 0.4, sw: 40, sb: 16, lo: 0 }) + [...Array(16)].map((_, i) => P(circ(630 + 360 * h1(i, 2), 140 + 520 * h1(i, 3), 2 + 3 * h1(i, 4)), '#fff', { opacity: (0.4 + 0.5 * Math.abs(wob(t, 1.2, i))).toFixed(2) })).join('') + glow(870, 280, 200, '#FFF3C8', 0.7) + P(circ(870, 280, 62), '#FFF6D8') + P(circ(896, 262, 54), '#1B2760') + L('M810 120V680M610 400H1010', '#8C78D8', 16) + L(box(610, 120, 400, 560, 30), '#A48CEB', 22), T(150, 400));     // beside the head: the first words need a clean wall
  s += glow(130, 620, 620, '#FFB65C', 0.62) + solid(S([[60, 560, 0.3], [200, 560, 0.3], [270, 760, 0.3], [-10, 760, 0.3]]), lg(['#FFF1C9', '#FFC25A', '#F08A3A']), { so: 0.25, sw: 30, sb: 12, lo: 0.6 }) + P(box(118, 760, 24, 300, 8), '#5A3A70');
  for (let i = 0; i < 13; i++) { const x = -30 + i * 95, y = 66 + 46 * Math.sin(i * 0.9); s += glow(x, y, 46, ['#FFD98A', '#FF9BC8', '#8FE3FF'][i % 3], 0.6 + 0.3 * Math.sin(t * 2 + i)) + P(circ(x, y, 9), '#fff'); }
  return s;
}
// A dog from the front, golden and soft. y opens the mouth.
function dog(t, y = 0, o = {}) {
  const { coat = ['#FFE0A6', '#F2B45C', '#C47A2C', '#6E3A10'], open = 0.8, ear = 1, tilt = 0, dots = 1 } = o, look = { sh: coat[3], so: 0.42, sx: -20, sy: -22, sw: 60, sb: 22, lo: 0.6, lw: 24, lb: 11 }, f = lg(coat.slice(0, 3), 0.2, 0, 0.8, 1), j = 92 * y;
  const flap = (s) => solid(S([[s * 128, -220], [s * 214, -256], [s * 292, -150], [s * 306, 20 + 12 * Math.sin(t * 2 + s)], [s * 252, 110 + 12 * Math.sin(t * 2 + s)], [s * 196, 40], [s * 176, -90]]), lg([coat[1], coat[2], mix(coat[2], coat[3], 0.4)]), look);
  const skull = S(sym([[0, -258], [124, -246], [206, -170], [226, -40], [204, 86], [150, 168], [70, 208 + j * 0.7], [0, 216 + j]]));
  const eye_ = (s) => { const op_ = Math.max(0, open * (1 - 1.3 * y)); return op_ < 0.08 ? L(`M${s * 92 - 36} -58Q${s * 92} ${-82} ${s * 92 + 36} -58`, '#3A1E12', 12) : P(circ(s * 92, -60, 38, 40 * Math.min(1, op_ + 0.15)), '#2A140C') + P(circ(s * 92 - 11, -74, 12), '#fff') + P(circ(s * 92 + 12, -46, 6), '#fff', { opacity: 0.8 }); };
  const mouthOpen = y > 0.05 ? P(S(sym([[0, 66], [64, 76], [104, 110], [96, 170 + j * 0.7], [52, 196 + j], [0, 204 + j]])), lg(['#4A0F1E', '#8E2038'])) + solid(S(sym([[0, 128 + j * 0.2], [44, 134 + j * 0.2], [58, 170 + j * 0.8], [40, 206 + j * 1.05 - 30 * y], [0, 214 + j * 1.05 - 40 * y]])), lg(['#D9566A', '#FF9BA3']), { sh: '#7A1534', so: 0.35, sw: 24, sb: 9, lo: 0.6, lw: 12, lb: 5 }) + [-1, 1].map((s) => P(poly([[s * 70, 84], [s * 92, 92], [s * 78, 124]]), '#fff')).join('') : L('M0 70V96M0 96Q-34 128 -70 104M0 96Q34 128 70 104', '#3A1E12', 11);
  return G(flap(-1) + flap(1) + solid(skull, f, look) + soft(circ(0, -160, 60, 90), '#fff', 26, 0.45) + mouthOpen + solid(S(sym([[0, -14], [70, -2], [122, 44], [112, 92], [56, 100], [0, 80]])), lg(['#FFF6E4', '#F7DDB0']), { ...look, so: 0.25, sw: 30, sb: 12 }) + (dots ? [-1, 1].map((s) => [0, 1, 2].map((i) => P(circ(s * (52 + i * 20), 50 + (i % 2) * 16, 4), '#B98A50')).join('')).join('') : '') + solid(S(sym([[0, -30], [38, -28], [50, -4], [26, 24], [0, 32]])), lg(['#5A3A30', '#1E0F0C']), { so: 0.3, sw: 12, sb: 5, lo: 0.7, lw: 9, lb: 4 }) + eye_(-1) + eye_(1) + [-1, 1].map((s) => L(`M${s * 62} ${-122 - 14 * y}Q${s * 92} ${-142 - 18 * y} ${s * 122} ${-120 - 12 * y}`, coat[2], 14)).join(''), `rotate(${f1(tilt)})`);
}
// The yawn that travels: arcs from x0 to x1 at height y; reach says how far they get.
const wave = (t, x0, x1, y, reach_ = 1, c = '#FFF3C0') => [0, 1, 2, 3].map((i) => { const u = (t * 0.75 + i / 4) % 1, x = lerp(x0, x1, u), dir = Math.sign(x1 - x0), fade = u > reach_ ? 0 : Math.sin(Math.PI * Math.min(1, u / reach_)); return L(`M${f1(x)} ${f1(y - 90 - 70 * u)}Q${f1(x + dir * 74)} ${f1(y)} ${f1(x)} ${f1(y + 90 + 70 * u)}`, c, 21, { opacity: (0.9 * fade).toFixed(2) }); }).join('');
const phone = (x, y, z, r, inside) => G(soft(box(-250, -480, 540, 1010, 80), '#0A0626', 34, 0.5) + solid(box(-260, -510, 520, 1020, 84), lg(['#4A4470', '#1C1838']), { so: 0.4, sw: 26, sb: 10, li: '#C9C0FF', lo: 0.7 }) + P(box(-234, -484, 468, 968, 62), lg(['#FFF4F8', '#FFDCE8'])) + clipTo(box(-234, -484, 468, 968, 62), inside) + P(box(-66, -468, 132, 30, 15), '#1C1838'), T(x, y, z, r));
const bubbleBox = (x, y, w, h, c, right) => solid(box(x, y, w, h, 46), lg(c), { so: 0.2, sw: 22, sb: 9, lo: 0.5 }) + P(poly(right ? [[x + w - 60, y + h - 6], [x + w + 14, y + h + 30], [x + w - 14, y + h - 46]] : [[x + 60, y + h - 6], [x - 14, y + h + 30], [x + 14, y + h - 46]]), c[1]);
// Her back while she stretches: both arms up over the head, then open, where the photo has them. q 0 to 1.
function stretch(t, q, c = ROSE) {
  const arm = (s) => { const D = Math.PI / 180, a1 = lerp(66, -8, q) * D, a2 = lerp(112, -15, q) * D, p0 = [s * 236, -86], p1 = [p0[0] + s * Math.cos(a1) * 300, p0[1] - Math.sin(a1) * 300], p2 = [p1[0] + s * Math.cos(a2) * 300, p1[1] - Math.sin(a2) * 300];
    return G(solid(circ(p2[0], p2[1], 46), lg([SKINS.fair.lite, SKINS.fair.base]), { sh: SKINS.fair.dark, so: 0.35, sw: 20, sb: 8 }), '') + solid(tube(curve([[s * 150, -60], p0, p1, p2], 30), [...Array(31)].map((_, i) => 122 - i * 2.1)), lg([c[0], c[1], c[2]]), { sh: c[3], so: 0.45, sx: -18 * s, sy: -24, sw: 66, sb: 24, lo: 0.6, lw: 22, lb: 11 }); };
  const jeans = [-1, 1].map((s) => solid(limb(s * 250, 1040, 196, s * 262, 1800, 170), lg(['#6E8FD0', '#46639F', '#2C4274']), { sh: '#152244', so: 0.45, sw: 70, sb: 26, lo: 0.4 })).join('');
  const hem = solid(box(-584, 944, 1168, 104, 48), lg([c[0], c[1], c[2]]), { sh: c[3], so: 0.4, sw: 34, sb: 13, lo: 0.6, inner: [...Array(38)].map((_, i) => L(`M${-560 + i * 30} 960V1034`, c[2], 6, { opacity: 0.5 })).join('') });
  return jeans + arm(-1) + arm(1) + clipTo(box(-1400, -1400, 2800, 2400, 10), hoodieBack(t, { c, hair: 'bun', ink: '#4A2A20', lean: 9 * Math.sin(Math.PI * q) })) + hem;
}
