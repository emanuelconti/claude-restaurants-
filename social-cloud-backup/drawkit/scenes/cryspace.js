// What happens if you cry in space? (Sowld)
/* eslint-disable no-undef */
const cw = (l, id, i) => l[id].words[i][1];

// A ball of water that trembles; under is what is seen through it, bigger, around (ux, uy).
function waterBall(t, x, y, r, under = '', ux = x, uy = y, big = 1.32) {
  if (r < 2) return '';
  const d = S([...Array(14)].map((_, i) => { const a = i / 14 * TAU, q = r * (1 + 0.035 * Math.sin(t * 7 + i * 1.8) + 0.022 * Math.sin(t * 11 - i * 2.6)); return [x + Math.cos(a) * q, y + Math.sin(a) * q]; }));
  return soft(d, '#2A0A1C', r * 0.16, 0.42, { transform: `translate(0 ${f1(r * 0.12)})` }) + clipTo(d, (under ? G(under, `translate(${f1(x)} ${f1(y)}) scale(${big}) translate(${f1(-ux)} ${f1(-uy)})`) : '') + P(d, rg([[0, '#EAFBFF', 0.10], [0.62, '#BDEBFF', 0.22], [0.88, '#8FD8FF', 0.55], [1, '#F4FDFF', 0.95]], 0.5, 0.5, 0.52)) + soft(circ(x + r * 0.3, y + r * 0.46, r * 0.46, r * 0.24), '#fff', r * 0.12, 0.6))
    + L(d, '#fff', Math.max(3, r * 0.03), { opacity: 0.85 }) + P(S([[x - r * 0.62, y - r * 0.2], [x - r * 0.42, y - r * 0.62], [x - r * 0.06, y - r * 0.76], [x - r * 0.32, y - r * 0.44]]), '#fff', { opacity: 0.95 }) + P(circ(x + r * 0.4, y + r * 0.42, r * 0.09), '#fff', { opacity: 0.95 });
}
// Small drops that float in every direction.
const floaters = (t, n = 14, seed = 5, o = 0.95) => drops(t, n, seed, (tt, i, a, b, c, d) => op(o, waterBall(tt + i, 1080 * a + 70 * Math.sin(tt * 0.35 + i), 1920 * b + 60 * Math.cos(tt * 0.3 + i * 2), 12 + 34 * c * c)));

function cryEye(t, l) {                                                       // the eye with a ball on it: the first picture
  const b = l.earth.a - 0.08, r = 214 + 12 * Math.sin(t * 5), eye_ = bigEye(t, { fill: 0.6, lid: 0.04, brow: 0 });
  return cam(540, 838, kf(t, [0, 1.03], [b, 1.13, 'sine']), 3 * Math.sin(t * 0.9), eye_ + waterBall(t, 600 + 16 * Math.sin(t * 1.7), 1040 + 12 * Math.cos(t * 1.4), r, eye_, 556, 960, 1.3) + floaters(t, 9, 8)) + `<rect width="${W}" height="${H}" fill="#2A4BD8" opacity="0.13" style="mix-blend-mode:color"/>` + vignette(0.5, '#0A0A3A');
}
function cryEarth(t, l) {                                                     // on Earth it simply falls
  const a = l.earth.a - 0.08, b = l.stay.a - 0.08, go = cw(l, 'earth', 3) - 0.1;
  return cam(540, kf(t, [a, 800], [go, 820, 'sine'], [b, 900, 'in2']), kf(t, [a, 1.1], [b, 1.02, 'sine']), -2, bigEye(t, { brow: 0, fill: kf(t, [a, 0.3], [go, 1, 'io2'], [go + 0.3, 0.4]), fall: tw(t, go, go + 0.85, 'lin'), lid: 0.1 })) + vignette(0.42, '#3A1020');
}
function cryGrow(t, l) {                                                      // up there it stays, and it grows
  const a = l.stay.a - 0.08, s1 = cw(l, 'stay', 4) - 0.1, g1 = cw(l, 'stay', 9) - 0.15, b = l.nose.a - 0.1, r = kf(t, [a, 40], [s1, 86, 'sine'], [s1 + 0.3, 150, 'back'], [g1, 196, 'sine'], [g1 + 0.6, 330, 'back'], [b, 350, 'sine']), e = bigEye(t, { brow: 0, fill: 0.8, lid: 0.05 });
  return cam(540, 830, kf(t, [a, 1.1], [g1, 1.03, 'sine'], [b, 0.98, 'sine']), 4 * Math.sin((t - a) * 0.8), e + waterBall(t, lerp(640, 566, inv(s1, g1, t)), lerp(1236, 985, tw(t, s1, g1 + 0.4)), r, e, 556, 950, lerp(1.1, 1.5, inv(80, 330, r))) + floaters(t, 7, 12)) + `<rect width="${W}" height="${H}" fill="#2A4BD8" opacity="0.16" style="mix-blend-mode:color"/>` + vignette(0.5, '#0A0A3A');
}
// Inside the station: a round window with the Earth, panels, a cable that floats.
function station(t) {
  let s = bg(['#DCE6F2', '#A9BBD3', '#6F84A6', '#3E4F74']);
  for (let i = 0; i < 4; i++) for (const k of [-1, 1]) s += solid(box(540 + k * 390 - 190, -40 + i * 520, 380, 480, 40), lg(['#F6F9FD', '#C8D4E4', '#8FA2BE']), { sh: '#2A3A5E', so: 0.4, sw: 50, sb: 18, lo: 0.8 }) + P(box(540 + k * 390 - 130, 30 + i * 520, 260, 60, 14), ['#FF7A2F', '#5C7FC8', '#3FB8A8', '#C9A53A'][(i + (k > 0 ? 2 : 0)) % 4], { opacity: 0.85 }) + [0, 1, 2].map((j) => P(box(540 + k * 390 - 120, 130 + i * 520 + j * 72, 240 - j * 50, 26, 13), '#5E7094', { opacity: 0.6 })).join('');
  return s + solid(circ(540, 330, 262), lg(['#FFFFFF', '#AFC0D8', '#5E7398']), { so: 0.45, sw: 46, sb: 16 }) + clipTo(circ(540, 330, 206), P(circ(540, 330, 210), '#05071E') + stars2(t) + earth_(540, 760, 520, t)) + L(circ(540, 330, 206), '#fff', 7, { opacity: 0.6 });
}
const stars2 = (t, n = 60, h = H) => [...Array(n)].map((_, i) => P(circ(W * h1(i, 3), h * h1(i, 4), 1.6 + 3 * h1(i, 5)), '#E6F4FF', { opacity: (0.35 + 0.5 * Math.abs(wob(t, 1.4, i))).toFixed(2) })).join('');
function earth_(x, y, r, t) {
  const land = [...Array(9)].map((_, i) => P(blob(x - r + ((h1(i, 2) * 2.4 * r + t * 14) % (2.4 * r)), y - r * 0.9 + 1.5 * r * h1(i, 3), r * (0.12 + 0.2 * h1(i, 4)), i + 3, 0.4, 10), i % 3 ? '#4FAE6A' : '#C9B26A', { opacity: 0.85 })).join(''), cl = [...Array(14)].map((_, i) => `<ellipse cx="${f1(x - r + ((h1(i, 6) * 2.4 * r + t * 22) % (2.4 * r)))}" cy="${f1(y - r + 1.6 * r * h1(i, 7))}" rx="${f1(r * (0.16 + 0.2 * h1(i, 8)))}" ry="${f1(r * 0.035)}" fill="#fff" opacity="0.75" ${blur(5)}/>`).join('');
  return glow(x, y, r * 1.32, '#5FC4FF', 0.75) + P(circ(x, y, r), lg(['#7FD8FF', '#2B8FE8', '#0F3F9E'])) + clipTo(circ(x, y, r), land + cl + soft(circ(x + r * 0.5, y + r * 0.6, r * 1.1), '#04103A', r * 0.2, 0.45)) + L(circ(x, y, r), '#D6F4FF', 9, { opacity: 0.8 });
}
function cryNose(t, l) {                                                      // the ball crosses the nose
  const a = l.nose.a - 0.1, go = cw(l, 'nose', 5) - 0.1, over = cw(l, 'nose', 8), end = cw(l, 'nose', 11) + 0.1, b = l.real.a - 0.14, k = SKINS.fair;
  const x = kf(t, [a, 104], [go, 100], [over, 6, 'io2'], [end, -104, 'io2']), y = kf(t, [a, 14], [go, 20], [over, 60, 'io2'], [end, 10, 'io2']), sq = 1 + 0.12 * Math.sin(t * 9), bob = 14 * Math.sin(t * 1.4);
  const face = head(t, { skin: k, ink: AUBURN, hair: 'short', fly: 0.5 + 0.2 * Math.sin(t * 1.6), neck: 1, iris: '#6B4A2A', wet: 1, gx: x / 130, gy: 0.35, open: 1.12, br: 0.8, tilt: -0.6, blush: 0.5, m: { w: 44, o: 0.14 + 0.1 * Math.sin(t * 5), round: 0.7, smile: -0.2, teeth: 0 } });
  const shirt = solid(S(sym([[0, 392, 0.4], [150, 384], [330, 450], [470, 620], [520, 900], [540, 1500, 0]])), lg(['#5C7FC8', '#34539E', '#1E3170']), { sh: '#0A1236', so: 0.5, sw: 70, sb: 26, lo: 0.5 }) + P(circ(210, 700, 60), '#FF7A2F') + L(circ(210, 700, 60), '#fff', 7);
  return cam(540, kf(t, [a, 870], [go, 860, 'sine'], [b, 815, 'sine']), kf(t, [a, 1.0], [go, 1.12, 'sine'], [over, 1.44, 'io2'], [b, 1.4, 'sine']), 5 * Math.sin(t * 0.8), station(t) + G(shirt + face + waterBall(t, x, y, 96 * sq, face, x, y, 1.35), T(540, 1010 + bob, 1.16)) + floaters(t, 12, 17)) + vignette(0.42, '#0A1236');
}
const spaceBack = (t) => bg(['#04061C', '#0A0F38', '#070A26']) + stars2(t) + earth_(540, 2260, 1240, t);
const CLOTH = { sh: '#3E4370', so: 0.5, sx: -24, sy: -30, sw: 74, sb: 25, lo: 0.9 };
// The whole astronaut, floating. rest 0 takes away the arm on the right, when it goes up to the glass.
function spaceman(t, inside, rest = 1) {
  const SUIT = lg(['#FFFFFF', '#E4E7F0', '#A6ABC8']), m = (i, a) => a * Math.sin(t * 0.8 + i * 1.9), strip = (x1, y1, x2, y2, r, at) => { const a = Math.atan2(y2 - y1, x2 - x1), x = lerp(x1, x2, at), y = lerp(y1, y2, at); return L(`M${f1(x - Math.sin(a) * r)} ${f1(y + Math.cos(a) * r)}Q${f1(x + Math.cos(a) * 26)} ${f1(y + Math.sin(a) * 26)} ${f1(x + Math.sin(a) * r)} ${f1(y - Math.cos(a) * r)}`, '#FF7A2F', 26); };
  const arm = (s) => { const ex = s * (590 + m(s, 14)), ey = 690 + m(s + 1, 20), hx = s * (780 + m(s + 2, 24)), hy = (s > 0 ? 470 : 930) + m(s + 3, 34); return solid(limb(s * 350, 500, 124, ex, ey, 100), SUIT, CLOTH) + solid(circ(hx, hy, 96), lg(['#FFFFFF', '#C6CADC', '#8D93AE']), CLOTH) + solid(limb(hx + (s > 0 ? -40 : 30), hy - 78, 34, hx + (s > 0 ? -76 : 66), hy - 128, 28), lg(['#FFFFFF', '#C6CADC']), CLOTH) + solid(limb(ex, ey, 100, hx, hy, 74), SUIT, CLOTH) + strip(ex, ey, hx, hy, 82, 0.62); };
  const leg = (s) => { const kx = s * (236 + m(s, 16)), ky = 1290 + m(s + 1, 14), fx = s * (176 + m(s + 4, 44)), fy = 1660 + m(s + 2, 20); return solid(S([[fx - 104, fy - 40], [fx + 104, fy - 40], [fx + 118 + s * 30, fy + 90], [fx + 90 + s * 44, fy + 146], [fx - 96 + s * 44, fy + 146], [fx - 118 + s * 30, fy + 90]]), lg(['#FFFFFF', '#B9BED4', '#7C829E']), CLOTH) + solid(limb(kx, ky, 128, fx, fy, 106), SUIT, CLOTH) + solid(limb(s * 170, 990, 158, kx, ky, 130), SUIT, CLOTH) + strip(kx, ky, fx, fy, 112, 0.5); };
  const chest = P(box(-128, 600, 256, 190, 34), lg(['#D9DCE8', '#A7ACC6'])) + L(box(-128, 600, 256, 190, 34), '#7F85A5', 5) + P(circ(-66, 664, 24), '#FF7A2F') + P(box(-14, 642, 110, 20, 10), '#5C6284') + P(box(-14, 680, 78, 20, 10), '#7E84A6') + P(box(-92, 724, 184, 30, 15), '#3B4060') + P(box(-92, 724, 118, 30, 15), '#57E0B5');
  return solid(box(-480, 190, 960, 800, 110), lg(['#C6CBDD', '#7E84A4', '#4C5170']), CLOTH) + leg(-1) + leg(1) + solid(S(sym([[0, 330, 0.4], [170, 338], [330, 384], [440, 480], [452, 660], [404, 880], [352, 1060], [190, 1126], [0, 1132]])), SUIT, { ...CLOTH, inner: P('M-460 930H460V976H-460Z', '#FF7A2F') }) + chest + arm(-1) + (rest ? arm(1) : '') + inside;
}
// A piece of the space station, with the rail and the cable that holds the astronaut.
const module_ = (t) => G(solid(box(-240, -700, 470, 3300, 60), lg(['#5D6B8E', '#E8ECF5', '#FFFFFF', '#9AA5C0', '#4A5676'], 0, 0, 1, 0), { so: 0.3, sw: 50, sb: 18 }) + [0, 1, 2, 3, 4, 5].map((i) => L(`M-236 ${-420 + i * 480}Q0 ${-392 + i * 480} 226 ${-420 + i * 480}`, '#6F7B9C', 9, { opacity: 0.8 }) + P(box(-60, -330 + i * 480, 170, 230, 22), lg(['#F7F9FD', '#B9C3D8'])) + L(box(-60, -330 + i * 480, 170, 230, 22), '#7E8AAA', 6)).join('') + L('M190 -600V2500', '#C98A12', 34) + L('M184 -600V2500', '#FFD257', 18) + [0, 1, 2, 3, 4].map((i) => P(box(150, -300 + i * 560, 70, 34, 12), '#6F7B9C')).join(''), T(-24, 60 + 16 * Math.sin(t * 0.5), 1, 7));
function cryWalk(t, l) {                                                      // outside, with a helmet on: the glove hits the glass
  const a = l.real.a - 0.14, w1 = l.wipe.a - 0.1, taps = [cw(l, 'wipe', 1) + 0.12, cw(l, 'wipe', 2) + 0.12, cw(l, 'wipe', 7)], b = l.foam.a - 0.1;
  const tap = taps.reduce((q, x) => q + Math.max(0, 1 - Math.abs(t - x) / 0.16), 0), inn = tw(t, w1, w1 + 0.34, 'back'), hit = taps.reduce((q, x) => q + pulse(t, x, 0.25), 0), near = tw(t, w1 - 0.3, w1 + 0.16, 'io2');
  const face = head(t, { skin: SKINS.fair, ink: '#5A3A22', open: 0.7 + 0.1 * Math.sin(t * 8), gx: inn * 0.7 * (1 - tap), gy: 0.1, br: 0.9, tilt: -0.9, wet: 1, blush: 0.6, m: { w: 58, o: 0.2 + 0.25 * inn, smile: -0.5, teeth: 1.4, tongue: 0 } }), full = `translate(0 ${f1(52)}) scale(0.86)`, ball = kf(t, [a, 60], [w1, 92, 'sine'], [b, 100, 'sine']);
  const headIn = G(helmetBack(['#101A44', '#1C2A62', '#2B3E86']), T(0, 20)) + G(face + waterBall(t, 96, 22, ball, face, 100, 10, 1.3), full) + ringFront() + helmetGlass(t, { view: 0, fog: 0.15 + 0.2 * inn, sun: 1, tint: ['#BFE3FF', '#8FC4FF', '#060A2A'] });
  const man = spaceman(t, headIn, inn < 0.01) + (inn > 0.01 ? G(glove(1), T(196 + (1 - inn) * 700 + 90 * (1 - tap), 70 + (1 - inn) * 500, 0.92, -14 + 10 * tap)) : '');
  const mx = kf(t, [a, 660], [w1 - 0.3, 640, 'sine'], [w1 + 0.16, 540, 'io2']), my = kf(t, [a, 900], [w1 - 0.3, 860, 'sine'], [w1 + 0.16, 1000, 'io2']), ms = kf(t, [a, 0.5], [w1 - 0.3, 0.6, 'sine'], [w1 + 0.16, 1.1, 'io2'], [b, 1.2, 'sine']), mr = lerp(10, 3, near) + 4 * Math.sin(t * 0.7);
  const cable = near < 1 ? op(1 - near, L(`M186 ${f1(1010 + 16 * Math.sin(t * 0.5))}C${f1(360 + 30 * Math.sin(t))} 1500 ${f1(520 + 30 * Math.cos(t))} 1640 ${f1(mx - 60)} ${f1(my + 940 * ms)}`, '#8D93AE', 15) + L(`M184 ${f1(1006 + 16 * Math.sin(t * 0.5))}C${f1(356 + 30 * Math.sin(t))} 1496 ${f1(516 + 30 * Math.cos(t))} 1636 ${f1(mx - 62)} ${f1(my + 936 * ms)}`, '#F4F6FB', 7)) : '';
  return cam(540 + wob(t, 30) * 9 * hit, 960, 1.02, 3 * Math.sin(t * 0.6), spaceBack(t) + G(module_(t), T(-900 * near, 0)) + cable + G(man, `translate(${f1(mx)} ${f1(my)}) rotate(${f1(mr)}) scale(${ms.toFixed(3)})`)) + vignette(0.5, '#02031A');
}
function cryFoam(t, l) {                                                      // the block of foam made for the nose
  const a = l.foam.a - 0.1, rub = cw(l, 'foam', 2) - 0.05, end = l.foam.b + 0.02, b = l.robot.a - 0.12, on = tw(t, rub, rub + 0.28, 'io2') * (1 - tw(t, end, end + 0.25)), go = on * Math.sin((t - rub) * 19), ok = tw(t, end, end + 0.26, 'back'), gone = 1 - tw(t, rub + 0.3, end, 'sine');
  const face = head(t, { skin: SKINS.fair, ink: '#5A3A22', open: lerp(lerp(0.7, 0.04, on), 1, ok), gx: lerp(0.5, 0, on), gy: 0.9 * (1 - ok), br: lerp(0.4, 0.7, ok), tilt: lerp(-0.8, 0.2, ok), wet: gone, blush: 0.7, m: ok > 0.4 ? { w: 62, o: 0, smile: 0.9 } : { w: 52, o: 0.12, smile: -0.3, teeth: 1.6, tongue: 0 } });
  const sq = 1 - 0.24 * on * (0.6 + 0.4 * Math.abs(go)), wetness = tw(t, rub + 0.3, end, 'sine');
  const foam_ = G(solid(box(-150, -70 * sq, 300, 150, 32), lg(['#9AA6C4', '#66728F', '#3A435E']), { so: 0.4, sw: 34, sb: 12, lo: 0.7 }) + [...Array(30)].map((_, i) => P(circ(-130 + 260 * h1(i, 2), -44 * sq + 100 * h1(i, 3), 5 + 6 * h1(i, 4), 4 + 4 * h1(i, 5)), '#2A3148', { opacity: 0.55 })).join('') + soft(circ(0, -44 * sq, 110, 40), '#141A2E', 16, 0.55 * wetness), T(96, 318));
  const px = lerp(0, 16, on) + go * 30, py = lerp(0, 172, on) + Math.abs(go) * 8;
  return cam(kf(t, [a, 540], [rub, 548], [rub + 0.4, 600, 'io2'], [end, 600], [b, 540, 'io2']), kf(t, [a, 1040], [rub, 1060, 'sine'], [rub + 0.4, 1220, 'io2'], [end, 1220], [b, 1030, 'io2']), kf(t, [a, 1.2], [rub, 1.3, 'sine'], [rub + 0.4, 1.86, 'io2'], [end, 1.8], [b, 1.24, 'io2']), 4 * Math.sin(t * 0.6), spaceBack(t) + G(bust() + G(helmetBack(['#101A44', '#1C2A62', '#2B3E86']), T(0, 20)) + clipTo(circ(0, 20, 440, 430), G(face + waterBall(t, 100, 40, 100 * gone * (1 - 0.3 * Math.abs(go))), `translate(${f1(px)} ${f1(52 + py)}) rotate(${f1(17 * on + 4 * go)}) scale(0.86)`) + foam_) + ringFront() + helmetGlass(t, { view: 0, fog: 0.15, tint: ['#BFE3FF', '#8FC4FF', '#060A2A'] }), T(540, 1010, 1.02))) + vignette(0.5, '#02031A');
}
function cryRobot(t, l, T0) {                                                 // a drop lands on its visor: it has a wiper
  const a = l.robot.a - 0.12, land = l.robot.a + 0.5, wipe = tw(t, land + 0.25, land + 0.8, 'io2'), ask = l.ask.a - 0.1, two = tw(t, ask, ask + 0.4, 'io3'), dx = lerp(900, 640, tw(t, a, land, 'sine')), dy = lerp(420, 880, tw(t, a, land, 'sine')), z = kf(t, [a, 1.0], [ask, 1.08, 'sine'], [ask + 0.4, 0.94, 'io3'], [T0.total, 1.0, 'sine']);
  const wiper = t > land && t < land + 1.0 ? G(L('M0 0L-4 -112', '#D9E2F2', 11) + L('M-4 -26L-6 -122', '#FF7A2F', 19), T(34, 62, 1, lerp(-66, 66, wipe))) : '';
  const drop = t < land + 0.25 ? waterBall(t, dx, dy, 62) : wipe < 1 ? op(1 - wipe, waterBall(t, 640 + 380 * wipe, 880 - 90 * wipe, 60 - 24 * wipe)) : '';
  const rob = G(G(solid(limb(0, 60, 44, 0, 330, 60), lg(['#4A526C', '#161B2C']), { so: 0.3, sw: 20, sb: 7 }) + solid(S([[-250, 330], [-120, 262], [130, 262], [262, 330], [300, 520], [310, 1100, 0], [-300, 1100, 0], [-292, 520]]), lg(['#FFFFFF', '#E1E6F2', '#98A3C4']), { sh: '#1A2350', so: 0.5, sw: 70, sb: 26, lo: 0.9, inner: P('M-400 470H400V508H-400Z', '#FF7A2F') }) + glow(60, 400, 90, '#5FE9FF', 0.9) + P(circ(60, 400, 24), '#D6FAFF') + G(robotHead(t, { eyes: t > land + 0.8 ? 'happy' : t > land ? 'wide' : 'dash' }) + wiper, T(0, 0, 1.0, 5 * Math.sin(t * 1.2)))), T(lerp(540, 330, two), 900 + 12 * Math.sin(t * 1.3), lerp(1.75, 1.18, two)));
  const big = kf(t, [ask + 0.9, 0], [ask + 1.5, 34, 'back'], [T0.total - 0.5, 62, 'sine'], [T0.total, 74]), sad = tw(t, ask + 0.9, ask + 1.5);
  const his = head(t, { skin: SKINS.fair, ink: AUBURN, iris: '#8A5A2E', gx: kf(t, [ask + 0.3, -0.8], [ask + 0.8, -0.8], [ask + 0.95, 0]), br: lerp(0.4, 1, sad), tilt: lerp(0, -0.8, sad), wet: 0.4 + 0.6 * sad, blush: 0.5, m: { w: lerp(58, 50, sad), o: 0.1 * sad + 0.05 * sad * Math.sin(t * 16), smile: lerp(0.5, -0.35, sad), teeth: 0, tongue: 0 } });
  const man = two > 0.01 ? G(bust({ down: 1900 }) + G(helmetBack(['#101A44', '#1C2A62', '#2B3E86']), T(0, 20)) + G(his + waterBall(t, 104, 20, big, his, 104, 12, 1.3), 'translate(0 52) scale(0.86)') + ringFront() + helmetGlass(t, { view: 0, fog: 0.1, tint: ['#BFE3FF', '#8FC4FF', '#060A2A'] }), T(770 + (1 - two) * 700, 1080 - 10 * Math.sin(t * 1.1), 0.72)) : '', dive = tw(t, T0.total - 0.5, T0.total, 'in2');
  return cam(lerp(540, 770 + 104 * 0.86 * 0.72, dive), lerp(960, 1080 + (52 + 14 * 0.86) * 0.72, dive), z * lerp(1, 4.6, dive), 2 * Math.sin(t * 0.7), spaceBack(t) + rob + (two < 0.5 ? drop : '') + man + floaters(t, 5, 23, 0.8 * (1 - two))) + vignette(0.48, '#02031A');
}

window.SCENE = (t, T0) => {
  const l = T0.lines, cuts = [[l.earth.a - 0.08, cryEye], [l.stay.a - 0.08, cryEarth], [l.nose.a - 0.1, cryGrow], [l.real.a - 0.14, cryNose], [l.foam.a - 0.1, cryWalk], [l.robot.a - 0.12, cryFoam], [T0.total + 1, cryRobot]];
  let s = cuts.find(([b]) => t < b)[1](t, l, T0);
  return s + grain('grain', 0.08, 'overlay');
};
