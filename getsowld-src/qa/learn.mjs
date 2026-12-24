// Repeats, on parts/learn.js itself, the check behind what #learn shows: 300 random objects, ten tries each.
// node getsowld-src/qa/learn.mjs     (expected: about 90% against 32%, and wrong well under 1% when sure)
import fs from 'node:fs';
const src = fs.readFileSync(new URL('../parts/learn.js', import.meta.url), 'utf8');
(0, eval)(src);
const { Mind, thing, test, careful, TRIES } = globalThis.sowldLearn;
let seed = 7; const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
const at = (a, f) => a.slice().sort((x, y) => x - y)[Math.floor(a.length * f)], pct = (x) => Math.round(x * 100) + '%';
const A = [], B = [], F = []; let wrong = 0, sure = 0, won = 0; const N = 300;
for (let r = 0; r < N; r++) {
  const o = thing(rnd), a = new Mind(), b = new Mind(); let f = 0;
  for (let t = 0; t < TRIES; t++) { let n = careful(o, rnd); a.see(n, test(o, n, rnd)); n = b.next; const q = test(o, n, rnd); if (q !== 1) f++; b.see(n, q); }
  A.push(a.known); B.push(b.known); F.push(f); if (b.known > a.known) won++;
  const C = b.mix.length / 3; for (let c = 0; c < C; c++) { const m = [b.mix[c * 3], b.mix[c * 3 + 1], b.mix[c * 3 + 2]], x = Math.max(...m); if (x < .9) continue; sure++; const n = 20 * (c + .5) / C; if (m.indexOf(x) !== (n < o.a ? 0 : n > o.b ? 2 : 1)) wrong++; }
}
console.log(`copying ${pct(at(A, .5))} (${pct(at(A, .1))} to ${pct(at(A, .9))}) · experimenting ${pct(at(B, .5))} (${pct(at(B, .1))} to ${pct(at(B, .9))}) · ahead in ${won} of ${N} · failures ${at(F, .5)} · wrong when sure ${(100 * wrong / sure).toFixed(2)}%`);
