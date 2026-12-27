// Inside the body: lungs, heart, the blood that climbs to the brain, and the brain that goes dark. Used by more than one Reel.
/* eslint-disable no-undef, no-unused-vars */

// Two lungs around (0, 0). air 0 to 1 is how full they are, c their colours.
function lungs(t, air, c = ['#FFB3C1', '#F0647F', '#A32A55']) {
  const g = 1 + 0.06 * air;
  const one = (s) => {
    const d = S([[s * 34, -214], [s * 92, -262], [s * 164, -196], [s * 218, -60], [s * 242, 110], [s * 226, 236], [s * 150, 236], [s * 70, 186], [s * 44, 90], [s * 56, -20], [s * 38, -110]].map(([x, y]) => [x * g, y * (1 + 0.03 * air)]));
    const tree = (x, y, a, len, n) => { if (!n) return ''; const x2 = x + Math.cos(a) * len, y2 = y + Math.sin(a) * len; return L(`M${f1(x)} ${f1(y)}Q${f1((x + x2) / 2 + s * 6)} ${f1((y + y2) / 2 - 8)} ${f1(x2)} ${f1(y2)}`, '#FFE1E6', 3 + n * 3.4, { opacity: 0.8 }) + tree(x2, y2, a - 0.52, len * 0.74, n - 1) + tree(x2, y2, a + 0.46, len * 0.74, n - 1); };
    return solid(d, lg(c), { sh: '#4A0E38', so: 0.5, sx: -16 * s, sy: -24, sw: 60, sb: 22, lo: 0.6, lx: 12 * s, ly: 14, lw: 20, lb: 9, inner: tree(s * 40, -130, s > 0 ? 1.0 : Math.PI - 1.0, 92, 5) });
  };
  return one(-1) + one(1) + solid(S([[-24, -430], [24, -430], [26, -200], [62, -150], [44, -118], [0, -160], [-44, -118], [-62, -150], [-26, -200]]), lg(['#FFD9DE', '#E99AAE']), { so: 0.3, sw: 24, sb: 8 }) + [...Array(6)].map((_, i) => L(`M-22 ${-410 + i * 36}Q0 ${-400 + i * 36} 22 ${-410 + i * 36}`, '#C76C88', 6, { opacity: 0.7 })).join('');
}
const beat = (t, bpm = 96) => { const p = (t * bpm / 60) % 1; return Math.exp(-p * 9) + 0.6 * Math.exp(-(((p - 0.24) * 14) ** 2)); };
function heart(t, c = ['#FF8A8A', '#E02E48', '#8E1238']) {
  const b = beat(t);
  return G(L('M-6 -64Q-14 -150 36 -156Q92 -156 90 -92', '#D92E4A', 34) + L('M30 -70Q36 -130 -30 -146', '#5C6BD6', 26)
    + solid(S([[0, -58], [54, -88], [104, -48], [96, 24], [40, 96], [-8, 122], [-54, 78], [-88, 8], [-76, -58], [-38, -80]]), lg(c), { sh: '#4A0420', so: 0.5, sx: -16, sy: -16, sw: 40, sb: 14, lo: 0.7, lx: 10, ly: 12, lw: 16, lb: 7 }) + L('M-10 -40Q18 10 -4 84M10 8Q44 20 52 50', '#7A0F30', 7, { opacity: 0.55 }), `scale(${(1 + 0.075 * b).toFixed(3)})`);
}

// The brain from the front, 520 wide. lit(i) says how bright each of its 12 parts is, hot adds a colour to a part: {3: '#ff5'}.
const BRAIN = S(sym([[0, -186], [56, -210], [132, -204], [196, -160], [244, -92], [262, -6], [246, 78], [196, 136], [128, 162], [62, 158], [18, 128], [0, 118]]));
const LOBES = [[-70, -140], [-168, -104], [-206, 6], [-92, -30], [-160, 92], [-52, 90], [70, -140], [168, -104], [206, 6], [92, -30], [160, 92], [52, 90]];
const FOLDS = [[[-30, -176], [-44, -130], [-86, -120], [-92, -160]], [[-118, -178], [-108, -132], [-150, -104], [-190, -128]], [[-222, -72], [-178, -64], [-166, -16], [-214, 4]], [[-140, -72], [-96, -76], [-72, -34], [-110, -6], [-146, -22]], [[-30, -92], [-46, -48], [-20, -8], [-40, 38]], [[-244, 40], [-196, 36], [-178, 78], [-206, 108]], [[-142, 26], [-100, 18], [-78, 60], [-116, 88], [-150, 72]], [[-128, 138], [-92, 112], [-52, 126]], [[-28, 66], [-54, 84], [-40, 116]]];
function brain(t, o = {}) {
  const { lit = () => 1, hot = {}, tint = ['#FFD0A8', '#FF9E86', '#D9567A'], dark = ['#4A3F78', '#332A5C', '#1F1840'], edge = '#FFE9D2' } = o;
  const all = LOBES.map((_, i) => lit(i)), mean = all.reduce((a, b) => a + b, 0) / 12;
  const base = solid(BRAIN, lg(dark), { sh: '#0B0722', so: 0.6, sx: -20, sy: -22, sw: 56, sb: 20, lo: 0.35, li: '#9C8CFF' });
  const light = LOBES.map(([x, y], i) => (all[i] > 0.01 ? `<circle cx="${x}" cy="${y}" r="${128}" fill="${rg([[0, hot[i] || tint[1], 1], [0.6, hot[i] || tint[1], 0.92], [1, hot[i] || tint[2], 0]])}" opacity="${all[i].toFixed(3)}"/>` : '')).join('');
  const lines = FOLDS.map((q) => S(q, false)).concat(FOLDS.map((q) => S(q.map(([x, y]) => [-x, y]), false))).join('');
  return base + clipTo(BRAIN, light + soft(circ(-90, -140, 150, 70), '#fff', 26, 0.45 * mean)) + L(lines, mix('#120A2E', '#A52F58', mean), 13, { opacity: 0.75 }) + L(lines, mix('#6A5CB0', edge, mean), 5, { opacity: 0.65, transform: 'translate(-3 -5)' })
    + L(S([[0, -188], [6, -100], [-5, -10], [4, 60], [0, 120]], false), mix('#0B0722', '#8E2450', mean), 12) + solid(S([[-34, 128], [34, 128], [30, 196], [22, 300], [-22, 300], [-30, 196]]), lg([mix('#332A5C', '#F3A58E', mean), mix('#1F1840', '#B9506E', mean)]), { so: 0.3, sw: 20, sb: 8 });
}

// The glass body everything happens in: head, neck, shoulders, chest.
const BODY = S(sym([[540, 60], [650, 84], [724, 176], [736, 300], [708, 420], [654, 506], [640, 596], [690, 668], [860, 726], [980, 800], [1034, 980], [1050, 1300], [1056, 2100, 0]], 540));
function glassBody(t, inner, o = {}) {
  const { c = ['#2F3FA8', '#27307F', '#1A1F58'], rim = '#8FB8FF' } = o;
  return soft(BODY, rim, 40, 0.35) + P(BODY, lg([[0, c[0], 0.85], [0.4, c[1], 0.85], [1, c[2], 0.95]])) + clipTo(BODY, inner + L(BODY, rim, 60, { opacity: 0.55 }).replace('/>', ` ${blur(24)}/>`)) + L(BODY, '#CFE2FF', 5, { opacity: 0.85 });
}

// The blood on its way up: red with bright oxygen in front, blue and empty from the point `front` down.
const VEINL = curve([[540, 1330], [520, 1200], [500, 1090], [470, 960], [462, 820], [476, 660], [480, 540], [462, 420], [440, 330]]), VEINR = curve([[552, 1330], [574, 1200], [596, 1070], [612, 950], [618, 820], [604, 660], [600, 540], [618, 420], [640, 330]]);
function blood(t, front, speed = 0.34) {
  const one = (pts, seed) => {
    const red = '#E93B52', blue = '#5B6FE0';
    const cut = pts.slice(0, Math.max(2, Math.round(front * pts.length)));
    let s = L(poly(pts, false), '#4A1030', 62, { opacity: 0.55 }) + L(poly(pts, false), red, 48, { opacity: 0.95 }) + (front > 0.02 ? L(poly(cut, false), blue, 50) : '') + L(poly(pts, false), '#fff', 9, { opacity: 0.28, transform: 'translate(-13 0)' });
    for (let i = 0; i < 26; i++) {
      const u = (i / 26 + t * speed * 0.5 + h1(i, seed) * 0.02) % 1, [x, y, a] = along(pts, u), empty = u < front, ox = (h1(i, seed + 1) - 0.5) * 20;
      s += G(P(circ(0, 0, 19, 12), empty ? '#3C4BB8' : '#FF6C7C') + P(circ(0, 0, 10, 5), empty ? '#2C3690' : '#C81E3C') + (empty ? '' : P(circ(9, -9, 6.5), '#EAFBFF') + glow(9, -9, 20, '#BFF3FF', 0.9)), T(x + ox, y, 1, a * 57.3 + 90 + 30 * h1(i, 3)));
    }
    return s;
  };
  return one(VEINL, 61) + one(VEINR, 67);
}

function marsBody(t, l) {
  const w = (id, i) => w_(l, id, i), a = l.blood.a - 0.16, b = l.out.b - 0.06;
  const front = kf(t, [w('blood', 3), 0.02], [l.blood.b, 0.34, 'sine'], [w('brain', 6), 0.93, 'io2'], [w('brain', 6) + 0.3, 1]);
  const dim = (i) => 1 - tw(t, w('brain', 6) + 0.06 + 0.075 * [3, 7, 1, 10, 4, 8, 0, 6, 11, 2, 9, 5][i], w('brain', 6) + 0.17 + 0.075 * [3, 7, 1, 10, 4, 8, 0, 6, 11, 2, 9, 5][i], 'in2');
  const lum = LOBES.reduce((x, _, i) => x + dim(i) / 12, 0);
  const cy = kf(t, [a, 1180], [w('blood', 6), 1130, 'sine'], [w('brain', 0) + 0.02, 330, 'io3'], [b, 300, 'sine']), z = kf(t, [a, 1.1], [a + 0.35, 1.3, 'out3'], [w('blood', 6), 1.4, 'sine'], [w('brain', 0) + 0.02, 1.34, 'io3'], [b, 1.62, 'in2']);
  const breath = 0.5 + 0.5 * Math.sin(t * 6.4), empty = tw(t, w('blood', 6), l.blood.b);
  const cells = drops(t, 34, 71, (tt, i, x, y, c, d) => G(P(circ(0, 0, 30, 20), '#5A3FA8') + P(circ(0, 0, 16, 9), '#452E88'), T(((x * 1400 + tt * (20 + 40 * c)) % 1400) - 160, y * 2300 - 200 + 30 * Math.sin(tt + i), 0.6 + c, d * 180 + tt * 20), { opacity: 0.35 }));
  const inside = glow(540, 300, 420, '#FFB28A', 0.55 * lum) + ribs() + G(lungs(t, breath, [mix('#FFB3C1', '#B9B4E8', empty), mix('#F0647F', '#7F78D0', empty), mix('#A32A55', '#453C97', empty)]), T(540, 1130, 1.12)) + blood(t, front) + G(heart(t), T(560, 1230, 1.1)) + G(brain(t, { lit: dim }), T(540, 262, 0.62));
  // the oxygen that is not there: bubbles that leave the lungs through the mouth while they empty
  const lost = drops(t, 26, 77, (tt, i, x, y, c, d) => { const s = (tt * (0.5 + 0.4 * c) + y) % 1; return s > 0 ? P(circ(540 + (x - 0.5) * 60 + wob(tt, 1, i) * 14, 1090 - s * 640, 7 + 7 * d), '#EAFBFF', { opacity: (0.9 * (1 - empty) * Math.sin(Math.PI * s)).toFixed(3) }) : ''; });
  let s = cam(540, cy, z, wob(t, 0.4) * 0.6, bg(['#3B2A8C', '#2A1B6B', '#170D45', '#0E0830']) + glow(540, 640, 900, '#6A4BD8', 0.5) + cells + glassBody(t, inside + lost));
  s += `<rect width="${W}" height="${H}" fill="#05020F" opacity="${(0.72 * (1 - lum) * tw(t, w('brain', 6), l.out.a)).toFixed(3)}"/>` + vignette(0.6, '#05020F');
  return s;
}
const ribs = () => [0, 1, 2, 3, 4, 5].map((i) => [-1, 1].map((s) => L(S([[540 + s * 20, 930 + i * 84], [540 + s * 190, 900 + i * 88], [540 + s * (318 + i * 8), 1000 + i * 92], [540 + s * (268 + i * 12), 1092 + i * 90]], false), '#A9C3FF', 24, { opacity: 0.16 })).join('')).join('');

// What you see: Mars, blurred, and your own eyelids that close.
function marsLids(t, l) {
  const a = l.out.b - 0.06, b = l.man.a - 0.02, q = kf(t, [a, 0.42], [a + 0.1, 0.62, 'out2'], [a + 0.2, 0.5, 'sine'], [b - 0.06, 1.06, 'in2']);
  const view = `<g ${blur(10 + 16 * q)}>${marsSky(t, { dx: 40, dusk: 0.15 }) + marsGround(t, { y: 1330 })}</g>`;
  const top = S([[-200, -400, 0], [1280, -400, 0], [1280, lerp(200, 980, q), 0.5], [860, lerp(-60, 1010, q)], [540, lerp(-120, 1030, q)], [220, lerp(-60, 1010, q)], [-200, lerp(200, 980, q), 0.5]]), low = S([[-200, 2300, 0], [1280, 2300, 0], [1280, lerp(1700, 960, q), 0.5], [860, lerp(1980, 1020, q)], [540, lerp(2060, 1032, q)], [220, lerp(1980, 1020, q)], [-200, lerp(1700, 960, q), 0.5]]);
  return cam(540, 960, 1.1, wob(t, 0.8) * 3, view) + `<g ${blur(20)}>${P(top, lg(['#050106', '#1B0508', '#3E100F']))}${P(low, lg(['#3E100F', '#1B0508', '#050106']))}</g>` + `<rect width="${W}" height="${H}" fill="#050106" opacity="${tw(t, b - 0.2, b - 0.04).toFixed(3)}"/>`;
}
