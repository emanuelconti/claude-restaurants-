// This video will make you yawn. (Good Message Studio)
/* eslint-disable no-undef */
const yw = (l, id, i) => l[id].words[i][1];

function yawnBig(t, l) {                                                      // she starts before the first word is over
  const a = l.dont.a + 0.25, y = Math.max(0.22 * yawnAt(t, 0.35, 1.5), yawnAt(t, a, 3.5)), b = l.jaw.a - 0.08;
  return cam(540, kf(t, [0, 868], [a, 885, 'sine'], [a + 1.9, 1035, 'sine'], [b, 1000, 'sine']), kf(t, [0, 1.04], [a, 1.1, 'sine'], [a + 2.0, 1.52, 'io2'], [b, 1.24, 'io2']), wob(t, 0.4) * 0.8 - 2 * y, bedroom(t) + G(sleepy(t, y, { look: { open: 0.62 } }), T(540, 1010, 1.2))) + vignette(0.5, '#0C0630');
}
function yawnJaw(t, l) {                                                      // she looks at whoever watches
  const a = l.jaw.a - 0.08, b = l.dogs.a - 0.1, know = tw(t, yw(l, 'jaw', 3) - 0.1, yw(l, 'jaw', 3) + 0.2, 'back');
  return cam(540, 765, kf(t, [a, 1.22], [b, 1.3, 'sine']), 2 * know, bedroom(t) + G(sleepy(t, 0, { look: { open: 0.95, smile: 0.2 + 0.7 * know, more: { gx: 0, gy: 0, tilt: 0.9 * know, br: 0.3 + 0.8 * know } } }), T(540, 1010, 1.2))) + vignette(0.5, '#0C0630');
}
function yawnDogs(t, l) {                                                     // one dog, then twenty-nine
  const a = l.dogs.a - 0.1, cut = yw(l, 'dogs', 4) - 0.1, b = l.not.a - 0.08;
  if (t < cut) { const y = yawnAt(t, a + 0.12, 1.5); return cam(540, 870, kf(t, [a, 1.16], [a + 0.3, 1.02, 'out3'], [cut, 1.1, 'sine']), 3 * y, bg(['#FFC46A', '#FF9A5A', '#E8607A']) + [...Array(14)].map((_, i) => { const g = i / 14 * TAU + t * 0.12; return P(poly([[540, 980], [540 + Math.cos(g) * 1700, 980 + Math.sin(g) * 1700], [540 + Math.cos(g + 0.22) * 1700, 980 + Math.sin(g + 0.22) * 1700]]), '#fff', { opacity: 0.12 }); }).join('') + solid(S(sym([[0, 300], [180, 290], [330, 420], [400, 700], [420, 1300, 0]])), lg(['#F2B45C', '#C47A2C']), { sh: '#6E3A10', so: 0.45, sw: 80, sb: 30 }, '').replace(/^/, '<g transform="translate(540 960) scale(1.5)">') + '</g>' + G(dog(t, y), T(540, 960 - 30 * y, 1.75))) + vignette(0.35, '#5A1638'); }
  let s = bg(['#FF9A5A', '#E8607A', '#A8386E']); const coats = [['#FFE0A6', '#F2B45C', '#C47A2C', '#6E3A10'], ['#FFFFFF', '#EFE3D6', '#C9B39C', '#6E5644'], ['#B98A68', '#8A5A3C', '#5A3420', '#2A140C'], ['#8E8A96', '#5F5A6C', '#38344A', '#15121F'], ['#FFD0B0', '#E8956A', '#B8603C', '#5A2412']];
  for (let i = 0; i < 29; i++) { const col = i < 25 ? i % 5 : (i - 25) + 0.5, row = i < 25 ? Math.floor(i / 5) : 5, x = 132 + col * 204, yy = 600 + row * 208, yes = ![3, 6, 11, 14, 17, 20, 24, 27].includes(i), at_ = cut + 0.1 + 0.055 * ((i * 11) % 29), y = yes ? tw(t, at_, at_ + 0.4, 'back') : 0; s += P(circ(x, yy, 96), yes && y > 0.5 ? '#FFE9A8' : '#7A2A5E', { opacity: yes ? 0.95 : 0.5 }) + G(dog(t + i, 0.9 * y, { coat: coats[(i * 3) % 5], dots: 0, open: yes ? 0.8 : 1, tilt: yes ? 0 : 14 * Math.sin(t * 3 + i) }), T(x, yy + 6, 0.31)); }
  return cam(540, 980, kf(t, [cut, 1.16], [cut + 0.35, 1.0, 'out3'], [b, 1.03, 'sine']), 0, s) + vignette(0.35, '#5A1638');
}
// Two people and what goes from one to the other.
function pair(t, o) { const { back, z, cx = 540, left, right, waves } = o; return cam(cx, 960, z, 0, back + left + right + waves) + vignette(0.42, '#0C0630'); }
const STREET = (t, c) => bg(c) + bokeh(t) + P(S([[-300, 1560, 0], [540, 1530], [1400, 1560, 0], [1400, 2500, 0], [-300, 2500, 0]]), '#1A1040', { opacity: 0.35 });
function yawnPairs(t, l) {
  const a = l.not.a - 0.08, s0 = l.stranger.a - 0.08, f0 = l.friend.a - 0.08, b = l.close.a - 0.1;
  if (t < s0) { const y = 0; return cam(540, 1000, kf(t, [a, 1.5], [s0, 1.6, 'sine']), 0, STREET(t, ['#46507E', '#2E3764', '#1C2246']) + G(sleepy(t, y, { look: { open: 0.95, smile: -0.1, more: { gx: kf(t, [a, 0], [a + 0.5, 0], [a + 0.7, -0.9], [a + 1.2, -0.9], [a + 1.4, 0.9]), br: 0.5 } } }), T(540, 1010, 1.2))) + vignette(0.5, '#0A0C28'); }
  if (t < f0) {
    const y = yawnAt(t, s0 + 0.1, 1.9), grey = ['#D9DEE6', '#A3ACBC', '#6C7689', '#2A3040'];
    return pair(t, { back: STREET(t, ['#46507E', '#2E3764', '#1C2246']), z: kf(t, [s0, 1.0], [f0, 1.06, 'sine']), left: G(sleepy(t, y, { c: grey, ink: '#3A3A42', k: SKINS.tan, hair: 'short', iris: '#3A4A5A', look: { open: 0.8 } }), T(236, 1080, 0.74)), right: G(sleepy(t + 3, 0, { look: { open: t > s0 + 1.3 && t < s0 + 1.42 ? 0 : 0.95, smile: 0, more: { gx: -0.85, br: 0.1 } } }), T(850, 1080, 0.74)), waves: wave(t, 380, 860, 1040, 0.6, '#C3CEEA') });
  }
  const y1 = yawnAt(t, f0 + 0.05, 1.7), y2 = yawnAt(t, f0 + 0.75, 2.2);
  return pair(t, { back: dusk(t, { hz: 1180 }), z: kf(t, [f0, 1.0], [b, 1.12, 'sine']), left: G(sleepy(t, y1, { c: CREAM, ink: '#1E1218', k: SKINS.brown, hair: 'long', iris: '#3B2414', look: { open: 0.85, more: { gx: 0.6 } } }), T(286, 1090, 0.8)), right: G(sleepy(t + 3, y2, { look: { open: 0.85, more: { gx: -0.6 } } }), T(800, 1090, 0.8)), waves: y2 < 0.6 ? wave(t * 1.6, 430, 720, 1050, 1, '#FFF3C0') : '' });
}
function yawnRings(t, l) {                                                    // far, near, nearest: the yawn runs inwards
  const a = l.close.a - 0.1, b = l.send.a - 0.1, u = t - a; let s = `<rect x="-900" y="-900" width="2900" height="3800" fill="${rg([[0, '#FF9BB8'], [0.45, '#C7508E'], [1, '#4A1C66']])}"/>`;
  [900, 640, 380].forEach((r, i) => { s += P(circ(540, 960, r), ['#6A2A7C', '#A03C8A', '#E0709E'][i], { opacity: 0.75 }) + L(circ(540, 960, r), '#fff', 6, { opacity: 0.35 }); });
  const go = (r, n, o, q, near) => [...Array(n)].map((_, i) => { const g = (i + o) / n * TAU + 0.05 * t, y = yawnAt(t, a + near + 0.08 * ((i * 5) % n), 2.1); return friendY(540 + Math.cos(g) * r, 960 + Math.sin(g) * r, q, i + n, t, y * (near > 1 ? 0.35 : 1)); }).join('');
  s += go(770, 13, 0.2, 86, 1.3) + go(510, 8, 0.5, 100, 0.75) + go(255, 4, 0.12, 116, 0.25) + glow(540, 960, 260, '#FFF1B8', 0.8) + P(circ(540, 960, 134), '#fff') + clipTo(circ(540, 960, 126), P(circ(540, 960, 126), '#FFD3E0') + G(head(t, { skin: SKINS.fair, ink: AUBURN, hair: 'bun', iris: '#6B4A2A', ...yawnFace(yawnAt(t, a, 1.7)) }), T(540, 990, 0.36)));
  return cam(540, 960, kf(t, [a, 2.3], [a + 0.6, 1.7, 'io2'], [b, 0.86, 'io2']), 5 - 3 * u, s) + vignette(0.4, '#2A0A3E');
}
const friendY = (x, y, r, i, t, q) => { const k = [SKINS.tan, SKINS.brown, SKINS.fair][i % 3], c = ['#3A1E16', '#7E3B2C', '#1E1218', '#D9A45A', '#5A2A6A', '#B2442E'][i % 6]; return G(P(circ(0, 0, 112), '#fff') + P(circ(0, 0, 104), ['#5FD3D8', '#FFB65C', '#FF8FBF', '#9A8CF0', '#7FD69A'][i % 5]) + clipTo(circ(0, 0, 104), G(head(t + i, { skin: k, ink: c, hair: ['short', 'long', 'bun'][(i * 7 + 1) % 3], ...yawnFace(q, { open: 0.9 }) }), T(0, 14, 0.29))), T(x, y, r / 112)); };
function yawnSend(t, l) {                                                     // from her phone to a friend, who yawns back
  const a = l.send.a - 0.1, fly = tw(t, yw(l, 'send', 1) - 0.05, yw(l, 'send', 1) + 0.5, 'io3'), ans = yw(l, 'send', 10) - 0.35, y = yawnAt(t, ans, 1.7), b = l.you.a - 0.08, came = tw(t, ans - 0.25, ans, 'back');
  const video = (x, yy, z) => G(bubbleBox(-150, -190, 300, 380, ['#FFFFFF', '#FFC9DC'], true) + clipTo(box(-126, -166, 252, 332, 32), P(box(-126, -166, 252, 332, 32), lg(['#54398F', '#2B1D5C'])) + G(sleepy(t, 0.55 + 0.45 * Math.sin(t * 2.2)), T(0, -20, 0.36))) + P(circ(92, 132, 25), '#fff', { opacity: 0.92 }) + P(poly([[84, 120], [106, 132], [84, 144]]), PINK), T(x, yy, z));
  const chat = bubbleBox(-206, -380, 260, 92, ['#FFFFFF', '#F3E3EC'], false) + P(box(-176, -346, 200, 22, 11), '#D9B8C8') + video(76, -60, 0.2 + 0.8 * fly) + (came > 0.01 ? G(bubbleBox(-206, 190, 270, 250, ['#FFFFFF', '#F3E3EC'], false) + clipTo(box(-186, 208, 230, 212, 32), P(box(-186, 208, 230, 212, 32), lg(['#C9B6E4', '#8E8FC8'])) + G(sleepy(t, y, { c: CREAM, ink: '#1E1218', k: SKINS.brown, hair: 'long', iris: '#3B2414' }), T(-71, 320, 0.3))), '', { opacity: clamp(came).toFixed(2) }) : [0, 1, 2].map((i) => P(circ(-170 + i * 34, 240 + 9 * Math.sin(t * 9 - i), 11), '#C890AA', { opacity: fly.toFixed(2) })).join(''));
  return cam(540, 960, kf(t, [a, 1.18], [a + 0.5, 1.02, 'out3'], [ans, 1.04, 'sine'], [ans + 0.5, 1.1, 'io2'], [b, 1.13, 'sine']), 0, bg(['#FF8FB4', '#E85A98', '#8E2A7A']) + suds(t, 9, 6) + phone(540, 1200, 1.34, -3 + 1.5 * Math.sin(t * 1.4), chat)) + vignette(0.35, '#4A0A3A');
}
function yawnBack(t, l) {                                                     // she stretches; her back becomes the photo
  const a = l.you.a - 0.08, b = window.TIMES.total, q = tw(t, a + 0.55, b - 0.1, 'io2'), z = kf(t, [a, 0.62], [a + 0.55, 0.6, 'sine'], [b, 1.12, 'io2']);
  return cam(540, kf(t, [a, 760], [a + 0.55, 770, 'sine'], [b, 960, 'io2']), z, 0, `<rect x="-1600" y="-1600" width="4300" height="5200" fill="${lg([[0, '#1488C4'], [0.3, '#1FA6D8'], [0.42, '#5FC9EA'], [0.52, '#BDEBF6']])}"/>` + glow(860, 260, 420, '#FFF6D8', 0.8) + P(S([[-1600, 1180, 0], [100, 1150], [540, 1168], [1000, 1146], [2700, 1180, 0], [2700, 3600, 0], [-1600, 3600, 0]]), lg(['#E9D2B8', '#CBA98C', '#8E6A5A'])) + G(stretch(t, q), T(546, 760, 1.08))) + vignette(0.3, '#1A2A4A');
}
window.SCENE = (t, T0) => {
  const l = T0.lines, cuts = [[l.jaw.a - 0.08, yawnBig], [l.dogs.a - 0.1, yawnJaw], [l.not.a - 0.08, yawnDogs], [l.close.a - 0.1, yawnPairs], [l.send.a - 0.1, yawnRings], [l.you.a - 0.08, yawnSend], [T0.total + 1, yawnBack]];
  let s = cuts.find(([b]) => t < b)[1](t, l, T0);
  return s + grain('grain', 0.08, 'overlay');
};
