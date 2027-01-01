// A stadium at night, you, and robots that run. Everybody runs to the right; the hip is at (0, 0), the ground at y = 425.
/* eslint-disable no-undef, no-unused-vars */
const way_ = (a, l) => [Math.sin(a) * l, Math.cos(a) * l];                    // an angle from straight down, forward is positive

// kind: 'you', 'old' (the robot of last year) or 'new'. phi is where the stride is, amp how wide it is.
function runner(t, o = {}) {
  const { kind = 'you', phi = 0, amp = 1, lean = 0.2, shoes = 'sneaker', face = {}, eyes = 'dash', glow_ = 1, arms = null, legs = null, tilt = 0, dent = 0, cone = 0, patch = 0 } = o, you = kind === 'you', k = SKINS.tan;
  const lk = { sh: '#1A2350', so: 0.5, sx: -12, sy: -12, sw: 36, sb: 13, lo: 0.8, lx: 8, ly: 9, lw: 14, lb: 6 }, sk = { sh: k.dark, so: 0.45, sx: -12, sy: -12, sw: 34, sb: 13, lo: 0.4, lw: 12, lb: 6 };
  const white = kind === 'old' ? lg(['#EDEFE9', '#C9CCC4', '#8E9490'], 0, 0, 1, 0.4) : lg(['#FFFFFF', '#E1E6F2', '#98A3C4'], 0, 0, 1, 0.4), dark = lg(['#4A526C', '#161B2C']), skin = lg([k.lite, k.base, mix(k.base, k.deep, 0.4)], 0, 0, 1, 0.4);
  const S1 = way_(Math.PI - lean, 236), sx = S1[0], sy = S1[1];
  const leg = (p, far) => {
    const [a1, k1] = legs ? legs[far ? 1 : 0] : [0.1 + 0.74 * amp * Math.sin(p), 0.2 + 1.5 * amp * Math.max(0, Math.cos(p)) ** 1.2], a2 = a1 - k1, [kx, ky] = way_(a1, 196), [dx, dy] = way_(a2, 196), fx = kx + dx, fy = ky + dy, fa = legs ? 0 : clamp(a2 * 0.9, -1.35, 0.25);
    const foot = shoes === 'flip' && you ? G(solid(S([[-46, -10], [20, -20], [92, 4], [100, 22], [-50, 22]]), skin, sk) + solid(box(-60, 20 + 12 * Math.max(0, Math.sin(p * 1 + 2)), 176, 20, 10), lg(['#FF8FC0', '#E0267F']), { so: 0.3, sw: 8, sb: 3 }) + L('M10 -16L52 20', '#E0267F', 11), T(fx, fy + 8, 1, -fa * 57.3))
      : G(solid(S([[-54, -34], [6, -38], [54, -14], [104, 4], [106, 28, 0.4], [-60, 30, 0.4]]), you ? lg(['#FFFFFF', '#FF6A4A', '#D8362A']) : dark, { so: 0.35, sw: 20, sb: 7, lo: 0.6, lw: 10, lb: 4 }) + (you ? L('M-58 32H104', '#fff', 11) : ''), T(fx, fy + 4, 1, -fa * 57.3));
    const w = far ? 0.92 : 1, body = you ? solid(limb(kx, ky, 40 * w, fx, fy, 27 * w), skin, sk) + foot + solid(limb(0, 0, 66 * w, kx * 0.94, ky * 0.94, 50 * w), lg(['#4B6BFF', '#2A3FC8', '#1B2A8A'], 0, 0, 1, 0.4), lk)
      : solid(limb(kx, ky, 26, fx, fy, 20), dark, { so: 0.3, sw: 14, sb: 5 }) + foot + solid(limb(kx + dx * 0.1, ky + dy * 0.1, 44, kx + dx * 0.72, ky + dy * 0.72, 32), white, lk) + solid(limb(0, 0, 58, kx * 0.8, ky * 0.8, 46), white, lk) + solid(circ(kx, ky, 31), dark, { so: 0.3, sw: 12, sb: 4 }) + P(circ(kx, ky, 12), kind === 'old' ? '#8A8F88' : '#FF7A2F');
    return far ? `<g opacity="1">${body}</g>` + '' : body;
  };
  const arm = (p, far) => {
    const [b1, e1] = arms ? arms[far ? 1 : 0] : [-0.15 - 0.95 * amp * Math.sin(p), 1.55], b2 = b1 + e1, x0 = sx * 0.9, y0 = sy * 0.86, [ex, ey] = way_(b1, 132), [hx, hy] = way_(b2, 124), x1 = x0 + ex, y1 = y0 + ey, x2 = x1 + hx, y2 = y1 + hy;
    return you ? solid(limb(x1, y1, 30, x2, y2, 23), skin, sk) + solid(circ(x2 + 6, y2 - 2, 30), skin, sk) + solid(limb(x0, y0, 44, x0 + ex * 0.72, y0 + ey * 0.72, 38), lg(['#3FE0C5', '#12A594'], 0, 0, 1, 0.4), lk) : solid(limb(x1, y1, 20, x2, y2, 17), dark, { so: 0.3, sw: 12, sb: 4 }) + solid(S([[x2 - 26, y2 - 24], [x2 + 30, y2 - 26], [x2 + 40, y2 + 10], [x2 + 8, y2 + 32], [x2 - 28, y2 + 16]]), dark, { so: 0.3, sw: 12, sb: 4 }) + solid(limb(x0, y0, 46, x0 + ex * 0.86, y0 + ey * 0.86, 33), white, lk) + solid(circ(x1, y1, 24), dark, { so: 0.3, sw: 10, sb: 4 }) + solid(limb(x1 + hx * 0.12, y1 + hy * 0.12, 31, x1 + hx * 0.66, y1 + hy * 0.66, 24), white, lk);
  };
  const g = lean * 57.3, torso = you ? G(solid(S([[-86, 30], [-104, -90], [-96, -196], [-40, -254], [44, -250], [96, -196], [104, -90], [88, 30], [0, 44]]), lg(['#5FF0D8', '#17B8A4', '#0B7F78'], 0, 0, 1, 0.4), { ...lk, sw: 60, sb: 22, inner: L('M-110 -96H110', '#fff', 26, { opacity: 0.85 }) }), `rotate(${f1(g)})`)
    : G(solid(S([[-60, 26], [-66, -40], [-50, -100], [50, -100], [66, -40], [60, 26], [0, 44]]), dark, { so: 0.35, sw: 30, sb: 11 }) + solid(S([[-104, -88], [-118, -190], [-72, -262], [60, -266], [120, -200], [112, -96], [40, -64], [-56, -64]]), white, { ...lk, sw: 56, sb: 20, inner: P('M-140 -150H140V-124H-140Z', kind === 'old' ? '#9AA39A' : '#FF7A2F') }) + (kind === 'new' ? glow(30, -196, 60, '#5FE9FF', 0.9 * glow_) + P(circ(30, -196, 17), '#D6FAFF') : P(circ(30, -196, 17), '#5E665E')), `rotate(${f1(g)})`);
  const nx = sx * 1.32, ny = sy * 1.3, heads = you ? G(head(t, { skin: k, ink: '#2B1822', neck: 0, turn: 1.7, ...face }), T(nx + 22, ny - 118, 0.44, g * 0.35 + tilt)) : G(robotHead(t, { eyes, old: kind === 'old', on: glow_, dent, cone, patch }), T(nx + 14, ny - 92, 1, g * 0.3 + tilt));
  const neck = you ? solid(limb(sx * 0.96, sy * 0.96, 36, nx + 6, ny - 40, 34), skin, sk) : solid(limb(sx * 0.96, sy * 0.96, 26, nx, ny - 30, 24), dark, { so: 0.3, sw: 12, sb: 4 });
  const bob = legs ? 0 : -20 * amp * Math.abs(Math.cos(phi));
  return G(G(arm(phi + Math.PI, true) + leg(phi + Math.PI, true), '', { filter: undefined }) + G(neck + leg(phi, false) + torso + heads + arm(phi, false)), `translate(0 ${f1(bob)})`);
}
// Its face: a dark visor and two lights. eyes: dash, happy, wide, cross (after the wall), off, angry.
function robotHead(t, o = {}) {
  const { eyes = 'dash', old = false, on = 1, dent = 0, cone = 0, patch = 0 } = o, c = old ? '#B9F0A0' : '#C9FBFF', gl = old ? '#8FD070' : '#5FE9FF', blink = ((t + 0.5) * 0.45 % 1) < 0.045 ? 0.12 : 1;
  const one = (x) => (eyes === 'happy' ? L(`M${x - 24} 10Q${x} -28 ${x + 24} 10`, c, 15) : eyes === 'wide' ? P(circ(x, -4, 27), c) + P(circ(x, -4, 11), '#0A1022') : eyes === 'cross' ? L(`M${x - 18} -22L${x + 18} 14M${x + 18} -22L${x - 18} 14`, c, 13) : eyes === 'angry' ? P(S([[x - 26, x < 30 ? -18 : -2, 0.3], [x + 26, x < 30 ? -2 : -18, 0.3], [x + 22, 18], [x - 22, 18]]), c) : P(box(x - 16, -4 - 25 * blink, 32, 50 * blink, 16), c));
  return solid(S([[-124, 20], [-128, -60], [-84, -116], [20, -124], [104, -98], [134, -30], [124, 50], [70, 92], [-60, 88]]), old ? lg(['#EDEFE9', '#C9CCC4', '#8E9490']) : lg(['#FFFFFF', '#E4E8F3', '#A3ADCB']), { sh: '#1A2350', so: 0.5, sx: -16, sy: -18, sw: 46, sb: 17, lo: 0.9, lw: 18, lb: 7 })
    + solid(S([[-64, 12], [-62, -56], [0, -80], [92, -68], [122, -20], [110, 40], [50, 58], [-38, 50]]), lg(['#0A1022', '#1A2747', '#0C1530']), { so: 0.4, sw: 16, sb: 6, lo: 0.25, li: '#7FD0FF' }) + op(on, glow(2, -4, 62, gl, 0.7) + glow(74, -4, 62, gl, 0.7) + one(2) + one(74)) + P(S([[-44, -44], [-6, -66], [54, -66], [4, -50], [-34, -30]]), '#fff', { opacity: 0.22 })
    + solid(circ(-92, -18, 27), lg(['#4A526C', '#1B2032']), { so: 0.3, sw: 10, sb: 4 }) + P(circ(-92, -18, 11), old ? '#8A8F88' : '#FF7A2F') + (old ? L('M-60 -112L-84 -188', '#8E9490', 9) + P(circ(-86, -194, 15), '#D65A4A') : '')
    + (dent ? L('M20 -122L34 -96L22 -84L42 -62', '#5E6890', 8) + P(S([[-20, -122], [10, -108], [44, -120], [30, -98], [-6, -96]]), '#7E88AC', { opacity: 0.55 }) : '') + (patch ? G(P(box(-52, -16, 104, 32, 16), '#F2B48C') + P(box(-18, -16, 36, 32, 4), '#E39A70') + [-36, -28, 28, 36].map((x) => P(circ(x, -5, 3), '#C47B52') + P(circ(x, 7, 3), '#C47B52')).join(''), T(-20, -92, 1, -24)) : '')
    + (cone ? [0, 1, 2, 3].map((i) => { const a = t * 5 + i / 4 * TAU; return G(P(poly([...Array(10)].map((_, j) => { const r = j % 2 ? 11 : 27, g = j / 10 * TAU - Math.PI / 2; return [Math.cos(g) * r, Math.sin(g) * r]; })), '#FFD84A'), T(Math.cos(a) * 170, -150 + Math.sin(a) * 42, 0.8 + 0.25 * Math.sin(a), t * 90)); }).join('') : '');
}

// The stadium from the side. dx is how far we ran; the far things move less.
function stadium(t, dx, o = {}) {
  const { night = 1, dull = 0, hz = 1130, crowd = 1, wave = 0 } = o, c = (a, b) => mix(a, b, dull);
  const wrap = (x, w, d) => (((x - dx * d) % w) + w) % w;
  let s = bg([[0, c('#0C1246', '#8FA9BE')], [0.3, c('#2A2F9A', '#B9CBD6')], [0.55, c('#6B4BD8', '#D9E0DC')]]);
  for (let i = 0; i < 3; i++) { const x = wrap(i * 620 + 200, 1860, 0.06) - 400; s += `<g ${blur(3)}>` + P(poly([[x - 14, 120], [x + 14, 120], [x + 20, 760], [x - 20, 760]]), c('#1B2166', '#7E8F9C')) + '</g>' + (dull ? '' : glow(x, 130, 420, '#DDE6FF', 0.75)) + P(box(x - 110, 80, 220, 96, 16), c('#D9E2FF', '#A9B8C2')) + [0, 1, 2, 3].map((j) => P(circ(x - 78 + j * 52, 128, 19), c('#FFFFFF', '#D3DDE2'))).join(''); }
  s += P(S([[-300, 640, 0], [100, 560], [540, 530], [980, 560], [1400, 640, 0], [1400, hz, 0], [-300, hz, 0]]), lg([c('#2B2C86', '#93A3AE'), c('#141650', '#6E7E8A')]));
  if (crowd) for (let r = 0; r < 9; r++) for (let i = 0; i < 26; i++) { const x = wrap(i * 58 + (r % 2) * 29, 1508, 0.16) - 200, y = 640 + r * 50 - 60 * Math.cos((x - 540) / 900) + 7 * Math.sin(t * 8 + i * 1.7 + r) * (0.4 + wave), h = h1(i * 13 + r, 4); s += P(circ(x, y, 17), ['#FFB68A', '#C98359', '#F7CBA8', '#8E5A3C'][Math.floor(h * 4)], { opacity: 0.9 }) + P(box(x - 21, y + 15, 42, 34, 14), c(['#FF5F8F', '#4FD6E8', '#FFC93A', '#8F7BFF', '#5FE08A'][Math.floor(h1(i * 7 + r, 9) * 5)], '#8FA0AA'), { opacity: 0.85 }); }
  s += P(`M-600 ${hz - 96}H1700V${hz}H-600Z`, lg([c('#FFFFFF', '#E6EAEA'), c('#C9D2F2', '#B9C2C4')])) + [...Array(7)].map((_, i) => P(box(wrap(i * 300, 2100, 0.62) - 500, hz - 82, 250, 66, 10), c(['#FF4F6E', '#FFB51F', '#19B5C9', '#7A5CFF'][i % 4], '#9FB0B8'))).join('');
  s += P(`M-600 ${hz}H1700V2500H-600Z`, lg([[0, c('#2E6BFF', '#A85B48')], [0.2, c('#2158E8', '#9C5040')], [1, c('#0F2C94', '#6E342C')]]));
  [40, 118, 236, 410, 660].forEach((y, i) => { s += P(`M-600 ${hz + y}H1700V${hz + y + 7 + i * 4}H-600Z`, '#fff', { opacity: 0.85 }); });
  for (let i = 0; i < 6; i++) { const x = wrap(i * 520, 3120, 1.0) - 900; s += P(poly([[x, hz + 44], [x + 16, hz + 44], [x - 300, 2300], [x - 356, 2300]]), '#fff', { opacity: 0.35 }); }
  return s;
}
const rush = (t, n = 26, o = 0.55, y0 = 200, y1 = 1900, c = '#fff') => drops(t, n, 61, (tt, i, a, b, c2, d) => { const u = ((tt * (2.6 + 2 * a) + b) % 1), y = lerp(y0, y1, c2); return L(`M${f1(1500 - 2300 * u)} ${f1(y)}h${f1(260 + 420 * d)}`, c, 4 + 9 * a, { opacity: (o * Math.sin(Math.PI * u)).toFixed(2) }); });
const shadow = (x, y, w, o = 0.45) => soft(circ(x, y, w, w * 0.13), '#050A30', 14, o);
// A padded wall, seen from the side of the track: blue mats. hole leaves the shape of a robot in it.
function mats(x, hz, o = {}) {
  const { hole = 0, hit = 0, c = ['#5FD3FF', '#1E8FE8', '#0F4FA8'] } = o, y0 = hz - 560;
  let s = soft(box(x - 30, y0 + 20, 900, 1300, 20), '#050A30', 30, 0.5);
  for (let i = 0; i < 5; i++) { const y = y0 + i * 236, d = hit * 46 * Math.exp(-(((y + 118 - (hz + 60)) / 300) ** 2)); s += solid(S([[x + d, y + 8, 0.4], [x + 860, y + 8, 0.2], [x + 860, y + 228, 0.2], [x + d, y + 228, 0.4], [x - 16 + d * 1.4, y + 118]]), lg(c), { sh: '#06224E', so: 0.45, sx: 20, sy: -20, sw: 50, sb: 18, lo: 0.7 }); }
  return s + (hole ? P(HOLE, '#071233', { transform: `translate(${x + 330} ${hz + 40})` }) + L(HOLE, '#BFE9FF', 9, { transform: `translate(${x + 330} ${hz + 40})`, opacity: 0.8 }) : '');
}
// The outline a robot leaves in a wall: arms up, legs apart.
const HOLE = S([[-60, -420, 0.6], [60, -420, 0.6], [96, -340], [66, -270], [150, -236], [232, -360], [292, -330], [214, -140], [120, -96], [112, 60], [170, 300], [196, 420, 0.5], [70, 420, 0.5], [6, 180], [-60, 420, 0.5], [-190, 420, 0.5], [-160, 300], [-108, 60], [-118, -96], [-214, -140], [-292, -330], [-232, -360], [-150, -236], [-66, -270], [-96, -340]]);
