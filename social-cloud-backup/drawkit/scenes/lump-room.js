// The control room of a throat: a pipe with two doors, and two small ones who fight over the same lever.
/* eslint-disable no-undef, no-unused-vars */
const BLUE = ['#8FE3FF', '#2FA8F0', '#1560B8', '#0A2F6E'], RED = ['#FFB09C', '#FF5A4E', '#C4233C', '#6E0C2C'];

// A small round one. hands: where its two hands are, from its own middle. mood: strain, proud, panic, calm.
function bean(t, o = {}) {
  const { c = BLUE, lean = 0, hands = [[-90, 30], [90, 30]], mood = 'calm', look = 0, step = 0, seed = 1, band = '#fff' } = o;
  const hard = mood === 'strain' ? 1 : 0, tr = hard ? wob(t, 24, seed) * 3 : 0, sq = 1 + 0.03 * Math.sin(t * 7 + seed);
  const body = S(sym([[0, -128], [66, -118], [104, -52], [110, 30], [80, 102], [0, 120]].map(([x, y]) => [x * sq, y / sq])));
  const arm = ([x, y], s) => L(`M${s * 84} 6Q${(s * 84 + x) / 2 + s * 10} ${(6 + y) / 2 + 34} ${f1(x)} ${f1(y)}`, c[2], 36) + L(`M${s * 84} 6Q${(s * 84 + x) / 2 + s * 10} ${(6 + y) / 2 + 34} ${f1(x)} ${f1(y)}`, c[1], 24) + solid(circ(x, y, 27), lg([c[0], c[1]]), { sh: c[3], so: 0.4, sw: 14, sb: 5, lo: 0.5, lw: 8, lb: 3 });
  const leg = (s) => L(`M${s * 40} 96L${s * 52 + step * s * 10} 166`, c[2], 38) + P(box(s * 52 + step * s * 10 - 36 + s * 8, 150, 72, 34, 17), c[3]);
  const eyes = [-1, 1].map((s) => { const open = mood === 'panic' ? 1.25 : hard ? 0.62 : 1; return P(circ(s * 36, -40, 28, 28 * open), '#fff') + P(circ(s * 36 + look * 11, -38, 13), c[3]) + P(circ(s * 36 + look * 11 - 4, -43, 4), '#fff') + (hard ? L(`M${s * 12} ${-66}L${s * 64} ${-86}`, c[3], 11) : mood === 'panic' ? L(`M${s * 14} -92Q${s * 40} -108 ${s * 62} -88`, c[3], 9) : L(`M${s * 14} -80Q${s * 40} -92 ${s * 62} -78`, c[3], 9)); }).join('');
  const m = hard ? P(box(-34, 14, 68, 34, 13), '#fff') + L('M-12 15V47M12 15V47M-33 31H33', c[3], 5) + L(box(-34, 14, 68, 34, 13), c[3], 7) : mood === 'proud' ? P('M-34 12Q0 66 34 12Z', c[3]) + P('M-24 14H24L20 24H-20Z', '#fff') : mood === 'panic' ? P(circ(0, 32, 22, 26), c[3]) : L('M-24 18Q0 38 24 18', c[3], 9);
  return G(leg(-1) + leg(1) + G(solid(body, lg([c[0], c[1], c[2]]), { sh: c[3], so: 0.45, sx: -18, sy: -20, sw: 50, sb: 18, lo: 0.75, lx: 12, ly: 14, lw: 20, lb: 9, inner: L('M-130 -84Q0 -70 130 -84', band, 24) }) + eyes + m + arm(hands[0], -1) + arm(hands[1], 1)
    + (hard ? [0, 1, 2].map((i) => { const u = (t * 1.6 + i / 3) % 1; return P(circ((i - 1) * 96, -120 - 70 * u, 8 * (1 - u) + 3), '#E8F8FF', { opacity: 1 - u }); }).join('') : ''), `translate(${f1(tr)} 0) rotate(${f1(lean)})`));
}

// lever -1 is open (blue won), 1 is closed. wide opens the pipe even more. drop 0 to 1 is a gulp that falls.
function throatRoom(t, o = {}) {
  const { lever = -1, wide = 0, drop = -1, blue = {}, red = {}, air = 1, alarm = 0, lamp = 0 } = o;
  const w = 210 + 74 * wide, gap = lerp(w + 26, 0, clamp((lever + 1) / 2)), y = 700, a = lever * 34;
  let s = bg(['#B03A74', '#8A2463', '#5C1450', '#360A3A']) + glow(540, 700, 900, '#FF8FA8', 0.35);
  for (let i = 0; i < 26; i++) { const x = 1200 * h1(i, 2) - 60, yy = 1960 * h1(i, 3); s += P(blob(x, yy, 34 + 60 * h1(i, 4), i, 0.2, 8, t * 0.4), i % 2 ? '#C04C82' : '#7A1C58', { opacity: 0.28 }); }
  // the pipe: light from above, rings under the doors
  const px = 540 - w, inside = lg(air > 0.02 ? ['#DDF6FF', '#8FCDF2', '#5E7CC8', '#4B3A8E'] : ['#F3C7D6', '#B9789F', '#6E3F7F', '#43265F']);
  s += P(box(px - 78, -80, 2 * w + 156, 1230, 60), lg(['#FFB3BC', '#E8718F', '#B4416F'], 0, 0, 1, 0)) + soft(box(px, -80, 2 * w, 1230, 40), '#3A0A3A', 26, 0.7) + P(box(px, -80, 2 * w, 1210, 34), inside);
  s += clipTo(box(px, -80, 2 * w, 1210, 34), [...Array(6)].map((_, i) => L(`M${px - 10} ${850 + i * 62}Q540 ${890 + i * 62} ${px + 2 * w + 10} ${850 + i * 62}`, '#fff', 20, { opacity: 0.16 })).join('')
    + (air > 0.02 ? drops(t, 34, 33, (tt, i, p, q, c, d) => { const u = (tt * (0.7 + 0.7 * c) * air + p) % 1, x = 540 + (q - 0.5) * 2 * (w - 30) * (u > 0.55 && gap < 20 ? 0 : 1), y0 = -160 + 1500 * u; if (gap < 40 && y0 > y - 160) return ''; const r = 7 + 9 * d, b = 40 * Math.sin(i + tt * 3); return P(tube([[x, y0], [x + b * 0.5, y0 + 70], [x + b, y0 + 150], [x + b * 0.6, y0 + 230]], [0.5, r, r * 0.8, 0.5]), '#fff', { opacity: (0.75 * Math.sin(Math.PI * u) * Math.min(1, air)).toFixed(3) }); }) : ''));
  for (let i = 0; i < 5; i++) s += [-1, 1].map((k) => solid(box(540 + k * (w + 39) - 47, 846 + i * 62, 94, 40, 20), lg(['#FFF1F1', '#F0A9BC']), { sh: '#8A2463', so: 0.4, sw: 14, sb: 6, lo: 0.5, lw: 8, lb: 4 })).join('');
  if (drop >= 0) { const dy = kf(drop, [0, -160], [0.62, y - 150, 'in2'], [0.7, y - 118, 'out2'], [1, y - 128]), q = drop > 0.6 ? 1 + 0.22 * Math.exp(-(drop - 0.62) * 16) * Math.cos((drop - 0.62) * 60) : 1; s += G(solid(S([[0, -150 * (drop < 0.6 ? 1.15 : 0.9)], [62, -48], [92, 26], [62, 88], [0, 106], [-62, 88], [-92, 26], [-62, -48]]), lg(['#E9FBFF', '#8ADCFF', '#3BA4EA']), { sh: '#125A9E', so: 0.4, sw: 40, sb: 14, lo: 0.95 }) + P(circ(-34, 20, 15, 26), '#fff', { opacity: 0.9 }), T(540, dy, 1.05 * q, 0, 1.05 / q)); }
  const pane = (k) => { const x = 540 + k * gap; return G(solid(S([[0, -66, 0.5], [k * 300, -76, 0.4], [k * 300, 76, 0.4], [0, 66, 0.5], [k * -14, 0]]), lg(['#FFFFFF', '#FFE3E3', '#F3A9B9']), { sh: '#8A2463', so: 0.4, sx: -8 * k, sy: -18, sw: 40, sb: 14, lo: 0.9 }) + L(`M${k * 26} -30V30`, '#E58BA2', 13), T(x, y)); };
  s += clipTo(box(px - 78, y - 130, 2 * w + 156, 260, 10), pane(-1) + pane(1));
  s += [-1, 1].map((k) => solid(box(540 + k * (w + 39) - 58, y - 108, 116, 216, 30), lg(['#FF9FB2', '#D9507A', '#9C2C62']), { sh: '#4A0A3A', so: 0.45, sw: 40, sb: 14, lo: 0.6 }) + glow(540 + k * (w + 39), y - 66, 46, lever < 0 ? '#5FE9FF' : '#FF6A4A', 0.9) + P(circ(540 + k * (w + 39), y - 66, 14), lever < 0 ? '#D6FAFF' : '#FFD3C4')).join('');
  // the floor, the lever, the two
  s += solid(S([[-200, 1620, 0], [200, 1590], [540, 1600], [880, 1590], [1280, 1620, 0], [1280, 2400, 0], [-200, 2400, 0]]), lg(['#D9507A', '#8A2463', '#4A0A3A']), { so: 0.3, sw: 60, sb: 22, lo: 0.5 });
  const hx = 540 + Math.sin(a / 57.3) * 400, hy = 1660 - Math.cos(a / 57.3) * 400;
  s += soft(circ(540, 1700, 190, 34), '#2A0524', 14, 0.6) + L(`M540 1660L${f1(hx)} ${f1(hy)}`, '#4A3A66', 46) + L(`M540 1660L${f1(hx)} ${f1(hy)}`, '#C9C4DE', 30) + L(`M534 1650L${f1(hx - 7)} ${f1(hy)}`, '#fff', 8, { opacity: 0.8 });
  s += solid(S([[-120, 0, 0.3], [-96, -76], [0, -112], [96, -76], [120, 0, 0.3]]), lg(['#8C84AE', '#3A2E5C']), { so: 0.4, sw: 30, sb: 10, lo: 0.6, lw: 14, lb: 6, inner: '' }).replace('<path', '<path transform="translate(0 0)"').replace(/^/, '<g transform="translate(540 1710)">') + '</g>';
  const bx = 540 - 296 + lever * 48, rx = 540 + 296 + lever * 48, by = 1530;
  s += soft(circ(bx, by + 186, 120, 22), '#2A0524', 12, 0.6) + soft(circ(rx, by + 186, 120, 22), '#2A0524', 12, 0.6);
  s += G(bean(t, { c: BLUE, seed: 3, look: 0.6, lean: -9 + lever * 7, hands: [[hx - bx - 34, hy - by + 34], [hx - bx + 8, hy - by - 6]], ...blue }), T(bx, by, 1.12)) + G(bean(t, { c: RED, seed: 8, look: -0.6, lean: 9 + lever * 7, hands: [[hx - rx - 8, hy - by - 6], [hx - rx + 34, hy - by + 34]], ...red }), T(rx, by, 1.12));
  s += solid(circ(hx, hy, 58), lg(lever < 0 ? ['#D6FAFF', '#38C6FF', '#1674C9'] : ['#FFE1D6', '#FF6A4A', '#C4233C']), { so: 0.4, sw: 26, sb: 9, lo: 0.9, lw: 14, lb: 6 });
  if (alarm) s += `<rect width="${W}" height="${H}" fill="${rg([[0, '#FF2A2A', 0.05], [1, '#FF1F2F', 0.75]], 0.5, 0.4, 0.8)}" opacity="${(alarm * (0.5 + 0.5 * Math.sin(t * 15))).toFixed(3)}"/>`;
  return s;
}
