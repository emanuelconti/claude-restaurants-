// parts: mars-body.js, lump-room.js, lump-girl.js, wash-salon.js, wash-shots.js
// "Why do hair washes feel so good?" (SocialPerks, January 2027): the drawings of wash-shots.js as silent shots, each with its own clock (see throat.js).
/* eslint-disable no-undef, no-unused-vars */
const still = (a, b, at = {}) => ({ a, b, words: [...Array(18)].map((_, i) => ['', at[i] ?? a + (b - a) * i / 18, 0]) });
const WASH = {
  not: still(0.06, 2.4, { 3: 0.72, 4: 1.3 }), nerve: still(0.08, 3, { 7: 0.5, 12: 2.2 }), fast: still(0.06, 1.4), slow: still(1.6, 3), right: still(0.06, 2.4, { 0: 90, 6: 1.0, 7: 91 }), hand: still(0.08, 2),
  brain: still(0.1, 2.6, { 11: 0.7, 17: 1.25 }), strange: still(0.12, 2.6, { 4: 0.35, 11: 1.35 }), need: still(0.1, 2.2), salon: still(0.1, 2.4, { 11: 95 }), team: still(97, 98),
};
const clockOf = (next) => ({ ...WASH, ...next });
function bathHook(t) { return washHook(t, clockOf({ not: still(2.9, 5) })); }                        // 2.8 s: foam, hands, bliss
function bathNot(t) { return washNot(t, clockOf({ nerve: still(2.5, 5) }), 0.2); }                        // 2.4 s: not the water, not the shampoo
function bathNerve(t) { return washNerve(t, clockOf({ fast: still(3.0, 5) })); }                     // 2.9 s: the nerve that sleeps
function bathFast(t) { return washSpeed(t, clockOf({ slow: still(1.66, 3), right: still(9, 10), hand: still(12, 13) })); }      // 1.6 s: too fast
function bathRight(t) { return washSpeed(t, clockOf({ fast: still(-9, -8), slow: still(-5, -4), hand: still(2.6, 4) })); }       // 2.5 s: the speed of a hand, and it wakes
function bathHair(t) { return washHair(t, clockOf({ brain: still(2.3, 4) })); }                      // 2.2 s
function bathBrain(t) { return washBrain(t, clockOf({ strange: still(2.8, 5) })); }                  // 2.7 s
function bathSelf(t) { return washSelf(t, clockOf({ need: still(2.8, 5) }), 200); }                       // 2.7 s: alone, the light goes out
function bathTwo(t) { return washNeed(t, clockOf({ salon: still(2.4, 5) }), 210); }                       // 2.3 s: two other hands
function bathSalon(t) {                                                                              // 2.8 s: whose hands they are, a little lower than in the first film: the words are above her face
  return cam(540, 785, kf(t, [0, 1.16], [0.7, 1.0, 'io3'], [2.8, 1.05, 'sine']), 0, salonRoom(t) + G(dresser(t), T(540, 590, 0.86)) + G(client(t, {}), T(540, 1330, 0.82)) + [-1, 1].map((s) => arm3(t, [[540 + s * 292, 1010], [540 + s * 420, 1230], [540 + s * 214, 1150]], { sleeve: UNIF, side: s, ph: s * 1.2, turn: s * 16, z: 0.72, r: [78, 62, 42] })).join('') + suds(t, 9, 13)) + vignette(0.35, '#4A0A3A');
}
function bathTell(t) {                                                                               // 3 s: and she tells everybody
  return crowd(t, WASH, 0.2, 3.2) + `<rect width="${W}" height="${H}" fill="${lg([[0, '#3A0430', 0.2], [0.1, '#3A0430', 0.78], [0.24, '#3A0430', 0.66], [0.36, '#3A0430', 0]])}" opacity="${tw(t, 0.3, 0.9).toFixed(2)}"/>`;
}
