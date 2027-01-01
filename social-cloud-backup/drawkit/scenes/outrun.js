// Could you outrun a robot? (Sowld)
/* eslint-disable no-undef */
const rw = (l, id, i) => l[id].words[i][1];
const HZ = 1130, GY = 1560;                                                   // the horizon of the track, the ground under the feet

function runTogether(t, l) {                                                  // side by side, you sweat, it does not
  const b = l.last.a - 0.06, dx = t * 1500, p = t * 15.5, up = 0.5 + 0.5 * Math.sin(t * 2.2);
  return cam(560 + wob(t, 7) * 8, 874 + wob(t, 8, 4) * 8, kf(t, [0, 1.14], [b, 1.05, 'sine']), -2 + wob(t, 0.8), stadium(t, dx) + rush(t, 20, 0.5) + shadow(740 + 40 * up, GY + 8, 260) + shadow(330 - 30 * up, GY + 60, 260)
    + G(runner(t, { kind: 'new', phi: p + 1.4, lean: 0.24, eyes: 'dash' }), T(740 + 40 * up, GY - 446, 1.06)) + G(runner(t, { phi: p, lean: 0.3, face: { gx: 0.8, br: 1.1, open: 1.2, sweat: 1, tilt: -0.6, m: { w: 62, o: 0.62, smile: -0.4, teeth: 1.4, tongue: 0 } } }), T(330 - 30 * up, GY - 410, 1.14))) + vignette(0.45, '#060A30');
}
function runSlow(t, l) {                                                      // the champion of last year
  const a = l.last.a - 0.06, b = l.flip.a - 0.08, dx = (t - a) * 170, p = (t - a) * 6.2, wobble = Math.sin((t - a) * 5.1), z = t < l.slow.a - 0.05 ? kf(t, [a, 1.42], [l.slow.a - 0.05, 1.5, 'sine']) : kf(t, [l.slow.a - 0.05, 1.0], [b, 1.12, 'sine']);
  const steam = drops(t, 9, 71, (tt, i, q, w, c, d) => { const u = (tt * (0.5 + 0.3 * q) + w) % 1; return puff(420 - 190 * u + 30 * (c - 0.5), 820 - 330 * u, 20 + 66 * u, (1 - u) * 0.85, ['#FFFFFF', '#EEF2F2', '#C3CDD0']); });
  const cones = [0, 1, 2].map((i) => { const x = (((i * 760 + 500 - dx) % 2280) + 2280) % 2280 - 500; return G(solid(poly([[-42, 0], [-14, -112], [14, -112], [42, 0]]), lg(['#FF9A4A', '#F0621C']), { so: 0.3, sw: 14, sb: 5 }) + P(box(-60, -8, 120, 20, 8), '#D9531A') + P(poly([[-28, -56], [-21, -84], [21, -84], [28, -56]]), '#fff'), T(x, HZ + 116, 1)); }).join('');
  return cam(t < l.slow.a - 0.05 ? 560 : 540, t < l.slow.a - 0.05 ? 850 : 970, z, 0, stadium(t, dx, { dull: 1, crowd: 1 }) + cones + steam + shadow(540, GY + 8, 230, 0.35) + G(runner(t, { kind: 'old', phi: p, amp: 0.5, lean: -0.05 + 0.13 * wobble, tilt: 9 * Math.sin(t * 4), eyes: 'dash', arms: [[0.9 + 0.5 * wobble, 0.9], [-0.4 + 0.5 * Math.cos(t * 6), 1.2]] }), `translate(${f1(540 + 16 * wobble)} ${GY - 418}) rotate(${f1(5 * wobble)}) scale(1.02)`)) + vignette(0.35, '#1C2A30');
}
function runFlip(t, l) {                                                      // you, in flip-flops, with an ice cream
  const a = l.flip.a - 0.08, b = l.then.a - 0.16, go = rw(l, 'flip', 5) - 0.06, dx = (t - a) * 620, p = (t - a) * 8.6, x = 470, pass = kf(t, [a, 620], [go, 330, 'lin'], [b, -330, 'lin']);
  const cone = G(solid(poly([[-30, 0], [30, 0], [0, 108]]), lg(['#F6C27A', '#D9913A']), { so: 0.3, sw: 12, sb: 4 }) + puff(-16, -22, 34, 1, ['#FFE3F0', '#FF9CC6', '#E0609A']) + puff(18, -26, 33, 1, ['#FFFFFF', '#FFF3D6', '#EBD3A0']) + puff(0, -60, 32, 1, ['#D9FFF4', '#7FE8CC', '#3FB89A']), T(0, 0, 1.15));
  const me = runner(t, { phi: p, amp: 0.72, lean: 0.06, shoes: 'flip', arms: [[0.35 + 0.05 * Math.sin(p), 1.9], [-0.7 * Math.sin(p + Math.PI), 1.3]], face: { gx: 0.1, br: 0.5, tilt: 0.2, open: t > go + 0.5 && t < go + 0.62 ? 0.08 : 0.9, m: { w: 64, o: 0, smile: 1.1 } } });
  const [ux, uy] = way_(0.35 + 0.05 * Math.sin(p), 132), [vx, vy] = way_(2.25 + 0.05 * Math.sin(p), 124), hx = -14 + ux + vx + 6, hy = -202 + uy + vy;
  const z = t < go ? kf(t, [a, 2.5], [go, 2.2, 'sine']) : kf(t, [go, 1.16], [go + 0.16, 1.02, 'out3'], [b, 1.08, 'sine']), cy = t < go ? 1500 : 1000;
  return cam(t < go ? 490 : 540, cy, z, 0, stadium(t, dx, { dull: 0.25 }) + shadow(x + pass, GY - 50, 220, 0.35) + G(runner(t, { kind: 'old', phi: (t - a) * 6.2, amp: 0.5, lean: 0.12 * Math.sin(t * 5), tilt: 9 * Math.sin(t * 4), eyes: 'wide' }), T(x + pass, GY - 480, 0.94)) + shadow(x, GY + 40, 240) + G(me + G(cone, T(hx, hy - 20, 1, 6)), T(x, GY - 400 + 8, 1.1))) + vignette(0.4, '#0A1030');
}
function runWake(t, l) {                                                      // August: two lights in the dark
  const a = l.then.a - 0.16, b = l.time.a - 0.14, on = rw(l, 'then', 2) - 0.02, lit = t < on ? 0 : clamp(0.5 + 0.5 * Math.sign(Math.sin((t - on) * 70)) + inv(on + 0.16, on + 0.24, t)), z = kf(t, [a, 2.5], [on, 2.7, 'sine'], [on + 0.2, 2.45, 'out3'], [b, 2.9, 'in2']);
  const sparks = drops(t, 26, 73, (tt, i, p, q, c, d) => { const u = (tt * (0.9 + p) + q) % 1, g = -Math.PI * (0.1 + 0.8 * c); return P(circ(540 + Math.cos(g) * 520 * u, 1240 + Math.sin(g) * 460 * u + 500 * u * u, 5 * (1 - u) + 1), '#FFD27A', { opacity: (lit * (1 - u)).toFixed(2) }); });
  return cam(552, 870, z, 0, bg(['#050720', '#0C1040', '#05071E']) + glow(540, 860, 620, '#3A5CFF', 0.35 + 0.5 * lit) + [0, 1, 2, 3, 4].map((i) => soft(circ(120 + i * 220, 1240, 260, 90), '#8FA6FF', 50, 0.12 + 0.1 * lit)).join('') + G(runner(t, { kind: 'new', phi: 0, lean: 0.16, glow_: lit, eyes: 'angry', legs: [[0.5, 0.7], [-0.4, 0.5]], arms: [[-0.7, 1.4], [0.5, 1.5]] }), T(488, 1234, 1.0)) + sparks) + vignette(0.75, '#000010');
}
function runFast(t, l) {                                                      // it passes once, then we cannot keep up
  const a = l.time.a - 0.14, cut = rw(l, 'time', 1) + 0.06, b = l.one.a - 0.06, k = t - a;
  if (t < cut) { const x = lerp(-260, 1700, inv(a + 0.04, a + 0.36, t)), sh = 26 * Math.exp(-Math.abs(x - 540) / 500); return cam(540 + wob(t, 40) * sh, 1000 + wob(t, 40, 3) * sh, 1.0, 0, stadium(t, 0, { wave: 3 }) + shadow(x, GY + 8, 280) + G(runner(t, { kind: 'new', phi: t * 34, lean: 0.34, eyes: 'angry' }), T(x, GY - 446, 1.06)) + rush(t, 40, 0.9, 700, 1650, '#CFF6FF')) + vignette(0.5, '#060A30'); }
  const dx = t * 4200, p = t * 27, line = tw(t, rw(l, 'bolt', 6) - 0.15, l.bolt.b + 0.3, 'io2'), gx = lerp(1500, -120, line), z = kf(t, [cut, 1.3], [cut + 0.2, 1.08, 'out3'], [l.bolt.a, 1.02, 'sine'], [b, 1.1, 'sine']);
  const gold = line > 0 && line < 1 ? P(poly([[gx + 60, HZ + 40], [gx + 84, HZ + 40], [gx - 210, 2100], [gx - 262, 2100]]), '#FFD23A') + glow(gx - 40, 1500, 420, '#FFD23A', 0.5) + G(P(box(-150, -64, 300, 118, 30), '#FFD23A') + words('9.58', 0, 30, 92, { w: 900, fill: '#3A2400', sd: 0 }), T(gx + 74, HZ - 30, 1)) : '';
  return cam(540 + wob(t, 18) * 12, 1010 + wob(t, 18, 3) * 12, z, -3 + wob(t, 1.2), stadium(t, dx, { wave: 2 }) + rush(t, 46, 0.8) + gold + shadow(600, GY + 8, 270) + [3, 2, 1].map((i) => op(0.12 * (4 - i), G(runner(t - i * 0.03, { kind: 'new', phi: p - i * 0.7, lean: 0.36, eyes: 'dash' }), T(600 - i * 74, GY - 446, 1.06)))).join('') + G(runner(t, { kind: 'new', phi: p, lean: 0.36, eyes: 'dash' }), T(600, GY - 446, 1.06)) + rush(t + 3, 14, 0.9)) + vignette(0.45, '#060A30');
}
function runWall(t, l) {                                                      // the ribbon, the joy, the wall
  const a = l.one.a - 0.06, see = rw(l, 'one', 3) - 0.02, bang = l.stop.b - 0.02, b = l.chase.a - 0.1, wx_ = t < bang ? lerp(3600, 806, inv(see - 0.5, bang, t)) : 806, dx = t < bang ? t * 3300 : bang * 3300, x = 470, after = t - bang;
  const arms = t < see + 0.1 ? [[2.7 + 0.12 * Math.sin(t * 20), 0.3], [2.9, 0.2]] : t < bang ? [[-2.2 + 0.5 * Math.sin(t * 40), 0.7], [2.2 + 0.5 * Math.cos(t * 38), 0.6]] : null, skid = tw(t, bang - 0.5, bang - 0.38);
  const rib = t < see ? L(S([[x + 150, 1180], [x + 40, 1130 + 20 * Math.sin(t * 30)], [x - 170, 1150 + 40 * Math.sin(t * 24)], [x - 420, 1120 + 50 * Math.sin(t * 22 + 1)], [x - 700, 1150]], false), '#FF4F6E', 34) + L(S([[x + 150, 1172], [x + 40, 1122 + 20 * Math.sin(t * 30)], [x - 170, 1142 + 40 * Math.sin(t * 24)], [x - 420, 1112 + 50 * Math.sin(t * 22 + 1)], [x - 700, 1142]], false), '#FFB3C0', 8) : '';
  const conf = drops(t, 50, 75, (tt, i, p, q, c, d) => { const u = (tt * (0.5 + 0.5 * p) + q) % 1; return P(box(-9, -14, 18, 28, 4), ['#FFD23A', '#FF4F6E', '#5FE9FF', '#8F7BFF'][i % 4], { transform: T(1180 * c - 40 - (t < bang ? 260 * u : 0), 1700 * u - 60, 1, 720 * u + i * 40), opacity: 0.95 }); });
  const smoke = skid > 0 ? drops(t, 18, 77, (tt, i, p, q, c, d) => { const age = clamp((t - bang + 0.5) * 2) * p; return puff(x - 40 - 420 * age, GY + 10 - 130 * age * q, 26 + 90 * age, (1 - age) * 0.9, ['#FFFFFF', '#E6EEFF', '#B3C2E6']); }) : '';
  const sq = after > 0 ? 1 - 0.62 * Math.exp(-after * 2.6) * Math.cos(after * 16) * (after < 1.1 ? 1 : 0) : 1, slide = after > 0 ? kf(after, [0, 0], [0.45, 0], [0.8, 60, 'in2']) : 0;
  const bot = after <= 0 ? G(runner(t, { kind: 'new', phi: t * 27, lean: 0.3 - 0.75 * skid, eyes: t < see + 0.1 ? 'happy' : 'wide', arms, ...(skid > 0.5 ? { legs: [[0.75, 0.05], [0.45, 0.15]] } : {}) }), T(x, GY - 446, 1.06))
    : G(runner(t, { kind: 'new', phi: 0, lean: 0.05, eyes: 'cross', dent: 1, cone: after > 0.35 ? 1 : 0, legs: [[0.35, 0.5], [-0.3, 0.45]], arms: [[2.3, 0.4], [-2.4, -0.4]], glow_: 0.75 }), `translate(${f1(720)} ${f1(GY - 446 + slide)}) scale(${(1.06 * clamp(sq, 0.35, 1.25)).toFixed(3)} ${(1.06 * (2 - clamp(sq, 0.72, 1.2))).toFixed(3)})`);
  const shake = after > 0 ? 46 * Math.exp(-after * 7) : 0, z = t < see + 0.1 ? kf(t, [a, 1.12], [see + 0.1, 1.2, 'sine']) : kf(t, [see + 0.1, 0.96], [bang, 1.06, 'sine'], [bang + 0.06, 1.34, 'out3'], [b, 1.24, 'sine']);
  return cam((after > 0 ? 650 : 540) + wob(t, 40) * shake, 1010 + wob(t, 40, 3) * shake, z, wob(t, 30, 5) * shake * 0.08, stadium(t, dx, { wave: 2 }) + (t < bang ? rush(t, 30, 0.7) : '') + (t > see - 0.5 ? mats(wx_, HZ, { hit: after > 0 ? Math.exp(-after * 5) : 0 }) : '') + smoke + shadow(after > 0 ? 720 : x, GY + 8, 260) + rib + bot + conf + (after > 0 ? burst(after, 800, 1130, { r0: 120, r1: 900, n: 22, w: 30, c: '#FFF3A0', d: 0.4 }) : '')) + (after > 0 && after < 0.12 ? `<rect width="${W}" height="${H}" fill="#fff" opacity="${(0.9 * (1 - after / 0.12)).toFixed(2)}"/>` : '') + vignette(0.45, '#060A30');
}
function runChase(t, l) {                                                     // it comes after you; you step aside
  const a = l.chase.a - 0.1, step = rw(l, 'side', 1) - 0.06, bang = step + 0.52, b = l.ask.a - 0.12, after = t - bang, stopx = tw(t, step, step + 0.2, 'back'), dx = t < step ? t * 1900 : step * 1900, near = kf(t, [a, 180], [step, 40, 'sine']);
  const me = stopx <= 0 ? runner(t, { phi: t * 18, lean: 0.32, face: { gx: -0.9, br: 1.2, open: 1.25, sweat: 1, tilt: -0.5, m: { w: 60, o: 0.8, smile: -0.2, round: 0.2, teeth: 1.2 } } })
    : runner(t, { phi: 0, lean: -0.04, legs: [[0.06, 0.02], [-0.1, 0.02]], arms: after > 0.3 ? [[0.75, 1.5], [-0.75, -1.5]] : [[0.15, 0.3], [-0.1, 0.2]], face: { gx: after > 0 ? (after < 0.3 ? 0.9 : 0) : -0.7, br: after > 0.3 ? 0.9 : 0.3, open: 1, m: after > 0.3 ? { w: 58, o: 0, smile: 0.6 } : { w: 44, o: 0, smile: 0 } } });
  const mx = lerp(700, 250, stopx), my = lerp(0, 150, stopx), wall = t < step ? 2400 : lerp(1400, 520, tw(t, step, bang, 'lin')), bx = t < step ? 700 - 430 - near : lerp(230, 850, inv(step, bang, t));
  const bot = after < 0 ? G(runner(t, { kind: 'new', phi: t * 25, lean: 0.34, eyes: t < step + 0.12 ? 'angry' : 'wide', arms: t < step ? null : [[1.6, 0.2], [1.9, 0.2]] }), T(bx, GY - 470, 1.0)) : '';
  const bits = after > 0 ? [...Array(26)].map((_, i) => { const g = Math.PI * (0.75 + 0.5 * h1(i, 3)), v = 500 + 900 * h1(i, 4); return P(blob(0, 0, 18 + 26 * h1(i, 5), i, 0.3, 6), ['#5FD3FF', '#1E8FE8', '#BFE9FF'][i % 3], { transform: T(850 + Math.cos(g) * v * after, 1080 - 300 * after - Math.sin(g) * v * 0.6 * after + 1900 * after * after, 1, 400 * after * (h1(i, 6) - 0.5)) }); }).join('') : '';
  const shake = after > 0 ? 40 * Math.exp(-after * 7) : 0;
  return cam(kf(t, [step, 540], [bang, 590, 'sine']) + wob(t, 40) * shake, 945 + wob(t, 40, 3) * shake, kf(t, [a, 1.12], [step, 1.0, 'sine'], [b, 1.05, 'sine']), 0, stadium(t, dx, { wave: 1 }) + (t < step + 0.1 ? rush(t, 22, 0.55) : '') + mats(wall, HZ, { hole: after > 0 ? 1 : 0 }) + (after < 0 ? shadow(bx, GY - 16, 240) : '') + bot + bits + (after > 0 ? burst(after, 850, 1100, { r0: 200, r1: 900, n: 20, w: 26, c: '#FFF3A0' }) + (after > 0.35 ? G(P(circ(0, 0, 9), '#C9FBFF') + P(circ(52, 0, 9), '#C9FBFF') + glow(0, 0, 46, '#5FE9FF', 0.8) + glow(52, 0, 46, '#5FE9FF', 0.8), T(826, HZ - 300, 1.4)) : '') : '') + shadow(mx, GY + 20 + my, 250) + G(me, T(mx, GY - 410 + my, 1.12))) + vignette(0.45, '#060A30');
}
function runAsk(t, l, T0) {                                                   // at the start again, with a plaster on its head
  const a = l.ask.a - 0.12, z = kf(t, [a, 1.16], [T0.total, 1.26, 'sine']), turn = tw(t, l.ask.a + 0.5, l.ask.a + 0.8, 'back');
  return cam(560, 870, z, 0, stadium(t, 0, { wave: 2 }) + P(poly([[640, HZ + 44], [668, HZ + 44], [350, 2300], [276, 2300]]), '#fff') + shadow(760, GY + 8, 250) + shadow(320, GY + 60, 250)
    + G(runner(t, { kind: 'new', phi: 0, lean: 0.02, eyes: turn > 0.5 ? 'happy' : 'dash', patch: 1, dent: 1, legs: [[0.16, 0.06], [-0.18, 0.06]], arms: [[0.2, 0.5], [-0.2, 0.3]], tilt: -9 * turn }), T(760, GY - 446 - 8 * Math.abs(Math.sin(t * 3)), 1.06))
    + G(runner(t, { phi: 0, lean: 0.02, legs: [[0.12, 0.04], [-0.16, 0.04]], arms: [[-0.7, 1.9], [0.75, -1.9]], face: { gx: 0.9 * (1 - turn), br: 0.4 + 0.6 * turn, tilt: turn * 0.4, open: t > l.ask.a + 0.35 && t < l.ask.a + 0.46 ? 0.08 : 1, m: { w: 60, o: 0, smile: 0.2 + 0.7 * turn } } }), T(320, GY - 392, 1.14))) + vignette(0.45, '#060A30');
}

window.SCENE = (t, T0) => {
  const l = T0.lines, cuts = [[l.last.a - 0.06, runTogether], [l.flip.a - 0.08, runSlow], [l.then.a - 0.16, runFlip], [l.time.a - 0.14, runWake], [l.one.a - 0.06, runFast], [l.chase.a - 0.1, runWall], [l.ask.a - 0.12, runChase], [T0.total + 1, runAsk]];
  let s = cuts.find(([b]) => t < b)[1](t, l, T0);
  const plate = (x, y, txt, k, c = ['#FF5247', '#E3222B']) => G(soft(box(-250, -98, 500, 186, 54), '#050A30', 26, 0.5) + P(box(-250, -98, 500, 186, 54), lg(c)) + words(txt, 0, 54, 158, { w: 860, sd: 0, ls: -0.03 }), T(x, y, k));
  const s2 = l.time.a - 0.02, d2 = clamp((t - s2) / Math.max(0.2, l.time.b - s2 - 0.1));
  if (t > s2) s += rise(t, s2, l.bolt.a - 0.06, plate(540, 330, (8.64 * d2).toFixed(2), 1 + 0.18 * pulse(t, l.time.b - 0.1, 0.5)));
  return s + grain('grain', 0.08, 'overlay');
};
