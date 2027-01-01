// The girl, her throat, her eye, her friend, and the back of the real hoodie.
/* eslint-disable no-undef, no-unused-vars */
const MINT = ['#E4FAFB', '#B4E1E8', '#7DB9C8', '#1F5468'], CREAM = ['#FFFDF6', '#F3E6D2', '#CBB094', '#6E4E44'], AUBURN = '#7E3B2C';

function hoodieFront(c = MINT) {
  const look = { sh: c[3], so: 0.5, sx: -26, sy: -30, sw: 76, sb: 28, lo: 0.7, lw: 26, lb: 12 }, fill = lg(c.slice(0, 3));
  const fold = (s) => solid(S([[s * 316, 420], [s * 272, 318], [s * 190, 300], [s * 138, 380], [s * 92, 500], [s * 6, 612], [s * 40, 668], [s * 160, 640], [s * 268, 552]]), lg([c[0], c[1], c[2]], 0, 0, 0.6, 1), { ...look, sx: -14, sy: -18, sw: 46, sb: 16 });
  return { body: solid(S(sym([[0, 520, 0.4], [170, 500], [330, 520], [474, 590], [566, 740], [612, 960], [650, 1500, 0]])), fill, { ...look, inner: L('M-410 760Q-372 960 -396 1300M410 760Q372 960 396 1300', c[3], 8, { opacity: 0.3 }) }), front: fold(-1) + fold(1) + [-1, 1].map((s) => L(`M${s * 66} 640Q${s * 84} 760 ${s * 74} 880`, '#fff', 15) + L(`M${s * 74} 862V900`, c[2], 19)).join('') };
}
const hoodBehind = (c = MINT) => solid(S(sym([[0, 232], [160, 220], [268, 290], [312, 420], [240, 560], [0, 620]])), lg([c[1], c[2], mix(c[2], c[3], 0.5)]), { sh: c[3], so: 0.5, sw: 60, sb: 22, lo: 0.4 });

// From behind, the way she sits in the photo of the shop: hood down, seam in the middle.
function hoodieBack(t, o = {}) {
  const { c = MINT, ink = AUBURN, hair = 'bun', lean = 0, skin = SKINS.fair } = o, look = { sh: c[3], so: 0.45, sx: -26, sy: -28, sw: 80, sb: 30, lo: 0.7, lw: 26, lb: 13 };
  const hk = lg([mix(ink, '#ffb08a', 0.35), ink, mix(ink, '#000000', 0.35)]), hl = { so: 0.4, sx: -16, sy: -18, sw: 50, sb: 16, li: '#FFC9A6', lo: 0.45, lw: 22, lb: 10 };
  const strands = [-3, -2, -1, 0, 1, 2, 3].map((i) => L(`M${i * 40} -400Q${i * 30} -540 ${i * 10 + 18} -636`, mix(ink, '#ffb08a', 0.45), 6, { opacity: 0.4 })).join('');
  const headArt = hair === 'bun' ? solid(circ(24, -690, 104, 88), hk, hl) + L('M-40 -700Q20 -760 90 -704M-50 -664Q30 -720 104 -668', mix(ink, '#ffb08a', 0.45), 7, { opacity: 0.45 }) + solid(S([[-166, -470], [-176, -580], [-110, -668], [0, -694], [110, -668], [176, -580], [166, -470], [110, -376], [0, -340], [-110, -376]]), hk, { ...hl, inner: strands })
    : solid(S([[-186, -470], [-184, -600], [-104, -690], [0, -712], [104, -690], [184, -600], [186, -470], [214, -250 + wob(t, 0.8, 2) * 6], [196, -60 + wob(t, 0.7, 3) * 8], [90, 0 + wob(t, 0.9, 4) * 8], [0, -30], [-90, 4 + wob(t, 0.8, 5) * 8], [-196, -60], [-214, -250]]), hk, { ...hl, inner: strands });
  const neck = P(S([[-92, -400], [92, -400], [108, -280], [-108, -280]]), lg([skin.deep, skin.base]));
  const hood = solid(S(sym([[0, -332], [118, -326], [196, -252], [262, -72], [214, 78], [104, 188], [0, 256]])), lg([c[0], c[1], mix(c[1], c[2], 0.6)]), { ...look, inner: L('M0 -330Q14 -80 0 250', c[2], 9, { opacity: 0.85 }) + L('M-196 -240Q-150 -60 -60 120M196 -240Q150 -60 60 120', c[2], 7, { opacity: 0.35 }) });
  const body = solid(S(sym([[0, -196, 0.5], [170, -190], [336, -110], [470, 60], [540, 330], [570, 640], [590, 1500, 0]])), lg([c[0], c[1], c[1], c[2]]), { ...look, inner: L('M-380 120Q-330 420 -372 900M380 120Q330 420 372 900', c[3], 9, { opacity: 0.3 }) });
  return G(neck + (hair === 'bun' ? G(headArt, `rotate(${f1(lean)} 0 -330)`) : '') + body + hood + (hair === 'bun' ? '' : G(headArt, `rotate(${f1(lean)} 0 -330)`)));
}

function dusk(t, o = {}) {
  const { hz = 1010, close = 0 } = o;
  let s = bg([[0, '#6C6FB8'], [0.24, '#A99AD8'], [0.44, '#E3BEDD'], [0.56, '#FFD9CF']]) + glow(760, hz - 40, 560, '#FFE3C2', 0.75);
  for (let i = 0; i < 9; i++) { const y = 90 + i * 96 + 30 * h1(i, 3), x = ((h1(i, 4) * 1500 + t * (5 + 8 * h1(i, 5))) % 1700) - 300, w = 200 + 330 * h1(i, 6); s += `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(w)}" ry="${f1(26 + 30 * h1(i, 7))}" fill="${i % 2 ? '#F7D8EC' : '#8C88CC'}" opacity="0.42" ${blur(22)}/>`; }
  s += P(`M-600 ${hz}H1700V2400H-600Z`, lg([[0, '#8E9FD6'], [0.14, '#6B83BE'], [1, '#4A5F9E']]));
  for (let i = 0; i < 16; i++) { const y = hz + 14 + i * i * 1.7 + i * 7; s += L(S([[-200, y + 5 * wob(t, 0.8, i), 0.6], [240, y + 6 * wob(t, 0.9, i + 3)], [560, y + 7 * wob(t, 0.7, i + 6)], [900, y - 5 * wob(t, 0.8, i + 9)], [1300, y, 0.6]], false), i % 3 ? '#C9D3F4' : '#FFE3DA', 2 + i * 0.4, { opacity: (0.24 + 0.2 * Math.abs(wob(t, 1.2, i))).toFixed(2) }); }
  const sh = hz + 330 + 14 * Math.sin(t * 1.1);
  return s + P(S([[-300, sh, 0], [100, sh + 30], [430, sh - 6], [760, sh + 26], [1300, sh - 10, 0], [1300, 2500, 0], [-300, 2500, 0]]), lg(['#E9C6B4', '#C99A8C', '#8E6272'])) + L(S([[-300, sh, 0], [100, sh + 30], [430, sh - 6], [760, sh + 26], [1300, sh - 10, 0]], false), '#fff', 17, { opacity: 0.8 });
}
const bokeh = (t, c = ['#FF9BC8', '#8FA8FF', '#FFD08A', '#B58CFF']) => [...Array(22)].map((_, i) => { const r = 26 + 90 * h1(i, 3); return `<circle cx="${f1(1180 * h1(i, 1) - 50 + 16 * wob(t, 0.4, i))}" cy="${f1(1500 * h1(i, 2) + 20 * wob(t, 0.3, i + 9))}" r="${f1(r)}" fill="${c[i % 4]}" opacity="${(0.1 + 0.16 * h1(i, 5)).toFixed(2)}"/>`; }).join('');

// Her face and her long neck; lump 0 to 1 is the red ball that hurts, gulp moves it down.
function herFace(t, o = {}) {
  const { lump = 1, gulp = 0, face = {}, tears = 0, k = SKINS.fair } = o, p = 0.5 + 0.5 * Math.sin(t * 7), ly = 398 + 74 * gulp;
  const neck = solid(S([[-98, 170], [-104, 330], [-124, 470], [-186, 560], [-60, 650], [60, 650], [186, 560], [124, 470], [104, 330], [98, 170]]), lg([k.deep, k.base, k.base]), { sh: k.dark, so: 0.45, sw: 40, sb: 16, lo: 0.2 }) + soft(S([[-106, 236], [0, 312], [106, 236], [110, 300], [0, 366], [-110, 300]]), k.dark, 14, 0.6) + L('M-54 556Q-30 470 -26 380M54 556Q30 470 26 380', k.deep, 8, { opacity: 0.45 });
  const ball = lump > 0.01 ? op(lump, glow(0, ly, 190 + 40 * p, '#FF2038', 0.85) + [0, 1].map((i) => { const u = (t * 0.9 + i / 2) % 1; return L(circ(0, ly, 44 + 110 * u), '#FF6A78', 8 * (1 - u), { opacity: (0.8 * (1 - u)).toFixed(2) }); }).join('') + P(circ(0, ly, 44 + 5 * p), rg([[0, '#FFD3C9'], [0.35, '#FF5A63'], [1, '#C80F33']], 0.38, 0.32, 0.72), { opacity: 0.94 })) : '';
  const drop = tears ? [-1, 1].map((s) => { const u = clamp(tears * 1.25 - (s < 0 ? 0.22 : 0)); return u <= 0 ? '' : L(`M${s * 112} 62Q${s * 142} ${62 + 60 * u} ${s * 134} ${62 + 150 * u}`, '#E6FAFF', 15, { opacity: 0.75 }) + P(S([[s * 134, 44 + 150 * u], [s * 134 + 17, 78 + 150 * u], [s * 134, 98 + 150 * u], [s * 134 - 17, 78 + 150 * u]]), lg(['#FFFFFF', '#A9E4FF'])) + P(circ(s * 134 - 5, 76 + 150 * u, 4), '#fff'); }).join('') : '';
  const h = hoodieFront();
  return hoodBehind() + h.body + soft(S(sym([[0, 470], [150, 460], [214, 520], [120, 610], [0, 640]])), MINT[3], 16, 0.5) + neck + h.front + ball + head(t, { skin: k, ink: AUBURN, hair: 'bun', neck: 0, iris: '#6B4A2A', wet: 1, sad: 1, tilt: -0.9, br: 0.35, blush: 0.6, m: { w: 46, o: 0, smile: -0.55 }, ...face }) + drop;
}
const nightRoom = (t) => bg(['#5A3FB4', '#3B2A8E', '#231A5E', '#150F3C']) + bokeh(t) + glow(540, 700, 760, '#FF7FB0', 0.32);

// One eye, as big as the screen. fill is how much water there is, fall 0 to 1 the tear that goes.
function bigEye(t, o = {}) {
  const { fill = 0, fall = 0, lid = 0, brow: withBrow = 1 } = o, k = SKINS.fair, up = 640 + 150 * lid, d = S([[96, 1016, 0.3], [250, 800 + 60 * lid], [420, up + 30], [570, up], [740, up + 44], [900, 830 + 40 * lid], [1004, 960, 0.3], [880, 1130], [720, 1232], [560, 1262], [380, 1234], [220, 1140]]);
  const ix = 556 + 8 * wob(t, 0.8), iy = 944 + 5 * wob(t, 0.7, 4), R = 272;
  let iris = P(circ(ix, iy, R), rg([[0, '#F2B45A'], [0.42, '#B26A28'], [0.8, '#6E3A18'], [1, '#2A120C']]));
  for (let i = 0; i < 110; i++) { const a = i / 110 * TAU + 0.02 * h1(i, 2), r0 = 104 + 20 * h1(i, 3), r1 = R - 14 - 46 * h1(i, 4); iris += L(`M${f1(ix + Math.cos(a) * r0)} ${f1(iy + Math.sin(a) * r0)}L${f1(ix + Math.cos(a + 0.03) * r1)} ${f1(iy + Math.sin(a + 0.03) * r1)}`, i % 3 ? '#FFD58A' : '#5A2A10', 2.6 + 3 * h1(i, 5), { opacity: 0.42 }); }
  const pr = 100 + 5 * wob(t, 1.2); iris += L(circ(ix, iy, R - 6), '#1C0A08', 18, { opacity: 0.7 }) + P(circ(ix, iy, pr), '#07040A') + P(S([[ix - 178, iy - 150, 0.4], [ix - 60, iy - 178, 0.4], [ix - 62, iy - 74, 0.4], [ix - 172, iy - 50, 0.4]]), '#fff', { opacity: 0.95 }) + P(circ(ix + 112, iy + 104, 28), '#fff', { opacity: 0.85 }) + P(circ(ix + 70, iy + 150, 12), '#fff', { opacity: 0.7 });
  const lash = (n, top) => [...Array(n)].map((_, i) => { const u = (i + 0.5) / n, x = lerp(top ? 150 : 250, top ? 985 : 890, u), base = top ? up + 1.02 * (1000 - up) * Math.abs((x - 565) / 450) ** 2.2 : 1262 - 190 * Math.abs((x - 560) / 380) ** 2.1, len = (top ? 150 + 60 * Math.sin(u * Math.PI) : 66) * (0.85 + 0.3 * h1(i, top ? 7 : 8)), bend = (u - 0.5) * (top ? 210 : 90), s = top ? -1 : 1; return P(tube([[x, base], [x + bend * 0.35, base + s * len * 0.55], [x + bend, base + s * len]], [top ? 9 : 5, top ? 6 : 3.4, 0.6]), '#22100F'); }).join('');
  const water = clamp(fill), wl = 1262 - 150 * water;
  const pool = water > 0.01 ? clipTo(d, P(S([[60, wl + 20, 0.5], [320, wl + 24 + 4 * Math.sin(t * 3)], [560, wl + 2], [800, wl + 24 - 4 * Math.sin(t * 3)], [1040, wl + 20, 0.5], [1040, 1400, 0], [60, 1400, 0]]), lg([[0, '#FFFFFF', 0.55], [0.3, '#D6F3FF', 0.5], [1, '#A9DDF7', 0.75]])) + L(S([[60, wl + 20, 0.5], [320, wl + 24], [560, wl + 2], [800, wl + 24], [1040, wl + 20, 0.5]], false), '#fff', 9, { opacity: 0.9 })) + P(circ(700, 1204, 18 * water), '#fff') + P(circ(410, 1206, 12 * water), '#fff') : '';
  const ty = kf(fall, [0, 1262], [0.3, 1310, 'in2'], [1, 2060, 'in2']), tr = fall > 0 ? L(`M640 1256Q664 ${(1256 + ty) / 2} 650 ${ty}`, '#E6FAFF', 44, { opacity: 0.4 }) + G(solid(S([[0, -128], [54, -34], [78, 34], [48, 88], [0, 104], [-48, 88], [-78, 34], [-54, -34]]), lg([[0, '#FFFFFF', 0.95], [0.5, '#C9EEFF', 0.9], [1, '#7FCBF2', 0.95]]), { sh: '#2F7FB8', so: 0.35, sw: 36, sb: 13, lo: 0.95 }) + P(circ(-28, 26, 13, 24), '#fff'), T(650, ty, 0.86 + 0.24 * Math.min(1, fall * 3))) : '';
  const brows = [...Array(46)].map((_, i) => { const u = i / 45, x = lerp(120, 1010, u), y = 330 - 96 * Math.sin(u * Math.PI * 0.86) + 34 * h1(i, 5); return P(tube([[x, y + 60], [x + 40, y + 16], [x + 104, y - 12 + 34 * u]], [11, 9, 1]), i % 2 ? AUBURN : mix(AUBURN, '#2A0F0C', 0.4)); }).join('');
  return bg([k.lite, k.base, k.lite, k.base, k.deep]) + soft(circ(560, 960, 620, 420), k.deep, 70, 0.35) + soft(circ(560, 1420, 480, 130), k.blush, 60, 0.45) + (withBrow ? brows : '') + L(S([[120, 880], [320, 610 + 60 * lid], [570, 528 + 80 * lid], [820, 600 + 60 * lid], [1010, 800]], false), k.deep, 17, { opacity: 0.8 })
    + soft(d, k.dark, 26, 0.5) + P(d, lg(['#EFE3E8', '#FFFFFF', '#FBF1F2'])) + clipTo(d, soft(circ(110, 1016, 120, 90), '#F0657A', 34, 0.6) + soft(circ(1000, 960, 90, 90), '#F08A95', 34, 0.45) + [0, 1, 2, 3, 4].map((i) => L(`M${120 + i * 22} ${960 + i * 36}Q${190 + i * 20} ${950 + i * 30} ${240 + i * 12} ${975 + i * 26}`, '#E8707F', 4, { opacity: 0.4 })).join('') + iris + soft(`M0 ${up - 200}H1080V${up + 170}Q560 ${up + 60} 0 ${up + 190}Z`, '#1C0B2A', 34, 0.5))
    + pool + L(S([[250, 1158], [380, 1234], [560, 1262], [720, 1232], [880, 1130]], false), '#F3A9A6', 17, { opacity: 0.9 }) + L(S([[96, 1016, 0.3], [250, 800 + 60 * lid], [420, up + 30], [570, up], [740, up + 44], [900, 830 + 40 * lid], [1004, 960, 0.3]], false), '#22100F', 30) + lash(30, true) + lash(20, false) + tr;
}

// A hand that comes to help. It points to the right; sleeve is its colour.
const reach = (o = {}) => { const { k = SKINS.brown, sleeve = '#FF8A5C' } = o, look = { sh: k.dark, so: 0.45, sx: -8, sy: -14, sw: 30, sb: 11, lo: 0.5, lw: 12, lb: 5 }, f = lg([k.lite, k.base], 0, 0, 0, 1); return solid(limb(-640, 20, 96, -30, 4, 58), f, look) + solid(S([[-900, -130, 0.3], [-300, -96, 0.5], [-268, 10], [-300, 126, 0.5], [-900, 160, 0.3]]), lg([mix(sleeve, '#ffffff', 0.35), sleeve, mix(sleeve, '#200020', 0.3)]), { so: 0.4, sw: 40, sb: 14 }) + solid(limb(34, 52, 32, 110, 128, 24), f, look) + [0, 1, 2, 3].map((i) => solid(limb(96, -66 + i * 40, 25, 226 + 22 * Math.sin((i + 0.6) * 1.3), -92 + i * 50, 20), f, look)).join('') + solid(S([[-40, -56], [60, -88], [122, -66], [132, 20], [96, 82], [10, 76], [-46, 56]]), f, look); };
