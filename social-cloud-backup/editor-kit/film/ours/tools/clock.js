// A clock of our own: until __hold() the page lives in real time; then time moves only with __step(ms), so that every frame of a film can take as long as it needs.
(() => {
  const R = { raf: requestAnimationFrame.bind(window), now: performance.now.bind(performance), date: Date.now, st: setTimeout.bind(window), ct: clearTimeout.bind(window), si: setInterval.bind(window), ci: clearInterval.bind(window) };
  let held = false, t = 0, d0 = 0, id = 1e7; const frames = new Map(), late = new Map(), seen = new WeakSet();
  const now = () => (held ? t : R.now());
  performance.now = now; const D = Date.now; Date.now = () => (held ? Math.round(d0 + t) : D.call(Date));
  const pump = () => { if (held) return; const list = [...frames.values()]; frames.clear(); const at = R.now(); for (const f of list) try { f(at); } catch (e) { console.error(e); } if (frames.size) R.raf(pump); };
  window.requestAnimationFrame = (f) => { frames.set(++id, f); if (!held && frames.size === 1) R.raf(pump); return id; };
  window.cancelAnimationFrame = (n) => { frames.delete(n); };
  window.setTimeout = (f, ms = 0, ...a) => { if (typeof f !== "function") return R.st(f, ms); const n = ++id; if (held) late.set(n, { at: t + Math.max(0, ms), f: () => f(...a) }); else { const k = { at: R.now() + Math.max(0, ms), f: () => f(...a) }; late.set(n, k); k.real = R.st(() => { if (!held && late.delete(n)) f(...a); }, ms); } return n; };
  window.clearTimeout = (n) => { const k = late.get(n); if (k) { late.delete(n); if (k.real) R.ct(k.real); } else R.ct(n); };
  window.__hold = () => { t = R.now(); d0 = D.call(Date) - t; held = true; for (const k of late.values()) if (k.real) R.ct(k.real); for (const a of document.getAnimations()) { a.pause(); seen.add(a); } };
  window.__step = (ms) => {
    t += ms;
    for (const [n, k] of [...late].sort((a, b) => a[1].at - b[1].at)) if (k.at <= t && late.delete(n)) try { k.f(); } catch (e) { console.error(e); }
    const list = [...frames.values()]; frames.clear(); for (const f of list) try { f(t); } catch (e) { console.error(e); }
    for (const a of document.getAnimations()) {
      if (!seen.has(a)) { seen.add(a); a.pause(); a.currentTime = 0; }
      const next = (a.currentTime ?? 0) + ms * (a.playbackRate || 1); const end = a.effect?.getComputedTiming().endTime ?? Infinity;
      if (next >= end && Number.isFinite(Number(end))) a.finish(); else a.currentTime = next;
    }
  };
})();
