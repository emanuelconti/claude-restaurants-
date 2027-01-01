// The people and the things more than one scene uses. Every one is drawn around (0, 0): place it with G(..., T(x, y, scale, turn)).
/* eslint-disable no-unused-vars, no-undef */
const SKINS = {
  tan: { base: '#EFA67B', lite: '#FFD2AE', deep: '#C26A4B', dark: '#8A3B31', lip: '#C8574F', blush: '#F0705A' },
  fair: { base: '#F7BFA0', lite: '#FFE3D0', deep: '#DB8A6E', dark: '#A8544A', lip: '#D9656B', blush: '#FF7F7A' },
  brown: { base: '#B06A45', lite: '#D9966B', deep: '#7E4129', dark: '#4F2219', lip: '#93403B', blush: '#C9503D' },
};

// One eye. open 0 to 1.3, gx gy where it looks (-1 to 1), wet adds the shine of tears.
function eye(x, y, o = {}) {
  const { open = 1, gx = 0, gy = 0, r = 50, iris = '#2F7F86', skin = SKINS.tan, wet = 0, pupil = 1, side = 1, sad = 0 } = o;
  const w = r * 1.12, up = r * 0.98 * open, lo = r * 0.62 * Math.min(1, 0.35 + 0.65 * open), tilt = side * (4 + 13 * sad);
  const d = `M${x - w} ${y + 5 + tilt * 0.5}C${x - w * 0.62} ${y - up * 1.22} ${x + w * 0.62} ${y - up * 1.22} ${x + w} ${y + 5 - tilt * 0.5}C${x + w * 0.6} ${y + lo * 1.2} ${x - w * 0.6} ${y + lo * 1.2} ${x - w} ${y + 5 + tilt * 0.5}Z`;
  const ix = x + gx * r * 0.36, iy = y - 2 + gy * r * 0.3, ir = r * 0.62;
  const ball = P(d, lg(['#E9EEF4', '#FFFFFF', '#F3F0F2'])) + P(circ(ix, iy, ir), rg([[0, mix(iris, '#ffffff', 0.25)], [0.62, iris], [1, mix(iris, '#04121a', 0.7)]], 0.5, 0.62, 0.55))
    + P(circ(ix, iy, ir * 0.5 * pupil), '#0A0D16') + P(circ(ix - ir * 0.34, iy - ir * 0.4, ir * 0.27), '#fff') + P(circ(ix + ir * 0.36, iy + ir * 0.34, ir * 0.13), '#fff', { opacity: 0.8 })
    + soft(`M${x - w} ${y - up * 1.3}H${x + w}V${y - up * 0.55 + 6}H${x - w}Z`, '#3a2140', 8, 0.35)
    + (wet ? P(`M${x - w * 0.8} ${y + lo * 0.42}Q${x} ${y + lo * 1.5} ${x + w * 0.85} ${y + lo * 0.35}Q${x} ${y + lo * 0.85} ${x - w * 0.8} ${y + lo * 0.42}Z`, '#DDF6FF', { opacity: 0.85 * wet }) + P(circ(x + w * 0.3, y + lo * 0.62, 5 * wet), '#fff') : '');
  if (open < 0.08) return L(`M${x - w} ${y + 6 + tilt * 0.4}Q${x} ${y + 6 + r * 0.42} ${x + w} ${y + 6 - tilt * 0.4}`, '#3B1A24', r * 0.17) + (o.lashes ? [0, 1, 2, 3].map((i) => { const u = 0.12 + i * 0.25, q = side < 0 ? u : 1 - u, lx = x - w + 2 * w * q, ly = y + 6 + r * 0.42 * 2 * q * (1 - q); return L(`M${f1(lx)} ${f1(ly)}l${f1(side * (15 - i * 5))} ${f1(r * 0.34)}`, '#3B1A24', r * 0.09); }).join('') : '');
  return P(d, skin.deep, { opacity: 0.35, transform: `translate(0 ${r * 0.1})` }) + clipTo(d, ball)
    + L(`M${x - w} ${y + 5 + tilt * 0.5}C${x - w * 0.62} ${y - up * 1.22} ${x + w * 0.62} ${y - up * 1.22} ${x + w} ${y + 5 - tilt * 0.5}`, '#2C1420', r * 0.17)
    + L(`M${x - w * 0.86} ${y - up * 0.72 - r * 0.24 + tilt * 0.4}Q${x} ${y - up * 1.12 - r * 0.32} ${x + w * 0.86} ${y - up * 0.72 - r * 0.24 - tilt * 0.4}`, skin.deep, r * 0.07, { opacity: 0.8 });
}

// A mouth from its two corners: w half width, o how far it opens, smile lifts the corners, round makes an "oh".
function mouth(x, y, o = {}) {
  const { w = 62, o: op_ = 0, smile = 0.3, round = 0, skin = SKINS.tan, teeth = 1, tongue = 0.5 } = o;
  const ww = w * (1 - 0.45 * round), c = -smile * w * 0.32, h = op_ * w * 1.25;
  if (h < 5) return L(`M${x - ww} ${y + c}Q${x} ${y + smile * w * 0.5 + 2} ${x + ww} ${y + c}`, skin.dark, w * 0.13) + L(`M${x - ww * 0.42} ${y + w * 0.42 + smile * 6}Q${x} ${y + w * 0.52 + smile * 6} ${x + ww * 0.42} ${y + w * 0.42 + smile * 6}`, skin.deep, w * 0.07, { opacity: 0.6 });
  const top = y - h * (0.12 + 0.34 * round), bot = y + h * (0.9 - 0.32 * round);
  const d = `M${x - ww} ${y + c}C${x - ww * 0.7} ${top - h * 0.1 * round} ${x + ww * 0.7} ${top - h * 0.1 * round} ${x + ww} ${y + c}C${x + ww * 0.86} ${bot} ${x - ww * 0.86} ${bot} ${x - ww} ${y + c}Z`;
  return L(d, skin.lip, w * 0.2) + clipTo(d, P(d, lg(['#4A0F1E', '#7A1B2C'])) + (teeth ? P(box(x - ww, top - h * 0.18, ww * 2, h * 0.36 * teeth, 10), '#FFFDF8') : '') + (tongue ? P(circ(x, bot + h * 0.02, ww * 0.72, h * 0.34 * tongue), lg(['#F58A92', '#D9566A'])) : ''));
}

const brow = (x, y, o = {}) => { const { w = 58, up = 0, tilt = 0, side = 1, c = '#2A1720', h = 17 } = o; const a = y - up; return L(`M${x - w * side} ${a + 6 + tilt * 0.5}Q${x - w * 0.1 * side} ${a - 15 - Math.abs(tilt) * 0.1} ${x + w * side} ${a + 5 - tilt * 0.5}`, c, h); };

// A head from the front. puff 0 to 1 blows it up like a balloon, frost 0 to 1 covers it with ice.
function head(t, o = {}) {
  const { skin = SKINS.tan, puff = 0, frost = 0, open = 1, gx = 0, gy = 0, br = 0, tilt = 0, m = {}, hair = 'short', fly = 0, ink = '#2B1822', wet = 0, iris, sad = 0, pupil = 1, sweat = 0, blush = 0.35, ears = 1, pale = 0, neck = 1, lashes = 0, rings = 0, jaw = 0, tongueOut = 0, turn = 0 } = o;
  const k = { ...skin };
  if (pale || frost) for (const n of Object.keys(k)) k[n] = mix(mix(k[n], '#B9C4DA', pale * 0.55), { base: '#7CC4EE', lite: '#D6F1FF', deep: '#3F86C4', dark: '#23508F', lip: '#4C7FC0', blush: '#A9DDF7' }[n], frost * 0.86);
  const q = 1 + 0.78 * puff, q2 = 1 + 1.32 * puff, qy = 1 + 0.4 * puff;
  const skull = S(sym([[0, -300 * qy], [134 * q, -284 * qy], [222 * q, -186 * qy], [240 * q, -36], [226 * q2, 88 + 26 * jaw], [172 * q2 - 16 * jaw, 204 * qy + 84 * jaw], [88 * q2, 272 * qy + 112 * jaw], [0, 290 * qy + 116 * jaw]]));
  const ex = 104 * (1 + 0.34 * puff), ey = 6 - 24 * puff, er = 60 * (1 + 0.2 * puff);
  const ear = (s) => (ears ? solid(S([[s * 222 * q, -20], [s * 268 * q, -46], [s * 290 * q, 0], [s * 268 * q, 58], [s * 226 * q, 78]]), k.base, { sh: k.dark, sx: -8 * s, sy: -8, sw: 22, sb: 8, lo: 0 }) + L(`M${s * 246 * q} -16Q${s * 270 * q} 4 ${s * 246 * q} 44`, k.deep, 9, { opacity: 0.6 }) : '');
  const f = (x) => fly * x, sway = (i) => (fly ? wob(t, 5, i) * 16 * fly : wob(t, 0.8, i) * 4);
  let crown = '', back = '';
  if (hair === 'short') crown = S([[-246 * q, 6, 0.4], [-262 * q, -120], [-248 * q, -236 - f(60)], [-196, -318 - f(120)], [-150, -318 - f(60)], [-104, -386 - f(170)], [-40, -366 - f(90)], [22, -412 - f(200)], [84, -372 - f(90)], [148, -380 - f(160)], [196, -312 - f(70)], [252 * q, -268 - f(80)], [264 * q, -130], [246 * q, 6, 0.4], [226 * q, -96], [206 * q, -168 * qy], [150, -204 * qy], [70, -176 * qy], [-10, -212 * qy], [-110, -172 * qy], [-196 * q, -178 * qy], [-226 * q, -96]].map(([x, y, c], i) => [x + sway(i), y * (y < 0 ? qy : 1), c]));
  if (hair === 'long') {
    back = S([[-120, -350], [-250, -300], [-318, -120], [-322, 120], [-344, 330 + sway(1)], [-300, 470 + sway(2)], [-170, 500 + sway(3)], [0, 440], [170, 500 + sway(4)], [300, 470 + sway(5)], [344, 330 + sway(6)], [322, 120], [318, -120], [250, -300], [120, -350], [0, -372]]);
    crown = S([[-270, 150, 0.4], [-300, -40], [-272, -220], [-150, -350], [0, -376], [150, -350], [272, -220], [300, -40], [270, 150, 0.4], [250, 20], [214, -90], [120, -170], [30, -236], [-60, -150], [-170, -92], [-240, 10]].map(([x, y, c], i) => [x + sway(i) * 0.6, y, c]));
  }
  if (hair === 'bun') { back = circ(20, -420, 104, 92) + S([[-236, -60], [-252, -220], [-150, -340], [0, -366], [150, -340], [252, -220], [236, -60]]); crown = S([[-248, 10, 0.4], [-268, -130], [-220, -270], [-110, -348], [0, -364], [110, -348], [220, -270], [268, -130], [248, 10, 0.4], [220, -110], [140, -214], [0, -252], [-140, -214], [-220, -110]]); }
  const cheeks = [-1, 1].map((s) => soft(circ(s * 150 * q, 104 + 14 * puff, 62 * q, 44 * q), k.blush, 22, blush + 0.3 * puff)).join('');
  const nx = turn * 26;
  const nose = soft(circ(nx + 6, 92, 34, 18), k.deep, 9, 0.6) + P(S([[nx - 24, 78], [nx - 4, 50], [nx + 20, 74], [nx + 22, 92], [nx, 100], [nx - 24, 92]]), mix(k.base, k.lite, 0.55)) + soft(circ(nx - 4, 72, 10, 8), '#fff', 4, 0.55) + L(`M${nx - 26} 92Q${nx - 2} 112 ${nx + 24} 92`, k.deep, 7, { opacity: 0.9 });
  const hairInk = lg([mix(ink, '#9a6656', 0.42), ink, mix(ink, '#000000', 0.25)]), hairLook = { so: 0.35, sx: -14, sy: -18, sw: 46, sb: 14, li: '#FFB08A', lo: 0.42, lx: 10, ly: 16, lw: 22, lb: 10 };
  const frostArt = frost > 0.02 ? op(clamp(frost * 1.4), [[-150, -196, 50], [-60, -240, 34], [70, -226, 56], [168, -176, 36], [-196, 70, 40], [196, 84, 48], [-128, 168, 54], [134, 186, 40], [-236, -40, 30], [232, -30, 34], [0, -150, 30]].map(([x, y, z], i) => { const a = h1(i, 4) * TAU; return G([0, 1, 2].map((j) => L(`M${-z} 0H${z}M${z * 0.5} ${-z * 0.26}L${z * 0.72} 0L${z * 0.5} ${z * 0.26}M${-z * 0.5} ${-z * 0.26}L${-z * 0.72} 0L${-z * 0.5} ${z * 0.26}`, '#fff', 6, { transform: `rotate(${j * 60})` })).join(''), T(x, y, clamp(frost * 1.6 - h1(i, 9) * 0.6), a * 40)); }).join('')
    + [[-26, 104], [0, 110], [24, 104], [-60, 226], [-20, 238], [30, 236], [70, 222]].map(([x, y], i) => P(`M${x - 12} ${y}L${x + 12} ${y}L${x + 1} ${y + (46 + 50 * h1(i, 2)) * frost}Z`, lg(['#F4FBFF', '#8FD0F5']))).join('')) : '';
  const E2 = { lashes, open, gx, gy, skin: k, wet, sad, pupil, r: er, ...(iris ? { iris } : {}) };
  const bc = mix(ink, '#cfe6f5', frost * 0.7);
  return (back ? solid(back, hairInk, hairLook) : '')
    + (neck ? solid(S([[-104, 190], [-112, 330], [-150, 420], [150, 420], [112, 330], [104, 190]]), k.base, { sh: k.dark, so: 0.5, sw: 40, sb: 16, lo: 0 }) + soft(S([[-112, 236], [0, 316], [112, 236], [116, 300], [0, 372], [-116, 300]]), k.dark, 14, 0.7) : '')
    + ear(-1) + ear(1)
    + solid(skull, lg([k.lite, k.base, k.base, mix(k.base, k.deep, 0.35)], 0.2, 0, 0.75, 1), { sh: k.dark, so: 0.55, sx: -30, sy: -26, sw: 70, sb: 28, lo: 0.4, inner: cheeks + (crown ? soft(crown, k.dark, 16, 0.45, { transform: 'translate(0 26)' }) : '') })
    + eye(nx * 0.5 - ex, ey, { ...E2, side: -1 }) + eye(nx * 0.5 + ex, ey, { ...E2, side: 1 }) + nose
    + brow(nx * 0.5 - ex, ey - 92 - 16 * puff, { up: br * 34, tilt: tilt * 30, side: -1, c: bc, h: 22, w: 60 }) + brow(nx * 0.5 + ex, ey - 92 - 16 * puff, { up: br * 34, tilt: tilt * 30, side: 1, c: bc, h: 22, w: 60 })
    + mouth(nx * 0.9, 176 + 18 * puff + 26 * jaw, { skin: k, ...m })
    + (rings ? [-1, 1].map((s) => L(circ(s * 262, 108, 24), '#FFC93A', 10) + L(circ(s * 262 - 4, 104, 24), '#FFF3B8', 3)).join('') : '')
    + (tongueOut > 0.02 ? solid(S([[-44, 186], [-50, 186 + 60 * tongueOut], [-30, 186 + 122 * tongueOut], [0, 186 + 138 * tongueOut], [30, 186 + 122 * tongueOut], [50, 186 + 60 * tongueOut], [44, 186]]), lg(['#D9566A', '#F58A92', '#EE7A86']), { sh: '#8A1F3A', so: 0.4, sw: 26, sb: 9, lo: 0.7, lw: 14, lb: 5 }) + L(`M0 196V${186 + 92 * tongueOut}`, '#B93B55', 6, { opacity: 0.6 }) : '')
    + (crown ? solid(crown, hairInk, hairLook) : '')
    + (frost ? op(frost * 0.75, P(crown || skull, lg(['#FFFFFF', '#BFE6FB', '#6FB9EA']), { opacity: 0.85 })) : '') + frostArt
    + (sweat ? [[-176, -86, 0], [186, -50, 1]].map(([x, y, i]) => { const u = (t * 0.9 + i * 0.5) % 1; return P(`M${x} ${y + u * 90 - 20}q15 26 0 38q-15 -12 0 -38Z`, '#E4F7FF', { opacity: sweat * (1 - u) }); }).join('') : '');
}

// The white suit from the neck down, and the ring the helmet locks on.
function bust(o = {}) {
  const { accent = '#FF7A2F', ring = 1, down = 1100, suit = ['#FFFFFF', '#E9EAF2', '#B9BCD2'] } = o;
  const body = S(sym([[0, 330, 0.4], [170, 338], [300, 372], [452, 430], [560, 560], [610, 760], [640, down, 0]]));
  const pack = P(box(-420, 250, 840, 700, 90), lg(['#8D93AE', '#4C5170'])) + P(box(-420, 250, 840, 700, 90), rg([[0, '#fff', 0.18], [1, '#fff', 0]], 0.3, 0.1, 0.6));
  const seams = L('M-330 470Q-306 640 -330 1000M330 470Q306 640 330 1000', '#8E93B0', 7, { opacity: 0.55 });
  const chest = P(box(-128, 600, 256, 190, 34), lg(['#D9DCE8', '#A7ACC6'])) + P(box(-128, 600, 256, 190, 34), 'none', { stroke: '#7F85A5', strokeWidth: 5 }) + P(circ(-66, 664, 24), accent) + P(circ(-66, 664, 24), rg([[0, '#fff', 0.6], [1, '#fff', 0]], 0.35, 0.3, 0.5)) + P(box(-14, 642, 110, 20, 10), '#5C6284') + P(box(-14, 680, 78, 20, 10), '#7E84A6') + P(box(-92, 724, 184, 30, 15), '#3B4060') + P(box(-92, 724, 118, 30, 15), '#57E0B5');
  const bands = [-1, 1].map((s) => P(S([[s * 470, 442], [s * 548, 520], [s * 520, 560], [s * 440, 474]]), accent)).join('');
  if (o.front) return ringFront(accent);
  return pack + solid(body, lg(suit), { sh: '#4A4E78', so: 0.5, sx: -34, sy: -40, sw: 96, sb: 34, lo: 0.9, inner: seams + bands }) + chest
    + (ring ? P(circ(0, 330, 264, 74), lg(['#B8BDD2', '#5E6485'])) + P(circ(0, 326, 226, 54), lg(['#1B1430', '#3B2A4C'])) : '');
}
const ringFront = (accent = '#FF7A2F') => solid(S([[-264, 322, 0.5], [-252, 372], [-160, 420], [0, 436], [160, 420], [252, 372], [264, 322, 0.5], [226, 326, 0.6], [150, 366], [0, 384], [-150, 366], [-226, 326, 0.6]]), lg(['#F6F7FB', '#C5C9DB', '#767C9C']), { so: 0.4, sw: 30, sb: 10, lo: 0.8, lw: 14 }) + L('M-244 356Q-150 408 0 414Q150 408 244 356', accent, 13);

// The helmet: its shell behind the head, its glass in front. view is what the glass mirrors, fog the breath on it.
const helmetShape = S(sym([[0, -470], [196, -440], [352, -330], [444, -158], [452, 44], [384, 224], [268, 336], [130, 384], [0, 392]]));
const glassShape = S(sym([[0, -372], [166, -346], [298, -248], [366, -96], [360, 76], [284, 212], [150, 286], [0, 304]]));
const helmetBack = (inside = ['#3B1B2E', '#6B2A30', '#7E3527']) => solid(helmetShape, lg(['#FFFFFF', '#E3E6F0', '#A6ACC8'], 0.2, 0, 0.8, 1), { sh: '#3E4370', so: 0.5, sx: -30, sy: -36, sw: 90, sb: 30, lo: 1, lw: 34 })
  + L(helmetShape, '#7F86A8', 5, { opacity: 0.5 }) + P(glassShape, lg(inside)) + [-1, 1].map((s) => solid(box(s * 432 - 34, -110, 68, 190, 30), lg(['#F9FAFD', '#9EA4C0']), { so: 0.35, sw: 30, sb: 10 }) + P(circ(s * 432, -14, 17), '#FF7A2F')).join('');
function helmetGlass(t, o = {}) {
  const { fog = 0, view = 1, glint = 0, tint = ['#FFB26B', '#FF8A4C', '#2A0A1C'], sun = 1 } = o;
  const land = P(S([[-420, 150, 0], [-250, 96], [-90, 134], [60, 84], [240, 130], [420, 92, 0], [420, 400, 0], [-420, 400, 0]]), '#7A2417', { opacity: 0.5 }) + P(S([[-420, 214, 0], [-200, 176], [20, 226], [220, 182], [420, 220, 0], [420, 400, 0], [-420, 400, 0]]), '#3E1018', { opacity: 0.55 });
  return clipTo(glassShape, P(glassShape, lg([[0, tint[0], 0.34], [0.45, tint[1], 0.05], [1, tint[2], 0.35]])) + op(view * 0.8, land)
    + (sun ? glow(232, -206, 120, '#FFF1D0', 0.95) + P(circ(232, -206, 26), '#FFFDF2') : '')
    + P(S([[-318, -30], [-292, -196], [-170, -306], [-92, -322], [-196, -226], [-256, -70], [-268, 60], [-304, 60]]), '#fff', { opacity: 0.5 }) + P(S([[-240, 156], [-206, 212], [-140, 246], [-172, 196], [-206, 128]]), '#fff', { opacity: 0.34 })
    + (fog ? soft(circ(0, 190, 210, 96), '#F4F6FF', 34, 0.62 * fog) : '') + (glint ? P(poly([[-500 + glint * 1000, -500], [-380 + glint * 1000, -500], [-620 + glint * 1000, 500], [-740 + glint * 1000, 500]]), '#fff', { opacity: 0.35 }) : ''))
    + L(glassShape, lg(['#C9CEE0', '#6E7494', '#3E4365']), 22) + L(glassShape, '#fff', 5, { opacity: 0.6, transform: 'translate(-4 -5)' });
}

// A gloved hand that holds something at its side. side -1 is the left of the picture.
const glove = (side, o = {}) => { const { accent = '#FF7A2F' } = o; const s = side; const finger = (y, l, r = 33) => solid(limb(s * 70, y, r + 3, s * (70 - l), y - 6, r), lg(['#FFFFFF', '#C9CDDF']), { so: 0.4, sw: 26, sb: 9, lo: 0.8, lw: 14, lb: 6 });
  return solid(limb(s * 150, 210, 96, s * 420, 720, 150), lg(['#FFFFFF', '#D5D8E6', '#A2A8C4']), { sh: '#4A4E78', so: 0.5, sw: 70, sb: 24, lo: 0.9 }) + L(`M${s * 96} 268Q${s * 196} 214 ${s * 262} 160`, accent, 26)
    + solid(S([[s * 20, -110], [s * 128, -150], [s * 226, -70], [s * 246, 90], [s * 200, 220], [s * 90, 236], [s * 30, 150]]), lg(['#FFFFFF', '#D3D6E5']), { sh: '#4A4E78', so: 0.5, sw: 50, sb: 16, lo: 0.8 })
    + finger(-92, 116) + finger(-22, 132) + finger(48, 126) + finger(116, 104, 29); };

// Mars by day. far moves the hills with the camera, warm 0 to 1 goes from day to the blue sunset of Mars.
function marsSky(t, o = {}) {
  const { hz = 1230, sunx = 800, suny = 560, sun = 1, dusk = 0, dx = 0, hills = 1 } = o;
  const c = (a, b) => mix(a, b, dusk);
  return bg([[0, c('#E8703A', '#20183A')], [0.3, c('#F79A55', '#4A3560')], [0.52, c('#FFC98A', '#7C7BA6')], [0.68, c('#FFD9A3', '#BFDCEB')]])
    + glow(sunx, suny, 620, c('#FFF0C9', '#7FD0FF'), 0.85 * sun) + glow(sunx, suny, 210, c('#FFFFFF', '#DDF4FF'), 0.9 * sun) + P(circ(sunx, suny, 46), c('#FFFDF5', '#F2FBFF'), { opacity: sun })
    + (hills ? P(S([[-300, hz + 40, 0], [-120 + dx * 0.2, hz - 70], [60 + dx * 0.2, hz - 128], [250 + dx * 0.2, hz - 60], [470 + dx * 0.2, hz - 96], [660 + dx * 0.2, hz - 30], [860 + dx * 0.2, hz - 122], [1060 + dx * 0.2, hz - 66], [1400, hz - 20, 0], [1400, hz + 500, 0], [-300, hz + 500, 0]]), lg([[0, c('#E2784A', '#7A4149')], [1, c('#D8683C', '#6B3440')]]), { opacity: 0.8 })
      + P(S([[-300, hz + 70, 0], [-60 + dx * 0.45, hz + 6], [200 + dx * 0.45, hz - 34], [430 + dx * 0.45, hz + 22], [700 + dx * 0.45, hz - 12], [940 + dx * 0.45, hz + 30], [1400, hz - 20, 0], [1400, hz + 700, 0], [-300, hz + 700, 0]]), lg([[0, c('#CF5530', '#5C2B3A')], [1, c('#B23F28', '#46202F')]])) : '');
}
function marsGround(t, o = {}) {
  const { y = 1290, dusk = 0, dx = 0, seed = 3, rocks = 12 } = o; const c = (a, b) => mix(a, b, dusk);
  let s = P(S([[-300, y + 30, 0], [0 + dx, y - 6], [300 + dx, y + 26], [620 + dx, y - 14], [900 + dx, y + 18], [1400, y, 0], [1400, 2500, 0], [-300, 2500, 0]]), lg([[0, c('#C94A2A', '#4D2331')], [0.35, c('#A93622', '#351728')], [1, c('#6E1C1B', '#1C0C1B')]]));
  for (let i = 0; i < 5; i++) { const yy = y + 60 + i * i * 34 + i * 46; s += L(S([[-200, yy, 0], [160 + dx * (1 + i * 0.2), yy - 18], [480 + dx * (1 + i * 0.2), yy + 14], [820 + dx * (1 + i * 0.2), yy - 12], [1300, yy + 10, 0]], false), c('#E87646', '#7D4450'), 5 + i * 2, { opacity: 0.35 }); }
  for (let i = 0; i < rocks; i++) { const u = h1(i, seed), yy = y + 40 + u * u * 560, z = 0.25 + (yy - y) / 520, x = -80 + 1240 * h1(i, seed + 1) + dx * (0.6 + z), r = (24 + 52 * h1(i, seed + 2)) * z;
    s += soft(circ(x + r * 0.7, yy + r * 0.62, r * 1.5, r * 0.3), '#3A0C14', 8, 0.5) + solid(blob(x, yy, r, i + seed, 0.28, 7), lg([c('#E77B4E', '#8A4B56'), c('#8C2C20', '#3A1727')]), { so: 0.4, sx: -r * 0.3, sy: -r * 0.3, sw: r * 0.7, sb: r * 0.2, lo: 0.4, lx: r * 0.12, ly: r * 0.14, lw: r * 0.22, lb: r * 0.1 }); }
  return s;
}
// Dust that runs with the wind: near grains are big and blurred, far ones small.
const dust = (t, o = {}) => { const { n = 60, v = 260, c = '#FFE3BE', seed = 1, y0 = 0, y1 = H, o: oo = 0.8 } = o; let s = ''; for (let i = 0; i < n; i++) { const z = 0.35 + 1.25 * h1(i, seed) ** 2, span = W + 240, x = ((h1(i, seed + 1) * span + t * v * z) % span) - 120, y = lerp(y0, y1, h1(i, seed + 2)) + wob(t, 0.7, i) * 26; s += `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(3.2 * z * (1 + v / 900))}" ry="${f1(2.6 * z)}" fill="${c}" opacity="${(oo * (0.25 + 0.6 * h1(i, seed + 3))).toFixed(2)}"/>`; } return s; };

// The clock, 00:14. hot turns it red.
const clock = (sec, x, y, size, o = {}) => { const { hot = 0 } = o; const n = Math.max(0, Math.floor(sec)), s = `${String(Math.floor(n / 60)).padStart(2, '0')}:${String(n % 60).padStart(2, '0')}`; return (hot > 0.01 ? G(soft(box(-size * 1.5, -size * 0.62, size * 3, size * 1.24, size * 0.36), '#2A0008', 26, 0.5) + P(box(-size * 1.5, -size * 0.62, size * 3, size * 1.24, size * 0.36), lg(['#FF5247', '#E3222B'])), T(x, y - size * 0.35, 0.7 + 0.3 * hot), { opacity: clamp(hot * 2).toFixed(2) }) : '') + words(s, x, y, size, { w: 800, ls: -0.03, sd: 0.45 * (1 - hot) }); };

const puff = (x, y, r, o = 1, c = ['#FFFFFF', '#FFFFFF', '#DCE4F4']) => `<circle cx="${f1(x)}" cy="${f1(y)}" r="${f1(r)}" fill="${rg([[0, c[0]], [0.6, c[1]], [1, c[2]]], 0.42, 0.34, 0.66)}" opacity="${o.toFixed(3)}"/>`;
const burst = (t, x, y, o = {}) => { const { n = 14, r0 = 120, r1 = 620, d = 0.45, c = '#fff', w = 16, seed = 1 } = o; if (t < 0 || t > d) return ''; const u = t / d; return [...Array(n)].map((_, i) => { const a = (i + 0.5 * h1(i, seed)) / n * TAU, a0 = lerp(r0, r1, E.out3(u)), a1 = lerp(r0, r1, E.out3(clamp(u * 1.6))); return L(`M${f1(x + Math.cos(a) * a0)} ${f1(y + Math.sin(a) * a0)}L${f1(x + Math.cos(a) * a1)} ${f1(y + Math.sin(a) * a1)}`, c, w * (1 - u) + 1); }).join(''); };
