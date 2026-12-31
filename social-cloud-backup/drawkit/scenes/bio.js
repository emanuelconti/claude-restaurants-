// The last picture of every SocialPerks Reel: where to go. Our profile, a finger on the link in the bio. (owner, 30 December 2026: "che vada in bio e inizino a usarlo")
/* eslint-disable no-undef, no-unused-vars */
const SPMARK = (s) => {                                                        // our own mark (public/brand/socialperks-mark.svg)
  const g = lg([[0, '#ff167b'], [0.48, '#e81aab'], [1, '#6214d8']], 5, 58, 121, 66, true);
  return G(P('M40.5 26.75H65.9c.8 0 1.2.7.8 1.4l-8 12c-.8 1.2-1.7 1.8-3.3 1.8H40.5c-8.2 0-10.9 5.5-10.9 7s2.7 6 10.9 6H50c10.7 0 16.8 6.2 16.8 14.5v9.7c0 9.2-7.8 15.6-19.3 15.6H21.5c-.9 0-1.2-.6-.8-1.3l8-11.9c.7-1.2 1.8-1.6 3.1-1.6H47c8.8 0 8.8-12.4 0-12.4H40.5c-13.3 0-21-8.7-21-20.1s7.7-20.8 21-20.8Z', g)
    + P('M75 26.75h12.5c13.3 0 21.3 8.9 21.3 21s-8 21.2-21.3 21.2H84c-5.4 0-10.1 2.2-14.1 7.7-.5.7-1.2.3-1.2-.4V55.7c0-.7.4-.9 1-.9h17.8c9 0 9-13.8 0-13.8H66.2c-.7 0-.9-.7-.5-1.3l7.4-11.6c.5-.9 1-1.35 1.9-1.35Z', g)
    + P('M83.5 71.8c6.5 0 11.2 4.9 11.2 11.7S90 94.7 83.5 94.7h-2.3c-1 0-1.4.3-2.2 1l-5.7 5.3c-.5.5-1 .2-1-.5V83.5c0-6.8 4.6-11.7 11.2-11.7Z', g)
    + P('M83.5 80.4c-3.9-4.1-9.2-.3-5.7 4.5l5.7 5 5.7-5c3.5-4.8-1.8-8.6-5.7-4.5Z', '#fff'), `scale(${s}) translate(-64 -62)`);
};
const pointing = (skin = ['#F6BE96', '#E39A6E', '#B9683F']) => {               // a hand whose fingertip is at 0 0
  const f = (d, o = {}) => solid(d, lg(skin, 0, 0, 0.6, 1), { sh: '#7A3412', so: 0.42, sx: -14, sy: -12, sw: 38, sb: 14, li: '#FFE9D6', lo: 0.55, lx: 9, ly: 10, lw: 16, lb: 8, ...o });
  return f(limb(250, 520, 118, 420, 1000, 150)) + f(blob(228, 410, 158, 3, 0.04, 10, 0)) + f(limb(20, 372, 46, 150, 500, 74))
    + f(limb(332, 236, 47, 330, 372, 58)) + f(limb(258, 196, 50, 262, 350, 60)) + f(limb(180, 178, 52, 190, 350, 62))
    + f(limb(6, 14, 42, 104, 330, 62)) + P(S([[-22, 0], [2, -20], [26, -6], [30, 26], [8, 34], [-14, 26]]), '#FFDCCB', { opacity: 0.85 })
    + [[332, 236], [258, 196], [180, 178]].map(([x, y]) => L(`M${x - 26} ${y + 74}q26 14 54 2`, '#9A4E28', 6, { opacity: 0.35 })).join('');
};
function bioTap(t) {
  const beat = (t - 0.62) % 1.05, on = t > 0.62 ? pulse(t, 0.62 + 1.05 * Math.floor((t - 0.62) / 1.05), 0.34) : 0;
  const come = tw(t, 0.08, 0.5, 'out3'), lift = t < 0.62 ? 1 - tw(t, 0.46, 0.62, 'in2') : 1 - Math.max(on > 0.5 ? 1 : 0, 1 - tw(beat, 0.12, 0.42, 'io2') + tw(beat, 0.86, 1.05, 'in2'));
  const up = clamp(lift), ring = t > 0.62 ? clamp(beat / 0.55) : 0;
  const pill = P(box(270, 166, 540, 100, 34), '#161B27') + L(box(300, 206, 24, 20, 5), '#AEB6C6', 4) + L('M305 206v-7a7 7 0 0 1 14 0v7', '#AEB6C6', 4) + words('trysocialperks.com', 562, 230, 42, { w: 500, fill: '#E8ECF4', sd: 0 });
  const card = soft(box(48, 590, 984, 800, 60), '#000', 40, 0.55) + P(box(36, 564, 1008, 820, 56), '#FCFBF7')
    + P(circ(232, 778, 134), '#fff') + L(circ(232, 778, 134), '#E4E0D8', 5) + G(SPMARK(1.94), 'translate(232 778)')
    + words('trysocialperks', 408, 768, 72, { w: 750, fill: '#0B0D14', anchor: 'start', sd: 0 }) + words('SocialPerks', 408, 844, 52, { w: 450, fill: '#6A6E7B', anchor: 'start', sd: 0 });
  const row = G(P(box(-448, -100, 896, 200, 52), mix('#EDEBFF', '#CFC7FF', on)) + (on ? L(box(-448, -100, 896, 200, 52), '#6214D8', 6, { opacity: on.toFixed(2) }) : '')
    + G(L('M-14 10l-22 22a26 26 0 0 0 37 37l26 -26', '#3A22C8', 12) + L('M14 -10l22 -22a26 26 0 0 0 -37 -37l-26 26', '#3A22C8', 12) + L('M-14 14l28 -28', '#3A22C8', 12), 'translate(-372 0) scale(.86)')
    + words('trysocialperks.com', 46, 26, 78, { w: 700, fill: '#2B16B8', sd: 0 }), T(540, 1106, 1 - 0.035 * on));
  const hint = words('Write your empty hour.', 104, 1300, 48, { w: 500, fill: '#6A6E7B', anchor: 'start', sd: 0 });
  const wave = ring > 0 && ring < 1 ? L(circ(700, 1116, 40 + 190 * ring), '#6214D8', 14 * (1 - ring) + 2, { opacity: (0.7 * (1 - ring)).toFixed(3) }) : '';
  const fx = lerp(1180, 700, come) + 54 * up, fy = lerp(2100, 1116, come) + 78 * up;
  return bg(['#04070E', '#070B16', '#04070E']) + glow(540, 1000, 900, '#5A2BD8', 0.34) + pill + words('Link in bio.', 540, 414, 104, { w: 700, fill: '#fff', sd: 0 }) + card + row + hint + wave
    + G(soft(limb(60, 120, 60, 330, 640, 150), '#1a0a2e', 34, 0.34), T(fx + 30 + 40 * up, fy + 40 + 40 * up)) + G(pointing(), T(fx, fy, 0.92, -8));
}
// The last picture since 31 December 2026 (owner: the films must bring people who buy): what it costs and when, then where to go. The sentence is the one of the first screen of the site.
function bioPay(t) {
  const beat = (t - 1.02) % 1.05, on = t > 1.02 ? pulse(t, 1.02 + 1.05 * Math.floor((t - 1.02) / 1.05), 0.34) : 0;
  const come = tw(t, 0.42, 0.9, 'out3'), lift = t < 1.02 ? 1 - tw(t, 0.86, 1.02, 'in2') : 1 - Math.max(on > 0.5 ? 1 : 0, 1 - tw(beat, 0.12, 0.42, 'io2') + tw(beat, 0.86, 1.05, 'in2'));
  const up = clamp(lift), ring = t > 1.02 ? clamp(beat / 0.55) : 0;
  const line = (s, y, w, at) => words(s, 540, y + 26 * (1 - tw(t, at, at + 0.3, 'out3')), 92, { w, fill: '#fff', sd: 0, fo: +tw(t, at, at + 0.22, 'out2').toFixed(3) });
  const say = line('You only pay after', 282, 450, -0.1) + line('a new client has come', 394, 450, -0.04) + line('and paid you.', 506, 800, 0.04);
  const card = soft(box(48, 646, 984, 760, 60), '#000', 40, 0.55) + P(box(36, 620, 1008, 776, 56), '#FCFBF7')
    + P(circ(232, 834, 134), '#fff') + L(circ(232, 834, 134), '#E4E0D8', 5) + G(SPMARK(1.94), 'translate(232 834)')
    + words('trysocialperks', 408, 824, 72, { w: 750, fill: '#0B0D14', anchor: 'start', sd: 0 }) + words('SocialPerks', 408, 900, 52, { w: 450, fill: '#6A6E7B', anchor: 'start', sd: 0 });
  const row = G(P(box(-448, -100, 896, 200, 52), mix('#EDEBFF', '#CFC7FF', on)) + (on ? L(box(-448, -100, 896, 200, 52), '#6214D8', 6, { opacity: on.toFixed(2) }) : '')
    + G(L('M-14 10l-22 22a26 26 0 0 0 37 37l26 -26', '#3A22C8', 12) + L('M14 -10l22 -22a26 26 0 0 0 -37 -37l-26 26', '#3A22C8', 12) + L('M-14 14l28 -28', '#3A22C8', 12), 'translate(-372 0) scale(.86)')
    + words('trysocialperks.com', 46, 26, 78, { w: 700, fill: '#2B16B8', sd: 0 }), T(540, 1140, 1 - 0.035 * on));
  const hint = words('Link in bio.', 104, 1330, 58, { w: 700, fill: '#0B0D14', anchor: 'start', sd: 0 });
  const wave = ring > 0 && ring < 1 ? L(circ(700, 1150, 40 + 190 * ring), '#6214D8', 14 * (1 - ring) + 2, { opacity: (0.7 * (1 - ring)).toFixed(3) }) : '';
  const fx = lerp(1180, 700, come) + 54 * up, fy = lerp(2100, 1150, come) + 78 * up;
  return bg(['#04070E', '#070B16', '#04070E']) + glow(540, 1000, 900, '#5A2BD8', 0.34) + say + card + row + hint + wave
    + G(soft(limb(60, 120, 60, 330, 640, 150), '#1a0a2e', 34, 0.34), T(fx + 30 + 40 * up, fy + 40 + 40 * up)) + G(pointing(), T(fx, fy, 0.92, -8));
}
