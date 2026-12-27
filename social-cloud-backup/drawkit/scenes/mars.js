// How long would you survive on Mars? (Sowld)
/* eslint-disable no-undef */
const w_ = (l, id, i) => l[id].words[i][1];

// 1. The face in the helmet; the helmet goes; the head does not explode and does not freeze; the tongue comes out.
function marsFace(t, l) {
  const w = (id, i) => w_(l, id, i);
  const off = w('off', 1) + 0.05, dive = w('boil', 5) - 0.06;
  const lift = tw(t, off, off + 0.6, 'in3');
  const pop = w('nope', 2) + 0.42, ice = w('nope', 3) + 0.02, crack = l.nope.b + 0.02;
  const puffed = t < pop ? tw(t, w('nope', 0) + 0.02, pop, 'in2') : -0.16 * Math.exp(-(t - pop) * 7) * Math.cos((t - pop) * 26);
  const frost = t < crack ? tw(t, ice, ice + 0.55, 'out2') : 1 - tw(t, crack, crack + 0.12);
  const hands = tw(t, 1.3, off - 0.05, 'back'), shock = tw(t, off + 0.18, off + 0.32, 'out3') * (1 - 0.55 * tw(t, pop + 0.05, pop + 0.4));
  const lookx = kf(t, [0, -0.6], [0.5, -0.6], [0.62, 0.7], [1.2, 0.7], [1.34, 0]) + (t > pop && t < ice ? kf(t, [pop, 0], [pop + 0.12, -0.7], [pop + 0.3, 0.6]) : 0);
  const tongue = tw(t, l.boil.a + 0.02, l.boil.a + 0.42, 'back');
  const blink = (t > 0.9 && t < 1.02) || (t > pop && t < pop + 0.1) ? 0.05 : 1;
  const breath = 0.5 + 0.5 * Math.sin(t * 5.2);
  const shiver = frost > 0.5 ? wob(t, 26) * 7 : 0;
  const c1 = w('off', 4) - 0.03, c2 = l.nope.a - 0.05, c3 = w('nope', 3) - 0.06, c4 = l.boil.a - 0.06;      // the cuts: every sentence has its own distance
  const z = t > c1 && t < c2 ? kf(t, [c1, 1.42], [c2, 1.52, 'sine']) : t > c3 && t < c4 ? kf(t, [c3, 1.26], [crack, 1.36, 'sine']) : t >= c2 && t <= c3 ? kf(t, [c2, 1.0], [pop, 0.9, 'sine'], [pop + 0.14, 1.12, 'out3'], [c3, 1.06, 'sine']) : t >= c4 && t < dive ? kf(t, [c4, 1.02], [dive, 1.16, 'sine']) : t < dive ? kf(t, [0, 1.03], [off, 1.12, 'sine'], [off + 0.6, 1.0, 'out3'], [l.off.b, 1.03, 'sine'], [pop, 0.93, 'sine'], [pop + 0.18, 1.08, 'out3'], [crack, 1.1], [dive, 1.16, 'in2']) : lerp(1.16, 5.2, E.in3(inv(dive, dive + 0.5, t)));
  const cy = t > c1 && t < c2 ? 900 : t > c3 && t < c4 ? 925 : t < dive ? 960 + kf(t, [0, 24], [2, -6, 'sine']) : lerp(960, 1262, tw(t, dive, dive + 0.4, 'out2'));
  const man = head(t, { puff: puffed, frost, open: lerp(blink, 1.22, shock) * (1 + 0.1 * Math.max(0, puffed)), gx: lookx, gy: 0.05 + 0.9 * tongue, br: lerp(0.3, 1.3, shock), tilt: lerp(-0.4, 0.05, shock) - 0.5 * frost, fly: shock * (0.75 + 0.25 * wob(t, 4)) * (1 - frost * 0.4), pupil: lerp(1, 0.5, shock), sweat: 0.7 * (1 - frost),
    m: tongue > 0.02 ? { w: 70, o: 0.75 * tongue, smile: 0, teeth: 1, tongue: 0 } : puffed > 0.05 ? { w: 40, o: 0.02, smile: -0.2 } : frost > 0.4 ? { w: 60, o: 0.16 + 0.05 * wob(t, 24), smile: -0.6, teeth: 1.6, tongue: 0 } : { w: lerp(56, 58, shock), o: lerp(0.0, 1.0, shock), round: shock, smile: lerp(-0.3, 0, shock), teeth: 1 - shock, tongue: 0.5 }, tongueOut: tongue * 1.05 });
  const hy = -lift * 1560, hr = lift * 16, a = t - off - 0.1;
  const air = a > 0 && a < 1.5 ? drops(t, 60, 5, (tt, i, x0, b, c, d) => { const age = a - c * 0.4, life = 0.55 + 0.5 * b; if (age < 0 || age > life) return ''; const u = age / life, s = x0 < 0.5 ? -1 : 1; return puff(s * (190 + 50 * b + 640 * E.out3(u) * (0.35 + b)), 330 - 640 * E.out2(u) * (d - 0.12), (30 + 74 * b) * Math.sin(Math.PI * Math.min(1, u * 1.1 + 0.12)), 0.95); }) : '';
  const shards = t > crack && t < crack + 0.8 ? [...Array(22)].map((_, i) => { const u = t - crack, x = (h1(i, 1) - 0.5) * 520, y = (h1(i, 2) - 0.6) * 620; return P(poly([[-22, -16], [26, -10], [6, 30]].map(([p, q]) => [p * (0.6 + h1(i, 3)), q * (0.6 + h1(i, 5))])), lg(['#F4FCFF', '#8FD3F7']), { transform: T(x + (h1(i, 4) - 0.5) * 900 * u, y + 1900 * u * u - 260 * u, 1.3, 700 * u * (h1(i, 6) - 0.5)), opacity: clamp(2.4 - 3 * u) }); }).join('') : '';
  const scene = marsSky(t, { dx: t * 14 }) + marsGround(t, { dx: t * 26, y: 1330 }) + dust(t, { n: 40, v: 340 })
    + G(bust() + G(lift < 1 ? helmetBack() : '', T(0, hy + 20, 1, hr)) + G(man, `translate(${f1(shiver)} ${f1(52 + breath * 5)}) scale(0.86)`) + ringFront() + air + shards
      + (lift < 1 ? G(helmetGlass(t, { fog: 0.12 + 0.5 * breath * (1 - lift), glint: ((t * 0.55) % 1.6) }) + (hands > 0.01 ? G(glove(-1), T(-420 - (1 - hands) * 560, 90 + (1 - hands) * 560, 0.92, 6)) + G(glove(1), T(420 + (1 - hands) * 560, 90 + (1 - hands) * 560, 0.92, -6)) : ''), T(wob(t, 14, 8) * 5 * hands, hy + 20, 1, hr)) : ''), T(540, 1030, 1.02))
    + (t > pop ? burst(t - pop, 540, 1040, { r0: 380, r1: 900, w: 26, n: 18 }) : '') + dust(t, { n: 16, v: 620, seed: 9, o: 0.6 });
  return cam(540, cy, z, wob(t, 0.5) * 0.7, scene) + vignette(0.42, '#3A0A12');
}

// 2. The money shot: the tongue fills the picture and boils.
function marsTongue(t, l) {
  const a = w_(l, 'boil', 5) + 0.38, b = l.boil.b + 0.24, u = inv(a, b, t), heat = tw(t, a + 0.1, w_(l, 'boil', 13), 'in2'), k = SKINS.tan;
  const jit = heat * wob(t, 22) * 5;
  const tong = S([[262, 1010, 0.6], [214, 1180], [236, 1400], [330, 1590], [470, 1678], [540, 1688], [610, 1678], [750, 1590], [844, 1400], [866, 1180], [818, 1010, 0.6], [700, 960], [540, 948], [380, 960]].map(([x, y, c], i) => [x + wob(t, 2.2, i) * 9 + jit, y + wob(t, 1.7, i + 20) * 8, c]));
  const hole = S(sym([[540, 556], [700, 566], [856, 640], [926, 800], [902, 1010], [800, 1196], [660, 1290], [540, 1310]], 540));
  const teeth = [-3, -2, -1, 0, 1, 2].map((i) => { const big = Math.abs(i + 0.5) < 1 ? 1 : 0.86, x = 540 + (i + 0.5) * 118, y = 562 + Math.abs(i + 0.5) ** 2 * 11; return solid(box(x - 57, y - 60, 114, (196 - Math.abs(i + 0.5) * 24) * big + 40, 40), lg(['#E9DCCB', '#FFFFFF', '#FFFDF6']), { sh: '#8E5A55', so: 0.35, sw: 30, sb: 10, lo: 0.8, lw: 12, lb: 5 }); }).join('');
  const upper = S([[80, 640, 0.4], [226, 500], [392, 428], [488, 424], [540, 446], [592, 424], [688, 428], [854, 500], [1000, 640, 0.4], [880, 604], [720, 566], [540, 580], [360, 566], [200, 604]]);
  const lower = S([[86, 640, 0.3], [196, 860], [250, 1040], [360, 1200], [540, 1270], [720, 1200], [830, 1040], [884, 860], [994, 640, 0.3], [1034, 900], [986, 1180], [850, 1400], [690, 1510], [540, 1540], [390, 1510], [230, 1400], [94, 1180], [46, 900]]);
  const lipFill = lg(['#E8877F', '#C9534F', '#A83C42']), lipLook = { sh: '#5E1525', so: 0.5, sx: -18, sy: -22, sw: 44, sb: 16, lo: 0.7, lx: 12, ly: 16, lw: 18, lb: 9 };
  const dots = [...Array(120)].map((_, i) => { const x = 270 + 540 * h1(i, 31), y = 1030 + 600 * h1(i, 32); return P(circ(x, y, 5 + 5 * h1(i, 33)), i % 3 ? '#FFB3BA' : '#C94C64', { opacity: 0.5 }); }).join('');
  // bubbles: they swell, tremble and burst, more and more of them
  let bub = '';
  const n = 110;
  for (let i = 0; i < n; i++) {
    const wait = h1(i, 41), life = lerp(0.95, 0.42, heat) * (0.7 + 0.6 * h1(i, 42)), start = a + 0.02 + wait * 1.1, age = t - start; if (age < 0) continue;
    const m = Math.floor(age / life), f = (age % life) / life; if (h1(i + m * 97, 43) > 0.35 + 0.65 * heat) continue;
    const x = lerp(268, 812, h1(i + m * 131, 44)), y = lerp(1030, 1610, h1(i + m * 57, 45) ** 0.85), r = (18 + 66 * h1(i + m * 23, 46) ** 1.5) * (0.5 + 0.75 * heat);
    if (Math.hypot((x - 540) / 320, (y - 1250) / 420) > 1) continue;
    if (f < 0.8) { const g = r * E.out2(f / 0.8) * (1 + 0.04 * Math.sin(t * 40 + i)); bub += G(P(circ(0, 0, g), rg([[0, '#FFFFFF', 0.1], [0.62, '#FFE9EE', 0.25], [0.88, '#FFFFFF', 0.75], [1, '#E9F6FF', 0.95]])) + P(S([[-g * 0.62, -g * 0.2], [-g * 0.4, -g * 0.62], [-g * 0.1, -g * 0.72], [-g * 0.34, -g * 0.42]]), '#fff') + P(circ(g * 0.36, g * 0.42, g * 0.11), '#fff', { opacity: 0.9 }), T(x, y, 1)); }
    else { const v = (f - 0.8) / 0.2; bub += L(circ(x, y, r * (1 + 0.22 * v)), '#fff', 10 * (1 - v), { opacity: (1 - v).toFixed(2) }) + [0, 1, 2, 3, 4].map((j) => { const g = j / 5 * TAU + i, d = r * (1 + 1.5 * v); return P(circ(x + Math.cos(g) * d, y + Math.sin(g) * d - 40 * v, 7 * (1 - v)), '#fff'); }).join(''); }
  }
  const steam = [...Array(9)].map((_, i) => { const s = (t * (0.5 + 0.3 * h1(i, 51)) + h1(i, 52)) % 1, x = 330 + 420 * h1(i, 53) + wob(t, 0.8, i) * 70, y = 1240 - s * 1050; return `<ellipse cx="${f1(x)}" cy="${f1(y)}" rx="${f1(70 + 170 * s)}" ry="${f1(90 + 190 * s)}" fill="${rg([[0, '#fff', 0.55], [1, '#fff', 0]])}" opacity="${(heat * Math.sin(Math.PI * s)).toFixed(3)}"/>`; }).join('');
  const nose = solid(S([[330, -120], [372, 96], [440, 196], [540, 226], [640, 196], [708, 96], [750, -120]]), lg([k.base, k.lite]), { sh: k.dark, so: 0.5, sw: 60, sb: 22, lo: 0.4 }) + P(circ(452, 168, 44, 24), k.dark, { transform: 'rotate(18 452 168)' }) + P(circ(628, 168, 44, 24), k.dark, { transform: 'rotate(-18 628 168)' });
  const art = bg([k.base, k.lite, k.base, k.deep]) + soft(circ(120, 900, 190, 300), k.blush, 70, 0.4) + soft(circ(960, 900, 190, 300), k.blush, 70, 0.4) + soft(S([[300, 240], [540, 300], [780, 240], [700, 420], [540, 400], [380, 420]]), k.deep, 26, 0.4) + soft(S([[60, 1500], [540, 1690], [1020, 1500], [900, 1800], [540, 1900], [180, 1800]]), k.dark, 46, 0.45)
    + nose + P(hole, lg(['#2A0612', '#5E1023', '#8E2038'])) + clipTo(hole, soft(circ(540, 760, 190, 130), '#14020A', 40, 0.9) + solid(S([[486, 640], [540, 624], [594, 640], [590, 740], [566, 800], [540, 812], [514, 800], [490, 740]]), lg(['#8E2038', '#D4596E']), { so: 0.3, sw: 24, sb: 8 }))
    + clipTo(S(sym([[540, 440], [860, 480], [960, 700], [902, 1010], [540, 1310]], 540)), teeth) + solid(upper, lipFill, lipLook) + solid(lower, lipFill, lipLook)
    + soft(tong, '#4A0A1C', 30, 0.65, { transform: 'translate(0 34)' })
    + solid(tong, lg(['#C6435F', '#EE7486', '#FF9BA3', '#F07F8E']), { sh: '#7A1534', so: 0.5, sx: -30, sy: -34, sw: 84, sb: 30, lo: 0.75, lx: 24, ly: 22, lw: 30, lb: 14, inner: dots + soft(S([[522, 980], [558, 980], [562, 1300], [548, 1580], [532, 1580], [518, 1300]]), '#A42A4C', 14, 0.75) + soft(circ(400, 1300, 60, 190), '#fff', 30, 0.4) + soft(circ(700, 1200, 40, 130), '#fff', 26, 0.3) })
    + bub + steam;
  const z = kf(t, [a - 0.1, 1.28], [a + 0.34, 1.02, 'out3'], [b, 1.16, 'sine']);
  return cam(540 + jit, kf(t, [a, 1120], [b, 1190, 'sine']) - 60, z, wob(t, 0.9, 4) * 1.2, art) + vignette(0.4, '#3A0A12');
}

window.SCENE = (t, T0) => {
  const l = T0.lines, w = (id, i) => w_(l, id, i);
  const cuts = [[w('boil', 5) + 0.38, marsFace], [l.blood.a - 0.16, marsTongue], [l.out.b - 0.06, marsBody], [l.man.a - 0.02, marsLids], [w('leak', 4) + 0.3, marsPort], [w('last', 5) - 0.05, marsLeak], [l.woke.a - 0.12, marsMemory], [l.nobody.a - 0.16, marsWoke], [l.nobody.b + 0.2, marsAlone], [T0.total + 1, marsRover]];
  let s = cuts.find(([b]) => t < b)[1](t, l);
  // what is written: the question, the clock, the last question
  const hook = 1 - tw(t, 2.0, 2.25, 'in2');
  s += op(hook, words('How long would you', 540, 366, 92, { w: 620 }) + words('survive on Mars?', 540, 474, 114, { w: 860 }));
  const ck = w('off', 5), four = w('brain', 0) + 0.02;
  if (t > ck && t < four) s += rise(t, ck, w('boil', 5) + 0.04, clock((t - ck) * 1.15, 540, 400, 170));
  if (t >= four && t < l.out.b) s += rise(t, four, l.out.b - 0.1, clock(14, 540, 420, 170 * (1 + 0.22 * pulse(t, four, 0.5)), { hot: 1 }));
  const again = w('nobody', 5), two = w('nobody', 11);
  if (t > again) s += rise(t, again, l.nobody.b + 0.2, clock(kf(t, [again, 14], [w('nobody', 9), 60, 'in2'], [two, 120, 'lin']), 540, 400, 170 * (1 + 0.2 * pulse(t, two, 0.5)), { hot: tw(t, two, two + 0.1) }));
  s += rise(t, w('leak', 2), w('leak', 4) + 0.3, words('1960s', 540, 330, 170, { w: 860, fill: '#FFEFC9' }));
  s += rise(t, l.ask.a - 0.02, 99, words('Would you still go?', 540, 420, 112, { w: 840 }));
  return s + grain('grain', 0.09, 'overlay');
};
