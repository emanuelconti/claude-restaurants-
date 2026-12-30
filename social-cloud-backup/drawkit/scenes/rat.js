// "This rat had to choose: chocolate, or a friend." (Good Message Studio, "Be kind.", January 2027; the study: Bartal, Decety and Mason, Science, 2011)
/* eslint-disable no-undef, no-unused-vars */
const FUR = { base: '#A9A3BC', lite: '#E6E1F2', deep: '#726A8A', dark: '#332B4A', belly: '#F6F1FA' };
const FUR2 = { base: '#D8A06A', lite: '#FFE0B8', deep: '#9C6535', dark: '#4E2C10', belly: '#FFF3E2' };
const PINK = ['#FFC4CF', '#F58DA2', '#C4566F'];
function rat(t, o = {}) {                                                     // the whole animal, from the front; the head is 640 wide
  const { k = FUR, gx = 0, gy = 0, open = 1, br = 0, tilt = 0, smile = 0.4, o: mo = 0, full = 0, ear = 0, blush = 0.45, body = 1, paws = [[-150, 470, -110, 330], [150, 470, 110, 330]], sweat = 0, pupil = 1, lick = 0, tail = 0, wet = 0 } = o;
  const breathe = 5 * Math.sin(t * 3.1), chew = full ? 10 * Math.sin(t * 16) : 0;
  const earArt = [-1, 1].map((s) => { const e = 6 * Math.sin(t * 2.3 + s) + ear * s; return G(solid(circ(0, 0, 150, 158), k.base, { sh: k.dark, so: 0.45, sx: -16 * s, sy: -10, sw: 46, sb: 18, lo: 0.6, inner: soft(circ(10 * s, 16, 96, 104), PINK[1], 12, 0.95) + soft(circ(18 * s, 46, 60, 60), PINK[2], 20, 0.6) }), T(s * 246, -226, 1, s * 14 + e)); }).join('');
  const skull = S(sym([[0, -286], [148, -262], [252, -150], [300, 6], [326 + 40 * full, 130 + chew], [244 + 40 * full, 236 + chew], [118, 276], [0, 286]]));
  const muzzle = S(sym([[0, 34], [96, 58], [164 + 60 * full, 140 + chew], [118 + 40 * full, 226], [0, 250]]));
  const wh = [-1, 1].map((s) => [0, 1, 2].map((i) => L(`M${s * (120 + 50 * full)} ${128 + i * 24}Q${s * 300} ${96 + i * 44 + 8 * Math.sin(t * 5 + i)} ${s * (440 + 10 * i)} ${70 + i * 66 + 14 * Math.sin(t * 5 + i + s)}`, '#fff', 6, { opacity: 0.8 })).join('')).join('');
  const nose = G(solid(S(sym([[0, 40], [44, 30], [54, 62], [0, 98]])), lg(['#FFB3C2', '#EE6F8C', '#B93F60']), { sh: '#7A1F3A', so: 0.4, sw: 16, sb: 6, lo: 0.9, lw: 10, lb: 4 }), `translate(0 ${f1(4 * Math.sin(t * 9))})`);
  const lip = mo > 0.05 ? mouth(0, 176, { w: 66 + 30 * mo, o: mo, smile, skin: { ...SKINS.tan, lip: k.deep, dark: k.dark }, teeth: 1, tongue: 1 }) : L(`M0 98V${138}M${-70} ${142 - 18 * smile}Q-34 ${168 + 22 * smile} 0 138Q34 ${168 + 22 * smile} 70 ${142 - 18 * smile}`, k.dark, 11) + P('M-24 150h22v30q-11 10 -22 0zM2 150h22v30q-11 10 -22 0z', '#fff', { stroke: k.deep, strokeWidth: 3 });
  const tongue = lick > 0.02 ? solid(S([[20, 158], [96, 150 + 10 * Math.sin(t * 10)], [150, 120], [120, 186], [40, 196]]), lg(['#FF9DAE', '#E9566F']), { so: 0.3, sw: 16, sb: 6 }) : '';
  const bodyArt = body ? (tail ? solid(tube(curve([[60, 760], [330, 800], [520, 700 + 24 * Math.sin(t * 2)], [560, 500], [660 + 20 * Math.sin(t * 2.4), 420]]), [34, 30, 24, 17, 9]), lg(PINK), { so: 0.35, sw: 20, sb: 8 }) : '')
    + solid(S(sym([[0, 170], [210, 200], [330, 420], [350, 660], [250, 840], [0, 880]])), lg([k.lite, k.base, k.deep]), { sh: k.dark, so: 0.5, sx: -30, sy: -26, sw: 80, sb: 30, lo: 0.4, inner: soft(S(sym([[0, 260 + breathe], [150, 330], [214, 560], [150, 800], [0, 850]])), k.belly, 22, 0.95) }) : '';
  const paw = ([x0, y0, x, y], i) => solid(limb(x0, y0, 62, x, y, 46), lg([k.lite, k.base, k.deep]), { sh: k.dark, so: 0.45, sw: 30, sb: 12, lo: 0.5 }) + [-1.5, -0.5, 0.5, 1.5].map((f) => solid(limb(x, y, 20, x + f * 26, y - 48 + 8 * Math.abs(f), 16), PINK[1], { sh: PINK[2], so: 0.5, sw: 12, sb: 5, lo: 0.7, lw: 8, lb: 3 })).join('') + solid(circ(x, y - 4, 38, 32), lg(PINK), { so: 0.35, sw: 14, sb: 6 });
  return bodyArt + earArt + solid(skull, lg([k.lite, k.base, k.base, mix(k.base, k.deep, 0.4)], 0.2, 0, 0.75, 1), { sh: k.dark, so: 0.5, sx: -30, sy: -26, sw: 76, sb: 30, lo: 0.5, inner: soft(muzzle, k.belly, 14, 0.96) + [-1, 1].map((s) => soft(circ(s * 214, 96, 66, 46), '#FF7F9A', 22, blush)).join('') })
    + [-1, 1].map((s) => eye(s * 128, -34, { r: 88, open, gx, gy, iris: '#3A2420', side: s, skin: { ...SKINS.tan, base: k.base, deep: k.deep }, pupil, wet })).join('') + [-1, 1].map((s) => brow(s * 130, -160 - 30 * br, { w: 58, h: 18, tilt: tilt * 30, side: s, c: k.dark })).join('')
    + wh + lip + tongue + nose + (sweat ? [[-236, -140, 0], [246, -100, 1]].map(([x, y, i]) => { const u = (t * 0.9 + i * 0.5) % 1; return P(`M${x} ${y + u * 110 - 20}q19 32 0 48q-19 -16 0 -48Z`, '#DDF5FF', { opacity: sweat * (1 - u) }); }).join('') : '')
    + (paws || []).map(paw).join('');
}
const CHOC = ['#A5683A', '#74401D', '#43200B'];
const piece = (x, y, s = 1, r = 0) => G(solid(box(-84, -72, 168, 144, 20), lg(CHOC, 0.1, 0, 0.7, 1), { sh: '#1E0B02', so: 0.55, sx: -12, sy: -12, sw: 34, sb: 12, li: '#FFD9A6', lo: 0.8, lx: 8, ly: 10, lw: 16, lb: 6 }) + solid(box(-54, -44, 108, 88, 14), lg(['#8A5028', '#6B3A18'], 0, 0, 0.4, 1), { sh: '#2A1004', so: 0.4, sw: 14, sb: 5, li: '#FFE1B8', lo: 0.9, lx: -6, ly: -7, lw: 12, lb: 4 }), T(x, y, s, r));
const bar = (t, rows = 3) => G([0, 1, 2].slice(0, rows).map((r) => [0, 1].map((c) => piece(-84 + 168 * c, -200 + 146 * r)).join('')).join('')
  + solid(poly([[-190, 60], [-150, 24], [-104, 70], [-60, 30], [-10, 74], [40, 28], [92, 70], [142, 26], [190, 62], [186, 300], [-186, 300]]), lg(['#FFF3B8', '#F2C24A', '#C98A1E'], 0, 0, 1, 0.8), { sh: '#6A3E06', so: 0.45, sw: 40, sb: 14, li: '#FFFFFF', lo: 0.9, lw: 18, lb: 6 }) + [[-120, 110, -90, 280], [-30, 120, -44, 290], [70, 104, 96, 284], [140, 120, 128, 270]].map(([a, b, c, d]) => L(`M${a} ${b}L${c} ${d}`, '#A86C12', 7, { opacity: 0.5 })).join(''), T(0, 0, 1, -6 + 1.5 * Math.sin(t * 2.2)));
const stack = (n) => [[-88, 60, -4], [92, 66, 5], [0, -66, -2]].slice(0, n).map(([x, y, r]) => piece(x, y, 0.92, r)).join('');
const star4 = (t, x, y, r, ph) => { const u = Math.abs(Math.sin(t * 3 + ph)); return P(S([[0, -r, 0.2], [r * 0.16, -r * 0.16], [r, 0, 0.2], [r * 0.16, r * 0.16], [0, r, 0.2], [-r * 0.16, r * 0.16], [-r, 0, 0.2], [-r * 0.16, -r * 0.16]]), '#FFF7D8', { transform: T(x, y, 0.3 + 0.8 * u), opacity: (0.3 + 0.7 * u).toFixed(2) }); };
function glassBox(x, y, w, h, inner, o = {}) {                                // a clear box, closed at the front by a round door
  const { door = 0, tint = '#BDF3FF', name } = o;
  return soft(box(x - w / 2 - 10, y + h / 2 - 30, w + 20, 90, 40), '#00121A', 26, 0.45) + solid(box(x - w / 2, y - h / 2, w, h, 70), lg([[0, tint, 0.3], [1, tint, 0.14]]), { so: 0 }) + clipTo(box(x - w / 2 + 8, y - h / 2 + 8, w - 16, h - 16, 62), G(inner, `translate(${f1(x)} ${f1(y)})`))
    + P(box(x - w / 2, y - h / 2, w, h, 70), lg([[0, '#fff', 0.34], [0.3, '#fff', 0.04], [0.75, '#fff', 0.02], [1, '#fff', 0.2]], 0, 0, 1, 1)) + L(box(x - w / 2, y - h / 2, w, h, 70), '#fff', 16, { opacity: 0.85 }) + L(box(x - w / 2 + 14, y - h / 2 + 14, w - 28, h - 28, 58), '#7FD6EA', 5, { opacity: 0.7 })
    + soft(`M${x - w * 0.38} ${y - h * 0.3}Q${x - w * 0.42} ${y} ${x - w * 0.36} ${y + h * 0.24}L${x - w * 0.29} ${y + h * 0.24}Q${x - w * 0.35} ${y} ${x - w * 0.3} ${y - h * 0.3}Z`, '#fff', 4, 0.75) + [[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([a, b]) => metal(circ(x + a * (w / 2 - 38), y + b * (h / 2 - 38), 17), STEEL)).join('');
}
const room = (c, x = 540, y = 760, g = '#fff', o = 0.4) => bg(c) + glow(x, y, 900, g, o);

function ratChoose(t) {                                                       // first picture: the two boxes and who has to choose
  const look = kf(t, [0, -0.95], [0.45, -0.95], [0.6, 0.95, 'io2'], [1.02, 0.95], [1.17, -0.95, 'io2'], [1.52, -0.95], [1.66, 0.95, 'io2'], [2.0, 0.95], [2.15, -0.95, 'io2'], [2.72, -0.95], [2.88, 0.95, 'io2'], [4.4, 0.95]), z = kf(t, [0, 1.06], [1.2, 1.0, 'out3'], [4.4, 1.07, 'sine']), hot = look < 0 ? 1 : 0;
  return cam(540, 960, z, 0, room(['#0FA3A0', '#0B6E7E', '#063748'], 540, 620, '#8FFFF0', 0.4)
    + glow(280, 560, 380, '#FFD36A', 0.5 + 0.25 * Math.sin(t * 5)) + glassBox(284, 560, 480, 620, G(bar(t), T(0, 20, 1.02)) + [[-140, -190, 60, 0], [130, -120, 46, 2], [30, -220, 36, 4]].map(([x, y, r, p]) => star4(t, x, y, r, p)).join(''))
    + glassBox(796, 560, 480, 620, G(rat(t + 1, { k: FUR2, gx: -0.35, gy: 0.35, open: 1.1, br: 0.9, tilt: -0.7, smile: -0.5, blush: 0.3, wet: 0.7, body: 1, paws: [[-150, 470, -190, 190 + 8 * Math.sin(t * 6)], [150, 470, 190, 190 - 8 * Math.sin(t * 6)]] }), T(0, 40, 0.74)))
    + G(rat(t, { gx: look, gy: -0.85, open: 1.16, br: 0.7, tilt: -0.35, smile: -0.05, sweat: 1, ear: 6 * look, paws: [[-170, 520, -96, 356], [170, 520, 96, 356]] }), T(540 + 22 * look, 1440, 1.16, 2.5 * look))) + vignette(0.42, '#02202A');
}
function ratChips(t) {                                                        // the chocolate, as the rat sees it
  const near = t > 1.78, z = near ? 1.34 + 0.06 * (t - 1.78) : kf(t, [0, 1.0], [1.78, 1.1, 'sine']);   // the bar, then the face that wants it
  return cam(540, near ? 1420 : 900, z, 0, room(['#FFD55E', '#F59A2B', '#B8480F'], 540, 800, '#FFF3B0', 0.8) + [0, 1, 2, 3, 4, 5, 6, 7, 8, 9].map((i) => P(poly([[540, 860], [540 + 1800 * Math.cos(i / 10 * TAU + t * 0.25), 860 + 1800 * Math.sin(i / 10 * TAU + t * 0.25)], [540 + 1800 * Math.cos((i + 0.45) / 10 * TAU + t * 0.25), 860 + 1800 * Math.sin((i + 0.45) / 10 * TAU + t * 0.25)]]), '#FFF2B8', { opacity: 0.2 })).join('')
    + G(bar(t), T(540, 800 + 10 * Math.sin(t * 4), 2.25)) + [[190, 420, 90, 0], [880, 520, 110, 1.4], [820, 1060, 70, 3], [230, 1010, 60, 4.4], [560, 330, 60, 2.2]].map(([x, y, r, p]) => star4(t, x, y, r, p)).join('')
    + G(rat(t, { gx: 0, gy: -1, open: 1.25, br: 1, smile: 0.7, lick: 1, body: 0, paws: null }), T(540, 1660, 1.25, 3 * Math.sin(t * 6)))) + vignette(0.35, '#4A1600');
}
function ratStuck(t) {                                                        // the friend behind the glass
  const fog = 0.5 + 0.5 * Math.sin(t * 2.6), near = t > 2.08, z = near ? 1.5 + 0.08 * (t - 2.08) : kf(t, [0, 1.0], [2.08, 1.08, 'sine']);
  return cam(540, near ? 900 : 960, z, 0, room(['#4A62D8', '#2B3C9E', '#141D58'], 540, 800, '#A9C0FF', 0.45)
    + G(rat(t, { k: FUR2, gx: 0.1 * Math.sin(t * 2), gy: 0.1, open: 1.12, br: 1.2, tilt: -1, smile: -0.8, wet: 1, blush: 0.25, ear: -8, paws: [[-260, 560, -330, 300 + 14 * Math.sin(t * 9)], [260, 560, 330, 300 - 14 * Math.sin(t * 9)]] }), T(540, 900, 1.42, 2 * Math.sin(t * 2.2)))
    + soft(circ(540, 1190, 210 * (0.8 + 0.3 * fog), 130 * (0.8 + 0.3 * fog)), '#EAF6FF', 34, 0.34 * fog) + P(box(40, 90, 1000, 1740, 130), lg([[0, '#fff', 0.26], [0.3, '#fff', 0.02], [0.8, '#fff', 0.02], [1, '#fff', 0.18]], 0, 0, 1, 1)) + L(box(40, 90, 1000, 1740, 130), '#fff', 26, { opacity: 0.85 }) + L(box(66, 116, 948, 1688, 110), '#8FC4FF', 8, { opacity: 0.7 }) + soft('M150 330Q110 800 170 1300L250 1300Q200 800 240 330Z', '#fff', 8, 0.6) + [[110, 160], [970, 160], [110, 1760], [970, 1760]].map(([x, y]) => metal(circ(x, y, 26), STEEL)).join('')) + vignette(0.45, '#080C30');
}
function ratThink(t) {                                                        // nobody would blame it
  const look = kf(t, [0, -0.9], [0.5, -0.9], [0.7, 0.9, 'io2'], [1.55, 0.9], [1.72, 0, 'io2']), bl = (t > 2.2 && t < 2.32) ? 0.05 : 1, z = kf(t, [0, 1.0], [2.8, 1.16, 'sine']);
  return cam(540, 940, z, 1.2 * wob(t, 3), room(['#F2589A', '#C22C7E', '#5E0F4C'], 540, 760, '#FFC0E0', 0.45) + G(rat(t, { gx: look, gy: 0, open: 1.2 * bl, br: 0.9, tilt: -0.5, smile: -0.25, sweat: 1, blush: 0.6, pupil: 0.8, paws: [[-190, 560, -70, 330], [190, 560, 70, 330]] }), T(540, 900, 1.5)) + [[120, 300, 0.7, -14], [930, 250, 0.8, 12], [970, 1240, 0.62, 20], [110, 1180, 0.6, -18]].map(([x, y, s, r], i) => piece(x, y + 26 * Math.sin(t * 2 + i * 1.7), s * 1.15, r + 8 * Math.sin(t * 2.4 + i))).join('')) + vignette(0.4, '#30042A');
}
function ratOpen(t) {                                                         // both doors fly open
  const hit = 0.62, u = tw(t, hit, hit + 0.42, 'out3'), jump = tw(t, hit + 0.06, hit + 0.6, 'back'), push = t < hit ? 14 * Math.sin(t * 40) * inv(0.1, hit, t) : 0;
  const lid = (x, s, h) => G(solid(circ(0, 0, 190, 190), lg([[0, '#fff', 0.34], [1, '#BDF3FF', 0.16]]), { so: 0 }) + L(circ(0, 0, 190), '#fff', 20) + metal(circ(0, 0, 40), STEEL), T(x + s * 460 * u, h - 560 * u + 500 * u * u, 1, s * 260 * u));
  return cam(540, 960, 1.02 + 0.1 * pulse(t, hit, 0.4), 1.5 * wob(t, 22) * pulse(t, hit, 0.4), room(['#FFE36A', '#FFB02E', '#E2601A'], 540, 800, '#FFFBE0', 0.7) + burst(t - hit, 540, 780, { r0: 240, r1: 1100, n: 18, c: '#fff', w: 26, d: 0.6 })
    + glassBox(262, 640, 440, 560, G(bar(t), T(0, 10, 0.94))) + glassBox(818, 640, 440, 560, '')
    + G(rat(t, { k: FUR2, gx: -0.3, gy: 0.1, open: lerp(1.05, 1.25, jump), br: lerp(1, 0.6, jump), tilt: lerp(-0.9, 0, jump), smile: lerp(-0.6, 1, jump), o: 0.55 * jump, wet: 0.5, paws: [[-170, 480, -250, lerp(300, 60, jump)], [170, 480, 250, lerp(300, 60, jump)]] }), T(lerp(818, 770, jump), lerp(680, 1010, jump), lerp(0.62, 0.98, jump), 6 * jump))
    + lid(262, -1, 640) + lid(818, 1, 640)
    + G(rat(t, { gx: 0.5, gy: -0.5, open: 1.1, br: lerp(-0.2, 0.6, jump), tilt: lerp(0.8, 0, jump), smile: lerp(0, 0.9, jump), paws: [[-190, 480, -260 + push, lerp(120, 200, jump)], [190, 480, 230 + push, lerp(60, 200, jump)]] }), T(330 + push, 1440, 1.12, -4))) + vignette(0.3, '#5A1C00');
}
function ratShare(t) {                                                        // side by side, and some of it is for the other
  const give = tw(t, 0.8, 1.5, 'io3'), eat = t > 2.95 ? 1 : 0, f = tw(t, 2.95, 3.2, 'back'), hearts = drops(t, 9, 12, (tt, i, p, q, c, d) => { const a = ((tt - 3) * (0.4 + 0.3 * c) + p) % 1; return tt < 3 ? '' : G(P(HEARTSHAPE, i % 2 ? '#FF4F7E' : '#FFB0C6'), T(540 + (q - 0.5) * 800 + 24 * Math.sin(tt * 3 + i), 620 - 520 * a, 0.5 + 0.5 * d, 16 * Math.sin(tt * 2 + i)), { opacity: Math.sin(Math.PI * clamp(a)).toFixed(2) }); });
  return cam(540, eat ? 930 : 1000, eat ? 1.2 + 0.03 * (t - 2.95) : kf(t, [0, 1.1], [1.6, 1.03, 'sine'], [2.95, 1.05, 'sine']), 0, room(['#FF9E7A', '#E85D6C', '#7A1F4E'], 540, 760, '#FFE3C0', 0.6) + solid(box(-200, 1500, 1480, 900, 40), lg(['#B0457A', '#5E1C4A']), { so: 0.3 }) + hearts
    + G(rat(t, { gx: lerp(0.8, 0.2, eat), gy: 0.2, open: eat ? 0.03 : 0.95, lashes: 0, br: 0.3, smile: 0.9, full: 0.7 * f, blush: 0.8, tail: 0, paws: [[-170, 500, -90, 350], [180, 500, lerp(110, 260, give), lerp(330, 380, give)]] }), T(262, 1010, 0.9, 5))
    + G(rat(t + 0.4, { k: FUR2, gx: lerp(-0.8, -0.2, eat), gy: lerp(0.5, 0.1, eat), open: eat ? 0.03 : 1.15, br: 0.6, smile: 0.95, full: 0.7 * f, blush: 0.8, paws: [[-180, 500, -100, 360], [170, 500, 90, 350]] }), T(818, 1010, 0.9, -5))
    + (eat ? '' : G(piece(0, 0, 1.05, 10 * Math.sin(t * 4)), `translate(${f1(lerp(400, 660, give))} ${f1(1300 - 120 * Math.sin(Math.PI * give))})`)) + G(stack(3), T(220, 1610, 1.0)) + G(stack(3), T(860, 1610, 1.0))) + vignette(0.35, '#3A0A2A');
}
const HEARTSHAPE = 'M0 60C-90 -6 -70 -84 -24 -76C-8 -73 0 -58 0 -46C0 -58 8 -73 24 -76C70 -84 90 -6 0 60Z';
