// Hands that play rock, paper, scissors: a person's and a robot's. They point to the right, seen from the back, thumb up.
/* eslint-disable no-undef, no-unused-vars */
// index, middle, ring, little, thumb: 0 is curled, 1 is stretched. Anything between is a hand that opens.
const ROCK = [0, 0, 0, 0, 0], PAPER = [1, 1, 1, 1, 1], CUT = [1, 1, 0, 0, 0];
const handMix = (a, b, q) => a.map((x, i) => lerp(x, b[i], q));

function bones(f, v = 0) {                                                    // v opens the two fingers like a pair of scissors
  const base = [[104, -94], [120, -33], [116, 30], [98, 88]], len = [210, 236, 214, 166], R = [37, 38, 36, 31], ang = [-6 - 12 * v, -1 + 12 * v, 4, 11];
  const fingers = base.map(([x, y], i) => { const e = clamp(f[i]), a = ang[i] * (0.35 + 0.65 * e) / 57.3, p = len[i] * 0.46 * lerp(0.62, 1, e), q = len[i] * 0.54 * Math.cos((1 - e) * 2.9), x1 = x + Math.cos(a) * p, y1 = y + Math.sin(a) * p; return { x, y, x1, y1, x2: x1 + Math.cos(a) * q, y2: y1 + Math.sin(a) * q, r: R[i], a, e }; });
  const e = clamp(f[4]);
  return { fingers, thumb: [[-34, -92], [lerp(46, 40, e), lerp(-134, -186, e)], [lerp(116, 104, e), lerp(-132, -254, e)]] };
}
const PALM = S([[-156, -80], [-30, -122], [92, -134], [150, -74], [154, 56], [108, 122], [-24, 116], [-156, 82]]);

function playHand(t, o = {}) {
  const { robot = false, k = SKINS.tan, sleeve = '#17B8A4', f = ROCK, v = 0, arm = 980 } = o, b = bones(f, v);
  const look = { sh: robot ? '#1A2350' : k.dark, so: robot ? 0.5 : 0.45, sx: -8, sy: -14, sw: 32, sb: 12, lo: robot ? 0.9 : 0.5, lx: 7, ly: 9, lw: 13, lb: 5 };
  const main = robot ? lg(['#FFFFFF', '#E1E6F2', '#9CA7C6']) : lg([k.lite, k.base, mix(k.base, k.deep, 0.35)]), end = robot ? lg(['#66708E', '#2E364F', '#161B2C']) : main;
  const finger = (g) => { const n = clamp((g.e - 0.6) / 0.3); return solid(limb(g.x1, g.y1, g.r * 0.95, g.x2, g.y2, g.r * 0.8), end, look) + (!robot && n > 0 ? G(P(box(-18, -g.r * 0.46, 40, g.r * 0.92, 14), mix(k.lite, '#FFD6D6', 0.6), { opacity: (0.9 * n).toFixed(2) }), `translate(${f1(g.x2 + Math.cos(g.a) * 2)} ${f1(g.y2 + Math.sin(g.a) * 2)}) rotate(${f1(g.a * 57.3)})`) : '') + solid(limb(g.x, g.y, g.r, g.x1, g.y1, g.r * 0.95), main, look) + (robot ? solid(circ(g.x1, g.y1, g.r * 0.62), end, { so: 0.3, sw: 8, sb: 3, lo: 0.4, lw: 6, lb: 2 }) + P(circ(g.x1, g.y1, g.r * 0.24), '#FF7A2F') : ''); };
  const [a0, a1, a2] = b.thumb, thumb = solid(limb(a1[0], a1[1], 37, a2[0], a2[1], 30), end, look) + solid(limb(a0[0], a0[1], 46, a1[0], a1[1], 38), main, look) + (robot ? solid(circ(a1[0], a1[1], 23), end, { so: 0.3, sw: 8, sb: 3, lo: 0.4, lw: 6, lb: 2 }) + P(circ(a1[0], a1[1], 9), '#FF7A2F') : '');
  const fore = robot ? solid(limb(-170, 0, 72, -300, 0, 72), end, { so: 0.35, sw: 30, sb: 11 }) + solid(limb(-arm, 10, 142, -290, 0, 104), main, { ...look, sw: 60, sb: 22, lw: 20, lb: 8, inner: P(`M-430 -200H-392V200H-430Z`, '#FF7A2F') })
    : solid(limb(-arm, 8, 130, -120, 0, 82), main, { ...look, sw: 50, sb: 18 }) + solid(S([[-arm - 80, -168, 0.3], [-430, -136, 0.5], [-366, -128, 0.4], [-350, 0], [-366, 128, 0.4], [-430, 140, 0.5], [-arm - 80, 184, 0.3]]), lg([mix(sleeve, '#ffffff', 0.32), sleeve, mix(sleeve, '#00202A', 0.35)]), { sh: '#053038', so: 0.42, sx: -14, sy: -22, sw: 56, sb: 20, lo: 0.6 }) + L('M-392 -118Q-366 0 -392 122', mix(sleeve, '#ffffff', 0.45), 13, { opacity: 0.8 });
  const back = robot ? solid(PALM, main, { ...look, sw: 54, sb: 20, inner: P('M-104 -200H-76V200H-104Z', '#FF7A2F') }) + b.fingers.map((g) => P(circ(g.x - 4, g.y, 15), '#232A40')).join('')
    : solid(PALM, main, { ...look, sw: 54, sb: 20 }) + b.fingers.map((g) => L(`M${f1(g.x - 6)} ${f1(g.y - 17)}Q${f1(g.x + 9)} ${f1(g.y)} ${f1(g.x - 6)} ${f1(g.y + 17)}`, k.deep, 6, { opacity: (0.75 - 0.35 * g.e).toFixed(2) })).join('');
  return fore + thumb + b.fingers.slice().reverse().map(finger).join('') + back;
}
// The same hand as a flat sign, one colour.
const handSign = (f, v, c) => { const b = bones(f, v), [a0, a1, a2] = b.thumb; return P(PALM, c) + b.fingers.map((g) => P(limb(g.x, g.y, g.r, g.x1, g.y1, g.r * 0.95), c) + P(limb(g.x1, g.y1, g.r * 0.95, g.x2, g.y2, g.r * 0.8), c)).join('') + P(limb(a0[0], a0[1], 46, a1[0], a1[1], 38), c) + P(limb(a1[0], a1[1], 37, a2[0], a2[1], 30), c); };

// Our robot down to its chest, seen from the front.
function robotBust(t, o = {}) {
  const { eyes = 'dash', tilt = 0, glowOn = 1 } = o;
  return solid(limb(0, 40, 46, 0, 300, 62), lg(['#4A526C', '#161B2C']), { so: 0.3, sw: 20, sb: 7 }) + solid(S([[-270, 330], [-120, 252], [130, 252], [280, 330], [330, 520], [346, 1200, 0], [-336, 1200, 0], [-320, 520]]), lg(['#FFFFFF', '#E1E6F2', '#98A3C4']), { sh: '#1A2350', so: 0.5, sw: 80, sb: 30, lo: 0.9, inner: P('M-400 560H400V602H-400Z', '#FF7A2F') }) + op(glowOn, glow(0, 440, 100, '#5FE9FF', 0.9) + P(circ(0, 440, 27), '#D6FAFF')) + G(robotHead(t, { eyes }), T(-12, 0, 1.16, tilt));
}
