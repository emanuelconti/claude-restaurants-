// Places of hospitality and the people in them, for SocialPerks. Loaded by clips.py before every scene, after cast.js.
// Everything is drawn around (0, 0) unless it says otherwise: place it with G(..., T(x, y, scale, turn)).
/* eslint-disable no-undef, no-unused-vars */
const BRASS = ['#FFF4C9', '#F2C65F', '#B87C1F', '#5A3407'], STEEL = ['#FFFFFF', '#D8DDE8', '#98A0B5', '#3B415A'], WALNUT = ['#C98A5A', '#8E5330', '#5C3019', '#2C1409'];
const metal = (d, c = BRASS, o = {}) => solid(d, lg([c[0], c[1], c[2]], 0, 0, 0.35, 1), { sh: c[3], so: 0.45, sx: -16, sy: -18, sw: 46, sb: 16, lo: 0.85, lw: 18, lb: 8, ...o });
const METALSKIN = { base: '#E4B24C', lite: '#FFE9A6', deep: '#9A6414', dark: '#5A3407', lip: '#B5452F', blush: '#FF8A5A' };

// A round button of a lift. eyes 0 to 1 opens two eyes on it (gx, gy: where they look), lit lights its ring, face draws a small mouth (smile -1 to 1).
function liftButton(t, label, o = {}) {
  const { r = 200, lit = 0, eyes = 0, gx = 0, gy = 0, smile = 0, size = 1, dark = '#4A2C08', mouthOn = 0, sweat = 0, blink = 0, c = ['#FFFEF6', '#F6E7C4', '#D9B77A'], fill } = o;
  const face = eyes > 0.02 ? [-1, 1].map((s) => eye(s * r * 0.34, -r * 0.42, { open: eyes * (1 - blink), gx, gy, r: r * 0.24, iris: '#7A4A12', side: s, skin: { ...METALSKIN, deep: '#C79A54' } })).join('') : '';
  const y = eyes > 0.02 ? lerp(r * 0.2, r * 0.42, eyes) : r * 0.2;
  return soft(circ(8, r * 0.16, r * 1.16), '#1a0a06', 22, 0.45) + metal(circ(0, 0, r * 1.14)) + (lit ? glow(0, 0, r * 1.9, '#FFC247', 0.75 * lit) + L(circ(0, 0, r * 1.02), mix('#C98A2A', '#FFF1B0', lit), r * 0.09) : P(circ(0, 0, r * 1.0), '#6B3F0C'))
    + solid(circ(0, 0, r * 0.94), rg([[0, c[0]], [0.65, c[1]], [1, c[2]]], 0.4, 0.34, 0.72), { sh: '#7A4A12', so: 0.35, sw: r * 0.3, sb: r * 0.1, lo: 0.8, lw: r * 0.1, lb: r * 0.05 })
    + words(label, 0, y + (eyes > 0.02 ? r * 0.18 : r * 0.14), r * (label.length > 2 ? 0.5 : 0.82) * (eyes > 0.02 ? lerp(1, 0.7, eyes) : 1) * size, { w: 800, fill: fill || dark, sd: 0 }) + face
    + (mouthOn ? L(`M${-r * 0.2} ${r * 0.72 - smile * r * 0.05}Q0 ${r * 0.72 + smile * r * 0.13} ${r * 0.2} ${r * 0.72 - smile * r * 0.05}`, dark, r * 0.055) : '')
    + (sweat ? [0, 1].map((i) => { const u = (t * 0.8 + i * 0.5) % 1; return P(`M${(i ? 0.72 : -0.78) * r} ${-r * 0.5 + u * r * 0.6}q${r * 0.09} ${r * 0.15} 0 ${r * 0.22}q${-r * 0.09} ${-r * 0.07} 0 ${-r * 0.22}Z`, '#BFEFFF', { opacity: (sweat * (1 - u)).toFixed(2) }); }).join('') : '');
}

// The brass plate the buttons sit on, filling the picture: screws in the corners, brushed by hand.
function brassWall(t, o = {}) {
  const { c = ['#E9BE62', '#C08A33', '#8E5C18'], seed = 2 } = o;
  let s = bg(c, 0, 0, 0.6, 1);
  for (let i = 0; i < 70; i++) { const y = 1960 * h1(i, seed) - 20; s += P(box(-60, y, 1200, 2 + 5 * h1(i, seed + 1)), h1(i, seed + 2) > 0.5 ? '#FFF0BE' : '#6B400C', { opacity: (0.05 + 0.1 * h1(i, seed + 3)).toFixed(3) }); }
  return s + glow(300, 260, 900, '#FFF3C4', 0.55);
}

// A lift with its doors shut (open 0) or drawn aside (open 1), in a wall. inside is what one sees behind them.
function liftDoors(t, o = {}) {
  const { open = 0, x = 540, y = 620, w = 760, h = 1500, inside = '', c = ['#F7DFA0', '#D9A94A', '#9C6A1E'], on = '' } = o;
  const leaf = (s) => { const a = s < 0 ? x - w / 2 - (w / 2) * open : x + (w / 2) * open; return P(box(a, y, w / 2, h), lg([c[0], c[1], c[2], c[1]], s < 0 ? 0 : 1, 0, s < 0 ? 1 : 0, 0.5)) + [0.2, 0.5, 0.8].map((q) => P(box(a + w / 2 * q - 3, y, 6, h), '#7A4A10', { opacity: 0.16 })).join('') + soft(box(s < 0 ? a + w / 2 - 26 : a, y, 26, h), '#3A1F04', 9, 0.4); };
  const d = box(x - w / 2, y, w, h, 6);
  return P(box(x - w / 2 - 56, y - 56, w + 112, h + 120, 26), lg(['#FFF1BE', '#C58D34', '#7A4A10'], 0, 0, 1, 0.6)) + soft(box(x - w / 2 - 6, y - 6, w + 12, h + 12, 12), '#2A1203', 12, 0.7)
    + clipTo(d, P(d, lg(['#5A3A66', '#2B1838'])) + inside + leaf(-1) + leaf(1) + (open < 0.02 ? L(`M${x} ${y}V${y + h}`, '#4A2A08', 9) + L(`M${x + 6} ${y}V${y + h}`, '#FFF1BE', 3, { opacity: 0.6 }) : '') + on);
}

// Shoulders and chest in a shirt, to go under a head at the same place. c: its colour. wide: 1 is a normal pair of shoulders.
function shirt(c = '#2F7DD1', o = {}) {
  const { wide = 1, collar = 1, tie = null, open = 0, skin = SKINS.tan, low = 1500 } = o, q = [mix(c, '#ffffff', 0.32), c, mix(c, '#05030f', 0.38)];
  const body = S(sym([[0, 392, 0.4], [118 * wide, 372], [270 * wide, 418], [404 * wide, 512], [470 * wide, 720], [500 * wide, low, 0]]));
  return solid(body, lg(q), { sh: mix(c, '#05030f', 0.7), so: 0.42, sw: 78, sb: 28, lo: 0.55, lw: 24, lb: 11, inner: L(`M${-330 * wide} 640Q${-300 * wide} 800 ${-318 * wide} ${low}M${330 * wide} 640Q${300 * wide} 800 ${318 * wide} ${low}`, mix(c, '#05030f', 0.5), 9, { opacity: 0.4 }) })
    + (open ? P(S([[-96, 384, 0.3], [0, 560, 0.3], [96, 384, 0.3], [0, 420]]), lg([skin.deep, skin.base])) : '')
    + (collar ? [-1, 1].map((s) => solid(S([[s * 8, 470, 0.2], [s * 52, 384, 0.4], [s * 140, 366, 0.4], [s * 150, 440, 0.4], [s * 74, 520, 0.2]]), lg([mix(c, '#ffffff', 0.5), mix(c, '#ffffff', 0.12)]), { sh: mix(c, '#05030f', 0.6), so: 0.35, sw: 22, sb: 8, lo: 0.6, lw: 10, lb: 4 })).join('') : '')
    + (tie ? solid(S([[-34, 452, 0.3], [34, 452, 0.3], [24, 510, 0.3], [58, 820, 0.4], [0, 900, 0.2], [-58, 820, 0.4], [-24, 510, 0.3]]), lg([mix(tie, '#ffffff', 0.3), tie, mix(tie, '#05030f', 0.3)]), { so: 0.35, sw: 24, sb: 8, lo: 0.5, lw: 10, lb: 4 }) : '');
}
// Somebody from the front, chest up: a head (every option of head()) on a shirt.
const person = (t, o = {}) => { const { c, wide, collar, tie, open: openShirt, face = {}, low } = o; return shirt(c, { wide, collar, tie, low, skin: face.skin || SKINS.tan }) + head(t, face); };

// A bed seen from its foot: pillow, somebody under the blanket up to the chin (pull 0) or the nose (pull 1).
function inBed(t, o = {}) {
  const { face = {}, pull = 0, blanket = ['#FFFFFF', '#E8ECF8', '#AEB8D8'], shade = '#2A3568', shake = 0 } = o, tr = shake * wob(t, 26, 3) * 9, top = lerp(300, 118, pull);
  const pillow = solid(S(sym([[0, -300], [300, -318], [470, -250], [500, 30], [440, 250], [0, 280]])), lg(['#FFFFFF', '#EEF1FA', '#C3CBE4']), { sh: shade, so: 0.4, sw: 80, sb: 30, lo: 0.8 });
  const cover = solid(S([[-900, top + 130, 0.4], [-420, top + 30], [-160, top - 6], [0, top + 6], [160, top - 6], [420, top + 30], [900, top + 130, 0.4], [1000, 1500, 0], [-1000, 1500, 0]]), lg(blanket), { sh: shade, so: 0.42, sx: -10, sy: -34, sw: 90, sb: 32, lo: 1, lw: 26, lb: 9,
    inner: [-3, -2, -1, 0, 1, 2, 3].map((i) => L(`M${i * 96} ${top + 40}Q${i * 150 + 20} ${top + 420} ${i * 260} ${top + 1100}`, shade, 16, { opacity: 0.12 })).join('') });
  const hands = [-1, 1].map((s) => G([0, 1, 2, 3].map((i) => solid(limb(s * (i * 40 - 60), -22, 25, s * (i * 40 - 62), 44, 22), lg([(face.skin || SKINS.tan).lite, (face.skin || SKINS.tan).base]), { sh: (face.skin || SKINS.tan).dark, so: 0.4, sw: 16, sb: 6, lo: 0.5, lw: 8, lb: 4 })).join(''), T(s * 250 + tr, top + 6, 1))).join('');
  return pillow + G(head(t, { neck: 0, ...face }), `translate(${f1(tr * 0.6)} 0)`) + cover + hands;
}

// Night outside a window, or day: x, y its middle.
function windowView(t, o = {}) {
  const { x = 540, y = 500, w = 520, h = 620, day = 0, inside = '' } = o, d = box(x - w / 2, y - h / 2, w, h, 20);
  const sky = P(d, lg([mix('#0C1440', '#4FB4F2', day), mix('#2A2F78', '#A9E2FF', day), mix('#5A4AA0', '#FFF0C9', day)]));
  const stars = op(1 - day, [...Array(26)].map((_, i) => P(circ(x - w / 2 + w * h1(i, 1), y - h / 2 + h * 0.7 * h1(i, 2), 2 + 4 * h1(i, 3)), '#fff', { opacity: (0.4 + 0.5 * Math.abs(Math.sin(t * 2 + i))).toFixed(2) })).join('') + glow(x + w * 0.24, y - h * 0.24, 150, '#FFF6D8', 0.7) + P(circ(x + w * 0.24, y - h * 0.24, 54), '#FFF8E2') + P(circ(x + w * 0.24 - 18, y - h * 0.24 - 12, 50), mix('#1A2258', '#1A2258', 0)));
  const sun = op(day, glow(x + w * 0.2, y - h * 0.2, 260, '#FFF3B8', 0.95) + P(circ(x + w * 0.2, y - h * 0.2, 58), '#FFFBE6'));
  const sea = P(box(x - w / 2, y + h * 0.16, w, h * 0.4), lg([mix('#1B2A66', '#2FA6DC', day), mix('#0E1A48', '#1577B4', day)])) + [0, 1, 2, 3].map((i) => L(`M${x - w / 2 + 40 + i * 30} ${y + h * 0.22 + i * 34}h${120 + 60 * i}`, '#fff', 5, { opacity: 0.35 })).join('');
  return P(box(x - w / 2 - 34, y - h / 2 - 34, w + 68, h + 68, 30), lg(['#FFFFFF', '#D9D4E4'])) + clipTo(d, sky + stars + sun + sea + inside) + L(`M${x} ${y - h / 2}V${y + h / 2}M${x - w / 2} ${y - h * 0.06}H${x + w / 2}`, '#F6F3FA', 20) + solid(box(x - w / 2 - 60, y + h / 2 + 26, w + 120, 44, 16), lg(['#FFFFFF', '#CFC8DE']), { so: 0.3, sw: 20, sb: 8 });
}

// A black cat that sits and stares (calm 0) or sleeps (calm 1).
function cat(t, o = {}) {
  const { calm = 0, look = 0 } = o, tail = 30 * Math.sin(t * 2.4), c = ['#4A4668', '#262340', '#0E0C1E'];
  const eyes = calm > 0.5 ? [-1, 1].map((s) => L(`M${s * 50 - 24} -196q24 20 48 0`, '#C9C4F0', 8)).join('') : [-1, 1].map((s) => glow(s * 50, -200, 60, '#E9FF5A', 0.6) + P(circ(s * 50, -200, 31, 34), '#E6F84A') + P(circ(s * 50 + look * 9, -200, 7, 27), '#0A0818')).join('');
  return L(S([[110, 130], [220, 120], [260, 20 + tail * 0.4], [210 + tail, -70]], false), c[1], 40) + solid(S(sym([[0, -110], [100, -80], [150, 60], [140, 170], [0, 186]])), lg(c), { li: '#9A93E0', lo: 0.55, so: 0.4 })
    + solid(S([[-120, -330, 0.2], [-60, -300], [60, -300], [120, -330, 0.2], [132, -210], [84, -120], [0, -100], [-84, -120], [-132, -210]]), lg(c), { li: '#9A93E0', lo: 0.6, so: 0.4 }) + eyes + P(S([[-13, -166], [13, -166], [0, -150]]), '#F08FA8') + [-1, 1].map((s) => L(`M${s * 34} -152l${s * 90} -10M${s * 34} -144l${s * 90} 12`, '#C9C4F0', 4, { opacity: 0.7 })).join('');
}

// A cobweb in a corner: x, y the corner, s its size, turn 0 to 3 which corner.
const cobweb = (x, y, s = 300, turn = 0, o = 0.7) => { const rays = [0, 1, 2, 3, 4].map((i) => i * 22.5 / 57.3), sx = turn === 1 || turn === 2 ? -1 : 1, sy = turn >= 2 ? -1 : 1; return G(rays.map((a) => L(`M0 0L${f1(Math.cos(a) * s)} ${f1(Math.sin(a) * s)}`, '#fff', 4)).join('') + [0.28, 0.5, 0.74, 0.96].map((q) => L(rays.map((a, i) => (i ? `Q${f1(Math.cos(a - 0.196) * s * q * 0.86)} ${f1(Math.sin(a - 0.196) * s * q * 0.86)} ` : 'M') + `${f1(Math.cos(a) * s * q)} ${f1(Math.sin(a) * s * q)}`).join(''), '#fff', 3.5)).join(''), `translate(${x} ${y}) scale(${sx} ${sy})`, { opacity: o }); };
// Letters z that rise from somebody asleep.
const zzz = (t, x, y, k = 1) => [0, 1, 2].map((i) => { const u = (t * 0.42 + i / 3) % 1; return G(`<text x="0" y="0" font-family="IT" font-weight="900" font-size="${f1((60 + 70 * u) * k)}" fill="#fff" opacity="${(Math.sin(Math.PI * u)).toFixed(2)}">z</text>`, T(x + (80 * u + 16 * Math.sin(t * 2 + i)) * k, y - 260 * u * k, 1, -8)); }).join('');
