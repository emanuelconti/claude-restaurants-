/* Header and hero text wait for their fonts (1 s at most), so they never jump from a fallback font. See parts/open.css.
   Checked at every frame, so the text shows in the very first frame its fonts are ready. */
(function(d){var h=d.documentElement,f=d.fonts;if(!f||!f.check||!f.load||!window.Promise)return;h.classList.add('sx-fl');
var t0=Date.now(),F=['400 1em "Libre Baskerville"','italic 400 1em "Libre Baskerville"','500 1em "Jost"'];
function ok(){for(var i=0;i<F.length;i++)if(!f.check(F[i]))return false;return true}
function u(){h.classList.remove('sx-fl')}
(function t(){if(!h.classList.contains('sx-fl'))return;if(ok()||Date.now()-t0>1000)return u();requestAnimationFrame(t)})();
Promise.all(F.map(function(x){return f.load(x)})).then(u,u);setTimeout(u,1000)})(document);
