// The shots of "Why do hair washes feel so good?" as scenes/wash.js uses them (silent film of 4 January 2027). hairwash.js is the other version, told with its own script: the two never load together.
/* eslint-disable no-undef, no-unused-vars */
// Why do hair washes feel so good? (SocialPerks, for whoever owns a salon)
const wx = (l, id, i) => l[id].words[i][1];

function washHook(t, l) {                                                     // foam, hands, bliss
  const b = l.not.a - 0.06, z = kf(t, [0, 1.12], [b, 1.02, 'sine']);
  return cam(540, 960, z, 0.8 * Math.sin(t * 1.3), tiles(t) + suds(t, 9, 6) + G(client(t, { face: { gx: 0 } }), T(540, 1130, 1.12)) + G(washHand(t, 1), T(262, 850, 1.0, -52)) + G(washHand(t, -1, { ph: 2.4 }), T(818, 850, 1.0, 52)) + suds(t, 10, 13)) + vignette(0.35, '#03324A');
}
function washNot(t, l, lead = 0) {                                                      // not the water, not the shampoo
  const a = l.not.a - 0.06, m = wx(l, 'not', 4) - 0.1, b = l.nerve.a - 0.08, one = t < m, gone1 = tw(t, wx(l, 'not', 3) + 0.34 - lead, m + 0.04, 'in3'), gone2 = tw(t, b - 0.3, b, 'in3');
  const spray = drops(t, 80, 21, (tt, i, p, q, c, d) => { const u = (tt * (1.7 + p) + q) % 1, g = (c - 0.5) * 0.9; return P(tube([[540 + g * 260 * (0.6 + u), 800 + 1150 * u], [540 + g * 262 * (0.62 + u), 850 + 1150 * u], [540 + g * 264 * (0.64 + u), 900 + 1150 * u]], [0.5, 6 + 6 * d, 0.5]), i % 3 ? '#FFFFFF' : '#8FE3FF', { opacity: 0.85 }); });
  const shower = G((one ? spray : '') + L('M540 -200V560', '#8FA6B8', 60) + L('M528 -200V560', '#F2F8FC', 20) + solid(S(sym([[540, 540], [612, 548], [780, 700], [800, 762], [540, 800]], 540)), lg(['#FFFFFF', '#C6D6E2', '#7F9CB2']), { sh: '#1D4A68', so: 0.45, sw: 50, sb: 18, lo: 1 }) + [-4, -3, -2, -1, 0, 1, 2, 3, 4].map((i) => P(circ(540 + i * 50, 772, 11), '#3E6A8E')).join(''), `translate(${f1(1500 * gone1)} 0) rotate(${f1(16 * gone1)} 540 900)`);
  const sq = 1 + 0.09 * Math.sin(Math.min(1, inv(m, m + 0.7, t)) * Math.PI);
  const bottle = G(G(solid(box(-190, -330, 380, 700, 90), lg(['#FF9CC6', '#EE4F97', '#A81E66']), { sh: '#4A0A34', so: 0.5, sw: 80, sb: 30, lo: 0.9, inner: P(box(-140, -120, 280, 300, 40), '#fff', { opacity: 0.92 }) + G(P(HEART, '#EE4F97'), T(0, 14, 1.0)) }) + solid(box(-92, -430, 184, 118, 24), lg(['#FFFFFF', '#D9E6EE']), { so: 0.35, sw: 24, sb: 9 }) + solid(box(-34, -520, 68, 104, 16), lg(['#FFFFFF', '#C3D3DE']), { so: 0.35, sw: 20, sb: 8 }) + solid(S([[-60, -560, 0.5], [150, -560, 0.5], [196, -520], [140, -500, 0.5], [-60, -490, 0.5]]), lg(['#FFFFFF', '#C3D3DE']), { so: 0.3, sw: 20, sb: 8 }) + drops(t, 9, 9, (tt, i, p) => { const u = (tt * 1.5 + p) % 1; return puff(200 + 60 * u, -490 + 760 * u * u, 26 * (1 - u * 0.5), 1, ['#FFFFFF', '#FFF0F7', '#FFC6DE']); }), `scale(${(2 - sq).toFixed(3)} ${sq.toFixed(3)})`), `translate(${f1(500 - 1500 * gone2)} ${f1(1120 + (1 - tw(t, m - lead, m - lead + 0.3, 'back')) * 1500)}) rotate(${f1(-20 * gone2)})`);
  return cam(540, 960, 1.02, 0, tiles(t, ['#7DE3DC', '#2FB6C6', '#127A9A']) + suds(t, 12, 8) + shower + (t > m - lead - 0.02 ? bottle : '')) + vignette(0.35, '#03324A');
}
function washNerve(t, l) {                                                    // down into the skin: a nerve with one job
  const a = l.nerve.a - 0.08, one = wx(l, 'nerve', 7) - 0.1, slow = wx(l, 'nerve', 12) - 0.1, b = l.fast.a - 0.06;
  const u = tw(t, slow, b + 0.1, 'sine'), fx = t > slow - 0.3 ? lerp(-260, 420, u) : null, sk = skin(t, { finger: fx, press: fx === null ? 0 : 1, vx: 1 });
  return cam(kf(t, [a, 540], [one, 560, 'sine'], [b, 540, 'sine']), kf(t, [a, 480], [one - 0.4, 820, 'io3'], [one + 0.5, 1140, 'io3'], [slow, 1130], [b, 980, 'io3']), kf(t, [a, 1.0], [one - 0.4, 1.04, 'sine'], [one + 0.5, 1.5, 'io3'], [slow, 1.56, 'sine'], [b, 1.06, 'io3']), 0, sk.s + G(nerve(t), T(655, sk.y0 + 292, 0.92)) + (fx === null ? '' : fingertip(fx, sk.surf(fx) + 8, SKINS.brown, 14))) + vignette(0.4, '#5A1638');
}
function washSpeed(t, l) {                                                    // too fast, too slow, right
  const a = l.fast.a - 0.06, b = l.slow.a - 0.06, c = l.right.a - 0.06, e = l.hand.a - 0.08; let fx, v = 1, peek = 0, wake = 0, extra = '';
  if (t < b) { const p = ((t - a) * 2.6) % 2; fx = p < 1 ? lerp(-200, 1280, p) : lerp(1280, -200, p - 1); v = p < 1 ? 1 : -1; peek = tw(t, a + 0.5, a + 0.62) * (1 - tw(t, a + 1.2, a + 1.35)); extra = [0, 1, 2, 3, 4].map((i) => L(`M${f1(fx - v * (150 + i * 60))} ${330 + i * 74}h${-v * 260}`, '#fff', 13, { opacity: 0.75 })).join(''); }
  else if (t < c) { fx = 640 + (t - b) * 12; peek = 0; extra = snail(t, 60 + (t - b) * 250, 734); }
  else { const p = ((t - c) / (e - c)); fx = 190 + 760 * (0.5 - 0.5 * Math.cos(p * Math.PI * 1.6)); v = p < 0.62 ? 1 : -1; wake = tw(t, wx(l, 'right', 6) - 0.02, wx(l, 'right', 6) + 0.2, 'back'); }
  const sk = skin(t, { finger: fx, press: 1, vx: v, wake }), hit = pulse(t, wx(l, 'right', 6), 0.5), z = t < b ? kf(t, [a, 1.06], [b, 1.12, 'sine']) : t < c ? kf(t, [b, 1.2], [c, 1.28, 'sine']) : kf(t, [c, 1.06], [wx(l, 'right', 6), 1.12, 'sine'], [wx(l, 'right', 6) + 0.25, 1.3, 'out3'], [e, 1.36, 'sine']);
  let s = cam(t < c && t >= b ? 520 : kf(t, [wx(l, 'right', 6), 540], [wx(l, 'right', 6) + 0.3, 600, 'out3']), t < b ? 960 : t < c ? 930 : kf(t, [wx(l, 'right', 6), 960], [wx(l, 'right', 6) + 0.3, 1050, 'out3']), z, wob(t, 22) * hit, sk.s + G(nerve(t, { peek, wake }), T(655, sk.y0 + 292, 0.92 + 0.3 * wake)) + fingertip(fx, sk.surf(fx) + 8, SKINS.brown, v * 14) + extra + (wake ? burst(t - wx(l, 'right', 6), 655, sk.y0 + 292, { r0: 150, r1: 620, n: 18, w: 20, c: '#FFF3A0' }) : '')) + vignette(0.4, '#5A1638');
  s += rise(t, wx(l, 'right', 0), wx(l, 'right', 7) + 0.1, words('1–10 cm/s', 540, 1560, 150, { w: 880 }));
  return s;
}
const snail = (t, x, y) => G(solid(S([[-150, 60, 0.4], [-120, 20], [60, 26], [120, -10], [160, -70], [200, -78], [214, -30], [180, 40], [120, 66, 0.5]]), lg(['#FFE3A8', '#E2A85A']), { so: 0.35, sw: 24, sb: 9 }) + solid(circ(-10, -40, 92, 88), lg(['#C792F0', '#7A4AC0', '#42226E']), { so: 0.4, sw: 34, sb: 12, lo: 0.7, inner: L(S([[60, -30], [20, -96], [-58, -70], [-60, 6], [-4, 26], [30, -20], [-6, -52], [-24, -24]], false), '#E9CFFF', 13, { opacity: 0.8 }) }) + [[186, -78, 176, -140], [206, -66, 222, -128]].map(([a, b, c, d]) => L(`M${a} ${b}L${c} ${d}`, '#E2A85A', 9) + P(circ(c, d, 14), '#fff') + P(circ(c + 3, d, 7), '#2B1822')).join(''), T(x, y + 4 * Math.sin(t * 5), 0.92));

function washHair(t, l) {                                                     // a hand in long hair, slowly
  const a = l.hand.a - 0.08, b = l.brain.a - 0.1, u = inv(a, b, t); let s = bg(['#5A2418', '#3A140E', '#1E0808']);
  const lock = (i) => { const x = -90 + i * 17.5, c = ['#8A4A2C', '#B5683C', '#6A3018', '#D98B54', '#4A1E10'][i % 5], d = x - 540, ph = i * 0.33, sw = 26 * Math.sin(t * 1.6 + i * 0.12); return L(S([[x, -200], [x + 30 * Math.sin(ph) + sw * 0.4, 300], [x - d * 0.12 + sw, 900], [x - d * 0.2 + 40 * Math.sin(ph + 1.4) + sw * 1.3, 1500], [x - d * 0.1 + sw * 1.5, 2200]], false), c, 24 + 10 * h1(i, 4)) + (i % 4 ? '' : L(S([[x + 5, -200], [x + 36 + sw * 0.4, 300], [x - d * 0.12 + sw + 5, 900], [x - d * 0.2 + sw * 1.3 + 44 * Math.sin(ph + 1.4), 1500], [x - d * 0.1 + sw * 1.5, 2200]], false), '#FFD3A0', 5, { opacity: 0.5 })); };
  for (let i = 0; i < 74; i++) s += lock(i);
  const y = lerp(560, 1050, E.sine(u)), shine = `<ellipse cx="540" cy="${f1(y + 60)}" rx="900" ry="320" fill="${rg([[0, '#FFE3B8', 0.55], [1, '#FFE3B8', 0]])}"/>`;
  const fingers = [[-236, -70, 0.94, 7], [0, 20, 1.05, 0], [238, -40, 0.98, -7]], shade = fingers.map(([dx, dy, z]) => soft(box(540 + dx - 118 * z, y + dy - 1100, 236 * z, 1130, 118), '#1E0808', 34, 0.6)).join('');
  const over = [30, 31, 41, 42, 43].map(lock).join('');   // the locks that run between the fingers
  return cam(540, 960, 1.12, -5 + 3 * u, s + shine + shade + fingers.map(([dx, dy, z, r]) => G(fingertip(0, 0, SKINS.brown, 0), T(540 + dx, y + dy, z * 1.12, r))).join('') + over) + vignette(0.6, '#14040A');
}
function washBrain(t, l) {                                                    // the call goes to the part for feelings
  const a = l.brain.a - 0.1, pass = wx(l, 'brain', 11) - 0.1, ring = wx(l, 'brain', 17) - 0.05, b = l.strange.a - 0.12;
  const on = tw(t, ring, ring + 0.24, 'back'), nope = pulse(t, pass, 0.9), lit = (i) => (i === 5 || i === 11 ? on : i === 0 || i === 6 ? 0.55 * nope : 0.0) + (on > 0.5 ? 0.6 * on : 0);
  const way = curve([[120, 1500], [250, 1330], [190, 1130], [300, 960], [330, 800], [430, 690], [500, 800], [470, 930]], 80), u = kf(t, [a, 0.05], [pass, 0.68, 'sine'], [ring, 1, 'io2']);
  const cut = way.slice(0, Math.max(2, Math.round(u * way.length))), [px, py] = along(way, u), z = kf(t, [a, 1.0], [pass, 1.1, 'sine'], [ring, 1.2, 'sine'], [ring + 0.22, 1.36, 'out3'], [b, 1.44, 'sine']);
  const hearts = on > 0.3 ? drops(t, 18, 31, (tt, i, p, q, c, d) => { const age = (tt * (0.5 + 0.4 * c) + p) % 1; return G(P(HEART, i % 2 ? '#FF4F93' : '#FFA3C6'), T(540 + (q - 0.5) * 620 + 20 * Math.sin(tt * 3 + i), 860 - 620 * age, (0.34 + 0.5 * d) * Math.sin(Math.PI * age) * on + 0.01, 20 * (q - 0.5))); }) : '';
  return cam(540, 900, z, wob(t, 22) * pulse(t, ring, 0.4), bg(['#5B3FC0', '#3A2694', '#1E1460']) + glow(540, 860, 820, on > 0.1 ? '#FF6FA8' : '#8F7BFF', 0.35 + 0.4 * on) + suds(t, 7, 17) + G(brain(t, { lit, hot: { 5: '#FF3F8E', 11: '#FF3F8E', 0: '#A9B4D8', 6: '#A9B4D8' }, tint: ['#FFC4DA', '#FF86B4', '#C93A86'] }), T(540, 870, 1.62))
    + L(poly(way, false), '#160C4A', 26, { opacity: 0.4 }) + L(poly(cut, false), '#FFE27A', 48, { opacity: 0.4 }).replace('/>', ` ${blur(14)}/>`) + L(poly(cut, false), '#FFC93A', 20) + L(poly(cut, false), '#FFF6C8', 6) + glow(px, py, 130, '#FFF3A0', 1) + P(circ(px, py, 24), '#fff') + burst(t - ring - 0.02, 540, 1010, { r0: 180, r1: 760, n: 20, w: 20, c: '#FFD0E4' }) + hearts) + vignette(0.45, '#0A0530');
}
function washSelf(t, l, up = 0) {                                                     // alone in her own shower: the light goes out
  const a = l.strange.a - 0.12, own = wx(l, 'strange', 4) - 0.1, off = wx(l, 'strange', 11) + 0.02, b = l.need.a - 0.1, dim = 1 - tw(t, off, off + 0.6, 'out2'), meh = tw(t, own + 0.2, own + 0.7);
  const rain = drops(t, 70, 23, (tt, i, p, q, c, d) => { const u = (tt * (1.5 + p) + q) % 1; return L(`M${f1(1120 * c - 20)} ${f1(-60 + 2050 * u)}v${f1(60 + 60 * d)}`, '#fff', 4 + 3 * d, { opacity: 0.35 }); });
  const me = G(head(t, { skin: SKINS.tan, ink: '#3A1E16', open: lerp(1, 0.62, meh), gx: 0.0, gy: lerp(0, -0.55, meh), br: -0.2 * meh, tilt: 0, blush: 0.25, m: { w: 54, o: 0, smile: lerp(0, -0.25, meh) } }) + foam(t, { grow: 0.8, seed: 9 }), T(540, 1190, 1.02));
  const cloud = tw(t, own + 0.15, own + 0.45, 'back');
  const think = cloud <= 0 ? '' : G([[-190, 330, 26], [-150, 262, 40]].map(([x, y, r]) => puff(x, y, r, 1, ['#FFFFFF', '#FFFFFF', '#D9E6F2'])).join('') + [[-210, 20, 130], [-110, -90, 150], [60, -116, 160], [200, -40, 140], [180, 74, 130], [0, 100, 160], [-150, 100, 120]].map(([x, y, r]) => puff(x, y, r, 1, ['#FFFFFF', '#FFFFFF', '#E3EDF6'])).join('') + G(brain(t, { lit: (i) => dim * (i === 5 || i === 11 ? 1 : 0.7), hot: { 5: '#FF3F8E', 11: '#FF3F8E' }, tint: ['#FFC4DA', '#FF86B4', '#C93A86'] }), T(0, -8, 0.62)), T(700, 420 + up * 0.37, cloud));
  const mine = [-1, 1].map((s) => arm3(t, [[540 + s * 330, 1690], [540 + s * 470, 1270], [540 + s * 276, 960]], { k: SKINS.tan, side: -s, rate: 2.0, ph: s, turn: -s * 34, z: 0.8, r: [84, 66, 48] })).join('');
  return cam(540, 960 + up, kf(t, [a, 1.16], [a + 0.4, 1.02, 'out3'], [b, 1.08, 'sine']), 0, tiles(t, ['#A9BECF', '#7C98B0', '#4E6A86']) + G(rain, T(0, up, 1)) + `<g>${solid(S(sym([[540, 1560, 0.4], [690, 1536], [860, 1590], [980, 1730], [1010, 2300, 0]], 540)), lg([SKINS.tan.base, SKINS.tan.deep]), { sh: SKINS.tan.dark, so: 0.4, sw: 60, sb: 22, lo: 0.3 })}</g>` + solid(S(sym([[540, 1716, 0.5], [760, 1706], [930, 1760], [1000, 2300, 0]], 540)), lg(up ? ['#8B79E6', '#5F4BC0', '#3A2C86'] : ['#FFFFFF', '#E3EDF5', '#A9C0D4']), { so: 0.35, sw: 50, sb: 18 }) + P(S([[440, 1420], [640, 1420], [664, 1600], [416, 1600]]), SKINS.tan.base) + me + mine + think) + `<rect width="${W}" height="${H}" fill="#1B2C44" opacity="${(0.3 * (1 - dim)).toFixed(3)}"/>` + vignette(0.45, '#0A1A2E');
}
function washNeed(t, l, up = 0) {                                                     // two other hands arrive
  const a = l.need.a - 0.1, b = l.salon.a - 0.1, inn = tw(t, a + 0.05, a + 0.55, 'back'), joy = tw(t, a + 0.4, a + 0.8);
  return cam(540, 960 + up, kf(t, [a, 1.2], [b, 1.06, 'sine']), 0.8 * Math.sin(t * 1.3), tiles(t) + glow(540, 1000, 900, '#FFE8A0', 0.5 * joy) + suds(t, 9, 6) + G(client(t, { bliss: joy }), T(540, 1130, 1.12)) + G(washHand(t, 1), T(306, 800 - 900 * (1 - inn), 1.05, -6)) + G(washHand(t, -1, { ph: 2.4 }), T(774, 800 - 900 * (1 - inn), 1.05, 6)) + burst(t - a - 0.45, 540, 900, { r0: 420, r1: 950, n: 20, w: 20, c: '#FFF3C0' }) + suds(t, 10, 13)) + vignette(0.35, '#03324A');
}
function salonRoom(t) {                                                       // warm, golden, mirrors with lamps
  let s = bg(['#FFD9B8', '#F7A98C', '#D9688A', '#8E2A6A']);
  for (const x of [40, 760]) { s += solid(box(x - 20, 150, 340, 660, 170), lg(['#FFF6E6', '#FFD9B0']), { so: 0.3, sw: 30, sb: 11, sh: '#8E2A6A' }) + P(box(x + 18, 190, 264, 580, 132), lg(['#FFF9F2', '#FFD3D8', '#E89AC0'])) + P(poly([[x + 60, 770], [x + 170, 190], [x + 230, 190], [x + 120, 770]]), '#fff', { opacity: 0.4 }); for (let i = 0; i < 6; i++) s += glow(x - 2, 230 + i * 100, 60, '#FFF1B8', 0.9) + P(circ(x - 2, 230 + i * 100, 15), '#FFFBE6') + glow(x + 302, 230 + i * 100, 60, '#FFF1B8', 0.9) + P(circ(x + 302, 230 + i * 100, 15), '#FFFBE6'); }
  return s;
}
function washSalon(t, l) {                                                    // the hands belong to somebody; the client tells her friends
  const a = l.salon.a - 0.1, tell = wx(l, 'salon', 11) - 0.12, b = l.team.a - 0.1;
  if (t < tell) return cam(540, 960, kf(t, [a, 1.36], [a + 0.7, 1.0, 'io3'], [tell, 1.05, 'sine']), 0, salonRoom(t) + G(dresser(t), T(540, 590, 0.86)) + G(client(t, {}), T(540, 1330, 0.82)) + [-1, 1].map((s) => arm3(t, [[540 + s * 292, 1010], [540 + s * 420, 1230], [540 + s * 214, 1150]], { sleeve: UNIF, side: s, ph: s * 1.2, turn: s * 16, z: 0.72, r: [78, 62, 42] })).join('') + suds(t, 9, 13)) + vignette(0.35, '#4A0A3A');
  return crowd(t, l, tell, b);
}
function washTeam(t, l, T0) {
  const a = l.team.a - 0.1, q = tw(t, a, a + 0.35, 'back'), s = crowd(t, l, wx(l, 'salon', 11) - 0.12, a);
  return s + `<rect width="${W}" height="${H}" fill="${lg([[0, '#3A0430', 0.1], [0.12, '#3A0430', 0.72], [0.34, '#3A0430', 0.62], [0.46, '#3A0430', 0]])}" opacity="${q.toFixed(2)}"/>` + rise(t, a, 99, words('Turn your customers', 540, 340, 92, { w: 640 }) + words('into your marketing team.', 540, 446, 88, { w: 880 }))
    + rise(t, wx(l, 'team', 4), 99, G(soft(box(-384, -72, 768, 144, 72), '#2A0220', 24, 0.5) + P(box(-384, -72, 768, 144, 72), '#fff') + words('trysocialperks.com', 0, 24, 76, { w: 840, fill: '#C01468', sd: 0 }), T(540, 1500)));
}

window.SCENE = (t, T0) => {
  const l = T0.lines, cuts = [[l.not.a - 0.06, washHook], [l.nerve.a - 0.08, washNot], [l.fast.a - 0.06, washNerve], [l.hand.a - 0.08, washSpeed], [l.brain.a - 0.1, washHair], [l.strange.a - 0.12, washBrain], [l.need.a - 0.1, washSelf], [l.salon.a - 0.1, washNeed], [l.team.a - 0.1, washSalon], [T0.total + 1, washTeam]];
  let s = cuts.find(([b]) => t < b)[1](t, l, T0);
  const hook = 1 - tw(t, l.hook.b + 0.02, l.hook.b + 0.2, 'in2');
  s += op(hook, words('Why do hair washes', 540, 322, 96, { w: 640 }) + words('feel so good?', 540, 440, 132, { w: 880 }));
  return s + grain('grain', 0.07, 'overlay');
};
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
