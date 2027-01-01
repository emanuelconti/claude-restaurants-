// A street with restaurants, a chef with a moustache, tables, pizza, people of every kind. For the Reels about a place that is empty.
/* eslint-disable no-undef, no-unused-vars */
const CLOTH = [['#FF9CC6', '#E0407F', '#8E1B55'], ['#FFDB8F', '#F2A024', '#9A5A0C'], ['#9BDDFF', '#3C9BE0', '#1B4E8E'], ['#C3B1FF', '#7454E0', '#38258E'], ['#A8E9BC', '#3FAE74', '#17603E'], ['#FFBDA6', '#EE6A4C', '#8E2A1C']];
const INKS = ['#3A1E16', '#1E1218', '#7E3B2C', '#D9A45A', '#5A2A1C', '#B2442E', '#4A4458'];
const kin = (i) => [SKINS.tan, SKINS.brown, SKINS.fair][(i * 2 + (i >> 2)) % 3];
const blink = (t, i) => ((t * 0.42 + h1(i, 3)) % 1 < 0.035 ? 0.1 : 1);

// The chef: white jacket, pink scarf, moustache, a tall hat. face goes to head().
function chef(t, o = {}) {
  const { face = {}, k = SKINS.tan, tip = 0, body = 1 } = o, ink = '#3A2430';
  const jacket = body ? solid(S(sym([[0, 372, 0.4], [130, 366], [300, 416], [410, 520], [456, 760], [470, 1300, 0]])), lg(['#FFFFFF', '#F1F2F8', '#B4B9D0']), { sh: '#3E4370', so: 0.42, sw: 76, sb: 28, lo: 0.9 })
    + L('M26 470Q0 800 10 1300', '#B9BED4', 8) + [0, 1, 2].map((i) => P(circ(-66, 610 + i * 150, 21), '#8D93B2') + P(circ(-70, 605 + i * 150, 8), '#fff', { opacity: 0.8 }) + P(circ(92, 610 + i * 150, 21), '#8D93B2') + P(circ(88, 605 + i * 150, 8), '#fff', { opacity: 0.8 })).join('') : '';
  const scarf = body ? solid(S([[-150, 372, 0.5], [-70, 418], [0, 430], [70, 418], [150, 372, 0.5], [164, 430], [84, 486], [0, 500], [-84, 486], [-164, 430]]), lg(['#FF9CC6', '#E0267F', '#8E1250']), { so: 0.35, sw: 26, sb: 9 }) + solid(S([[-14, 474], [44, 468], [92, 600], [40, 630], [4, 560]]), lg(['#FF8FBF', '#C01468']), { so: 0.35, sw: 20, sb: 8 }) : '';
  const sides = [-1, 1].map((s) => solid(S([[s * 196, -176], [s * 246, -150], [s * 256, -30], [s * 236, 30], [s * 216, -30]]), lg(['#5E3F48', ink]), { so: 0.2, sw: 14, sb: 5, lo: 0.3, lw: 8, lb: 3 })).join('');
  const lift = (face.m && face.m.smile > 0.4 ? 12 : 0), stache = solid(S([[0, 120, 0.5], [46, 102], [104, 118], [158, 94 - lift], [204, 48 - lift, 0.4], [188, 128 - lift], [122, 164], [50, 156], [0, 136, 0.5], [-50, 156], [-122, 164], [-188, 128 - lift], [-204, 48 - lift, 0.4], [-158, 94 - lift], [-104, 118], [-46, 102]]), lg(['#6E4A54', ink]), { so: 0.3, sw: 18, sb: 6, lo: 0.6, lw: 9, lb: 3 });
  const hat = G(solid(S([[-186, -262], [-250, -330], [-292, -430], [-232, -530], [-126, -530], [-50, -604], [66, -598], [136, -530], [238, -526], [294, -426], [250, -326], [186, -262]]), lg(['#FFFFFF', '#F6F7FC', '#C3C8DE']), { sh: '#4A4E78', so: 0.4, sx: -26, sy: -34, sw: 66, sb: 24, lo: 1, inner: [-110, -20, 80].map((x) => L(`M${x} -300Q${x - 10} -400 ${x + 16} -490`, '#A9AFCB', 9, { opacity: 0.6 })).join('') }) + solid(box(-216, -324, 432, 128, 36), lg(['#FFFFFF', '#E3E6F1']), { sh: '#4A4E78', so: 0.35, sw: 34, sb: 12, lo: 0.9 }), `rotate(${f1(tip)} 0 -260)`);
  return jacket + head(t, { skin: k, ink, hair: 'none', blush: 0.45, iris: '#5A3A22', ...face }) + scarf + sides + stache + hat;
}
// Somebody at a table or in a queue, from the waist up. i chooses skin, hair and clothes.
function guest(t, i, o = {}) {
  const { face = {}, hair = ['short', 'long', 'bun', 'long', 'short', 'bun'][i % 6], c = CLOTH[(i * 5 + 1) % 6], k = kin(i), ink = INKS[(i * 3) % 7] } = o;
  return solid(S(sym([[0, 366, 0.4], [120, 360], [270, 408], [372, 520], [410, 760], [420, 1200, 0]])), lg(c), { sh: '#1B0F2B', so: 0.35, sw: 70, sb: 26, lo: 0.6 }) + head(t + i * 1.7, { skin: k, ink, hair, blush: 0.45, open: blink(t, i), br: 0.3, m: { w: 62, o: 0, smile: 0.7 }, ...face });
}
// A whole little person who stands on (x, y). walk 1 moves the legs.
function folk(t, x, y, s, i, o = {}) {
  const { walk = 0, face = {}, c = CLOTH[(i * 5 + 1) % 6], flip = 1, up = 0 } = o, k = kin(i), p = t * 8 + i * 2, sw = Math.sin(p) * walk, trouser = ['#3B4468', '#5A4032', '#2C3A3A', '#6A5A7A'][i % 4];
  const leg = (q, m) => solid(limb(q * 44, -230, 46, q * 46 + 58 * m, -34, 32), trouser, { so: 0.3, sw: 20, sb: 8, lo: 0.3, lw: 10, lb: 4 }) + solid(S([[q * 46 + 58 * m - 36, -36], [q * 46 + 58 * m + 40, -40], [q * 46 + 58 * m + 66, -4], [q * 46 + 58 * m - 40, 0]]), '#2A1B2E', { so: 0.2, sw: 12, sb: 4, lo: 0.4, lw: 6, lb: 3 });
  const arm = (q, m) => { const hx = q * 168 + 44 * m, hy = up ? -640 - 30 * Math.sin(t * 11 + q) : -262; return solid(limb(q * 118, -438, 40, hx, hy, 30), lg([c[0], c[1]]), { so: 0.3, sw: 18, sb: 7, lo: 0.4, lw: 9, lb: 4 }) + solid(circ(hx, hy + (up ? -26 : 26), 33), k.base, { sh: k.dark, so: 0.4, sw: 14, sb: 5, lo: 0.4, lw: 7, lb: 3 }); };
  return G(soft(circ(0, 0, 170, 26), '#0A0616', 10, 0.45) + leg(-1, sw) + leg(1, -sw) + arm(-1, -sw) + arm(1, sw) + solid(S(sym([[0, -486, 0.5], [92, -478], [146, -430], [160, -300], [136, -196], [0, -186]])), lg(c), { so: 0.35, sw: 40, sb: 15, lo: 0.6, lw: 18 }) + G(head(t + i, { skin: k, ink: INKS[(i * 3) % 7], hair: ['short', 'long', 'bun'][i % 3], blush: 0.45, open: blink(t, i), br: 0.3, neck: 1, m: { w: 60, o: 0, smile: 0.7 }, ...face }), T(0, -640, 0.47)), T(x, y - 10 * Math.abs(Math.sin(p)) * walk, s * flip, 0, s));
}

// A lamp that hangs, a chair, a table laid for two, a pizza seen from the side.
const lamp = (x, y, on = 1, r = 1) => L(`M${x} -400V${y - 60}`, '#2A1420', 7) + (on ? glow(x, y + 60, 420 * r, '#FFD98A', 0.75 * on) : '') + solid(S([[x - 30, y - 64, 0.4], [x + 30, y - 64, 0.4], [x + 110 * r, y + 40, 0.3], [x - 110 * r, y + 40, 0.3]]), lg(['#FF9CC6', '#D61F78', '#7A0E48']), { so: 0.35, sw: 26, sb: 9 }) + P(`M${x - 100 * r} ${y + 42}Q${x} ${y + 72} ${x + 100 * r} ${y + 42}Z`, on > 0.4 ? '#FFF6D2' : '#8A6A5A');
const chair = (x, s) => solid(box(x - 74, -250, 148, 300, 46), lg(['#B8683F', '#8A4428', '#562216']), { so: 0.4, sw: 34, sb: 12, lo: 0.4 }) + P(box(x - 44, -206, 88, 120, 26), '#4A1D16', { opacity: 0.55 }) + L(`M${x - 56} 40V330M${x + 56} 40V330`, '#5A2618', 24);
const candle = (t, x, y) => { const f = 1 + 0.12 * Math.sin(t * 17) + 0.08 * Math.sin(t * 29); return glow(x, y - 74, 150, '#FFD27A', 0.8) + solid(box(x - 14, y - 58, 28, 66, 9), '#FFF6E2', { so: 0.25, sw: 10, sb: 4 }) + P(S([[x, y - 112 * f, 0.3], [x + 15, y - 76], [x, y - 58], [x - 15, y - 76]]), lg(['#FFF3B8', '#FF9A2E'])); };
const plate = (x, y, r = 84) => P(circ(x, y + 6, r, r * 0.27), '#A98C9C', { opacity: 0.6 }) + P(circ(x, y, r, r * 0.27), '#FFFFFF') + P(circ(x, y + 1, r * 0.68, r * 0.17), '#E9E2EA');
const laid = (t, x, y, z = 1, o = {}) => { const { chairs = 1, food = 0, light = 1 } = o; return G((chairs ? chair(-330, -1) + chair(330, 1) : '') + soft(circ(0, 372, 330, 44), '#1A0612', 16, 0.5) + L('M0 60V360', '#4A1D16', 46) + solid(S([[-252, 0, 0.4], [-258, 70], [-286, 214], [-196, 232], [-98, 208], [0, 236], [98, 208], [196, 232], [286, 214], [258, 70], [252, 0, 0.4]]), lg(['#FFFFFF', '#F3E6EA', '#B493A6']), { sh: '#5E2A4A', so: 0.35, sw: 50, sb: 18, lo: 0.8 }) + P(circ(0, 0, 254, 62), lg(['#FFFFFF', '#F7ECEF'])) + plate(-138, -4) + plate(138, -4) + (food ? G(pizza(1), T(-138, -14, 0.3)) + G(pizza(1), T(138, -14, 0.3)) : '') + (light ? candle(t, 0, 0) : ''), T(x, y, z)); };
function pizza(flat = 0) {                                                     // round, seen from above; flat 1 lays it on a table
  const top = P(circ(0, 0, 232), lg(['#FFD493', '#E29A48', '#A4611F'])) + P(circ(0, 0, 232), rg([[0.8, '#fff', 0], [0.92, '#FFF0CF', 0.55], [1, '#8A4A14', 0.5]])) + P(circ(0, 0, 194), rg([[0, '#FFE27A'], [0.7, '#FFC94A'], [0.94, '#E8622E'], [1, '#B83A1E']]))
    + [[-90, -96, 60], [70, -110, 52], [120, 20, 58], [30, 60, 66], [-110, 60, 60], [-20, -20, 50], [60, 140, 44]].map(([x, y, r], i) => P(blob(x, y, r, i + 2, 0.2, 8), '#FFF3C4', { opacity: 0.85 })).join('')
    + [[-118, -40], [-30, -132], [98, -66], [128, 70], [16, 10], [-60, 118], [62, 134]].map(([x, y], i) => solid(circ(x, y, 36), lg(['#F0664A', '#C22F24']), { sh: '#5E0E12', so: 0.45, sw: 16, sb: 6, lo: 0.5, lw: 8, lb: 3 })).join('')
    + [[-74, -84, 20], [54, -28, -40], [-10, 78, 70], [98, 128, 10], [-136, 30, -30]].map(([x, y, r]) => G(P('M-34 0Q0 -26 36 0Q0 26 -34 0Z', lg(['#7FD66A', '#2E8E3A'])) + L('M-26 0H28', '#1F6B2A', 3), T(x, y, 1, r))).join('');
  return flat ? G(P(circ(0, 16, 232), '#8A4A14') + top, 'scale(1 0.42)') : soft(circ(0, 24, 236), '#1A0612', 18, 0.45) + top;
}
const steam = (t, x, y, n = 4, h = 320) => [...Array(n)].map((_, i) => { const u = (t * 0.55 + i / n) % 1, q = x + (i - (n - 1) / 2) * 74, yy = y - h * u; return L(S([[q, yy, 0.6], [q + 26 * Math.sin(t * 3 + i), yy - 60], [q - 22 * Math.sin(t * 3 + i), yy - 120], [q + 10, yy - 180, 0.6]], false), '#fff', 17, { opacity: (0.5 * Math.sin(Math.PI * u)).toFixed(2) }).replace('/>', ` ${blur(5)}/>`); }).join('');

// The dining room, seen from the street or from a chair. on 0 to 1 turns the lamps up.
function diner(t, o = {}) {
  const { on = 1, floor = 1240, lamps = [190, 540, 890], ly = 360 } = o, c = (a, b) => mix(b, a, on);
  let s = bg([[0, c('#7A2E4E', '#2A1A3A')], [0.3, c('#D9634E', '#4A2C4E')], [0.62, c('#FFC07A', '#7A4A56')], [0.7, c('#E98A55', '#5A3446')], [1, c('#7A2E35', '#241426')]]);
  s += [...Array(9)].map((_, i) => L(`M${-140 + i * 170} -300V${floor}`, '#FFE3B0', 5, { opacity: 0.13 })).join('');
  for (const [x, w, h] of [[60, 210, 250], [812, 210, 250]]) s += solid(box(x, 610, w, h, 18), lg(['#8A4428', '#5A2618']), { so: 0.35, sw: 24, sb: 9 }) + P(box(x + 22, 632, w - 44, h - 44, 10), lg(['#FFE3B8', '#F2A05C'])) + P(S([[x + 40, 800], [x + 90, 720], [x + 130, 770], [x + 170, 730], [x + w - 40, 806], [x + w - 40, 820, 0], [x + 40, 820, 0]]), '#C4543F');
  s += P(poly([[-900, floor], [2000, floor], [2000, 3000], [-900, 3000]]), lg([[0, c('#A4483C', '#3A2236')], [0.4, c('#6E2A32', '#221426')], [1, '#2A0F1C']])) + L(`M-900 ${floor}H2000`, c('#FFD9A0', '#7A5A66'), 12, { opacity: 0.6 });
  for (let i = -5; i < 12; i++) s += L(`M${540 + (i - 3) * 190} ${floor}L${540 + (i - 3) * 520} 3000`, '#1E0A14', 7, { opacity: 0.35 });
  return s + lamps.map((x) => lamp(x, ly, on)).join('');
}

// One restaurant from the street, 500 wide, its left edge at x. crowd: how many people are inside, on: its light.
function place(t, x, o = {}) {
  const { crowd = 0, on = 1, ch = null, chx = 216 } = o, wx0 = x + 34, wy = 960, ww = 432, wh = 420;
  let s = solid(box(x, 300, 500, 1230, 16), lg(['#FFDDB8', '#EDA27C', '#A65458']), { sh: '#4A1238', so: 0.3, sw: 40, sb: 16, lo: 0.4 });
  for (let i = 0; i < 9; i++) for (let j = 0; j < 4; j++) if (h1(i * 7 + j, 9) > 0.55) s += P(box(x + 24 + j * 118 + (i % 2) * 30, 330 + i * 52, 84, 30, 8), '#8E3A3A', { opacity: 0.2 });
  for (const q of [70, 290]) s += solid(box(x + q, 390, 140, 220, 16), lg(['#FFFFFF', '#D9C6D2']), { so: 0.3, sw: 20, sb: 8 }) + P(box(x + q + 16, 406, 108, 188, 8), lg(['#3A3F7A', '#1E2148'])) + P(poly([[x + q + 30, 594], [x + q + 74, 406], [x + q + 96, 406], [x + q + 52, 594]]), '#fff', { opacity: 0.16 });
  s += solid(box(x + 30, 660, 440, 110, 22), lg(['#4A1640', '#2A0A28']), { so: 0.3, sw: 26, sb: 10, lo: 0.4 }) + words('RESTAURANT', x + 250, 736, 56, { w: 880, ls: 0.03, fill: on > 0.5 ? '#FFE9B8' : '#C9A6B8', sd: 0 }) + (on > 0.5 ? glow(x + 250, 716, 260, '#FFC76A', 0.35) : '');
  // the window and what is behind it
  let inn = `<rect x="${wx0}" y="${wy}" width="${ww}" height="${wh}" fill="${lg([[0, mix('#5A3A5E', '#F28A5A', on)], [0.6, mix('#7A5060', '#FFD08A', on)], [1, mix('#4A2C46', '#C4543F', on)]])}"/>`;
  inn += [90, 216, 342].map((q) => glow(wx0 + q, wy + 40, 130, '#FFE9A8', 0.8 * on) + P(circ(wx0 + q, wy + 30, 13), '#FFF6D2', { opacity: 0.4 + 0.6 * on })).join('');
  inn += G(laid(t, 0, 0, 1, { light: on > 0.4 }), T(wx0 + 112, wy + 292, 0.3)) + G(laid(t, 0, 0, 1, { light: on > 0.4 }), T(wx0 + 322, wy + 306, 0.32));
  if (ch) inn += G(chef(t, ch), T(wx0 + chx, wy + 214, 0.29));
  const seats = [[62, 226, 0.27], [368, 220, 0.27], [214, 206, 0.26], [140, 262, 0.29], [292, 266, 0.29], [44, 318, 0.31], [392, 322, 0.31], [216, 330, 0.33]];
  for (let i = 0; i < Math.min(8, Math.ceil(crowd)); i++) { const [a, b, z] = seats[i], q = E.back(clamp(crowd - i)), hop = 7 * Math.abs(Math.sin(t * 5 + i)); inn += G(guest(t, i + 2, { face: { m: { w: 66, o: 0.22 + 0.2 * Math.abs(Math.sin(t * 7 + i * 2)), smile: 1, tongue: 0.4 }, gx: i % 2 ? 0.5 : -0.5 } }), T(wx0 + a, wy + b + 120 * (1 - q) - hop, z)); }
  s += clipTo(box(wx0, wy, ww, wh, 20), inn + P(poly([[wx0 + 60, wy + wh], [wx0 + 190, wy], [wx0 + 236, wy], [wx0 + 106, wy + wh]]), '#fff', { opacity: 0.12 })) + L(box(wx0, wy, ww, wh, 20), '#6A2A2E', 20) + L(`M${wx0 + ww / 2} ${wy}V${wy + wh}`, '#6A2A2E', 12);
  for (let i = 0; i < 8; i++) { const a = x - 8 + i * 64.5, b = a + 64.5, f = i % 2 ? ['#FFFFFF', '#F1D9E2'] : ['#F2559A', '#C01468']; s += P(`M${f1(a + 14)} 800H${f1(b + 2 - (i === 7 ? 14 : 0) + (i < 4 ? 6 : 0))}L${f1(b)} 916A32 34 0 0 1 ${f1(a)} 916Z`, lg(f)); }
  s += soft(box(x + 6, 948, 488, 26, 10), '#2A0A1E', 9, 0.45) + solid(box(x + 14, 1400, 472, 130, 10), lg(['#8E3F48', '#4E1C2E']), { so: 0.3, sw: 24, sb: 10, lo: 0.3 });
  return s + (on < 0.98 ? P(box(x, 300, 500, 1230, 16), '#1A1440', { opacity: (0.42 * (1 - on)).toFixed(2) }) : '');
}
// The street in the evening: sky, houses far away, pavement.
function street(t, o = {}) {
  const { night = 0.3 } = o; let s = bg([[0, mix('#5A4FC0', '#1A1650', night)], [0.3, mix('#C77BC8', '#4A3490', night)], [0.55, mix('#FFB8A0', '#A85A9A', night)], [0.62, '#6A4A7E'], [1, '#2A1C46']]);
  for (let i = 0; i < 9; i++) { const x = -300 + i * 200, h = 620 + 220 * h1(i, 4); s += P(box(x, 1500 - h - 420, 190, h + 460, 10), i % 2 ? '#4A3A86' : '#5A4496', { opacity: 0.75 }); for (let j = 0; j < 7; j++) if (h1(i * 11 + j, 6) > 0.5) s += P(box(x + 28 + (j % 2) * 84, 1500 - h - 370 + j * 76, 44, 46, 6), '#FFD98A', { opacity: 0.7 }); }
  s += P(poly([[-2000, 1524], [3200, 1524], [3200, 3200], [-2000, 3200]]), lg([[0, '#8A7AAE'], [0.09, '#6A5A94'], [0.3, '#4A3C76'], [1, '#1E1640']])) + L('M-2000 1530H3200', '#C9BCE6', 8, { opacity: 0.6 });
  for (let i = -8; i < 18; i++) s += L(`M${540 + (i - 5) * 170} 1532L${540 + (i - 5) * 300} 1920`, '#2E2456', 6, { opacity: 0.4 });
  return s + L('M-2000 1690H3200', '#2E2456', 6, { opacity: 0.4 });
}
const tumble = (t, x, y, r = 78) => G([...Array(9)].map((_, i) => { const a = i / 9 * TAU, q = r * (0.72 + 0.26 * h1(i, 2)); return L(S([0, 1, 2, 3, 4, 5].map((j) => { const g = a + j * 1.05; return [Math.cos(g) * q * (j % 2 ? 0.55 : 1), Math.sin(g) * q * (j % 2 ? 1 : 0.6)]; })), i % 2 ? '#C08A4E' : '#8E5F2E', 6, { opacity: 0.95 }); }).join(''), `translate(${f1(x)} ${f1(y - Math.abs(Math.sin(t * 5.2)) * 60)}) rotate(${f1(t * 300)})`);
const heartFly = (t, x, y, n, seed = 1, w = 300) => drops(t, n, seed, (tt, i, a, b, c, d) => { const u = (tt * (0.5 + 0.35 * c) + b) % 1; return G(P(HEART, i % 2 ? '#FF4F93' : '#FFB0D0'), T(x + (a - 0.5) * w + 18 * Math.sin(tt * 3 + i), y - 420 * u, (0.3 + 0.35 * d) * Math.sin(Math.PI * u) + 0.01, 24 * (a - 0.5))); });
