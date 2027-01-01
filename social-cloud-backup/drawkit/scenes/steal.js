// parts: mars-body.js, lump-room.js, lump-girl.js, wash-salon.js
// "Why do you steal their hoodie?" (Good Message Studio, January 2027): it is the smell. A girl inside a hoodie that is not hers, her nose, a brain with a face, a night.
// Shots for drawkit/clips.py: every function is a clip, t is the second since it began.
/* eslint-disable no-undef, no-unused-vars */
const COCOA = ['#D3A27A', '#A06A46', '#74452B', '#38190F'];
const wool = (c, o = {}) => ({ sh: c[3], so: 0.5, sx: -24, sy: -28, sw: 70, sb: 26, li: '#FFE9D2', lo: 0.5, lw: 24, lb: 12, ...o });

// A sleeve that is far too long: the hand is lost inside. From (x0, y0) to the cuff at (x1, y1).
function longSleeve(x0, y0, x1, y1, c = COCOA, r = 112) {
  const a = Math.atan2(y1 - y0, x1 - x0) * 57.3;
  return solid(limb(x0, y0, r * 1.16, x1, y1, r), lg([c[0], c[1], c[2]]), wool(c, { sw: 54, sb: 20 })) + G([0, 1, 2].map((i) => L(`M${-150 - i * 74} ${-r * 0.72}Q${-112 - i * 74} 0 ${-150 - i * 74} ${r * 0.72}`, c[3], 11, { opacity: 0.28 })).join('')
    + solid(box(-56, -r * 1.04, 118, r * 2.08, 46), lg([c[1], c[2]]), wool(c, { sw: 30, sb: 12 })) + [-3, -2, -1, 0, 1, 2, 3].map((i) => L(`M-40 ${i * r * 0.27}H46`, c[3], 7, { opacity: 0.25 })).join(''), T(x1, y1, 1, a));
}
// A face inside a big hood. hide 0 to 1 pulls the collar over the mouth; paws: where the two cuffs are.
function hooded(t, o = {}) {
  const { c = COCOA, hide = 1, face = {}, k = SKINS.fair, paws = [[-236, 250], [236, 250]], hair = 'long' } = o, top = lerp(330, 96, hide);
  const ringIn = sym([[0, -382], [148, -358], [256, -252], [292, -70], [276, 130], [214, 300], [0, 372]]);
  return solid(S(sym([[0, -500], [204, -466], [356, -322], [410, -92], [392, 150], [330, 350], [0, 440]])), lg([c[0], c[1], c[2]]), wool(c)) + P(S(ringIn), lg([c[3], mix(c[3], '#000000', 0.3)]))
    + clipTo(S(sym([[0, -404], [166, -378], [280, -262], [318, -70], [300, 140], [240, 330], [0, 420]])), head(t, { skin: k, ink: '#4A2A22', hair, neck: 1, iris: '#5A7A4A', blush: 0.65, ...face }))
    + L(S(ringIn), c[2], 64) + L(S(ringIn), c[1], 44) + L(S(ringIn), c[0], 9, { opacity: 0.55, transform: 'translate(-9 -11)' })
    + solid(S(sym([[0, top, 0.6], [130, top - 8], [250, top + 46], [356, 330], [500, 520], [612, 800], [650, 1400, 0]])), lg([c[0], c[1], c[1], c[2]]), wool(c, { sw: 90, sb: 32, inner: L(`M-190 ${top + 70}Q0 ${top + 128} 190 ${top + 70}`, c[3], 10, { opacity: 0.35 }) + L('M0 560V1400', c[3], 8, { opacity: 0.2 }) }))
    + [-1, 1].map((s) => L(`M${s * 74} ${top + 120}Q${s * 92} ${top + 260} ${s * 82 + 6 * Math.sin(t * 2 + s)} ${top + 400}`, '#F6E6D6', 15) + L(`M${s * 82 + 6 * Math.sin(t * 2 + s)} ${top + 384}v44`, c[2], 20)).join('')
    + paws.map(([x, y], i) => longSleeve(x + (i ? 1 : -1) * 250, y + 560, x, y, c)).join('');
}
// The smell: soft ribbons that run from (x, y) up to a nose at (nx, ny). bad = green.
function scent(t, x, y, nx, ny, o = {}) {
  const { n = 5, c = ['#FFB6D4', '#FF7FB5', '#FFE3F0'], w = 30, on = 1, wide = 300 } = o;
  return [...Array(n)].map((_, i) => { const x0 = x + (i - (n - 1) / 2) * wide / n, u = (t * 0.55 + i * 0.23) % 1, p = curve([[x0, y], [x0 + 70 * Math.sin(t * 2 + i), lerp(y, ny, 0.3)], [lerp(x0, nx, 0.6) - 60 * Math.sin(t * 2.3 + i * 1.7), lerp(y, ny, 0.66)], [nx + (i % 2 ? 14 : -14), ny]], 50), a = Math.floor(clamp(u * 1.5 - 0.5) * 49), b = Math.max(a + 3, Math.floor(clamp(u * 1.5) * 50)); return L(poly(p.slice(a, b), false), c[i % c.length], w * (0.7 + 0.5 * h1(i, 3)), { opacity: (0.72 * on * Math.sin(Math.PI * u)).toFixed(2) }).replace('/>', ` ${blur(5)}/>`) + L(poly(p.slice(a, b), false), '#fff', 7, { opacity: (0.6 * on * Math.sin(Math.PI * u)).toFixed(2) }); }).join('');
}
const love = (t, x, y, n = 9, w = 500, seed = 1) => drops(t, n, seed, (tt, i, a, b, c, d) => { const u = (tt * (0.42 + 0.3 * c) + b) % 1; return G(P(HEART, ['#FF4F93', '#FFB0D0', '#FF86B4'][i % 3]), T(x + (a - 0.5) * w + 20 * Math.sin(tt * 3 + i), y - 480 * u, (0.34 + 0.4 * d) * Math.sin(Math.PI * u) + 0.01, 26 * (a - 0.5))); });

function stealHook(t) {                                                       // 2.9 s: only her eyes, and they know
  const gx = kf(t, [0, -0.9], [0.5, -0.9], [0.66, 0.95, 'io2'], [1.3, 0.95], [1.46, -0.8, 'io2'], [2.0, -0.8], [2.14, 0, 'io2']), up = kf(t, [0, 1], [2.1, 1], [2.3, 1.16, 'back']), dip = 10 * Math.sin(t * 2.2);
  return cam(540, 985, kf(t, [0, 1.0], [2.9, 1.09, 'sine']), 0.8 * Math.sin(t * 1.2), nightRoom(t) + G(hooded(t, { hide: up, paws: [[-226, 236 - 14 * Math.sin(t * 2.2)], [226, 236 - 14 * Math.sin(t * 2.2 + 0.5)]], face: { gx, gy: 0.05, open: t > 2.15 ? 1.18 : 0.86, br: t > 2.15 ? 0.9 : 0.35, tilt: 0.1, m: { w: 40, o: 0, smile: 0.4 } } }), T(540, 1060 + dip, 1.13))) + vignette(0.5, '#0A0524');
}
function stealSmell(t) {                                                      // 2.7 s: the cuff on her nose, and she melts
  const melt = tw(t, 0.35, 1.0), pink = tw(t, 0.3, 1.2);
  return cam(540, 1000, kf(t, [0, 1.16], [0.5, 1.24, 'out3'], [2.7, 1.34, 'sine']), -1.2, bg([[0, mix('#5A3FB4', '#FF9CC6', pink)], [0.5, mix('#3B2A8E', '#F0609C', pink)], [1, mix('#150F3C', '#8E1B62', pink)]]) + glow(540, 1000, 900, '#FFD6E8', 0.25 + 0.4 * pink) + bokeh(t, ['#FFFFFF', '#FFD0E4', '#FFE9B8', '#FFB0D8'])
    + G(hooded(t, { hide: 0.94 + 0.05 * Math.sin(t * 2.4), paws: [[-214, 226 - 10 * melt], [214, 226 - 10 * melt]], face: { open: lerp(0.95, 0, melt), lashes: 1, gy: 0.3, br: 0.7 * melt, tilt: -0.4, blush: 0.6 + 0.4 * melt } }), T(540, 1130, 1.08)) + scent(t, 540, 1560, 540, 1262, { on: 0.35 + 0.65 * pink, n: 7, wide: 620, w: 34 }) + love(t, 540, 940, Math.round(10 * melt), 820, 4)) + vignette(0.35, '#4A0A3A');
}
// A brain with a face. calm 0 is the alarm, 1 is peace.
function thinker(t, calm, o = {}) {
  const { gx = 0 } = o, on = (0.5 + 0.5 * Math.sin(t * 17)) * (1 - calm), sh = 9 * (1 - calm) * wob(t, 22);
  const siren = G((calm < 0.9 ? [0, 1].map((k) => { const g = t * 5.5 + k * Math.PI; return P(poly([[0, -10], [Math.cos(g - 0.24) * 1300, Math.sin(g - 0.24) * 1300], [Math.cos(g + 0.24) * 1300, Math.sin(g + 0.24) * 1300]]), rg([[0, '#FF7A7A', 0.8], [1, '#FF1F3A', 0]], 0, 0, 1000, true), { opacity: (1 - calm).toFixed(2) }); }).join('') : '') + solid(S([[-64, 52, 0.3], [-60, -18], [0, -74], [60, -18], [64, 52, 0.3]]), rg([[0, mix('#FFE1DA', '#E9E2F4', calm)], [0.4, mix('#FF5148', '#B9AAD8', calm)], [1, mix('#B40F2C', '#7A6AA8', calm)]], 0.5, 0.45, 0.7), { so: 0.3, sw: 26, sb: 9, lo: 0.8 }) + solid(box(-90, 42, 180, 42, 17), lg(['#8C84AE', '#3A2E5C']), { so: 0.3, sw: 16, sb: 6 }), T(0, -232, 1));
  const lid = lerp(1.3, 0.34, calm), e = [-1, 1].map((s) => eye(s * 104, 6, { open: lid, gx, gy: lerp(0, 0.25, calm), r: 66, iris: '#3A2F7A', side: s, pupil: lerp(0.62, 1.1, calm) })).join('');
  const C = calm > 0.5 ? ['#FFC4DA', '#FF93B8', '#C9527F', '#7A2450'] : ['#FFB49A', '#F4685A', '#A82A42', '#5A0C2A'], hx = lerp(212, 96, calm), hy = lerp(86, 214, calm), shake = (1 - calm) * 8 * Math.sin(t * 40);
  const legs = [-1, 1].map((q) => L(`M${q * 74} 150Q${q * 84} 226 ${q * 80 + (1 - calm) * 10 * Math.sin(t * 26 + q)} 292`, C[2], 40) + P(box(q * 80 + (1 - calm) * 10 * Math.sin(t * 26 + q) - 44 + q * 10, 272, 88, 42, 21), C[3])).join('');
  const arms = [-1, 1].map((q) => L(`M${q * 216} 96Q${q * lerp(310, 262, calm)} ${lerp(176, 206, calm)} ${q * hx + shake} ${hy}`, C[2], 36) + L(`M${q * 216} 96Q${q * lerp(310, 262, calm)} ${lerp(176, 206, calm)} ${q * hx + shake} ${hy}`, C[1], 23) + solid(circ(q * hx + shake, hy, 34), lg([C[0], C[1]]), { sh: C[3], so: 0.4, sw: 16, sb: 6, lo: 0.5, lw: 8, lb: 3 })).join('');
  return G(siren + legs + clipTo(BRAIN, brain(t, { lit: () => lerp(0.75 + 0.25 * on, 1, calm), tint: calm > 0.5 ? ['#FFD0E0', '#FFA3C4', '#E0679A'] : ['#FFC4A8', '#FF7A6A', '#C4304A'] })) + e + brow(-104, lerp(-98, -74, calm), { side: -1, tilt: lerp(-26, -6, calm), c: '#5A1638', w: 62, h: 21 }) + brow(104, lerp(-98, -74, calm), { side: 1, tilt: lerp(-26, -6, calm), c: '#5A1638', w: 62, h: 21 })
    + mouth(0, 104, { w: 52, o: lerp(0.75, 0.12, calm), round: lerp(0.9, 0, calm), smile: lerp(-0.2, 1, calm), skin: { ...SKINS.fair, lip: '#B23A62', dark: '#6E1438' }, teeth: 0, tongue: calm < 0.5 ? 0.6 : 0 }) + [-1, 1].map((s) => soft(circ(s * 176, 66, 38, 24), '#FF5A8A', 10, 0.65 * calm)).join('') + arms, `translate(${f1(sh)} ${f1(sh * 0.6)})`);
}
function stealCalm(t) {                                                       // 2.9 s: the smell arrives, the alarm goes off
  const calm = tw(t, 0.75, 1.5, 'io2'), c = (a, b) => mix(a, b, calm);
  return cam(540, 960, kf(t, [0, 1.1], [0.8, 1.04, 'sine'], [1.5, 1.0, 'io2'], [2.9, 1.06, 'sine']), 0, bg([c('#8E1638', '#7A6AE0'), c('#5E0C2A', '#C77BE0'), c('#33071C', '#FF9CC6')]) + glow(540, 1060, 900, c('#FF5A5A', '#FFE3F0'), 0.5) + scent(t, 20, 1560, 440, 1180, { n: 4, wide: 260, w: 40, on: tw(t, 0.1, 0.6) }) + scent(t + 0.4, 1060, 1560, 640, 1180, { n: 4, wide: 260, w: 40, on: tw(t, 0.1, 0.6) }) + G(thinker(t, calm, { gx: 0.4 * Math.sin(t * 1.3) * calm }), T(540, 1060, 1.5)) + love(t, 540, 880, Math.round(11 * calm), 900, 9)) + vignette(0.4, '#1A0424');
}
const teeShirt = (c, q = 1) => solid(S([[-96, -210, 0.3], [-190, -176, 0.4], [-330, -40, 0.3], [-232, 62, 0.3], [-176, 12, 0.3], [-182, 250, 0.3], [0, 268], [182, 250, 0.3], [176, 12, 0.3], [232, 62, 0.3], [330, -40, 0.3], [190, -176, 0.4], [96, -210, 0.3], [0, -160]]), lg(c), { sh: '#1A2A14', so: 0.45, sw: 50, sb: 18, lo: 0.5 }) + (q ? words('?', 0, 130, 270, { w: 900, fill: '#F4FFE0', sd: 0.2 }) : '');
function stealStranger(t) {                                                   // 2.7 s: the same with somebody else's shirt
  const hit = tw(t, 0.5, 0.75), calm = 1 - hit, inn = tw(t, 0, 0.35, 'back');
  return cam(540 + 12 * hit * wob(t, 24), 960, kf(t, [0, 1.0], [0.5, 1.02, 'sine'], [0.72, 1.1, 'out3'], [2.7, 1.14, 'sine']), 0, bg([mix('#7A6AE0', '#6E1430', hit), mix('#9A8CF0', '#4A0C2A', hit), mix('#C4B8FF', '#22061A', hit)]) + glow(540, 1000, 900, '#FF4A4A', 0.5 * hit) + G(teeShirt(['#A9C07A', '#6E8A44', '#3E5A28']), T(540, 1660 + 500 * (1 - inn), 0.94, 4 * Math.sin(t * 3))) + scent(t * 1.25, 250, 1600, 430, 1000, { n: 3, wide: 160, w: 38, c: ['#B7D86A', '#86B03A', '#E3F2A8'], on: 1 }) + scent(t * 1.25 + 0.3, 830, 1600, 650, 1000, { n: 3, wide: 160, w: 38, c: ['#B7D86A', '#86B03A', '#E3F2A8'], on: 1 }) + G(thinker(t, calm, { gx: 0 }), T(540, 900, 1.16))) + vignette(0.45, '#14021A');
}
function stealSleep(t) {                                                      // 2.9 s: asleep with the hoodie in her arms
  const br = Math.sin(t * 1.7), k = SKINS.fair, c = COCOA; let s = bg(['#2B2F86', '#232268', '#17164A']);
  const pane = box(560, 420, 430, 520, 30);
  s += clipTo(pane, P(pane, lg(['#1B2370', '#4A58C4', '#8C86E0'])) + drops(t, 24, 7, (tt, i, a, b, q, d) => P(circ(560 + 430 * a, 420 + 520 * b, 2 + 4 * d), '#fff', { opacity: (0.4 + 0.5 * Math.abs(Math.sin(tt * 1.4 + i))).toFixed(2) })) + glow(800, 600, 300, '#FFF3C4', 0.8) + P(circ(800, 600, 86), lg(['#FFFDF0', '#FFE9A8'])) + P(circ(774, 580, 16), '#F2D890', { opacity: 0.6 }) + P(circ(828, 628, 22), '#F2D890', { opacity: 0.5 })) + L(pane, '#6A5CC0', 26) + L('M775 430V930M570 680H980', '#6A5CC0', 15);
  s += P(poly([[540, 940], [1000, 940], [700, 1920], [-200, 1920]]), '#FFF3C4', { opacity: 0.07 });
  // the bed: headboard, pillow, she lies on her side with the hoodie under her cheek, the blanket
  s += solid(box(-120, 900, 1000, 900, 90), lg(['#8A5AD0', '#5E3A9E', '#3A2270']), { so: 0.4, sw: 60, sb: 22, lo: 0.4 }) + solid(S([[-80, 1210], [110, 1110], [420, 1090], [700, 1120], [860, 1230], [840, 1480], [640, 1570], [280, 1580], [0, 1540], [-110, 1390]]), lg(['#FFFFFF', '#E4E1F8', '#A9A2D8']), { sh: '#3A2E7A', so: 0.4, sw: 70, sb: 26, lo: 0.9 });
  const hoodie = solid(S([[60, 1420], [250, 1330], [520, 1310], [780, 1370], [900, 1500], [930, 1700], [600, 1800], [200, 1760], [20, 1600]]), lg([c[0], c[1], c[2]]), wool(c, { inner: L('M180 1500Q420 1420 760 1520M240 1620Q480 1540 820 1640', c[3], 11, { opacity: 0.3 }) }));
  const face = G(head(t, { skin: k, ink: '#4A2A22', hair: 'long', open: 0, lashes: 1, blush: 0.8, br: 0.4, tilt: -0.3, neck: 0, m: { w: 54, o: 0, smile: 0.8 } }), T(440, 1290 + 5 * br, 0.74, -74));
  const hood2 = solid(S([[610, 1400], [690, 1300], [820, 1268], [930, 1330], [960, 1450], [900, 1560], [760, 1590], [640, 1520]]), lg([c[0], c[1], c[2]]), wool(c, { sw: 46, sb: 17 })) + P(S([[680, 1420], [730, 1350], [820, 1330], [888, 1380], [896, 1460], [840, 1520], [750, 1526], [690, 1486]]), lg([c[3], mix(c[3], '#000000', 0.25)])) + L('M700 1530Q640 1600 660 1690', '#F6E6D6', 14) + L('M790 1566Q770 1640 800 1716', '#F6E6D6', 14), cover = solid(S([[-200, 1790, 0], [60, 1720 + 6 * br], [380, 1690 + 9 * br], [720, 1660 + 9 * br], [1010, 1560], [1300, 1480, 0], [1300, 2200, 0], [-200, 2200, 0]]), lg(['#FF9CC6', '#D9509A', '#7A1E6A']), { sh: '#3A0A3A', so: 0.45, sw: 90, sb: 34, lo: 0.6, inner: [0, 1, 2].map((i) => L(`M-200 ${1880 + i * 90}Q500 ${1790 + i * 90} 1300 ${1660 + i * 90}`, '#fff', 9, { opacity: 0.16 })).join('') });
  const z = [0, 1, 2].map((i) => { const u = (t * 0.4 + i / 3) % 1; return G(`<text x="0" y="0" font-family="IT" font-weight="900" font-size="${f1(70 + 90 * u)}" fill="#fff" opacity="${(0.9 * Math.sin(Math.PI * u)).toFixed(2)}">z</text>`, T(250 + 90 * u + 20 * Math.sin(t * 2 + i), 1040 - 330 * u, 1, -10)); }).join('');
  return cam(540, 1000, kf(t, [0, 1.12], [2.9, 1.0, 'sine']), 0, s + soft(circ(440, 1420, 330, 120), '#2A1A5E', 30, 0.45) + hoodie + hood2 + face + cover + z + love(t * 0.7, 300, 1180, 4, 300, 12)) + vignette(0.5, '#06051E');
}
