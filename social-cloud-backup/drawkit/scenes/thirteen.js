// "This lift is lying to you." The floor nobody wants, and the hour nobody wants. (SocialPerks, January 2027)
/* eslint-disable no-undef, no-unused-vars */
function thirteenLie(t) {                                                     // the lift itself, caught
  const g = tw(t, 0.66, 1.06, 'back'), look = kf(t, [0, -0.95], [0.26, -0.95], [0.4, 0.95, 'io2'], [0.66, 0.95], [0.8, 0.35, 'io2']), z = kf(t, [0, 1.0], [0.66, 1.03, 'sine'], [0.95, 1.1, 'out3'], [3, 1.17, 'sine']);
  const nose = [540 + 330 * g, 1150 - 40 * g], k = { ...METALSKIN };
  const faceArt = [-1, 1].map((s) => soft(circ(540 + s * 190, 930, 178), '#5A3407', 22, 0.35) + eye(540 + s * 178, 930, { r: 138, open: 1.02 + 0.22 * g, gx: look, gy: 0.1, iris: '#1E8C8A', skin: k, side: s, pupil: 1 - 0.25 * g })).join('')
    + [-1, 1].map((s) => brow(540 + s * 180, 762 - 34 * g, { w: 120, h: 34, tilt: -34 * g - 8, side: s, c: '#5A3407' })).join('')
    + mouth(540, 1440, { w: 170, o: 0.12 + 0.1 * g, smile: lerp(0.75, -0.1, g), skin: { ...SKINS.tan, lip: '#A8452E', dark: '#5A2410' }, teeth: 1, tongue: 0 });
  const rod = soft(limb(550, 1178, 58, nose[0] + 20, nose[1] + 46, 56), '#3A1F04', 18, 0.5) + metal(limb(540, 1150, 62, nose[0], nose[1], 54)) + G(liftButton(t, '', { r: 74, lit: g }), T(nose[0], nose[1], 1)) + G(P('M0 -30L30 22H-30Z', '#7A4A12'), T(nose[0], nose[1], 0.9));
  const dial = P(box(400, 566 - 4, 280, 0, 0), '#000');
  const wall = bg(['#8E1638', '#5E0C2A', '#33071C']) + [0, 1, 2, 3, 4, 5].map((i) => P(box(-60 + i * 220, -300, 200, 2600, 18), '#FF6A8A', { opacity: 0.05 })).join('');
  const drop = g > 0.4 ? [0, 1, 2].map((i) => { const u = ((t - 0.8) * 0.9 + i * 0.34) % 1; return P(`M${[214, 868, 300][i]} ${[800, 760, 1240][i] + u * 260}q26 44 0 66q-26 -22 0 -66Z`, '#DDF7FF', { opacity: (Math.sin(Math.PI * clamp(u)) * g).toFixed(2) }); }).join('') : '';
  return cam(540 + 60 * g, 1010, z, 1.2 * wob(t, 9) * pulse(t, 0.68, 0.5), wall + liftDoors(t, { y: 640, w: 800, h: 1500, on: faceArt }) + rod + drop + burst(t - 0.7, nose[0], nose[1], { r0: 120, r1: 330, n: 12, c: '#FFE9A6' })) + vignette(0.45, '#1a0410');
}
function thirteenCount(t) {                                                   // eleven, twelve, fourteen
  const n = t < 0.86 ? 11 : t < 1.74 ? 12 : 14, at = n === 11 ? 0 : n === 12 ? 0.86 : 1.74, hit = pulse(t, at, 0.3), odd = tw(t, 1.95, 2.15);
  const panel = solid(box(110, 250, 860, 640, 70), lg(['#3A2A3E', '#1C1222', '#0D0812']), { so: 0.5, sw: 60, sb: 22, li: '#FFD79A', lo: 0.5 }) + P(box(150, 290, 780, 560, 46), '#14060A') + glow(540, 570, 560, '#FF5A1F', 0.36 + 0.3 * hit)
    + `<g ${blur(20)}>${words(String(n), 606, 730, 470, { w: 800, fill: '#FF6A1F', sd: 0 })}</g>` + words(String(n), 606, 730, 470, { w: 800, fill: '#FFD9A8', sd: 0 }) + G(P('M0 -70L62 34H-62Z', '#FF8A3A', { opacity: (0.5 + 0.5 * Math.abs(Math.sin(t * 6))).toFixed(2) }), T(256, 560 - 14 * ((t * 1.6) % 1), 1.1));
  const who = [[180, 1330, 0.66, SKINS.fair, '#6B2F1A', 'bun', '#E2567E'], [900, 1330, 0.68, SKINS.brown, '#1E1218', 'short', '#2F9E7A'], [540, 1580, 0.9, SKINS.tan, '#2B1822', 'long', '#F2B136']];
  return cam(540, 960, kf(t, [0, 1.0], [1.74, 1.04, 'sine'], [1.9, 1.1, 'out3'], [3.4, 1.14, 'sine']), 0, bg(['#7A1433', '#4A0B25', '#26061A']) + [0, 1, 2, 3, 4, 5].map((i) => P(box(-60 + i * 220, -300, 200, 2600, 18), '#FF6A8A', { opacity: 0.05 })).join('') + panel
    + who.map(([x, y, s, skin, ink, hair, c], i) => { const side = i === 0 ? 1 : i === 1 ? -1 : 0; return G(person(t, { c, face: { skin, ink, hair, open: 1.05 + 0.2 * odd, gx: lerp(side * 0.35, side || Math.sin(t * 7) * 0.9, odd), gy: lerp(-1, -0.25, odd), br: 0.35 + 0.7 * odd, tilt: -0.3 * odd, m: { w: 46, o: 0.1 + 0.34 * odd, smile: 0.1, round: 0.9 * odd, teeth: 0 } } }), T(x, y, s)); }).join('')) + vignette(0.45, '#14040c');
}
function thirteenMask(t) {                                                    // the button that hides
  const up = tw(t, 1.8, 2.2, 'back'), look = kf(t, [0, 0], [0.3, 0], [0.5, -1, 'io2'], [0.95, -1], [1.15, 1, 'io2'], [1.7, 1], [1.85, 0]), z = kf(t, [0, 1.12], [1.8, 1.0, 'sine'], [2.2, 1.06, 'out3'], [3.6, 1.1, 'sine']), bl = t > 2.62 && t < 2.75 ? 1 : 0;
  const small = (label, x, y, r) => G(liftButton(t, label, { r }), T(x, y));
  const mask = G(metal(limb(0, 250, 20, 0, 760, 24), WALNUT) + solid(S([[-250, -170], [0, -232], [250, -170], [272, 40], [160, 232], [0, 262], [-160, 232], [-272, 40]]), lg(['#FFFFFF', '#FFF4DC', '#E9CFA0']), { sh: '#7A4A12', so: 0.35, sw: 50, sb: 18, lo: 0.9 })
    + [-1, 1].map((s) => P(circ(s * 96, -78, 62, 54), '#2A1606') + eye(s * 96, -78, { open: up > 0.7 ? 1.05 * (1 - bl) : 0.02, gx: kf(t, [2.3, 0], [2.45, 0.8, 'io2'], [2.8, 0.8], [2.95, -0.6, 'io2']), r: 46, iris: '#7A4A12', side: s, skin: { ...METALSKIN, deep: '#8A5A20' } })).join('') + words('14', 0, 176, 250, { w: 800, fill: '#C2203A', sd: 0 }) + L('M-60 214Q0 244 60 214', '#C2203A', 14), T(540, lerp(2300, 960, up), 1.12, -5 + 5 * up + 2 * Math.sin(t * 5) * up));
  return cam(540, 960, z, 0, brassWall(t) + small('12', 540, 300, 138) + small('15', 540, 1650, 138) + [[70, 640], [1010, 640], [70, 1280], [1010, 1280]].map(([x, y]) => metal(circ(x, y, 26)) + L(`M${x - 14} ${y - 10}L${x + 14} ${y + 10}`, '#5A3407', 7)).join('')
    + G(liftButton(t, '13', { r: 330, eyes: 1, gx: look, gy: 0, sweat: 1 - up, lit: 0 }), T(540 + 10 * wob(t, 18) * (1 - up), 960)) + mask) + vignette(0.4, '#2a1204');
}
function thirteenCity(t) {                                                    // towers that look the other way
  let s = bg(['#1B1450', '#4A2A86', '#B0508E', '#FF9A6A']) + glow(540, 1400, 1000, '#FFC27A', 0.7) + drops(t, 40, 5, (tt, i, a, b, c) => P(circ(1080 * a, 900 * b, 1.5 + 3 * c), '#fff', { opacity: (0.35 + 0.5 * Math.abs(Math.sin(tt * 2 + i))).toFixed(2) }));
  const tower = (x, top, w, i, near) => {
    const c = near ? [['#7A5AE0', '#4A32A8', '#2A1A70'], ['#F2607A', '#B8305A', '#701638'], ['#2FA8B8', '#1A6E88', '#0E3E58']][i % 3] : ['#5A3E98', '#38246C'], y0 = top + (near ? 16 * Math.sin(t * 2.6 + i * 2) : 0), rows = 13, rh = near ? 104 : 70, n = near ? 4 : 3, face = near ? 300 : 40;
    const off = tw(t, 3.05 + i * 0.13, 3.2 + i * 0.13), gx = t < 2.9 ? 0.75 * Math.sin(t * 2.3 + i * 1.7) : [0.9, -0.9, 0.85][i % 3] * tw(t, 3.3 + i * 0.13, 3.5 + i * 0.13, 'io2');
    let q = metal(box(x - 6, y0 - 120, 12, 130), STEEL) + P(circ(x, y0 - 124, 13), '#FF4A5A', { opacity: (0.4 + 0.6 * Math.abs(Math.sin(t * 3 + i))).toFixed(2) }) + solid(box(x - w / 2, y0, w, 2200, 26), lg(c), { sh: '#0C0828', so: 0.45, sw: 60, sb: 22, li: '#FFD0E4', lo: near ? 0.6 : 0.3 });
    for (let r = 0; r < rows; r++) { const y = y0 + face + r * rh, no = r === 2 ? off : 0; for (let k = 0; k < n; k++) q += P(box(x - w / 2 + 24 + k * (w - 48) / n + 6, y, (w - 48) / n - 14, rh * 0.56, 7), no > 0.5 ? '#0B0626' : h1(i * 97 + r * 7 + k, 4) > 0.26 ? '#FFDF8A' : '#6A5AB0', { opacity: near ? 1 : 0.8 }); if (no > 0.02) q += L(`M${x - w / 2 + 16} ${y + rh * 0.28}h${f1((w - 32) * no)}`, '#FF2B4E', near ? 17 : 9); }
    if (near) q += [-1, 1].map((k) => eye(x + k * w * 0.2, y0 + 128, { r: w * 0.17, open: 1, gx, gy: -0.25 * Math.abs(gx), iris: '#3A2A78', side: k, skin: { ...SKINS.tan, deep: c[2] } })).join('') + L(circ(x + 46 * Math.sign(gx || 1) * Math.abs(gx), y0 + 232, 13 + 4 * Math.sin(t * 12)), '#1A0A30', 10);
    return q;
  };
  s += tower(150, 860, 190, 3, 0) + tower(420, 760, 200, 4, 0) + tower(700, 800, 200, 5, 0) + tower(960, 880, 190, 3, 0) + tower(170, 1010, 330, 0, 1) + tower(910, 1060, 330, 2, 1) + tower(540, 900, 370, 1, 1);
  const note = (x, y, d) => { const u = ((t - 3.5 + d) * 0.8) % 1; return t < 3.55 ? '' : G(words('♪', 0, 0, 90, { sd: 0 }), T(x + 50 * Math.sin(u * 7), y - 230 * u, 0.7 + 0.5 * u, 14 * Math.sin(u * 9)), { opacity: Math.sin(Math.PI * u).toFixed(2) }); };
  const [vx, vy, vz] = t < 1.45 ? [885 - 14 * t, 1330, 1.86 + 0.05 * t] : t < 2.9 ? [190 + 14 * (t - 1.45), 1270, 1.86 + 0.05 * (t - 1.45)] : [540, 960, kf(t, [2.9, 1.0], [6.2, 1.07, 'sine'])];
  return cam(vx, vy, vz, 0, s + note(700, 960, 0) + note(330, 1060, 0.4) + note(1010, 1110, 0.75)) + vignette(0.3, '#120a3a');
}
function bedroom(t, day, plate, flip) {                                       // the same room twice: only the number changes
  const wall = bg([mix('#1B2260', '#FFE9C4', day), mix('#2A2E78', '#FFD39A', day), mix('#141a4a', '#F2B27A', day)]);
  const num = G(solid(box(-170, -120, 340, 240, 34), lg(['#FFFFFF', '#F3E3BF', '#D0A95C']), { sh: '#5A3407', so: 0.35, sw: 34, sb: 12, lo: 0.9 }) + L(box(-146, -96, 292, 192, 22), '#B87C1F', 6) + words(plate, -8, 66, 190, { w: 800, fill: plate === '13' ? '#B01230' : '#1F6A54', sd: 0 }), `translate(540 330) scale(1 ${Math.max(0.04, Math.abs(flip)).toFixed(3)})`);
  return wall + num;
}
function thirteenBed(t) {                                                     // on the thirteenth floor nobody closes an eye
  const gx = Math.sin(t * 5.2) > 0 ? 0.95 : -0.95, flash = pulse(t, 0.32, 0.35) + 0.7 * pulse(t, 1.5, 0.3);
  return cam(540, 1000, 1.03 + 0.03 * t, 0.6 * wob(t, 12), bedroom(t, 0, '13', 1) + windowView(t, { x: 150, y: 760, w: 250, h: 420, day: 0 }) + G(cat(t, { look: Math.sin(t * 3) }), T(905, 800, 1.0)) + solid(box(700, 980, 460, 60, 20), lg(WALNUT), { so: 0.4 })
    + G(inBed(t, { pull: 0.88, shake: 1, face: { skin: SKINS.fair, hair: 'long', ink: '#5A2A1C', open: 1.32, gx, gy: 0.1, br: 1.25, tilt: -0.5, pale: 0.45, sweat: 1, pupil: 0.62, m: { w: 40, o: 0 } }, blanket: ['#8FA0F0', '#5A68C8', '#2A3280'], shade: '#101648' }), T(540, 1290, 1.32))) + `<rect width="${W}" height="${H}" fill="#DCE6FF" opacity="${(0.5 * clamp(flash)).toFixed(3)}"/>` + vignette(0.55, '#050826');
}
function thirteenCalm(t) {                                                    // same room, same view, another number
  const a = 1.95, u = inv(a, a + 0.34, t), flip = Math.cos(Math.PI * E.io2(u)), day = tw(t, a + 0.16, a + 0.6, 'io2'), ok = tw(t, a + 0.3, a + 0.7), asleep = t > a + 1.08;
  const [vx, vy, vz] = t < 0.92 ? [540, 1000, 1.08 + 0.03 * t] : t < 1.86 ? [290 + 20 * (t - 0.92), 900, 1.95 + 0.08 * (t - 0.92)] : t < a + 0.8 ? [540, 440, 2.0 + 0.1 * (t - 1.86)] : [540, 1130, 1.14 + 0.03 * (t - a - 0.8)];   // the room, the view, the number, the face
  return cam(vx, vy, vz, 0, bedroom(t, day * 0.92, u < 0.5 ? '13' : '14', flip) + windowView(t, { x: 150, y: 760, w: 250, h: 420, day }) + G(cat(t, { calm: day }), T(905, 800, 1.0)) + solid(box(700, 980, 460, 60, 20), lg(WALNUT), { so: 0.4 })
    + G(inBed(t, { pull: lerp(0.88, 0.05, ok), shake: 1 - ok, face: { skin: SKINS.fair, hair: 'long', ink: '#5A2A1C', open: asleep ? 0 : lerp(1.3, 0.8, ok), lashes: asleep ? 1 : 0, gx: lerp(Math.sin(t * 5.2) > 0 ? 0.95 : -0.95, 0, ok), gy: 0.1, br: lerp(1.2, 0.35, ok), tilt: lerp(-0.5, -0.1, ok), pale: 0.45 * (1 - ok), sweat: 1 - ok, pupil: lerp(0.62, 1, ok), blush: 0.3 + 0.4 * ok, m: { w: 58, o: 0, smile: lerp(-0.2, 1.1, ok) } }, blanket: [mix('#8FA0F0', '#FFFFFF', day), mix('#5A68C8', '#FFE6EC', day), mix('#2A3280', '#E8A9BC', day)], shade: mix('#101648', '#8A3A5A', day) }), T(540, 1290, 1.32)) + (asleep ? zzz(t, 740, 900, 1) : '') + burst(t - a - 0.17, 540, 330, { r0: 190, r1: 420, n: 16, c: '#fff' })) + vignette(lerp(0.55, 0.2, day), mix('#050826', '#7A3A10', day));
}
const WEEK = ['MON', 'TUE', 'WED', 'THU', 'FRI', 'SAT', 'SUN'];
function thirteenDays(t) {                                                    // your own panel: one button nobody presses
  const in4 = tw(t, 2.72, 3.02, 'back'), z = kf(t, [0, 1.0], [1.5, 1.04, 'sine'], [2.1, 1.5, 'io3'], [4.2, 1.6, 'sine']), cy = kf(t, [0, 960], [1.5, 960], [2.1, 820, 'io3']), cx = 540;
  const xy = [[540, 330], [540, 820], [250, 1310], [830, 1310], [250, 1690], [830, 1690]];
  const others = [0, 2, 3, 4, 5].map((i) => { const [x, y] = xy[i]; return G(liftButton(t, WEEK[i], { r: 150, lit: 0.55 + 0.45 * Math.abs(Math.sin(t * 3 + i)) }), T(x, y)); }).join('');
  const gx = kf(t, [0, 0], [0.5, -0.8, 'io2'], [1.2, 0.8, 'io2'], [1.8, 0, 'io2'], [2.6, 0], [2.9, 0.9, 'io2']), sp = kf(t, [0, 0], [2.0, 60], [2.9, 250, 'io2'], [3.8, 226, 'io2']);
  const spider = L(`M0 0V${f1(sp)}`, '#F2F0F8', 4) + G([-1, 1].map((q) => [0, 1, 2, 3].map((i) => L(`M${q * 20} ${-6 + i * 8}Q${q * 58} ${-44 + i * 22 + 5 * Math.sin(t * 9 + i)} ${q * 66} ${4 + i * 24}`, '#1A1420', 7)).join('')).join('') + solid(circ(0, 6, 36, 40), lg(['#5A4A6E', '#2A1E3A', '#120A1C']), { li: '#C9B4F0', lo: 0.6, sw: 16, sb: 6, lw: 9, lb: 4 }) + [-1, 1].map((q) => P(circ(q * 13, 0, 11), '#fff') + P(circ(q * 13 - 3, 2, 5), '#120A1C')).join(''), T(0, sp + 30));
  return cam(cx, cy, z, 0, brassWall(t, { c: ['#CFA04A', '#9C6A22', '#6B400C'] }) + others + G(liftButton(t, 'TUE', { r: 270, eyes: 1, gx, gy: 0.35, blink: (t % 1.7) < 0.1 ? 1 : 0, c: ['#E6E2DC', '#C7C0B6', '#9A9084'], dark: '#5C554C' }) + cobweb(-206, -214, 250, 2, 0.85) + cobweb(212, 214, 190, 0, 0.7) + G(spider, T(296, -120))
    + (in4 > 0.01 ? G(solid(box(-190, -66, 380, 132, 66), lg(['#FF6A7C', '#D81E44', '#8E0E30']), { so: 0.35, sw: 30, sb: 10, lo: 0.6 }) + words('2 PM', 0, 36, 104, { w: 800, sd: 0 }), T(0, 330, in4)) : ''), T(540, 820))) + vignette(0.5, '#241004');
}
function thirteenName(t) {                                                    // the same hour with another name
  const a = 1.2, on = tw(t, a, a + 0.42, 'back'), lit = tw(t, a + 0.3, a + 0.7), z = kf(t, [0, 1.6], [a, 1.56, 'sine'], [a + 0.5, 1.34, 'out3'], [4, 1.42, 'sine']);
  const seal = G(soft(box(-330, -196, 660, 420, 26), '#1a0a06', 24, 0.5) + solid(box(-330, -210, 660, 420, 24), lg(['#FFFFFF', '#FFF8EA', '#EBD9B4']), { sh: '#7A4A12', so: 0.3, sw: 44, sb: 16, lo: 0.9 }) + L(box(-304, -184, 608, 368, 14), '#C79A3E', 5) + words('PRIVATE', 0, -34, 112, { w: 800, fill: '#7A1433', sd: 0 }) + words('INVITATION', 0, 74, 96, { w: 800, fill: '#7A1433', sd: 0 })
    + P(box(-330, 126, 660, 40), lg(['#E23A5E', '#A8123A'])) + solid(circ(0, 146, 62), lg(['#FF7A90', '#D81E44', '#8E0E30']), { so: 0.4, sw: 24, sb: 8, lo: 0.7 }) + P(S([[0, 120, 0.5], [18, 104], [38, 112], [38, 136], [18, 160], [0, 178, 0.3], [-18, 160], [-38, 136], [-38, 112], [-18, 104]]), '#FFE9EE'), T(540, lerp(-500, 946, on), 0.8, -7 + 4 * on));
  return cam(540, 850, z, 0, brassWall(t, { c: ['#E9BE62', '#C08A33', '#8E5C18'] }) + burst(t - a - 0.3, 540, 820, { r0: 300, r1: 560, n: 20, w: 16, c: '#FFF3C4' }) + G(liftButton(t, 'TUE', { r: 270, lit, eyes: 1, gx: 0, gy: lerp(0.35, 0.5, lit), open: 1 }), T(540, 820)) + G(solid(box(-190, -66, 380, 132, 66), lg(['#FF6A7C', '#D81E44', '#8E0E30']), { so: 0.35, sw: 30, sb: 10, lo: 0.6 }) + words('2 PM', 0, 36, 104, { w: 800, sd: 0 }), T(540, 1216)) + seal) + vignette(0.4, '#241004');
}
