// Why does your throat hurt before crying? (Good Message Studio)
/* eslint-disable no-undef */
const wd = (l, id, i) => l[id].words[i][1];

function lumpHook(t, l) {                                                     // her face, the red ball in the throat
  const end = l.feels.a - 0.06, z = kf(t, [0, 1.0], [end - 0.35, 1.08, 'sine'], [end, 2.6, 'in3']), cy = kf(t, [0, 970], [end - 0.35, 990, 'sine'], [end, 1450, 'in3']);
  const blink = t > 0.62 && t < 0.74 ? 0.1 : 0.86;
  return cam(540, cy, z, wob(t, 0.5) * 0.8, nightRoom(t) + G(herFace(t, { lump: 1, face: { open: blink, gx: 0.12 * wob(t, 0.9), gy: -0.1, m: { w: 44 + 3 * wob(t, 9), o: 0, smile: -0.7 } } }), T(540, 1010, 1.12))) + vignette(0.5, '#0A0524');
}
function lumpRoom1(t, l) {                                                    // it feels closed, it is open
  const a = l.feels.a - 0.06, op1 = wd(l, 'feels', 5) + 0.02, lever = kf(t, [a, 0.2], [wd(l, 'feels', 4) - 0.1, 1, 'io2'], [op1, 1], [op1 + 0.24, -1, 'back']);
  const done = t > op1 + 0.2;
  return cam(540 + wob(t, 24) * 12 * pulse(t, op1 + 0.16, 0.4), 960, kf(t, [a, 1.5], [a + 0.4, 1.06, 'out3'], [op1, 1.0, 'sine'], [op1 + 0.3, 1.1, 'out3']), 0, throatRoom(t, { lever, air: done ? 1.6 : 0, blue: { mood: done ? 'proud' : 'strain' }, red: { mood: done ? 'panic' : 'strain' } }) + `<rect x="-600" y="-600" width="2300" height="3200" fill="#1A0420" opacity="${(0.45 * (1 - tw(t, op1, op1 + 0.25))).toFixed(3)}"/>` + burst(t - op1 - 0.12, 540, 700, { r0: 200, r1: 900, n: 20, w: 20, c: '#D9F8FF' })) + vignette(0.5, '#1A0420');
}
function lumpAlarm(t, l) {                                                    // the alarm in the head, the heart that runs
  const a = l.alarm.a - 0.1, b = l.open.a - 0.06, on = 0.5 + 0.5 * Math.sin((t - a) * 17), z = kf(t, [a, 1.9], [wd(l, 'alarm', 3), 1.7, 'sine'], [b, 1.24, 'io3']), cy = kf(t, [a, 290], [wd(l, 'alarm', 3), 330, 'sine'], [b, 700, 'io3']);
  const inside = glow(540, 262, 520, '#FF3048', 0.35 + 0.55 * on) + ribs() + G(lungs(t, 0.5 + 0.5 * Math.sin(t * 13), undefined), T(540, 1130, 1.12)) + blood(t * 2.4, 0) + G(heart(t * 1.9), T(560, 1230, 1.1 + 0.1 * on)) + G(brain(t, { lit: (i) => 0.45 + 0.55 * Math.abs(Math.sin(t * 9 + i)), hot: { 5: '#FF2A3C', 11: '#FF2A3C', 3: '#FF7A4A', 9: '#FF7A4A' } }), T(540, 262, 0.66));
  const rays = [0, 1].map((k) => { const g = (t - a) * 5 + k * Math.PI; return P(poly([[540, 40], [540 + Math.cos(g - 0.22) * 1700, 40 + Math.sin(g - 0.22) * 1700], [540 + Math.cos(g + 0.22) * 1700, 40 + Math.sin(g + 0.22) * 1700]]), rg([[0, '#FF6A6A', 0.75], [1, '#FF1F3A', 0]], 540, 40, 1300, true)); }).join('');
  const siren = G(solid(S([[-74, 60, 0.3], [-70, -20], [0, -84], [70, -20], [74, 60, 0.3]]), rg([[0, '#FFE1DA'], [0.4, '#FF5148'], [1, '#B40F2C']], 0.5, 0.45, 0.7), { so: 0.3, sw: 30, sb: 10, lo: 0.8 }) + solid(box(-104, 48, 208, 46, 18), lg(['#8C84AE', '#3A2E5C']), { so: 0.3, sw: 18, sb: 7 }), T(540, 6, 1.0 + 0.05 * on));
  return cam(540 + wob(t, 22) * 5, cy, z, wob(t, 18, 5) * 0.5, bg(['#5A1246', '#3A0C3E', '#1E0628']) + rays + glassBody(t, inside, { c: ['#5B2A8E', '#3E1F73', '#260F4C'], rim: '#FF9BB8' }) + siren) + vignette(0.6, '#14021A');
}
function lumpOpen(t, l) {                                                     // wider than normal, and down with the air
  const a = l.open.a - 0.06, wide = tw(t, wd(l, 'open', 5) - 0.05, wd(l, 'open', 5) + 0.5, 'back'), cut = wd(l, 'open', 8) - 0.1;
  if (t < cut) return cam(540 + wob(t, 24) * 8 * wide * (1 - inv(cut - 0.3, cut, t)), kf(t, [a, 990], [cut - 0.3, 940, 'sine'], [cut, 760, 'in3']), kf(t, [a, 1.0], [cut - 0.3, 1.08, 'sine'], [cut, 3.1, 'in3']), 0, throatRoom(t, { lever: -1 - 0.4 * wide, wide: wide * 1.25, air: 1 + 1.2 * wide, blue: { mood: wide > 0.05 ? 'strain' : 'proud', lean: -14 - 10 * wide }, red: { mood: 'panic' } })) + vignette(0.45, '#1A0420');
  const b = l.swallow.a - 0.08, u = inv(cut, b, t), full = E.out3(clamp(u * 1.15));
  const down = drops(t, 60, 51, (tt, i, p, q, c, d) => { const s = (tt * (1.3 + c) + p) % 1, side = q < 0.5 ? -1 : 1, x = s < 0.55 ? 540 + (q - 0.5) * 44 : 540 + side * (s - 0.55) * (360 + 200 * d), y = s < 0.55 ? lerp(420, 1000, s / 0.55) : 1000 + (s - 0.55) * (620 + 300 * c); return P(circ(x, y, 9 + 9 * d), '#F2FDFF', { opacity: (0.95 * Math.sin(Math.PI * Math.min(1, s * 1.05))).toFixed(2) }) + glow(x, y, 34, '#9BEBFF', 0.7 * Math.sin(Math.PI * s)); });
  return cam(540, 1090, kf(t, [cut, 1.7], [cut + 0.4, 1.12, 'out3'], [b, 1.2, 'sine']), 0, bg(['#28418E', '#1D2F78', '#101B50']) + glow(540, 1130, 900, '#5FD0FF', 0.5 * full) + glassBody(t, glow(540, 1130, 620, '#8FE8FF', 0.6 * full) + ribs() + G(lungs(t, 2.6 * full, [mix('#F9B8C8', '#D9FBFF', full * 0.75), mix('#E8718F', '#7FD8FF', full * 0.7), mix('#8E3A66', '#3A7FD0', full * 0.7)]), T(540, 1130, 1.1 + 0.14 * full)) + down + G(heart(t * 1.5), T(560, 1240, 0.9)))) + vignette(0.5, '#0A1030');
}
function lumpSwallow(t, l) {                                                  // she swallows; the red one shuts the doors in time
  const a = l.swallow.a - 0.08, cut = wd(l, 'swallow', 3) - 0.1, g = tw(t, wd(l, 'swallow', 2) - 0.05, wd(l, 'swallow', 2) + 0.42, 'io2');
  if (t < cut) return cam(540, 1190, kf(t, [a, 1.5], [cut, 1.66, 'sine']), -1.5, nightRoom(t) + G(herFace(t, { gulp: Math.sin(g * Math.PI) * 0.9, face: { open: 0.8 - 0.75 * Math.sin(g * Math.PI), gy: 0.5, m: { w: 44, o: 0, smile: -0.9 } } }), T(540, 940, 1.12))) + vignette(0.5, '#0A0524');
  const shut = wd(l, 'swallow', 8) - 0.02, d = inv(cut + 0.1, shut + 0.42, t), lever = kf(t, [shut - 0.26, -1], [shut + 0.02, 1, 'back']);
  return cam(540 + wob(t, 24) * 16 * pulse(t, shut + 0.22, 0.4), 960, kf(t, [cut, 1.0], [shut, 1.06, 'sine'], [shut + 0.2, 1.14, 'out3']), 0, throatRoom(t, { lever, drop: d, air: 1 - tw(t, shut - 0.2, shut), blue: { mood: t < shut - 0.2 ? 'proud' : 'panic' }, red: { mood: t < shut - 0.2 ? 'panic' : t > shut + 0.3 ? 'proud' : 'strain' } }) + burst(t - shut - 0.2, 540, 610, { r0: 120, r1: 520, n: 14, w: 18, c: '#BFF0FF' })) + vignette(0.5, '#1A0420');
}
function lumpFight(t, l) {                                                    // open, close, open, close
  const n = [0, 1, 2, 3].map((i) => wd(l, 'fight', i)), i = n.filter((x) => t >= x - 0.12).length - 1, want = i % 2 ? 1 : -1, from = i < 0 ? 1 : -want, u = tw(t, n[Math.max(0, i)] - 0.12, n[Math.max(0, i)] + 0.1, 'back');
  const lever = (i < 0 ? 1 : lerp(from, want, u)) + 0.07 * wob(t, 20), hit = i < 0 ? 0 : pulse(t, n[i] + 0.05, 0.35), who = want < 0;
  const word = i < 0 ? '' : G(words(who ? 'OPEN' : 'CLOSE', 0, 0, 230, { w: 900, fill: who ? '#A9F0FF' : '#FFC2B0', ls: -0.02, sd: 0.6 }), T(540, 420, 0.8 + 0.2 * tw(t, n[i] - 0.06, n[i] + 0.12, 'back') + 0.1 * hit, who ? -3 : 3));
  return cam(540 + wob(t, 26) * 18 * hit + (who ? -24 : 24) * u, 975 + wob(t, 26, 4) * 14 * hit, 1.04 + 0.04 * i + 0.05 * hit, (who ? -1.5 : 1.5) * u, throatRoom(t, { lever, air: who ? 1.4 : 0, blue: { mood: 'strain' }, red: { mood: 'strain' } })) + vignette(0.45, '#1A0420') + word;
}
function lumpNone(t, l) {                                                     // no ball at all: two muscles nose to nose
  const a = l.nolump.a - 0.08, gone = wd(l, 'nolump', 2) + 0.06, cut = wd(l, 'nolump', 4) - 0.1;
  if (t < cut) return cam(540, 1360, kf(t, [a, 2.0], [gone, 2.2, 'sine'], [gone + 0.15, 2.05, 'out3']), 0, nightRoom(t) + G(herFace(t, { lump: t < gone ? 1 : 0, face: { open: 0.86 } }), T(540, 940, 1.12)) + burst(t - gone, 540, 1386, { r0: 60, r1: 300, n: 16, w: 13, c: '#FFD3D8', d: 0.5 })) + vignette(0.5, '#0A0524');
  const push = 26 * wob(t, 2.6, 3), b = l.tears.a - 0.1;
  return cam(540 + push * 0.6 + wob(t, 22) * 4, 960, kf(t, [cut, 0.96], [b, 1.12, 'sine']), push * 0.05, bg(['#C2487E', '#8A2463', '#4A0A3A']) + glow(540, 900, 700, '#FFB0B8', 0.6) + [...Array(18)].map((_, i) => { const g = i / 18 * TAU + t * 0.25; return P(poly([[540, 900], [540 + Math.cos(g) * 1700, 900 + Math.sin(g) * 1700], [540 + Math.cos(g + 0.17) * 1700, 900 + Math.sin(g + 0.17) * 1700]]), i % 2 ? '#FFD0D0' : '#3A0A3A', { opacity: 0.1 }); }).join('') + soft(circ(540, 1452, 520, 50), '#2A0524', 26, 0.6)
    + G(bean(t, { c: BLUE, seed: 3, mood: 'strain', look: 1, lean: 14, step: -1, hands: [[-120, 70], [150, 54]] }), T(312 + push, 1060, 2.15)) + G(bean(t, { c: RED, seed: 8, mood: 'strain', look: -1, lean: -14, step: 1, hands: [[-150, 54], [120, 70]] }), T(768 + push, 1060, 2.15)) + burst((t * 2.2 % 1) * 0.45, 540 + push, 960, { r0: 40, r1: 260, n: 9, w: 15, c: '#FFF1C9', seed: Math.floor(t * 2.2) })) + vignette(0.45, '#1A0420');
}
function lumpEye(t, l) {
  const a = l.tears.a - 0.1, b = l.cross.a - 0.1, go = wd(l, 'tears', 3) + 0.1;
  return cam(540, kf(t, [a, 900], [go + 0.3, 960, 'sine'], [b, 1180, 'in2']), kf(t, [a, 1.22], [a + 0.4, 1.06, 'out3'], [b, 1.14, 'sine']), kf(t, [a, 2], [b, -1.5, 'sine']), bigEye(t, { fill: kf(t, [a, 0.15], [go, 1, 'io2'], [go + 0.3, 0.55]), fall: tw(t, go, go + 1.05, 'lin'), lid: 0.12 + 0.5 * pulse(t, go - 0.12, 0.3) })) + vignette(0.45, '#2A0A1C');
}
const FPS30 = (x) => Math.floor(x * 30) / 30;
function lumpCross(t, l) {                                                    // two frames of a face with tears, and black again
  const f = FPS30(l.cross.b + 0.62), back = wd(l, 'study', 5) - 0.08, help = wd(l, 'study', 10) - 0.12;
  const face = (z, x) => cam(540, 900, z, 0, bg(['#6C5FC0', '#40338F', '#1E1650']) + bokeh(t) + G(herFace(t, { lump: 0, tears: x, face: { open: 0.95, sad: 0.2, tilt: 0, br: 0, gy: 0, gx: 0, m: { w: 46, o: 0, smile: 0 }, blush: 0.4 } }), T(540, 900, 1.18)));
  if (t >= f && t < f + 2 / 30 - 0.001) return face(1.0, 0.8);
  const black = `<rect width="${W}" height="${H}" fill="${rg([[0, '#1B1830'], [1, '#07060E']])}"/>` + G(L('M-74 0H74M0 -74V74', '#fff', 20), T(540, 900, 1 + 0.06 * Math.sin(t * 6)));
  if (t < back) return black;
  const q = tw(t, back, back + 0.45, 'io2'), hand = (i) => tw(t, help + i * 0.09, help + 0.5 + i * 0.09, 'back');
  return op(1 - q, black) + op(q, face(kf(t, [back, 1.16], [l.friend.a, 1.0, 'sine']), 0.8 + 0.2 * q)) + [[-110, 1130, 8, SKINS.brown, '#FF8A5C', 1], [1190, 1010, 172, SKINS.tan, '#7FE0C8', -1], [-90, 1560, -24, SKINS.fair, '#FFD36A', 1], [1180, 1470, 204, SKINS.brown, '#FF7FB0', -1]].map(([x, y, r, k, sl, m], i) => { const h = hand(i), dx = Math.cos(r / 57.3), dy = Math.sin(r / 57.3); return G(reach({ k, sleeve: sl }), `translate(${f1(x + dx * (560 * h - 330))} ${f1(y + dy * (560 * h - 330))}) rotate(${r}) scale(0.8 ${m * 0.8})`); }).join('') + vignette(0.45, '#0A0524');
}
function lumpFriend(t, l) {                                                   // the friend who goes quiet
  const w = (i) => wd(l, 'friend', i), a = l.friend.a - 0.12, g = tw(t, w(7) - 0.08, w(7) + 0.42, 'io2'), ask = tw(t, w(9) + 0.05, w(9) + 0.3), hush = tw(t, w(12) - 0.05, w(12) + 0.25);
  const one = herFace(t, { lump: 0.0 + 0.55 * Math.sin(g * Math.PI), gulp: g, face: { open: 0.62 - 0.55 * Math.sin(g * Math.PI), gx: -0.35, gy: 0.75, wet: 1, m: { w: 42, o: 0, smile: -0.5 } } });
  const hc = hoodieFront(CREAM), two = hoodBehind(CREAM) + hc.body + solid(S([[-98, 170], [-104, 330], [-124, 470], [-186, 560], [-60, 650], [60, 650], [186, 560], [124, 470], [104, 330], [98, 170]]), SKINS.brown.base, { sh: SKINS.brown.dark, so: 0.5, sw: 40, sb: 16, lo: 0 }) + hc.front + head(t, { skin: SKINS.brown, ink: '#1E1218', hair: 'long', neck: 0, iris: '#3B2414', turn: -0.6, gx: kf(t, [a + 0.5, 0], [a + 0.7, -0.85]), gy: 0.1, br: 0.5, tilt: -0.5, m: ask * (1 - hush) > 0.05 ? { w: 50, o: 0.42 * ask * (1 - hush), smile: 0, round: 0.4 } : { w: 48, o: 0, smile: 0.15 }, open: t > w(5) && t < w(5) + 0.12 ? 0.1 : 1 });
  return cam(kf(t, [a, 430], [w(6), 420, 'sine'], [w(9) - 0.1, 420], [w(9) + 0.3, 640, 'io3'], [l.stay.a, 650, 'sine']), kf(t, [a, 960], [w(9), 990, 'sine'], [l.stay.a, 960, 'sine']), kf(t, [a, 1.0], [w(6), 1.3, 'sine'], [w(9) - 0.1, 1.36], [w(9) + 0.3, 1.2, 'io3'], [l.stay.a, 1.26, 'sine']), 0, dusk(t) + G(two, T(782, 902, 0.8, 1.5 * Math.sin(t * 1.1))) + G(one, T(300, 960, 0.8, 1.2 * Math.sin(t * 0.9 + 1) - 3))) + vignette(0.4, '#2A1A4A');
}
function lumpStay(t, l) {                                                     // she stays; her back becomes the real hoodie
  const a = l.stay.a - 0.1, b = l.print.a, say = wd(l, 'stay', 2) - 0.1, near = tw(t, a + 0.1, a + 0.9, 'io3'), go = tw(t, say, b, 'io3');
  const x = lerp(1010, 826, near), z = lerp(0.98, 2.33, go), cx = lerp(540, 330, go), cy = lerp(960, 1226, go);      // ends where the hood of the photo is
  const arm = solid(tube(curve([[x - 180, 960], [x - 330, 940], [lerp(x - 290, 236, near), lerp(1090, 988, near)]], 20), [...Array(21)].map((_, i) => 66 - i * 0.7)), lg([CREAM[0], CREAM[1], CREAM[2]]), { sh: CREAM[3], so: 0.45, sw: 40, sb: 15, lo: 0.6 }) + G([0, 1, 2, 3].map((i) => solid(limb(20 - i * 4, -30 + i * 21, 15, -56 - i * 5, 6 + i * 25, 12), SKINS.brown.base, { sh: SKINS.brown.dark, so: 0.45, sw: 12, sb: 5, lo: 0.2, lw: 6, lb: 3 })).join('') + solid(S([[70, -44], [18, -46], [-6, -20], [-4, 34], [24, 56], [72, 42]]), SKINS.brown.base, { sh: SKINS.brown.dark, so: 0.4, sw: 20, sb: 8, lo: 0.2 }), T(lerp(x - 336, 192, near), lerp(1086, 986, near), 0.95));
  return cam(cx, cy, z, 0, dusk(t) + G(hoodieBack(t, { c: CREAM, ink: '#1E1218', hair: 'long', lean: -13 * near, skin: SKINS.brown }), T(x, 1010, 0.6)) + G(hoodieBack(t, { lean: 9 * near }), T(338, 1040, 0.6)) + op(near > 0.02 ? 1 - tw(t, b - 0.55, b - 0.2) : 0, arm)) + vignette(0.4, '#2A1A4A');
}
function lumpPhoto(t, l) {                                                    // the shop's own photo; the line that is read gets a marker
  const a = l.print.a - 0.02, end = l.link.b + 1, s = kf(t, [a, 1.2], [a + 0.5, 1.26, 'out3'], [end, 1.42, 'sine']), w = 1142 * s, h = 1700 * s, x = 540 - 570 * s, y = 1090 - 1052 * s, r = (i) => wd(l, 'print', i);
  const mark = (yy, x0, x1, t0, t1) => { const q = tw(t, t0, t1, 'lin'); return q <= 0 ? '' : `<path d="${box(x + (x0 - 14) * s, y + (yy - 6) * s, Math.max(4, (x1 - x0 + 28) * q * s), 66 * s, 10)}" fill="#FFE66B" opacity="0.8" style="mix-blend-mode:multiply"/>`; };
  return `<rect width="${W}" height="${H}" fill="#A9E6E0"/>` + img('hoodie', x, y, w, h) + mark(960, 212, 864, r(0), r(5)) + mark(1024, 212, 652, r(6) - 0.02, r(8) + 0.32) + mark(1087, 212, 656, r(9) - 0.02, l.print.b) + vignette(0.28, '#1A2A4A');
}

window.SCENE = (t, T0) => {
  const l = T0.lines, cuts = [[l.feels.a - 0.06, lumpHook], [l.alarm.a - 0.1, lumpRoom1], [l.open.a - 0.06, lumpAlarm], [l.swallow.a - 0.08, lumpOpen], [l.fight.a - 0.12, lumpSwallow], [l.nolump.a - 0.08, lumpFight], [l.tears.a - 0.1, lumpNone], [l.cross.a - 0.1, lumpEye], [l.friend.a - 0.12, lumpCross], [l.stay.a - 0.1, lumpFriend], [l.print.a + 0.14, lumpStay], [T0.total + 1, lumpPhoto]];
  let s = cuts.find(([b]) => t < b)[1](t, l);
  if (t > l.print.a - 0.08 && t < l.print.a + 0.14) s += op(inv(l.print.a - 0.08, l.print.a + 0.14, t), lumpPhoto(t, l));
  const hook = 1 - tw(t, 1.7, 1.95, 'in2');
  s += op(hook, words('Why does your throat', 540, 330, 92, { w: 620 }) + words('hurt before crying?', 540, 438, 110, { w: 860 }));
  return s + grain('grain', t > l.print.a ? 0.03 : 0.08, 'overlay');
};
