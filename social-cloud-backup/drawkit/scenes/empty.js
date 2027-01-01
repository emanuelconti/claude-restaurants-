// parts: mars-body.js, lump-room.js, lump-girl.js, wash-salon.js, venue-street.js
// "Why does an empty restaurant stay empty?" (SocialPerks, January 2027): the chef with the moustache, two restaurants, the suspicious brain,
// people who copy, the guest who brings a friend. Shots for drawkit/clips.py: every function is a clip, t is the second since it began.
/* eslint-disable no-undef, no-unused-vars */
function emptyHook(t) {                                                       // the chef behind the glass of his empty place, people walk past
  const b = 2.9, p1 = inv(0.25, 1.4, t), p2 = inv(1.4, 2.75, t), gx = t < 1.4 ? lerp(-1, 1, E.io2(p1)) : lerp(1, -1, E.io2(p2)), sigh = pulse(t, 1.5, 0.9);
  const walker = (x, s, c) => G(P(S([[-250, 900, 0], [-250, 330], [-150, 210], [-64, 170], [-60, 90], [-112, 20], [-128, -90], [-96, -190], [0, -232], [98, -186], [124, -84], [150, -30], [118, 10], [112, 70], [60, 104], [66, 172], [160, 214], [246, 330], [250, 900, 0]]), c), `translate(${f1(x)} 1500) scale(${s} 1)`).replace('<path', `<path ${blur(9)}`);
  const glass = box(96, 560, 888, 1130, 34), k = SKINS.tan;
  const inside = G(diner(t, { floor: 1330, ly: 650, lamps: [250, 830] }), '') + G(laid(t, 0, 0, 1), T(262, 1290, 0.42)) + G(laid(t, 0, 0, 1), T(838, 1290, 0.42)) + `<rect width="${W}" height="${H}" fill="#2A0F2E" opacity="0.18"/>`
    + G(chef(t, { tip: 5 * sigh, face: { gx, gy: 0.05, open: 1.06, br: 0.75, tilt: -1.15, sad: 1, wet: 0.7, m: { w: 56, o: 0, smile: -0.95 } } }), T(540, 1222 + 14 * sigh, 0.94))
    + [-1, 1].map((s) => G(openHand(t, k, 0.2 * Math.sin(t * 2), s), T(540 + s * 330, 1560 + 10 * sigh, 1.02, -90 + s * 8))).join('')
    + soft(circ(540, 1440, 150 + 30 * Math.sin(t * 3.2), 84 + 16 * Math.sin(t * 3.2)), '#fff', 26, 0.34 + 0.12 * Math.sin(t * 3.2))
    + P(poly([[250, 1700], [560, 540], [690, 540], [380, 1700]]), '#fff', { opacity: 0.1 }) + P(poly([[440, 1700], [750, 540], [790, 540], [480, 1700]]), '#fff', { opacity: 0.08 });
  const wall = bg(['#3A4A8E', '#2A3372', '#1A1F4E']) + [...Array(12)].map((_, j) => [...Array(7)].map((__, i) => (h1(i * 13 + j, 3) > 0.42 ? P(box(-60 + i * 190 + (j % 2) * 90, 20 + j * 170, 160, 60, 14), '#6A7AC8', { opacity: 0.13 }) : '')).join('')).join('');
  const frame = L(glass, '#5A2A2E', 46) + L(glass, '#A85A46', 26) + L(glass, '#FFC79A', 6, { opacity: 0.6, transform: 'translate(-9 -9)' }) + solid(box(40, 1700, 1000, 74, 20), lg(['#C87A5A', '#8A4438', '#5A2628']), { so: 0.3, sw: 24, sb: 9 });
  const sign = G(L('M-96 -74L-20 -140M96 -74L20 -140', '#E6D3C8', 6) + solid(box(-150, -74, 300, 128, 26), lg(['#FF8FBF', '#E0267F', '#9A1458']), { so: 0.3, sw: 26, sb: 10, lo: 0.7 }) + words('OPEN', 0, 24, 96, { w: 900, ls: 0.04, sd: 0 }), `translate(540 1660) rotate(${f1(3 * Math.sin(t * 2.6))} 0 -140)`);
  return cam(540, 1000, kf(t, [0, 1.12], [b, 1.0, 'sine']), 0, wall + clipTo(glass, inside) + frame + sign + (t < 1.5 ? walker(lerp(-420, 1560, p1), 1, '#0B0E2A') : '') + (t > 1.35 ? walker(lerp(1540, -440, p2), -1, '#10133A') : '')) + vignette(0.45, '#05071E');
}
function emptySame(t) {                                                       // two places, one full, one empty; same menu, same prices
  const a = 0, menu = 0.95, price = 1.75, b = 2.9, q1 = tw(t, menu, menu + 0.3, 'back'), q2 = tw(t, menu + 0.1, menu + 0.4, 'back'), g1 = tw(t, price, price + 0.26, 'back'), g2 = tw(t, price + 0.1, price + 0.36, 'back'), dim = tw(t, menu - 0.05, menu + 0.25);
  const tag = (x, g) => (g <= 0 ? '' : G(L('M0 -78V-150', '#FFE9B8', 7) + solid(S([[-150, -70, 0.2], [150, -70, 0.2], [176, 0, 0.4], [150, 70, 0.2], [-150, 70, 0.2], [-176, 0, 0.4]]), lg(['#FFFFFF', '#FFF0D6', '#E8C89A']), { so: 0.25, sw: 20, sb: 8 }) + words('€12', 0, 40, 112, { w: 900, fill: '#C01468', sd: 0 }), T(x, 1420, g, 4 * Math.sin(t * 3 + x))));
  const queue = [0, 1, 2, 3].map((i) => folk(t, 60 + i * 128, 1650 + (i % 2) * 26, 0.42, i + 1, { face: { gx: 0.4, m: { w: 60, o: 0.15 + 0.12 * Math.sin(t * 8 + i), smile: 1, tongue: 0.2 } } })).join('');
  const roll = lerp(1180, 520, inv(a, b, t));
  return cam(540, 925, kf(t, [a, 1.08], [a + 0.5, 0.98, 'out3'], [b, 1.01, 'sine']), 0, street(t) + place(t, 26, { crowd: 7, on: 1 }) + place(t, 554, { crowd: 0, on: 0.34, chx: 322, ch: { face: { br: 0.7, tilt: -1.1, sad: 1, gx: -0.8, m: { w: 56, o: 0, smile: -0.9 } } } }) + queue + tumble(t, roll, 1660)
    + `<rect x="-600" y="-600" width="2400" height="3200" fill="#1A0A30" opacity="${(0.62 * dim).toFixed(3)}"/>` + (q1 > 0 ? G(pizza(), T(278, 1080, 1.02 * q1, -20 + 20 * q1)) + G(pizza(), T(802, 1080, 1.02 * q2, 20 - 20 * q2)) : '') + tag(278, g1) + tag(802, g2)) + vignette(0.35, '#0A0420');
}
function emptyRoom(t) {                                                       // hands around the eyes, nobody inside; the brain turns detective
  const a = 0, brainAt = 1.5;
  {
    const hi = tw(t, 0.05, 0.45, 'back'), k = SKINS.fair, wave = Math.sin(t * 13) * 22;
    const tiny = G(chef(t, { face: { open: 1.15, br: 0.9, m: { w: 64, o: 0.35, smile: 1, tongue: 0.3 } } }) + arm3(t, [[330, 560], [470, 300], [430 + wave, 20]], { k: SKINS.tan, sleeve: '#E9EBF4', rate: 0, r: [84, 70, 50], turn: -8, z: 0.95 }), T(540, 1010 + 260 * (1 - hi), 0.36));
    const pane = box(70, 250, 940, 1430, 30), frame = L(pane, '#2A1230', 70, { opacity: 0.5 }).replace('/>', ` ${blur(16)}/>`) + L(pane, '#5A2A2E', 52) + L(pane, '#A85A46', 30) + L(pane, '#FFC79A', 6, { opacity: 0.6, transform: 'translate(-10 -10)' }) + solid(box(20, 1690, 1040, 80, 20), lg(['#C87A5A', '#8A4438', '#5A2628']), { so: 0.3, sw: 24, sb: 9 });
    return cam(540, 960, kf(t, [a, 1.0], [brainAt, 1.2, 'sine']), 0, bg(['#3A4A8E', '#2A3372', '#1A1F4E']) + clipTo(pane, diner(t, { floor: 1180, ly: 420, on: 0.86 }) + G(laid(t, 0, 0, 1), T(300, 1120, 0.36)) + G(laid(t, 0, 0, 1), T(790, 1120, 0.36)) + tiny + G(laid(t, 0, 0, 1), T(230, 1330, 0.62)) + G(laid(t, 0, 0, 1), T(860, 1330, 0.62)) + G(laid(t, 0, 0, 1), T(545, 1620, 0.86)) + P(poly([[250, 2000], [620, -100], [760, -100], [390, 2000]]), '#fff', { opacity: 0.09 }) + P(poly([[470, 2000], [840, -100], [890, -100], [520, 2000]]), '#fff', { opacity: 0.07 })) + frame) + vignette(0.5, '#0A0418');
  }
}
function emptyBrain(t) {                                                      // the brain turns detective
  const brainAt = 0, b = 2.2;
  const look = 0.95 * Math.sin((t - brainAt) * 2.6), pop = tw(t, brainAt, brainAt + 0.3, 'back'), why = 1.0, z = kf(t, [brainAt, 1.0], [why, 1.03, 'sine'], [why + 0.25, 1.08, 'out3'], [b, 1.1, 'sine']);
  const hat = G(solid(S([[-330, -110, 0.4], [-300, -250], [-190, -360], [0, -400], [190, -360], [300, -250], [330, -110, 0.4], [180, -156], [0, -168], [-180, -156]]), lg(['#D9A066', '#A8703C', '#6E4320']), { sh: '#2E1608', so: 0.4, sw: 60, sb: 22, lo: 0.5, inner: [...Array(9)].map((_, i) => L(`M${-360 + i * 90} -420V-80`, '#6E4320', 16, { opacity: 0.35 }) + L(`M-380 ${-400 + i * 44}H380`, '#F2CC94', 9, { opacity: 0.25 })).join('') }) + solid(S([[-350, -120], [-190, -160], [0, -172], [190, -160], [350, -120], [240, -74], [0, -60], [-240, -74]]), lg(['#C48A50', '#7E4E26']), { so: 0.35, sw: 24, sb: 9 }) + solid(circ(0, -408, 40, 26), '#8E1B55', { so: 0.3, sw: 14, sb: 5 }), T(0, -96 - 260 * (1 - pop), 1.06, 6 * Math.sin(t * 2.6)));
  const eyes = [-1, 1].map((s) => eye(s * 118, 40, { open: 0.72, gx: look, gy: 0.1, r: 78, iris: '#3A2F7A', side: s })).join('') + brow(-118, -66, { side: -1, tilt: 34, c: '#5A1638', w: 74, h: 26 }) + brow(118, -92, { side: 1, tilt: 8, c: '#5A1638', w: 74, h: 26 });
  const coat = solid(S(sym([[0, 250, 0.3], [70, 190], [150, 150], [230, 176], [330, 300], [400, 520], [420, 900, 0]])), lg(['#E2AE72', '#B07A44', '#6E4320']), { sh: '#2E1608', so: 0.42, sw: 60, sb: 22, lo: 0.6 }) + [-1, 1].map((q) => solid(S([[q * 8, 262, 0.3], [q * 150, 128, 0.4], [q * 236, 190, 0.4], [q * 150, 330, 0.4], [q * 36, 470, 0.3]]), lg(['#F2CC94', '#C48A50', '#8A5A2E']), { sh: '#2E1608', so: 0.35, sw: 26, sb: 10, lo: 0.6 })).join('') + P(circ(0, 540, 20), '#4E2A1A');
  const gx = 780 + 70 * look, gy = 1560 + 24 * Math.sin(t * 3), lens = G(P(circ(0, 0, 150), '#DFF4FF', { opacity: 0.35 }) + clipTo(circ(0, 0, 150), G(eye(0, 10, { open: 1.2, gx: look, r: 116, iris: '#3A2F7A' }), 'translate(0 0)')) + P(S([[-96, -40], [-70, -96], [-10, -118], [-50, -70]]), '#fff', { opacity: 0.8 }) + L(circ(0, 0, 150), '#4A2A5E', 34) + L(circ(0, 0, 150), '#FFD98A', 18), '') ;
  const marks = [[140, 760, 0], [940, 700, 0.18], [150, 1380, 0.34]].map(([x, y, d], i) => { const q = tw(t, why - 0.5 + d, why - 0.2 + d, 'back'); return q <= 0 ? '' : G(words('?', 0, 80, 220, { w: 900, fill: ['#FFD98A', '#FF9CC6', '#FFFFFF'][i], sd: 0.3 }), T(x, y, q, 10 * Math.sin(t * 3 + i * 2))); }).join('');
  return cam(540, 960, z, 1.2 * Math.sin(t * 2), bg(['#5B3FC0', '#3A2694', '#1E1460']) + glow(540, 1000, 900, '#A78BFF', 0.5) + marks + G(brain(t, { lit: () => 0.95, tint: ['#FFD0E0', '#FF9EBE', '#D9567A'] }) + coat + eyes + hat, T(540, 1215, 1.27 * (0.7 + 0.3 * pop))) + G(solid(limb(108, 108, 26, 250, 250, 34), lg(['#8E5A3A', '#4E2A1A']), { so: 0.35, sw: 20, sb: 8 }) + lens, T(gx, gy, 1.0))) + vignette(0.45, '#0A0530');
}
function emptyTaste(t) {                                                      // the lid goes up: the pizza was perfect all along
  const a = 0, up = tw(t, 0.12, 0.6, 'back'), b = 2.4, hurt = tw(t, 0.95, 1.6);
  const dish = G(soft(circ(0, 96, 430, 60), '#1A0612', 22, 0.5) + solid(circ(0, 40, 420, 128), lg(['#FFFFFF', '#E6DCE6', '#A98CA0']), { so: 0.3, sw: 40, sb: 15 }) + P(circ(0, 26, 330, 94), '#F6EDF4') + G(pizza(1), T(0, -4, 1.34)), T(540, 1560));
  const lid = G(solid(S([[-400, 40, 0.3], [-372, -150], [-250, -300], [0, -360], [250, -300], [372, -150], [400, 40, 0.3]]), lg(['#FFFFFF', '#D6DBEA', '#8E95B4']), { sh: '#3E4370', so: 0.5, sx: -40, sy: -30, sw: 90, sb: 32, lo: 1, lw: 40 }) + solid(circ(0, -384, 36), lg(['#FFE9A8', '#E0A02E']), { so: 0.35, sw: 14, sb: 5 }) + solid(box(-424, 26, 848, 44, 22), lg(['#FFFFFF', '#A9B0CC']), { so: 0.3, sw: 16, sb: 6 }), `translate(${f1(540 + 300 * up)} ${f1(1540 - 900 * up)}) rotate(${f1(34 * up)})`);
  const rays = [...Array(14)].map((_, i) => { const g = i / 14 * TAU + t * 0.25; return P(poly([[540, 1510], [540 + Math.cos(g) * 1700, 1510 + Math.sin(g) * 1700], [540 + Math.cos(g + 0.2) * 1700, 1510 + Math.sin(g + 0.2) * 1700]]), '#FFF3C4', { opacity: (0.16 * up).toFixed(3) }); }).join('');
  const stars = up > 0.3 ? drops(t, 12, 5, (tt, i, p, q, c, d) => { const u = (tt * (0.8 + 0.5 * c) + p) % 1, z = Math.sin(Math.PI * u) * (0.4 + 0.6 * d); return G(P('M0 -46Q6 -6 46 0Q6 6 0 46Q-6 6 -46 0Q-6 -6 0 -46Z', '#FFFBE2'), T(150 + 780 * q, 1310 + 260 * c, z)); }) : '';
  return cam(540, 1040, kf(t, [a, 1.0], [a + 0.6, 1.05, 'out3'], [b, 1.09, 'sine']), 0, diner(t, { floor: 1300, ly: 300, lamps: [120, 960] }) + rays
    + G(chef(t, { tip: -4 * hurt, face: { open: lerp(1.1, 1.24, hurt), gy: lerp(0.5, -0.05, hurt), br: 0.9, tilt: -1.2 * hurt, sad: hurt, wet: hurt, pupil: 1 + 0.35 * hurt, m: { w: 58, o: 0, smile: lerp(0.8, -0.8, hurt) } } }), T(540, 1062, 0.82)) + dish + (up > 0.5 ? steam(t, 540, 1460, 5, 300) : '') + lid + stars) + vignette(0.4, '#2A0618');
}
function emptyCopy(t) {                                                       // six people: one looks right, all look right; then everybody is a sheep
  const a = 0, wool = 1.15, b = 2.4; let s = bg(['#3A2694', '#1E1460']);
  const c = ['#5FD3D8', '#FFB65C', '#FF8FBF', '#9A8CF0', '#7FD69A', '#FF9A7A'], ord = [0, 1, 2, 3, 4, 5];
  ord.forEach((i) => {
    const x = (i % 2) * 540, y = 450 + Math.floor(i / 2) * 490, at_ = a + 0.25 + i * 0.17, turn = tw(t, at_, at_ + 0.18), sh = tw(t, wool + i * 0.1, wool + i * 0.1 + 0.26, 'back'), k = kin(i);
    const who = guest(t, i, { face: { gx: lerp(0, 1, turn), turn: 0.9 * turn, br: 0.3 + 0.5 * turn, ears: sh > 0.2 ? 0 : 1, m: { w: 52, o: 0.34 * turn, round: turn, smile: 0.2 } } });
    const sheep = sh <= 0 ? '' : [-1, 1].map((q) => solid(S([[q * 210, -70], [q * 330, -120], [q * 400, -50], [q * 340, 20], [q * 220, 4]]), lg(['#FFFFFF', '#E3DCE8', '#B7A8C4']), { so: 0.3, sw: 22, sb: 8 }) + P(S([[q * 236, -56], [q * 320, -86], [q * 366, -48], [q * 316, -8], [q * 240, -16]]), '#FFB0C8')).join('') + foam(t + i, { grow: 1.04, seed: 4 + i });
    s += clipTo(box(x, y, 540, 490, 0), `<rect x="${x}" y="${y}" width="540" height="490" fill="${rg([[0, mix(c[i], '#ffffff', 0.45)], [1, c[i]]], 0.5, 0.4, 0.8)}"/>` + G(who + (sh > 0 ? G(sheep, `translate(0 ${f1(-10)}) scale(${sh.toFixed(3)})`) : ''), T(x + 270, y + 292 + 8 * Math.sin(t * 4 + i), 0.56))) + P(poly([[x, y], [x + 540, y], [x + 540, y + 490], [x, y + 490]]), 'none', { stroke: '#fff', strokeWidth: 14 });
  });
  return cam(540, 960, kf(t, [a, 1.05], [b, 1.0, 'sine']), 0, s) + vignette(0.25, '#1A0A30');
}
// Seen from the window: people on the pavement who stare up at us. look 0 walks past, 1 looks up.
function upFace(t, x, y, z, i, look = 1, pop = 1) {
  const c = CLOTH[(i * 5 + 1) % 6], k = kin(i); if (pop <= 0.01) return '';
  return G(soft(circ(60, 330, 420, 190), '#0A0A2A', 30, 0.45) + solid(S(sym([[0, 90], [230, 120], [400, 240], [420, 400], [280, 520], [0, 560]])), lg(c), { so: 0.35, sw: 60, sb: 22, lo: 0.6 }) + head(t + i * 1.3, { skin: k, ink: INKS[(i * 3) % 7], hair: ['short', 'bun', 'long', 'short', 'bun'][i % 5] === 'long' ? 'bun' : ['short', 'bun', 'short'][i % 3], neck: 0, blush: 0.4, open: lerp(0.62, 1.22, look) * (blink(t, i) < 0.5 ? 0.2 : 1), gy: lerp(1, -0.12, look), gx: lerp(0.3, 0, look), br: look, m: { w: 48, o: 0.52 * look, round: look, smile: 0, tongue: 0.3 } }), T(x, y, z * pop, 5 * Math.sin(i * 3)));
}
function pavement(t) {
  let s = bg(['#AEB9D8', '#8E9BC4']); for (let i = -2; i < 8; i++) for (let j = -2; j < 12; j++) s += P(box(i * 200 + 6 + (j % 2) * 40, j * 200 + 6, 188, 188, 10), h1(i * 17 + j + 40, 2) > 0.5 ? '#C3CCE6' : '#A3AFD2', { opacity: 0.55 });
  const y = ((t * 900) % 3400) - 700; return s + P(box(1010, -700, 700, 3400, 0), lg(['#3A3F5E', '#2A2E4A'], 0, 0, 1, 0)) + P(box(984, -700, 34, 3400, 0), '#E3E8F6') + G(solid(box(-150, -300, 300, 600, 90), lg(['#FFE27A', '#FFC21E', '#C98A08']), { so: 0.35, sw: 50, sb: 18, lo: 0.8 }) + P(box(-112, -120, 224, 110, 34), '#2A2E4A') + P(box(-112, 120, 224, 84, 30), '#2A2E4A') + P(box(-54, -6, 108, 96, 16), '#FFF6D2'), T(1210, y, 0.95));
}
const CREW = [[540, 900], [330, 760], [760, 740], [330, 1090], [770, 1100], [540, 1250], [540, 580], [150, 930], [930, 930], [180, 1270], [900, 1300], [180, 590], [900, 560], [350, 1440], [730, 1450]];
function emptyWindow(t) {                                                     // what they are all looking at: nothing
  let s = bg(['#C4614E', '#A8483E', '#7E2E34']); for (let j = -3; j < 26; j++) for (let i = -2; i < 9; i++) s += P(box(i * 176 + (j % 2) * 88 + 5, j * 84 + 5, 166, 74, 8), h1(i * 19 + j, 7) > 0.5 ? '#D9785E' : '#9A3E3A', { opacity: 0.5 });
  s += solid(box(270, 470, 540, 860, 20), lg(['#FFFFFF', '#E9DCE4', '#B79AA8']), { so: 0.35, sw: 40, sb: 15 }) + P(box(316, 516, 448, 768, 8), lg(['#2A2E5E', '#14163A'])) + [0, 1, 2, 3, 4].map((i) => P(box(316, 516 + i * 44, 448, 36, 4), lg(['#FFF3DC', '#D9C2A8']))).join('') + L('M540 736V1284M316 1000H764', '#F3E6EC', 20) + P(poly([[360, 1284], [500, 736], [560, 736], [420, 1284]]), '#fff', { opacity: 0.12 }) + solid(box(226, 1322, 628, 70, 16), lg(['#FFFFFF', '#D9C6D2', '#9A7E92']), { so: 0.3, sw: 20, sb: 8 })
    + G(solid(S([[-60, 0, 0.3], [60, 0, 0.3], [46, 96, 0.3], [-46, 96, 0.3]]), lg(['#F08A5A', '#B8482E']), { so: 0.35, sw: 18, sb: 7 }) + solid(S([[-34, 6], [-42, -80], [0, -132], [42, -80], [34, 6]]), lg(['#7FD66A', '#2E8E3A']), { so: 0.35, sw: 18, sb: 7 }), T(660, 1226, 1));
  return cam(540, 940, kf(t, [0, 0.92], [1.4, 1.1, 'sine']), 0, s) + vignette(0.45, '#2A0612');
}
function emptyLook(t) {                                                       // one looks up at the window, then fifteen
  let s = pavement(t); CREW.map(([x, y], i) => [x, y, i, i === 0 ? 1 : tw(t, 0.3 + 0.07 * i, 0.3 + 0.07 * i + 0.26, 'back')]).sort((p, q) => p[1] - q[1]).forEach(([x, y, i, pop]) => { s += upFace(t, x, y, 0.36, i, 1, pop); });
  return cam(540, 900, kf(t, [0, 1.5], [0.35, 1.44, 'sine'], [1.5, 1.0, 'io2'], [2.2, 0.98, 'sine']), 1.4 * Math.sin(t * 0.9), s) + vignette(0.35, '#0A0A2A');
}
function emptyMany(t) {                                                       // and who walks by looks up too
  let s = pavement(t + 2); const list = CREW.map(([x, y], i) => [x, y, i, 1]);
  for (let i = 0; i < 34; i++) { const g = i / 34 * TAU + 0.3 * h1(i, 5), r = 1.0 + 0.4 * h1(i, 6), from = 0.05 + 1.1 * h1(i, 8), go = tw(t, from, from + 0.4, 'out2'), rr = lerp(1900, 760 * r, go); if (990 + Math.sin(g) * 760 * r * 1.32 < 470) continue; list.push([540 + Math.cos(g) * rr * 0.86, 990 + Math.sin(g) * rr * 1.32, i + 20, h1(i, 9) < 0.14 ? 0 : tw(t, from + 0.3, from + 0.55)]); }
  s += list.sort((p, q) => p[1] - q[1]).map(([x, y, i, look]) => upFace(t, x, y, 0.36, i, look, 1)).join('');
  return cam(540, 850, kf(t, [0, 1.0], [2.1, 0.74, 'sine']), 1.4 * Math.sin(t * 0.9 + 2), s) + vignette(0.35, '#0A0A2A');
}
// The dining room with the client who sits alone, then with her friend. joy 0 to 1 is the chef's.
function emptyGuest(t) {
  const one = 0, fr = 0.85, b = 2.3;
  const come = tw(t, fr - 0.28, fr + 0.14, 'back'), joy = tw(t, fr, fr + 0.4), pop = tw(t, one, one + 0.3, 'back'), her = { m: { w: 66, o: 0.25 + 0.18 * Math.abs(Math.sin(t * 8)), smile: 1, tongue: 0.4 }, gx: come > 0.4 ? 0.8 : 0.1, br: 0.6 };
  const card = G(solid(box(-130, -86, 260, 172, 24), lg(['#FF9CC6', '#E0267F', '#9A1458']), { so: 0.3, sw: 24, sb: 9, lo: 0.7 }) + P(HEART, '#fff', { transform: 'translate(0 2) scale(.5)' }), T(540, 1372 - 22 * Math.sin(t * 3), 0.92 * pop, 8 * Math.sin(t * 2.2)));
  return cam(540, 905, kf(t, [one, 1.06], [fr, 1.0, 'sine'], [b, 0.98, 'sine']), 0, diner(t, { floor: 1290, ly: 300, lamps: [150, 540, 930] }) + glow(540, 1150, 800, '#FFE2A0', 0.4 + 0.3 * joy)
    + G(chef(t, { tip: 6 * Math.sin(t * 10) * joy, face: { gx: come > 0.3 ? 0.6 : -0.5, open: 1 + 0.25 * joy, br: 0.5 + 0.5 * joy, pupil: 1 + 0.3 * joy, m: { w: 66, o: 0.42 * joy, smile: lerp(0.3, 1, joy), tongue: 0.4 } } }), T(540, 800 - 26 * Math.abs(Math.sin(t * 7)) * joy, 0.6))
    + G(solid(S(sym([[0, 366, 0.4], [120, 360], [270, 408], [372, 520], [410, 760], [420, 1300, 0]])), lg(CLOTH[0]), { so: 0.35, sw: 70, sb: 26, lo: 0.6 }) + head(t, { skin: SKINS.tan, ink: '#5A2A1C', hair: 'long', blush: 0.6, open: blink(t, 3), ...her }), T(262, 1190, 0.72 * (0.8 + 0.2 * pop)))
    + G(guest(t, 1, { hair: 'short', k: SKINS.brown, c: CLOTH[2], ink: '#1E1218', face: { gx: -0.7, br: 0.7, m: { w: 68, o: 0.4, smile: 1, tongue: 0.4 } } }) + arm3(t, [[330, 560], [480, 330], [430, 60]], { k: SKINS.brown, sleeve: CLOTH[2][1], rate: 2.4, r: [84, 70, 50], turn: -6, z: 0.95 }), T(lerp(1700, 792, come), 1190, 0.72, 10 * (1 - come)))
    + G(laid(t, 0, 0, 1, { chairs: 0, food: 1 }), T(540, 1510, 1.52)) + card + (joy > 0.2 ? heartFly(t, 540, 760, 9, 3, 700) : '') + burst(t - fr, 812, 1150, { r0: 220, r1: 620, n: 16, w: 16, c: '#FFF3C0' })) + vignette(0.35, '#2A0618');
}
function emptyFull(t) {                                                       // the empty one fills up, the queue is on its side now
  const a = 0, four = 0.7, all = 1.35, b = 4.2, n = t < four ? 2 * tw(t, a, a + 0.3) : t < all ? 2 + 2 * tw(t, four, four + 0.3) : 4 + 4 * tw(t, all, all + 0.5, 'lin'), on = kf(t, [a, 0.55], [four, 0.75], [all, 1, 'io2']);
  const line = [...Array(7)].map((_, i) => { const at_ = all - 0.1 + i * 0.13, q = tw(t, at_, at_ + 0.34, 'out3'), tx = 1010 - i * 136; return q <= 0 ? '' : folk(t, lerp(-300, tx, q), 1660 + (i % 2) * 30, 0.44, i + 3, { walk: 1 - q, up: i === 0 || i === 3 ? 1 : 0, face: { gx: 0.4, m: { w: 64, o: 0.35 + 0.15 * Math.sin(t * 9 + i), smile: 1, tongue: 0.4 } } }); }).join('');
  const jump = Math.abs(Math.sin((t - four) * 6.5)) * (t > four ? 1 : 0.3);
  const boss = G([-1, 1].map((q) => arm3(t, [[q * 330, 540], [q * 520, 210], [q * (560 + 26 * Math.sin(t * 12)), -210]], { k: SKINS.tan, sleeve: '#E9EBF4', side: q, rate: 0, r: [84, 70, 50], turn: q * 4, z: 1.05 })).join('') + chef(t, { tip: 7 * Math.sin(t * 8), face: { open: 0.02, lashes: 0, br: 1, blush: 0.7, m: { w: 80, o: 0.62, smile: 1, tongue: 0.5 } } }), T(804, 1590 - 46 * jump, 0.31));
  return cam(kf(t, [a, 790], [all, 750, 'io2'], [b, 620, 'sine']), kf(t, [a, 1062], [all, 1062], [b, 1030, 'sine']), kf(t, [a, 1.3], [four, 1.26, 'sine'], [all, 1.2, 'sine'], [b, 1.06, 'sine']), 0, street(t) + place(t, 26, { crowd: 3, on: 0.9 }) + place(t, 554, { crowd: n, on }) + line + boss + heartFly(t, 804, 1000, 12, 7, 460)) + vignette(0.35, '#0A0420');
}
