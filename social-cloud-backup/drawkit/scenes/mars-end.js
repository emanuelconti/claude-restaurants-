// Mars from above, and the one that does not need to breathe.
/* eslint-disable no-undef, no-unused-vars */

// The astronaut seen from straight above, on his back, arms open. Head up, 700 tall.
function fallen(t) {
  const suit = lg(['#FFFFFF', '#E3E5EE', '#B4B9CF']), look = { sh: '#4A4E78', so: 0.5, sx: -12, sy: -14, sw: 36, sb: 12, lo: 0.8, lw: 12, lb: 5 };
  const arm = (s) => solid(limb(s * 96, -96, 50, s * 226, -30, 42), suit, look) + solid(limb(s * 226, -30, 42, s * 318, 66, 36), suit, look) + solid(circ(s * 338, 92, 40), lg(['#FFFFFF', '#C6CADC']), look) + L(`M${s * 292} 66L${s * 336} 30`, '#FF7A2F', 15);
  const leg = (s) => solid(limb(s * 54, 130, 62, s * 84, 300, 52), suit, look) + solid(limb(s * 84, 300, 52, s * 108, 452, 46), suit, look) + solid(S([[s * 70, 450], [s * 150, 446], [s * 166, 520], [s * 140, 560], [s * 84, 562], [s * 64, 520]]), lg(['#D4D8E6', '#8E95B0']), look);
  return arm(-1) + arm(1) + leg(-1) + leg(1) + solid(S(sym([[0, -170, 0.6], [94, -164], [142, -110], [134, 30], [116, 150], [70, 186], [0, 192]])), suit, look) + P(box(-52, -40, 104, 80, 16), lg(['#D9DCE8', '#A7ACC6'])) + P(box(-38, 14, 76, 12, 6), '#3B4060') + P(circ(-26, -14, 9), '#FF7A2F')
    + solid(circ(0, -176, 92, 40), lg(['#F6F7FB', '#8E94B2']), look) + G(head(t, { neck: 0, open: 0, pale: 0.8, m: { w: 44, o: 0.1, round: 1, smile: 0, teeth: 0 } }), T(0, -270, 0.4));
}
function crater(x, y, r, dusk) { const c = (a, b) => mix(a, b, dusk); return P(circ(x, y, r * 1.18, r * 1.1), c('#D9663A', '#6B3A47'), { opacity: 0.7 }) + P(circ(x, y, r, r * 0.92), lg([c('#7E2419', '#23101F'), c('#C4512E', '#5A2D3C')])) + L(`M${x - r * 0.98} ${y + r * 0.1}A${r} ${r * 0.92} 0 0 0 ${x + r * 0.98} ${y + r * 0.1}`, c('#F29A66', '#A9707A'), r * 0.07, { opacity: 0.8 }); }

function marsAlone(t, l) {                                                    // the camera leaves
  const w = (id, i) => w_(l, id, i), a = l.nobody.a - 0.16, b = l.nobody.b + 0.2, dusk = tw(t, w('nobody', 7), l.nobody.b, 'sine');
  const z = kf(t, [a, 1.2], [w('nobody', 2), 1.06, 'sine'], [b, 0.2, 'io3']), rot = kf(t, [a, 0], [b, 34, 'sine']), c = (p, q) => mix(p, q, dusk);
  let g = `<rect x="-5200" y="-6400" width="11600" height="15200" fill="${rg([[0, c('#D9623A', '#5E3340')], [0.5, c('#BC452B', '#46222F')], [1, c('#7A211B', '#180A16')]])}"/>`;
  for (let i = 0; i < 34; i++) { const y = -4200 + i * 330 + 60 * h1(i, 5), x = -200; g += L(S([[-4200, y + 200 * noise(i, 3), 0], [-2200, y + 150 * noise(i + 9, 3)], [-300, y - 130 * noise(i + 5, 4)], [1500, y + 160 * noise(i + 2, 6)], [3300, y - 120 * noise(i + 1, 8)], [5400, y, 0]], false), c('#EE8450', '#8A5360'), 46 + 40 * h1(i, 6), { opacity: 0.2 }); }
  for (const [x, y, r] of [[-900, -700, 360], [1900, -300, 520], [-1500, 2100, 620], [2300, 2500, 420], [500, -1900, 440], [600, 3600, 700], [-2700, 400, 380], [3400, 900, 460], [1500, 1700, 150], [-420, 1720, 120]]) g += crater(x, y, r, dusk);
  for (let i = 0; i < 90; i++) { const x = -2600 + 6200 * h1(i, 21), y = -2600 + 7200 * h1(i, 22), r = 12 + 46 * h1(i, 23) ** 2; if (Math.hypot(x - 540, y - 960) < 460) continue; g += soft(circ(x + r * 0.9, y + r * 0.7, r * 1.5, r * 0.8), '#2A0711', 8, 0.5) + solid(blob(x, y, r, i, 0.25, 7), lg([c('#EE8653', '#9A5B64'), c('#8E2E20', '#3A1727')]), { so: 0.35, sw: r * 0.6, sb: r * 0.2, lo: 0.4, lw: r * 0.2, lb: r * 0.1 }); }
  const steps = [...Array(20)].map((_, i) => [0, 1].map((k) => P(circ(0, 0, 24, 42), '#6E1C1B', { opacity: 0.5, transform: T(980 + i * 132 + k * 66, 1330 + i * 74 + (k ? -44 : 40) + 40 * Math.sin(i * 0.4), 1, -62) })).join('')).join('');
  const long = 90 + 330 * dusk;
  const man = G(soft(S([[-330, 60], [-140, -120], [0, -380], [130, -130], [330, 70], [170, 180], [150, 560], [0, 420], [-150, 560], [-150, 180]]), '#1E0510', 26, 0.6), T(540 + 46 + long * 0.35, 1010 + 60 + long * 0.2, 0.96 + long * 0.0004, -58)) + G(fallen(t), T(540, 1010, 0.96, -58)) + G(helmetSide(), T(236, 1560, 0.5, 28));
  const veil = tw(t, w('nobody', 12), b) * 0.5;
  return cam(560, 1040, z, rot, g + steps + man) + dust(t, { n: 60, v: 760, c: c('#FFD9B0', '#C9A6B8'), o: 0.7 }) + [0, 1, 2, 3].map((i) => { const x = ((t * (420 + 90 * i) + i * 640) % 2100) - 600; return `<ellipse cx="${f1(x)}" cy="${380 + i * 420}" rx="620" ry="130" fill="${rg([[0, c('#FFC58F', '#A98499'), 0.55], [1, c('#FFC58F', '#A98499'), 0]])}" opacity="${(0.35 + veil).toFixed(2)}"/>`; }).join('') + vignette(0.6, '#14040E');
}
// A helmet on its side, seen from above: the glass and the ring.
const helmetSide = () => soft(circ(60, 70, 330, 250), '#1E0510', 26, 0.5) + solid(circ(0, 0, 300), lg(['#FFFFFF', '#D9DCE8', '#9AA0BE']), { sh: '#3E4370', so: 0.5, sw: 80, sb: 26, lo: 0.9 }) + clipTo(circ(-40, -20, 220, 226), P(circ(-40, -20, 226), lg(['#FFB26B', '#8E3324', '#2A0A1C'])) + P(S([[-220, -40], [-190, -160], [-90, -220], [-150, -110], [-180, 20]]), '#fff', { opacity: 0.6 })) + L(circ(-40, -20, 222, 228), '#6E7494', 18);

const wheel = (x, y, r, a) => { let s = soft(circ(x, y + r * 0.98, r * 1.15, r * 0.18), '#12040E', 14, 0.7) + solid(circ(x, y, r), lg(['#5A6076', '#262A3A', '#12141F']), { so: 0.4, sw: 26, sb: 9, li: '#8FD4FF', lo: 0.8, lw: 16, lb: 7 }); for (let i = 0; i < 22; i++) { const g = a + i / 22 * TAU; s += L(`M${f1(x + Math.cos(g) * r * 0.9)} ${f1(y + Math.sin(g) * r * 0.9)}L${f1(x + Math.cos(g + 0.05) * r * 1.03)} ${f1(y + Math.sin(g + 0.05) * r * 1.03)}`, '#0B0C14', r * 0.075); } s += P(circ(x, y, r * 0.72), lg(['#30354A', '#171A28'])); for (let i = 0; i < 6; i++) { const g = a + i / 6 * TAU; s += L(S([[x + Math.cos(g) * r * 0.16, y + Math.sin(g) * r * 0.16], [x + Math.cos(g + 0.3) * r * 0.44, y + Math.sin(g + 0.3) * r * 0.44], [x + Math.cos(g + 0.12) * r * 0.74, y + Math.sin(g + 0.12) * r * 0.74]], false), '#C6CDE0', r * 0.085); } return s + solid(circ(x, y, r * 0.22), lg(['#F0F2F8', '#8890A8']), { so: 0.3, sw: 8, sb: 3 }) + P(circ(x, y, r * 0.09), '#30354A'); };
// The rover, wheels on y = 0. roll turns the wheels, look -1 to 1 turns its head, nod tilts it like a dog that listens.
function rover(t, o = {}) {
  const { roll = 0, look = 0, nod = 0, bob = 0, blink = 0 } = o, white = lg(['#FFFFFF', '#E4E7F0', '#A7AEC8']), body = { sh: '#33406E', so: 0.5, sw: 56, sb: 20, lo: 0.8, li: '#DFF4FF' }, arm = (d, w = 30) => L(d, '#59617C', w) + L(d, '#C8CEDF', w * 0.42, { transform: 'translate(-3 -5)' });
  const wheels = [-330, -40, 290].map((x) => wheel(x, -92, 92, roll)).join('');
  const back = [-300, -10, 320].map((x) => P(circ(x + 34, -104, 84), '#0E0F1A')).join('');
  const eyeR = 62, headArt = G(solid(box(-190, -112, 380, 206, 56), white, body) + L(box(-190, -112, 380, 206, 56), '#7A83A3', 5, { opacity: 0.5 })
    + solid(box(-152, -78, 304, 138, 62), lg(['#0A1022', '#1A2747', '#0C1530']), { so: 0.4, sw: 20, sb: 8, lo: 0.25, li: '#7FD0FF' }) + [-62, 62].map((x) => glow(x + look * 34, -10, 74, '#5FE9FF', 0.6) + P(box(x + look * 34 - 23, -10 - 34 * (1 - blink) - 4, 46, 68 * (1 - blink) + 8, 23), '#C9FBFF')).join('') + P(S([[-128, -40], [-96, -66], [30, -68], [-40, -52], [-104, -26]]), '#fff', { opacity: 0.22 }) + solid(circ(112, -112, 40), lg(['#4A526C', '#1B2032']), { so: 0.3, sw: 14, sb: 5 }) + P(circ(112, -112, 25), rg([[0, '#0A1326'], [0.6, '#1C4B86'], [1, '#0B1428']])) + P(circ(104, -121, 7), '#fff')
    + P(box(-190, 72, 380, 10, 0), '#FF7A2F'), `translate(${f1(170 + look * 14)} ${f1(-836 + bob)}) rotate(${f1(nod)})`);
  return back + arm('M-330 -92L-190 -224L-40 -92M-190 -224L70 -262L290 -92', 34)
    + solid(S([[-560, -520, 0.4], [-430, -560], [-390, -420], [-410, -330, 0.4], [-540, -350, 0.4]]), lg(['#59617C', '#232A3E']), { so: 0.3, sw: 20, sb: 7 }) + [0, 1, 2, 3].map((i) => L(`M${-548 + i * 34} -520L${-532 + i * 32} -350`, '#0E1322', 9)).join('')
    + solid(box(-420, -424, 780, 176, 34), white, body) + P(box(-420, -330, 780, 26, 0), '#FF7A2F', { opacity: 0.95 }) + [-330, -210, -90].map((x) => P(box(x, -398, 84, 48, 12), '#6E7694', { opacity: 0.6 })).join('') + P(circ(270, -374, 26), '#2B3350') + P(circ(270, -374, 12), '#5FE3C0')
    + solid(box(-446, -462, 830, 46, 20), lg(['#F9FAFD', '#B7BED4']), { ...body, sw: 20, sb: 8 }) + L('M-250 -470V-640', '#8D95B0', 12) + solid(circ(-250, -668, 62, 18), lg(['#FFFFFF', '#AEB5CC']), { so: 0.3, sw: 12, sb: 5 }) + L('M-120 -466V-560', '#8D95B0', 9) + P(circ(-120, -566, 12), '#FF7A2F')
    + L(`M170 -462V-720`, '#767F9C', 52) + L('M160 -462V-720', '#E8ECF5', 18) + solid(box(120, -748, 100, 40, 14), lg(['#C9CFE0', '#767F9C']), { so: 0.3, sw: 14, sb: 5 })
    + arm('M350 -350L520 -430L640 -300', 40) + solid(circ(520, -430, 38), lg(['#E8ECF5', '#7A83A3']), { so: 0.3, sw: 14, sb: 5 }) + solid(box(596, -312, 96, 104, 24), lg(['#4A526C', '#1B2032']), { so: 0.3, sw: 16, sb: 6 }) + wheels + headArt;
}
function marsRover(t, l) {
  const w = (id, i) => w_(l, id, i), a = l.nobody.b + 0.2, stop = w('robots', 8) + 0.1, ask = l.ask.a;
  const go = kf(t, [a - 0.1, -760], [stop, 0, 'out3']), close = t < w('robots', 3) + 0.14;
  const o = { roll: go / 92, look: kf(t, [stop - 0.3, -1], [stop + 0.05, 0, 'back']), nod: kf(t, [stop, 0], [stop + 0.3, -9, 'back'], [ask + 0.55, -9], [ask + 0.95, 8, 'back']), bob: Math.abs(Math.sin(go / 60)) * -5, blink: Math.max(1 - Math.abs(t - ask - 0.42) / 0.08, 0) };
  const world = (dx) => marsSky(t, { dusk: 1, sunx: 760, suny: 1010, hz: 1230, dx }) + stars(t) + marsGround(t, { y: 1300, dusk: 1, dx: dx * 1.4, rocks: 10, seed: 8 });
  const hel = G(soft(circ(20, 262, 330, 46), '#0A0210', 16, 0.8) + G(helmetBack(), T(0, 0)) + G(helmetGlass(t, { view: 1 }), T(0, 0)), T(262, 1650, 0.44, -24));
  const track = (x0) => [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map((i) => P(box(x0 - 130 - i * 96, 1560, 60, 34, 10), '#14070F', { opacity: 0.55 })).join('');
  if (close) {                                                                // first only a wheel that passes next to the helmet
    const x = kf(t, [a, 1300], [w('robots', 3) + 0.14, 470, 'sine']), p = 1 - 0; const q = -(x - 1300) / 330;
    return cam(540, 960, kf(t, [a, 1.05], [w('robots', 3) + 0.14, 1.16, 'sine']), 0, world(-t * 20 + 600) + G(soft(circ(20, 262, 330, 46), '#0A0210', 16, 0.8) + helmetBack() + helmetGlass(t, { view: 1 }), T(230, 1380, 0.66, -22)) + wheel(x, 1230, 330, -q) + L(`M${x} 1230L${x + 420} 640L${x + 1300} 560`, '#59617C', 74) + L(`M${x} 1230L${x + 420} 640L${x + 1300} 560`, '#C8CEDF', 26, { transform: 'translate(-6 -10)' }) + drops(t, 24, 14, (tt, i, m, n, c, d) => { const s = (tt * 1.8 + m) % 1; return P(circ(x + 180 + 330 * s * n + 40, 1530 - 210 * Math.sin(Math.PI * s) * c, 8 + 14 * d), '#7A3A44', { opacity: (1 - s).toFixed(2) }); })) + dust(t, { n: 30, v: 420, c: '#BFE3FF', o: 0.5 }) + vignette(0.55, '#0A0410');
  }
  const z = kf(t, [w('robots', 3), 1.02], [stop, 1.1, 'sine'], [l.ask.b + 1.2, 1.13, 'sine']);
  return cam(kf(t, [stop, 540], [l.ask.b + 1.2, 556, 'sine']), kf(t, [stop, 980], [l.ask.b + 1.2, 950, 'sine']), z, 0, world(200) + track(go + 300) + soft(circ(560 + go, 1592, 560, 60), '#0A0210', 24, 0.75) + G(rover(t, o), T(500 + go, 1590, 0.86)) + hel) + dust(t, { n: 34, v: 300, c: '#BFE3FF', o: 0.55 }) + glow(700, 960, 700, '#7FD0FF', 0.16) + vignette(0.55, '#0A0410');
}
const stars = (t) => [...Array(46)].map((_, i) => P(circ(1080 * h1(i, 3), 720 * h1(i, 4), 1.6 + 3 * h1(i, 5)), '#E6F4FF', { opacity: (0.35 + 0.45 * Math.abs(wob(t, 1.4, i))).toFixed(2) })).join('') + P(circ(236, 300, 26, 22), '#D9C7C9', { opacity: 0.75 }) + P(circ(880, 210, 13), '#EBDDE0', { opacity: 0.8 });
