// parts: mars-body.js, lump-room.js, lump-girl.js, lump.js
// "Why does your throat hurt before you cry?" (Good Message Studio, January 2027): the drawings of lump.js as silent shots, each with its own clock.
// The seconds below take the place of the voice: every drawing of lump.js hangs on the words of a line, so the line gets the moments it needs.
/* eslint-disable no-undef, no-unused-vars */
const quiet = (a, b, at = {}) => ({ a, b, words: [...Array(14)].map((_, i) => ['', at[i] ?? a + (b - a) * i / 14, 0]) });
const THROAT = {
  feels: quiet(2.86, 5.3, { 4: 3.75, 5: 4.05 }), alarm: quiet(0.1, 2.7, { 3: 0.9 }), open: quiet(0.06, 2.1, { 5: 0.6, 8: 1.25 }), swallow: quiet(0.08, 2.1, { 2: 0.3, 3: 0.95, 8: 1.65 }),
  fight: quiet(0.12, 2.1, { 0: 0.14, 1: 0.62, 2: 1.1, 3: 1.58 }), nolump: quiet(0.08, 2.6, { 2: 0.5, 4: 1.15 }), friend: quiet(0.12, 2.9, { 5: 0.5, 6: 0.6, 7: 0.75, 9: 1.6, 12: 2.15 }), stay: quiet(0.1, 9, { 2: 98 }),
};
const shotOf = (next) => ({ ...THROAT, ...next });
function throatHook(t) { return lumpHook(t, THROAT); }                                             // 2.8 s: her face, then down into her throat
function throatOpen(t) { return lumpRoom1(t + 2.8, THROAT); }                                       // 2.6 s: it feels closed, it is open
function throatAlarm(t) { return lumpAlarm(t, shotOf({ open: quiet(2.86, 4) })); }                  // 2.8 s
function throatAir(t) { return lumpOpen(t, shotOf({ swallow: quiet(2.28, 4) })); }                  // 2.2 s
function throatSwallow(t) {                                                                        // 2.2 s: she swallows, then the doors shut. Her face stays low: the words are above
  if (t >= 0.85) return lumpSwallow(t, THROAT);
  const g = Math.sin(tw(t, 0.1, 0.75, 'io2') * Math.PI);
  return cam(540, 975, 1.06 + 0.05 * t, 0.6, nightRoom(t + 5) + G(herFace(t + 5, { lump: 1, gulp: 0.9 * g, face: { open: 0.86 - 0.8 * g, gy: 0.4, m: { w: 44, o: 0, smile: -0.9 } } }), T(540, 1030, 1.12))) + vignette(0.5, '#0A0524');
}
function throatFight(t) { return lumpFight(t, THROAT); }                                            // 2.1 s: OPEN, CLOSE, OPEN, CLOSE
function throatTwo(t) {                                                                            // 2.8 s: no ball at all, two muscles nose to nose
  if (t >= 1.05) return lumpNone(t, shotOf({ tears: quiet(2.9, 4) }));
  const gone = 0.45;
  return cam(540, 975, kf(t, [0, 1.05], [gone, 1.1, 'sine'], [gone + 0.15, 1.06, 'out3']), 0, nightRoom(t + 8) + G(herFace(t + 8, { lump: t < gone ? 1 : 0, face: { open: t < gone ? 0.86 : 1.12, br: t < gone ? 0 : 0.7, m: { w: 44, o: 0, smile: t < gone ? -0.7 : 0.1 } } }), T(540, 1030, 1.12)) + burst(t - gone, 540, 1476, { r0: 50, r1: 330, n: 18, w: 15, c: '#FFD3D8', d: 0.5 })) + vignette(0.5, '#0A0524');
}
function throatFriend(t) { return lumpFriend(t, shotOf({ stay: quiet(3.0, 4) })); }                 // 2.9 s
function throatStay(t) { return lumpStay(t, shotOf({ print: quiet(99, 100) })); }                   // 2.4 s and more
