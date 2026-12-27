// The sixties: a round steel room without air, a man in a silver test suit, a hose that comes off.
/* eslint-disable no-undef, no-unused-vars */
const SILVER = ['#FFFFFF', '#DCE5EC', '#93A2B3'], AMBER = '#F2A33A';

// A whole man in a silver suit. Feet at (0, 600). arms: [[left upper, left lower], [right upper, right lower]] in degrees, 90 hangs down.
function suitMan(t, o = {}) {
  const { arms = [[112, 100], [68, 80]], legs = [[96, 92], [84, 88]], face = {}, fog = 0 } = o;
  const look = { sh: '#2D3A52', so: 0.55, sx: -14, sy: -14, sw: 40, sb: 14, lo: 0.8, lx: 8, ly: 9, lw: 14, lb: 6 }, fill = lg(SILVER, 0, 0, 1, 0.3), D = Math.PI / 180;
  const two = (x, y, [a, b], la, lb, r, cuff, end) => { const x1 = x + Math.cos(a * D) * la, y1 = y + Math.sin(a * D) * la, x2 = x1 + Math.cos(b * D) * lb, y2 = y1 + Math.sin(b * D) * lb; return solid(limb(x1, y1, r[1], x2, y2, r[2]), fill, look) + solid(limb(x, y, r[0], x1, y1, r[1]), fill, look) + L(circ(x1, y1, r[1] * 0.92, r[1] * 0.92), '#8894A3', 5, { opacity: 0.5 }) + end(x2, y2, b) + (cuff ? L(`M${f1(x2 - Math.sin(b * D) * r[2])} ${f1(y2 + Math.cos(b * D) * r[2])}L${f1(x2 + Math.sin(b * D) * r[2])} ${f1(y2 - Math.cos(b * D) * r[2])}`, AMBER, 15) : ''); };
  const boot = (s) => (x, y, b) => G(solid(S([[-44, -26], [40, -26], [54, 16], [52, 48, 0.4], [-62 - 26 * (s < 0 ? 1 : 0) + 20, 48, 0.4], [-52, 10]]), lg(['#3B4660', '#171E31']), { so: 0.3, sw: 20, sb: 7, lo: 0.5, lw: 10, lb: 4 }), T(x, y + 4, 1, b - 90));
  const hand = (x, y, b) => G(solid(S([[-34, -20], [30, -24], [40, 14], [24, 50], [-14, 54], [-40, 22]]), lg(['#3B4660', '#1B2338']), { so: 0.3, sw: 18, sb: 6, lo: 0.5, lw: 10, lb: 4 }), T(x, y, 1, b - 90));
  const torso = S(sym([[0, -196, 0.6], [92, -190], [148, -142], [150, -40], [126, 70], [120, 168], [84, 204], [0, 208]]));
  return two(-54, 170, legs[0], 190, 180, [66, 56, 50], 0, boot(-1)) + two(54, 170, legs[1], 190, 180, [66, 56, 50], 0, boot(1)) + two(-136, -128, arms[0], 148, 134, [54, 44, 38], 1, hand)
    + solid(torso, fill, { ...look, sw: 70, sb: 24 }) + L('M-118 78Q0 110 118 78M-120 110Q0 142 120 110', '#7C8897', 7, { opacity: 0.6 }) + L('M0 -186V74', '#7C8897', 7, { opacity: 0.5 })
    + two(136, -128, arms[1], 148, 134, [54, 44, 38], 1, hand)
    + solid(circ(56, -52, 34), lg(['#5C6A80', '#222C42']), { so: 0.3, sw: 14, sb: 5 }) + P(circ(56, -52, 17), '#0A0F1C')
    + solid(circ(0, -196, 104, 32), lg(['#C9D0D9', '#6E7B8C']), { so: 0.3, sw: 16, sb: 6 })
    + solid(circ(0, -306, 140, 144), lg(['#F6F8FA', '#A8B2BF']), { ...look, sw: 40 }) + clipTo(circ(0, -300, 112, 112), P(circ(0, -300, 114), lg(['#33506A', '#1B2C44'])) + G(head(t, { neck: 0, ears: 1, skin: SKINS.fair, ink: '#6B3A22', ...face }), T(0, -290, 0.33)) + (fog ? soft(circ(0, -236, 90, 50), '#fff', 14, fog) : '') + P(S([[-84, -300], [-72, -366], [-20, -398], [-44, -350], [-58, -290]]), '#fff', { opacity: 0.55 }))
    + L(circ(0, -300, 113), lg(['#E8EDF2', '#66748A']), 12);
}

function chamber(t, o = {}) {
  const { alarm = 0, light = 1 } = o;
  const tones = ['#0B3238', '#114650', '#175A62', '#1D6C70', '#247D7E', '#2C8E8B'];
  let s = `<rect x="-600" y="-600" width="2300" height="3200" fill="#072328"/>`;
  [1680, 1330, 1060, 850, 690, 570].forEach((r, i) => { s += solid(circ(540, 860, r), lg([mix(tones[i], '#ffffff', 0.1), tones[i], mix(tones[i], '#000000', 0.35)]), { so: 0.45, sw: 70, sb: 24, lo: 0.25, lw: 20, li: '#9FE8E0' });
    for (let k = 0; k < 26; k++) { const a = k / 26 * TAU + i * 0.12, x = 540 + Math.cos(a) * (r - r * 0.075), y = 860 + Math.sin(a) * (r - r * 0.075); s += P(circ(x, y, r * 0.0105), '#0A2A2F', { opacity: 0.6 }) + P(circ(x - r * 0.003, y - r * 0.004, r * 0.006), '#8FD9D2', { opacity: 0.5 }); } });
  s += solid(circ(540, 860, 440), lg(['#3AA39C', '#2A807E', '#1A5B60']), { so: 0.5, sw: 80, sb: 28, lo: 0.4 }) + L(circ(540, 860, 392), '#17555A', 12, { opacity: 0.7 });
  for (let k = 0; k < 14; k++) { const a = k / 14 * TAU; s += solid(circ(540 + Math.cos(a) * 416, 860 + Math.sin(a) * 416, 17), lg(['#BFE9E2', '#2F6F70']), { so: 0.4, sw: 10, sb: 4, lo: 0 }); }
  const lamp = (x, y, r) => glow(x, y, r * 6, alarm > 0.5 ? '#FF5A3C' : '#FFE7B0', 0.55 * light) + P(circ(x, y, r, r * 0.8), alarm > 0.5 ? '#FFB09E' : '#FFF6DC');
  s += lamp(196, 300, 34) + lamp(884, 300, 34) + lamp(330, 486, 21) + lamp(750, 486, 21);
  s += P(poly([[230, 1236], [850, 1236], [1640, 2360], [-560, 2360]]), lg(['#1D5C61', '#0E3A41', '#06252B'])) + [0, 1, 2, 3, 4, 5, 6].map((i) => { const y = 1236 + 28 * i + 24 * i * i, q = (y - 1236) / 1124; return L(`M${lerp(230, -560, q)} ${y}L${lerp(850, 1640, q)} ${y}`, '#06252B', 6 + 3 * i, { opacity: 0.6 }); }).join('') + [-3, -2, -1, 0, 1, 2, 3].map((i) => L(`M${540 + i * 90} 1236L${540 + i * 330} 2360`, '#06252B', 7, { opacity: 0.4 })).join('');
  return s;
}
// A round window with people who watch, for the door of the room.
const windowIn = (x, y, r) => solid(circ(x, y, r * 1.2), lg(['#D7E3E0', '#6A8F8E']), { so: 0.4, sw: 26, sb: 9 }) + P(circ(x, y, r), lg(['#FFF3CF', '#F6CE7E'])) + clipTo(circ(x, y, r), [[0.02, 0.52, 0.62]].map(([a, b, q]) => P(circ(x + a * r, y + (b - 0.55) * r, q * r * 0.6), '#3B2A20') + P(S([[x + (a - q) * r, y + 1.2 * r], [x + (a - q * 0.8) * r, y + (b - 0.02) * r], [x + a * r, y + (b - 0.16) * r], [x + (a + q * 0.8) * r, y + (b - 0.02) * r], [x + (a + q) * r, y + 1.2 * r]]), '#4A3527')).join('')) + L(circ(x, y, r), '#fff', 5, { opacity: 0.6 });
function dial(t, x, y, r, v) {
  const a = lerp(-128, 128, v) + wob(t, 9, 2) * 3; let s = soft(circ(x, y + 14, r * 1.1), '#03181C', 20, 0.6) + solid(circ(x, y, r * 1.12), lg(['#E9EEF0', '#7F9094']), { so: 0.4, sw: 20, sb: 7 }) + P(circ(x, y, r), rg([[0, '#FFFBEF'], [1, '#EFDDB7']]));
  s += L(`M${x + Math.cos((-218) / 57.3) * r * 0.76} ${y + Math.sin((-218) / 57.3) * r * 0.76}A${r * 0.76} ${r * 0.76} 0 0 1 ${x + Math.cos((-160) / 57.3) * r * 0.76} ${y + Math.sin((-160) / 57.3) * r * 0.76}`, '#E5432F', r * 0.13);
  for (let i = 0; i <= 10; i++) { const g = (lerp(-128, 128, i / 10) - 90) / 57.3; s += L(`M${f1(x + Math.cos(g) * r * 0.66)} ${f1(y + Math.sin(g) * r * 0.66)}L${f1(x + Math.cos(g) * r * 0.84)} ${f1(y + Math.sin(g) * r * 0.84)}`, '#2C2A2A', i % 5 ? 5 : 9); }
  return s + G(P(poly([[-9, 26], [9, 26], [3.5, -r * 0.74], [-3.5, -r * 0.74]]), '#D62F22'), T(x, y, 1, a)) + solid(circ(x, y, r * 0.12), '#2C2A2A', { so: 0.2, sw: 6, sb: 3 });
}
// The hose from the wall to the chest; loose 0 to 1 when it has come off.
const hoseEnd = (t, x, y, loose) => (loose > 0 ? [lerp(x, x + 190, E.out3(clamp(loose * 3))) + Math.sin(t * 24) * 74 * Math.exp(-loose * 1.6), lerp(y, y + 330, E.in2(clamp(loose * 1.6))) + Math.cos(t * 19) * 60 * Math.exp(-loose * 1.6)] : [x, y]);
function hose(t, x, y, loose) {
  const e = hoseEnd(t, x, y, loose);
  const p = curve([[1180, 640], [1010, 900 + 40 * loose], [900, 1130 + 90 * loose], [lerp(760, e[0] + 90, 0.5 + 0.5 * loose), lerp(1080, e[1] + 60, 0.5 + 0.5 * loose)], e], 44);
  let s = L(poly(p, false), '#0A1E26', 58, { opacity: 0.5, transform: 'translate(8 20)' }) + L(poly(p, false), '#E8A13C', 46) + L(poly(p, false), '#FFD58A', 10, { transform: 'translate(-9 -9)', opacity: 0.8 });
  for (let i = 1; i < 40; i++) { const [a, b, g] = along(p, i / 40); s += L(`M${f1(a - Math.sin(g) * 21)} ${f1(b + Math.cos(g) * 21)}L${f1(a + Math.sin(g) * 21)} ${f1(b - Math.cos(g) * 21)}`, '#A65F17', 6, { opacity: 0.7 }); }
  const [a, b, g] = along(p, 1); return s + G(solid(box(-34, -32, 60, 64, 14), lg(['#8F9DB0', '#303B52']), { so: 0.3, sw: 14, sb: 5 }), T(a, b, 1, g * 57.3));
}
const jets = (t, x, y, age, dir, n = 40, len = 520) => age <= 0 ? '' : drops(t, n, 91, (tt, i, a, b, c, d) => { const p = ((tt * (1.6 + a) + b) % 1), born = age - p / (1.6 + a); if (born < 0) return ''; const g = dir + (c - 0.5) * 0.75; return puff(x + Math.cos(g) * len * E.out2(p), y + Math.sin(g) * len * E.out2(p), (12 + 66 * E.out2(p) * (0.5 + d)) * (p > 0.6 ? (1 - p) / 0.4 : 1), 1); });
// Old film: warmer, a gate that trembles, a few scratches.
const old = (t, inner) => { const k = Math.floor(t * 12); return G(inner, `translate(${f1((h1(k, 1) - 0.5) * 6)} ${f1((h1(k, 2) - 0.5) * 9)})`) + `<rect width="${W}" height="${H}" fill="#FFDFA6" opacity="0.24" style="mix-blend-mode:multiply"/>` + `<rect width="${W}" height="${H}" fill="#FFC36B" opacity="${(0.05 + 0.04 * h1(k, 3)).toFixed(3)}" style="mix-blend-mode:screen"/>` + [0, 1, 2].map((i) => (h1(k, 10 + i) > 0.55 ? L(`M${f1(1080 * h1(Math.floor(k / 3), 20 + i))} 0V1920`, '#FFF6DE', 2.5, { opacity: 0.28 }) : '')).join('') + vignette(0.62, '#04191C'); };

function marsPort(t, l) {                                                     // the man behind the round window
  const w = (id, i) => w_(l, id, i), a = l.man.a - 0.1, wave = Math.sin(t * 9) * 12 * tw(t, w('man', 4) - 0.1, w('man', 4) + 0.2);
  const R = 402, x = 540, y = 960, smile = tw(t, w('man', 4), w('man', 4) + 0.3);
  const inside = `<rect x="0" y="400" width="1080" height="1200" fill="${lg(['#F9DFA4', '#E6B45E', '#A96B2B'])}"/>` + soft(circ(300, 760, 200, 260), '#fff', 60, 0.5) + G(bust({ accent: AMBER, suit: SILVER, ring: 1 }) + G(helmetBack(['#1C3440', '#2B5058', '#3B6A6C']), T(0, 20)) + G(head(t, { skin: SKINS.fair, ink: '#6B3A22', gx: kf(t, [a, 0.6], [w('man', 4), 0.6], [w('man', 4) + 0.14, 0]), br: 0.3 + 0.5 * smile, m: { w: 70, o: 0.28 * smile, smile: 0.2 + 0.8 * smile, tongue: 0 }, open: t > a + 0.7 && t < a + 0.8 ? 0.05 : 1 }), `translate(0 ${f1(52 + 4 * Math.sin(t * 4))}) scale(0.86)`) + ringFront(AMBER) + helmetGlass(t, { view: 0, fog: 0.1, sun: 0, tint: ['#FFE7B0', '#FFE7B0', '#0A2A2E'] }) + G(glove(1, { accent: AMBER }), T(410 + (1 - tw(t, w('man', 4) - 0.16, w('man', 4) + 0.16, 'back')) * 500, 420, 0.8, -18 + wave)), T(x, y + 70, 0.78));
  let rivets = ''; for (let i = 0; i < 20; i++) { const g = i / 20 * TAU; rivets += solid(circ(x + Math.cos(g) * (R + 74), y + Math.sin(g) * (R + 74), 24), lg(['#E6F4F1', '#4C8381']), { so: 0.4, sw: 12, sb: 5, lo: 0 }); }
  const wall = bg(['#2A8783', '#1C686A', '#0E4048']) + [250, 1670].map((yy) => L(`M-300 ${yy}H1400`, '#0B363C', 16, { opacity: 0.8 }) + L(`M-300 ${yy + 13}H1400`, '#6CC6BD', 5, { opacity: 0.5 }) + [...Array(12)].map((_, i) => solid(circ(-60 + i * 110, yy - 46, 13), lg(['#BFE9E2', '#2F6F70']), { so: 0.4, sw: 8, sb: 3, lo: 0 })).join('')).join('');
  return old(t, cam(540, 960, kf(t, [a, 1.3], [a + 0.5, 1.0, 'out3'], [w('leak', 4) + 0.3, 1.1, 'sine']), 0, wall + soft(circ(x, y + 40, R + 160), '#03181C', 50, 0.6) + solid(circ(x, y, R + 130), lg(['#EDF3F1', '#A9C2BE', '#587E7C']), { so: 0.5, sw: 60, sb: 20 }) + rivets + L(circ(x, y, R + 22), '#2A4B4C', 30) + clipTo(circ(x, y, R + 8), inside + P(S([[190, 900], [240, 700], [420, 570], [500, 560], [350, 700], [270, 900], [250, 1060], [200, 1060]]), '#fff', { opacity: 0.35 }))));
}
function marsLeak(t, l) {                                                     // the hose comes off, the needle drops, he falls
  const w = (id, i) => w_(l, id, i), a = w('leak', 4) + 0.3, off = w('leak', 7) + 0.1, n1 = off - 0.28, n2 = off + 0.62, fall = l.last.a - 0.02, gone = t - off;
  const scare = tw(t, off + 0.06, off + 0.26, 'back'), down = tw(t, fall, fall + 0.98, 'in2'), bounce = pulse(t, fall + 0.98, 0.5);
  const tremble = gone > 0 ? wob(t, 20) * 5 * (1 - down) : 0;
  const man = suitMan(t, { arms: [[lerp(112, 200, scare) + tremble * 2 - 60 * down, lerp(100, 226, scare) + tremble * 3 - 90 * down], [lerp(70, -18, scare) + tremble * 2 + 60 * down, lerp(78, -46, scare) + tremble * 2 + 100 * down]], legs: [[96 + 14 * down, 92 - 26 * down], [84 + 6 * down, 88 - 40 * down]], fog: 0.5 * scare, face: { open: lerp(1, 1.3, scare) * (1 - 0.96 * tw(t, fall + 0.5, fall + 0.85)), gx: 0.35 * scare, gy: 0.7 * scare * (1 - down), br: 1.2 * scare, m: { w: 56, o: 0.9 * scare * (1 - 0.6 * down), round: scare, smile: 0.2, teeth: 0 }, pupil: lerp(1, 0.6, scare), pale: 0.6 * down } });
  const z = kf(t, [a, 1.12], [off - 0.05, 1.2, 'sine'], [off + 0.12, 1.34, 'out3'], [fall, 1.14, 'sine'], [fall + 1, 0.94, 'sine']), slide = 330 * E.out2(down);
  const hx = 540 + 56 * 1.02, hy = 1130 - 52 * 1.02;
  const s = chamber(t, { alarm: gone > 0 && (gone * 3.2) % 1 < 0.5 ? 1 : 0 }) + windowIn(540, 470, 104) + soft(circ(540 + slide - 420 * down, 1766, 260 + 240 * down, 44), '#03181C', 18, 0.7)
    + (gone > 0 ? '' : '') + G(G(man, T(0, -600, 1.02)), `translate(${f1(540 + slide + tremble)} ${f1(1742 - 26 * Math.abs(Math.sin(bounce * 5)) * bounce)}) rotate(${f1(-86 * down)})`) + hose(t, hx, hy, clamp(gone, 0, 1.4)) + (gone > 0 && down < 0.4 ? jets(t, hx, hy, gone, -0.35, 46, 600) + jets(t, ...hoseEnd(t, hx, hy, clamp(gone, 0, 1.4)), gone, 2.5, 26, 260) : '');
  const shake = pulse(t, off, 0.6) * (t < n2 ? 7 : 14) + pulse(t, fall + 0.98, 0.35) * 20;
  if (t > n1 && t < n2) return old(t, cam(hx + 34 + wob(t, 24, 3) * shake, hy + 4 + wob(t, 24, 4) * shake, kf(t, [n1, 2.5], [off, 2.75, 'in2'], [off + 0.1, 2.35, 'out3'], [n2, 2.2, 'sine']), -3, s));   // the hose comes off, close
  return old(t, cam(kf(t, [a, 560], [off, 590, 'sine'], [fall, 560, 'sine'], [fall + 1, 445, 'sine']) + wob(t, 24, 3) * shake, kf(t, [a, 1130], [off, 1100, 'sine'], [fall + 1, 1240, 'sine']) + wob(t, 24, 4) * shake, z, wob(t, 0.6) * 0.8 - 3 * down, s)
    + G(dial(t, 0, 0, 150, kf(t, [off, 0.78], [off + 1.25, 0.03, 'out2'])), T(250, 440, tw(t, off + 0.1, off + 0.45, 'back') || 0.001)));
}
function marsMemory(t, l) {                                                   // the last thing he felt, in the colours of the old film
  const a = w_(l, 'last', 5) - 0.05; const s = marsTongue(9.05 + (t - a) * 0.72, l);
  return old(t, `<g>${s}</g><rect width="${W}" height="${H}" fill="#0E7F80" opacity="0.62" style="mix-blend-mode:color"/><rect width="${W}" height="${H}" fill="#FFD9A0" opacity="0.32" style="mix-blend-mode:soft-light"/>`);
}
function marsWoke(t, l) {                                                     // the air comes back
  const w = (id, i) => w_(l, id, i), a = l.woke.a - 0.12, up = w('woke', 8) - 0.05, cut = w('woke', 5) + 0.18, u = t - a;
  const wind = (n, o = 1) => drops(t, n, 95, (tt, i, p, q, c, d) => { const s = (tt * (0.8 + 0.7 * c) + p) % 1, x0 = -100 + 1280 * q, x = x0 + 120 * Math.sin(s * 5 + i) + (q < 0.5 ? 1 : -1) * 260 * s, y = -80 + 1900 * s; const q2 = 230 + 300 * d, bend = 46 * Math.sin(i + tt * 2.4), r = 6 + 9 * d; return P(tube([[x, y], [x + bend * 0.6, y + q2 * 0.3], [x + bend, y + q2 * 0.65], [x + bend * 0.7, y + q2]], [0.5, r * 0.6, r, 0.5]), i % 3 ? '#F2FDFF' : '#A6ECFA', { opacity: (o * 0.85 * Math.sin(Math.PI * s)).toFixed(3) }); });
  if (t < cut) {
    const man = suitMan(t, { arms: [[150, 170], [36, 20]], legs: [[104, 74], [88, 60]], fog: 0.3, face: { open: 0, pale: 0.7, m: { w: 50, o: 0.18, round: 1, smile: 0, teeth: 0 } } });
    return old(t, cam(436, 1240, kf(t, [a, 0.95], [cut, 1.02, 'sine']), -1.5, chamber(t, {}) + windowIn(540, 470, 104) + soft(circ(450, 1782, 500, 46), '#03181C', 18, 0.7) + G(G(man, T(0, -600, 1.02)), `translate(870 1742) rotate(-86)`) + wind(70) + glow(540, 60, 900, '#CFF8FF', 0.55 * tw(t, a, a + 0.5))) + G(dial(t, 0, 0, 150, kf(t, [a + 0.05, 0.03], [cut, 0.8, 'io2'])), T(250, 440, 1)));
  }
  const op1 = tw(t, up, up + 0.12, 'out3'), gasp = op1 * (1 - 0.5 * tw(t, up + 0.3, up + 0.6));
  return old(t, cam(540, 960 - 30 * pulse(t, up, 0.5), kf(t, [cut, 1.12], [up, 1.2, 'sine'], [up + 0.12, 1.36, 'out3'], [up + 0.8, 1.3, 'sine']), 4 - 4 * op1, chamber(t, {}) + wind(26, 0.6)
    + G(bust({ accent: AMBER, suit: SILVER }) + G(helmetBack(['#1C3440', '#2B5058', '#3B6A6C']), T(0, 20)) + G(head(t, { skin: SKINS.fair, ink: '#6B3A22', open: lerp(0, 1.32, op1), pale: 0.7 * (1 - op1), br: 1.4 * gasp, pupil: 0.7, m: { w: 64, o: lerp(0.1, 1.15, gasp), round: 0.8, smile: 0, teeth: 0 } }), `translate(0 ${f1(52 - 22 * pulse(t, up, 0.5))}) scale(0.86)`) + ringFront(AMBER) + helmetGlass(t, { view: 0, fog: 0.2 + 0.7 * gasp, sun: 0, tint: ['#DFFBFF', '#BFF3EC', '#0A2A2E'] }), T(540, 1000, 1.0)) + wind(12, 0.55)));
}
