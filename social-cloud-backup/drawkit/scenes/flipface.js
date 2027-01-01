// parts: mars-body.js, lump-room.js, lump-girl.js, wash-salon.js, steal.js, share.js
// "Why do you look weird in photos?" (Good Message Studio, January 2027): you know the face in your mirror, your friends know the other one (Mita and others, 1977; adults again in Frontiers in Psychology, 2010).
// Shots for drawkit/clips.py: every function is a clip, t is the second since it began.
/* eslint-disable no-undef, no-unused-vars */
const PLUM = ['#FFB3D9', '#F0609C', '#B02E74', '#4E0A36'], MIA = { k: SKINS.tan, ink: '#5A2A1E', hair: 'long', rings: 0, top: PLUM, iris: '#3F7A4A' };
// Her two sides are not the same: a daisy in the hair on one side, a beauty spot on the other. flip -1 is the mirror, 1 is what the others see.
const daisyAt = (t, x, y, z) => G([...Array(7)].map((_, i) => P(circ(Math.cos(i / 7 * TAU) * 40, Math.sin(i / 7 * TAU) * 40, 27), i % 2 ? '#FFFFFF' : '#FFF3E0')).join('') + solid(circ(0, 0, 27), lg(['#FFE27A', '#F5A623']), { so: 0.35, sw: 14, sb: 5, lo: 0.7, lw: 8, lb: 3 }), T(x, y, z, 6 * Math.sin(t * 2)));
function mia(t, face = {}, flip = 1, o = {}) {
  return G((o.bare ? head(t, { skin: MIA.k, ink: MIA.ink, hair: 'long', neck: 1, iris: MIA.iris, blush: 0.6, ...face }) : pal(t, MIA, face)) + P(circ(-132, 148, 11), '#5A2418') + P(circ(-135, 145, 4), '#A86A50', { opacity: 0.8 }) + daisyAt(t, 214, -232, 1.25), `scale(${flip.toFixed(3)} 1)`);
}
// A photograph printed on white card, with her inside. tag: one word under it.
function print(t, x, y, z, turn, face, flip, o = {}) {
  const w = 300, h = 360, sq = o.sq ?? 1;
  return G(soft(box(-w - 10, -h + 26, 2 * w + 40, 2 * h + 130, 30), '#14062E', 24, 0.45) + solid(box(-w - 34, -h - 34, 2 * w + 68, 2 * h + 190, 26), lg(['#FFFFFF', '#F4EFFA', '#D9D0E8']), { sh: '#3A2A5E', so: 0.25, sw: 30, sb: 12, lo: 0.9 }) + clipTo(box(-w, -h, 2 * w, 2 * h, 14), P(box(-w, -h, 2 * w, 2 * h, 14), lg(o.back ?? ['#8FE3FF', '#5FB8F0'])) + G(mia(t, face, flip), T(0, 86, 0.82)))
    + (o.tag ? `<text x="0" y="${h + 104}" text-anchor="middle" font-family="IT" font-weight="800" font-size="92" letter-spacing="2" fill="${o.ink ?? '#4A2A7A'}">${o.tag}</text>` : ''), `translate(${f1(x)} ${f1(y)}) rotate(${f1(turn)}) scale(${(z * sq).toFixed(4)} ${z.toFixed(4)})`);
}

const phone = (x, y, z, r, inside) => G(soft(box(-250, -480, 540, 1010, 80), '#0A0626', 34, 0.5) + solid(box(-260, -510, 520, 1020, 84), lg(['#4A4470', '#1C1838']), { so: 0.4, sw: 26, sb: 10, li: '#C9C0FF', lo: 0.7 }) + clipTo(box(-234, -484, 468, 968, 62), inside) + P(box(-66, -468, 132, 30, 15), '#1C1838'), T(x, y, z, r));
// The photo on her phone: the real side of her face, and a smile that tried.
const selfie = (t) => P(box(-234, -484, 468, 968, 62), lg(['#9FE8FF', '#6CC4F4', '#4A8AE0'])) + soft(circ(-120, -300, 130, 60), '#fff', 20, 0.7) + soft(circ(150, -360, 110, 50), '#fff', 20, 0.6) + G(mia(0.3, { open: 1.12, gx: 0.15, br: 0.55, tilt: 0.15, m: { w: 78, o: 0.34, smile: 0.72, teeth: 1.7, tongue: 0 } }, 1), T(0, -50, 0.68));
const hand2 = (x, y, side, k, c) => solid(limb(x + side * 210, y + 480, 116, x + side * 84, y + 130, 84), lg([c[0], c[1], c[2]]), { sh: c[3], so: 0.45, sx: -20, sy: -22, sw: 56, sb: 20, lo: 0.5 }) + solid(S([[x + side * 20, y - 60], [x + side * 110, y - 40], [x + side * 140, y + 70], [x + side * 96, y + 170], [x, y + 150], [x - side * 16, y + 40]]), lg([k.lite, k.base, k.deep]), { sh: k.dark, so: 0.4, sw: 36, sb: 13, lo: 0.4 }) + solid(limb(x + side * 52, y + 46, 38, x - side * 18, y - 6, 31), lg([k.lite, k.base]), { sh: k.dark, so: 0.4, sx: -6, sy: -10, sw: 24, sb: 9, lo: 0.5, lw: 10, lb: 4 });

function flipHook(t) {                                                        // 2.9 s: click, and she does not like what she sees
  const flash = t < 0.16 ? 0 : Math.max(0, 1 - (t - 0.16) / 0.34), ugh = tw(t, 0.75, 1.05), look = tw(t, 0.3, 0.6), back = 26 * ugh;
  return cam(540, 1000, kf(t, [0, 1.06], [0.7, 1.0, 'out3'], [2.9, 1.08, 'sine']), 0.5 * Math.sin(t * 1.4), bg(['#6A4AE0', '#A85AE0', '#FF8AB0']) + sunrays(t, 540, 900, '#fff', 0.09) + glow(540, 900, 900, '#FFD6F2', 0.4) + bokeh(t, ['#FFD0E4', '#C9C0FF', '#FFFFFF', '#FFE3A8'])
    + G(mia(t, { open: lerp(1.05, 0.62, ugh), gx: 0.05 * Math.sin(t * 3), gy: lerp(0, 0.95, look), br: lerp(0.5, -0.2, ugh), tilt: 0.95 * ugh, blush: 0.5, m: { w: lerp(56, 62, ugh), o: lerp(0.15, 0.2, ugh), smile: lerp(0.8, -0.95, ugh), teeth: 1.5, tongue: 0 } }, 1), T(540, 850 - back, 0.84, 4 * ugh))
    + phone(540, 1560, 0.84, -4 + 2 * Math.sin(t * 2), selfie(t)) + hand2(304, 1716, -1, MIA.k, PLUM) + hand2(776, 1716, 1, MIA.k, PLUM)) + `<rect width="${W}" height="${H}" fill="#fff" opacity="${(0.95 * flash).toFixed(3)}"/>` + vignette(0.38, '#1E0A4A');
}
function flipMirror(t) {                                                      // 2.5 s: the face of every morning
  const oval = circ(0, 0, 380, 480), bulbs = [...Array(16)].map((_, i) => { const a = i / 16 * TAU + 0.2; return glow(540 + Math.cos(a) * 452, 900 + Math.sin(a) * 552, 96, '#FFE9A8', 0.65 + 0.2 * Math.sin(t * 3 + i)) + P(circ(540 + Math.cos(a) * 452, 900 + Math.sin(a) * 552, 27), '#FFFDF0'); }).join('');
  const face = { open: 1, gx: 0.12 * Math.sin(t * 1.6), gy: 0.05, br: 0.5, tilt: -0.1, blush: 0.8, m: { w: 64, o: 0.05 + 0.25 * tw(t, 0.5, 0.9), smile: 1, tongue: 0 } }, sway = 2.4 * Math.sin(t * 1.9);
  return cam(540, 985, kf(t, [0, 1.1], [2.5, 1.0, 'sine']), 0, bg(['#FFC9DE', '#FF9EC2', '#D9608F']) + G(bulbs, '') + G(solid(circ(0, 0, 424, 524), lg(GOLD.slice(0, 3)), { sh: GOLD[3], so: 0.4, sw: 50, sb: 18, lo: 0.9 }) + clipTo(oval, P(oval, lg(['#E6FAFF', '#B4E4F4', '#8AC4E4'])) + G(mia(t, face, -1), T(0, 90, 0.9, sway)) + P(poly([[-300, 520], [60, -520], [180, -520], [-180, 520]]), '#fff', { opacity: 0.16 }) + P(poly([[-140, 520], [220, -520], [260, -520], [-100, 520]]), '#fff', { opacity: 0.12 })), T(540, 900))
    + G(hoodieBack(t, { c: PLUM, ink: MIA.ink, hair: 'long', skin: MIA.k }) + daisyAt(t, -150, -600, 0.8), T(540, 2440, 1.6, -sway))) + vignette(0.35, '#5A0A3A');
}
const ring4 = (t, a, o = {}) => [[126, 540, 0], [954, 560, 1], [124, 1500, 3], [956, 1480, 4]].map(([x, y, i], j) => friend(x + 8 * Math.sin(t * 2 + j), y + 10 * Math.cos(t * 2.3 + j), 116, i + (o.seed ?? 0), tw(t, a + j * 0.09, a + j * 0.09 + 0.3, 'back'), t)).join('');
function flipNobody(t) {                                                      // 2.5 s: the card turns, and the others know the other side
  const a = tw(t, 0.75, 1.25, 'io2'), c = Math.cos(Math.PI * a), real = a > 0.5, f = { open: 1, gx: 0.05, gy: 0, br: 0.45, blush: 0.7, m: { w: 66, o: 0.3, smile: 1, tongue: 0 } };
  return cam(540, 1000, kf(t, [0, 1.0], [0.75, 1.05, 'sine'], [1.3, 1.0, 'io2'], [2.5, 1.05, 'sine']), 0, bg([mix('#3A2E9A', '#FF8A5C', a), mix('#6A4AC8', '#FF6A8A', a), mix('#A86AE0', '#FFC46A', a)]) + sunrays(t, 540, 1020, '#fff', 0.1 + 0.06 * a) + glow(540, 1020, 860, '#FFE9F4', 0.4) + love(t, 540, 760, Math.round(10 * tw(t, 1.3, 1.8)), 1050, 21) + print(t, 540, 990, 1.0, 2.5 * Math.sin(t * 1.8), f, real ? 1 : -1, { sq: Math.max(0.04, Math.abs(c)), tag: real ? 'REAL' : 'MIRROR', ink: real ? '#E0245E' : '#4A2A7A', back: real ? ['#FFE08A', '#FFB65C'] : ['#8FE3FF', '#5FB8F0'] }) + ring4(t, 1.15)) + vignette(0.36, '#1E0A4A');
}
// Ten people choose between two photographs. right: how many go to the real one.
function ballot(t, right, o = {}) {
  const f = { open: 1, br: 0.45, blush: 0.7, m: { w: 66, o: 0.3, smile: 1, tongue: 0 } }, win = right > 5 ? 1 : -1, done = tw(t, 1.5, 1.8, 'back'), L_ = [], n = [0, 0];
  for (let i = 0; i < 10; i++) { const s = [0, 1, 3, 4, 6, 7, 9, 2, 5, 8].indexOf(i) < (win > 0 ? right : 10 - right) ? win : -win, k = n[(s + 1) / 2]++, g = tw(t, 0.3 + i * 0.09, 0.62 + i * 0.09, 'io2'), x0 = 110 + (i % 5) * 215, y0 = 1560 + Math.floor(i / 5) * 200, x1 = 540 + s * 262 + ((k % 3) - 1) * 150, y1 = 1400 + Math.floor(k / 3) * 150;
    L_.push([lerp(y0, y1, g), friend(lerp(x0, x1, g), lerp(y0, y1, g) - 120 * Math.sin(Math.PI * g), 72, i + (o.seed ?? 0), tw(t, i * 0.02, 0.2 + i * 0.02, 'back'), t)]); }
  return cam(540, 1000, kf(t, [0, 1.05], [1.5, 1.0, 'sine'], [2.7, 1.04, 'sine']), 0, bg(o.sky) + sunrays(t, 540, 900, '#fff', 0.1) + glow(540 + win * 262, 820, 620, '#FFF3C0', 0.75 * done)
    + G(print(t, 540 - 262, 850, 0.66 * (win < 0 ? 1 + 0.1 * done : 1 - 0.08 * done), -3, { ...f, ...(win < 0 ? {} : { m: { w: 60, o: 0, smile: 0.4 } }) }, -1, { tag: 'MIRROR' }), '', { opacity: win < 0 ? 1 : (1 - 0.35 * done).toFixed(2) }) + G(print(t, 540 + 262, 850, 0.66 * (win > 0 ? 1 + 0.1 * done : 1 - 0.08 * done), 3, { ...f, ...(win > 0 ? {} : { m: { w: 60, o: 0, smile: 0.4 } }) }, 1, { tag: 'REAL', ink: '#E0245E', back: ['#FFE08A', '#FFB65C'] }), '', { opacity: win > 0 ? 1 : (1 - 0.35 * done).toFixed(2) })
    + L_.sort((a, b) => a[0] - b[0]).map((x) => x[1]).join('') + love(t, 540 + win * 262, 760, Math.round(8 * done), 480, 5) + burst(t - 1.55, 540 + win * 262, 850, { r0: 260, r1: 620, n: 16, w: 16, c: '#FFF3C0' })) + vignette(0.36, '#1E0A4A');
}
function flipSelf(t) { return ballot(t, 3, { sky: ['#4A3AC0', '#8A5AE0', '#E07AC8'] }); }                            // 2.7 s: seven of ten keep the mirror
function flipFriend(t) { return ballot(t, 8, { seed: 3, sky: ['#FF8A5C', '#FF6A8A', '#C2347A'] }); }                 // 2.7 s: eight of ten friends take the real one
function flipLove(t) {                                                        // 3 s: the same photo, and everybody who loves it
  const joy = tw(t, 0.9, 1.4), P4 = [[146, 1230, 0], [934, 1230, 1], [140, 1530, 4], [940, 1530, 3]];
  return cam(540, 1000, kf(t, [0, 1.06], [1.0, 1.0, 'sine'], [3.0, 1.07, 'sine']), 0.4 * Math.sin(t * 1.4), bg([mix('#6A4AE0', '#FF6A8A', joy), mix('#A85AE0', '#FF8A7A', joy), mix('#FF8AB0', '#FFC46A', joy)]) + sunrays(t, 540, 1300, '#FFF3C0', 0.08 + 0.1 * joy) + glow(540, 1400, 900, '#FFE9A8', 0.35 + 0.4 * joy)
    + G(mia(t, { open: lerp(0.62, 1.1, joy), gx: 0, gy: lerp(0.95, 0.35, joy), wet: 0.8 * joy, br: lerp(-0.2, 0.9, joy), tilt: lerp(0.95, -0.5, joy), blush: 0.5 + 0.4 * joy, m: { w: lerp(62, 74, joy), o: lerp(0.2, 0.42, joy), smile: lerp(-0.95, 1, joy), teeth: 1, tongue: 0 } }, 1), T(540, 824 + 20 * joy, 0.84, 4 - 6 * joy))
    + phone(540, 1560, 0.84 + 0.02 * joy * Math.sin(t * 8), -4 + 2 * Math.sin(t * 2), selfie(t)) + hand2(304, 1716, -1, MIA.k, PLUM) + hand2(776, 1716, 1, MIA.k, PLUM) + P4.map(([x, y, i], j) => friend(x + 8 * Math.sin(t * 2.2 + j), y + 9 * Math.cos(t * 2 + j), 122, i, tw(t, 0.25 + j * 0.13, 0.55 + j * 0.13, 'back'), t)).join('') + love(t, 150, 1120, Math.round(8 * tw(t, 0.4, 1.0)), 230, 9) + love(t, 930, 1120, Math.round(8 * tw(t, 0.4, 1.0)), 230, 14)) + vignette(0.34, '#3A0A3A');
}
