/* ===== Sowld 2026-12: hero Earth, header, triptych, manifesto, chart, reveal ===== */
(function(){
var root=document.documentElement, LITE=root.classList.contains('sw-lite'), RM=root.classList.contains('sw-rm');
function cl(x){ return x<0?0:x>1?1:x; }
function ease(x){ return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2; }
function onScrollRaf(fn){ var t=false; addEventListener('scroll',function(){ if(!t){ t=true; requestAnimationFrame(function(){ t=false; fn(); }); } },{passive:true}); }

/* ---------- header: solid once you scroll, away on the way down, back on the way up ---------- */
(function(){
  var hd=document.querySelector('.sx-hd'); if(!hd) return;
  var lastY=0; /* scrollY is read from the first frame on: reading it now would force a layout while the page is parsed */
  function menuOpen(){ var m=document.getElementById('sowld-menu'); return !!(m&&!m.hidden); }
  function upd(){ var y=scrollY; hd.classList.toggle('sx-solid',y>24||menuOpen());
    if(menuOpen()||y<420){ hd.classList.remove('sx-away'); lastY=y; return; }
    if(y>lastY+8){ hd.classList.add('sx-away'); lastY=y; } else if(y<lastY-8){ hd.classList.remove('sx-away'); lastY=y; } }
  onScrollRaf(upd); requestAnimationFrame(upd);
  hd.addEventListener('focusin',function(){ hd.classList.remove('sx-away'); });
})();

/* ---------- in-page links: lazy sections (content-visibility) are rendered before the jump, so the target holds still ---------- */
function jump(t){ root.classList.add('sx-jump'); void t.offsetTop;
  t.scrollIntoView({behavior:RM?'auto':'smooth',block:'start'});
  var done=function(){ if(!done) return; done=null; root.classList.remove('sx-jump'); };
  if('onscrollend' in window) addEventListener('scrollend',function(){ if(done) done(); },{once:true});
  setTimeout(function(){ if(done) done(); },2200); }
window.sxJump=jump;
document.addEventListener('click',function(e){
  if(e.defaultPrevented||e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey) return;
  var a=e.target.closest&&e.target.closest('a[href^="#"]'); if(!a||a.closest('.sx-menu')) return;
  var h=a.getAttribute('href'); if(h.length<2||h==='#agent') return;
  var t=document.getElementById(h.slice(1)); if(!t) return;
  e.preventDefault(); jump(t); if(history.replaceState) history.replaceState(null,'',h); });

/* ---------- mobile menu: a night panel under the header ---------- */
(function(){
  var btn=document.querySelector('.sx-burger'), hd=document.querySelector('.sx-hd'); if(!btn) return;
  var p=document.createElement('div'); p.id='sowld-menu'; p.hidden=true; p.className='sx-menu';
  var L=[['How it works','#system'],['One experiment','#experiment'],['Four steps','#ambassador-point'],['What it learns','#models'],['Who it is for','#places'],['Partners','#plans'],['Questions','#faq'],['Careers','#agent']];
  p.innerHTML='<nav aria-label="Menu">'+L.map(function(l,i){ return '<a href="'+l[1]+'" style="--i:'+i+'">'+l[0]+'</a>'; }).join('')+'</nav><a class="sx-pill sx-pill-l" href="#agent">Talk to us</a>';
  document.body.appendChild(p);
  var prev='';
  function set(o){ if(o===!p.hidden) return; p.hidden=!o; btn.setAttribute('aria-expanded',o); btn.setAttribute('aria-label',o?'Close menu':'Open menu'); hd.classList.toggle('sx-open',o); hd.classList.toggle('sx-solid',o||scrollY>24);
    if(o){ prev=root.style.overflow; root.style.overflow='hidden'; requestAnimationFrame(function(){ p.classList.add('sx-in'); }); } else { p.classList.remove('sx-in'); root.style.overflow=prev; } }
  btn.setAttribute('aria-controls','sowld-menu'); btn.setAttribute('aria-expanded','false');
  btn.addEventListener('click',function(e){ e.preventDefault(); e.stopPropagation(); set(p.hidden); });
  p.addEventListener('click',function(e){ var a=e.target.closest('a'); if(!a) return; var h=a.getAttribute('href'); if(/^(talk to us|careers)$/i.test(a.textContent.trim())){ set(false); return; } e.preventDefault(); set(false); var t=document.querySelector(h); if(t) jump(t); });
  document.addEventListener('keydown',function(e){ if(e.key==='Escape'&&!p.hidden){ set(false); btn.focus(); } });
  addEventListener('resize',function(){ if(innerWidth>=1024) set(false); });
})();

/* ---------- hero: the Earth. The poster is the same frame at t = 0, drawn at the same size: the swap is invisible ---------- */
(function(){
  var box=document.querySelector('.sx-globe'); if(!box||!window.sxEarth||RM) return;
  var pin=box.querySelector('.sx-pin'), hero=box.closest('.sx-hero');
  var E=null, ready=false, run=false, raf=0, T=0, prev=0, minDt=LITE?32:0, lastDraw=0, L0=0, P0={x:.4266,y:.3382}, pinTx='', visible=true;
  /* B: the poster this screen shows (860 or 1400 px). The canvas never draws smaller than it, with the same dot scale */
  var B=matchMedia('(max-width: 899px)').matches?860:1400, D=window.sxEarthDot[B], DPR=Math.min(window.devicePixelRatio||1,2);
  function res(w){ return LITE?B:Math.max(B,Math.round(w*DPR)); }
  function img(s){ return new Promise(function(ok,ko){ var i=new Image(); i.decoding='async'; i.onload=function(){ if(i.decode) i.decode().then(function(){ok(i);},function(){ok(i);}); else ok(i); }; i.onerror=ko; i.src=s; }); }
  /* decoded off the main thread where the browser can, so the upload does not freeze the page */
  function load(s){ if(!window.createImageBitmap||!window.fetch) return img(s);
    return fetch(s).then(function(r){ if(!r.ok) throw r.status; return r.blob(); }).then(function(b){ return createImageBitmap(b); }).catch(function(){ return img(s); }); }
  function idle(f){ if(window.requestIdleCallback) requestIdleCallback(f,{timeout:400}); else setTimeout(f,40); }
  function pinAt(lon){ if(!pin) return; var m=E.mark(lon), w=box.clientWidth;
    var tx='translate3d('+((m.x-P0.x)*w).toFixed(1)+'px,'+((m.y-P0.y)*w).toFixed(1)+'px,0)';
    if(tx!==pinTx){ pin.style.transform=tx; pinTx=tx; } pin.classList.toggle('sx-off',m.z<.2); }
  function frame(now){ raf=0; if(!run) return;
    /* it holds still while it takes the poster's place, then starts to turn, gently */
    var dt=prev?Math.min(now-prev,50)/1000:0; prev=now;
    if(L0){ var k=cl((now-L0-900)/1600); T+=dt*k*k*(3-2*k); }
    if(!lastDraw||now-lastDraw>=minDt){ lastDraw=now; var lon=E.draw(T); pinAt(lon);
      if(!L0){ L0=now; box.classList.add('sx-live','sx-ready'); setTimeout(function(){ box.classList.add('sx-done'); },900); } }
    raf=requestAnimationFrame(frame); }
  function start(){ if(run||!E||!ready||document.hidden) return; run=true; prev=0; lastDraw=0; raf=requestAnimationFrame(frame); }
  function stop(){ run=false; if(raf) cancelAnimationFrame(raf); raf=0; }
  function boot(){
    window.sxEarth(box,{px:res,dot:function(px){ return D*px/B; }},function(e){
      if(!e) return; E=e;
      /* the same maps the poster was rendered with: 4k for the 1400 px poster, 2k for the 860 px one */
      var src=B>1000&&E.big()?['img/earth-day-4k.webp','img/earth-night-4k.webp','img/earth-clouds-2k.webp']:['img/earth-day-2k.webp','img/earth-night-2k.webp','img/earth-clouds-1k.webp'];
      Promise.all(src.map(load)).then(function(im){
        var k=0; (function up(){ if(!E) return; E.tex(k,im[k]); if(im[k].close) im[k].close(); k++; if(k<3) idle(up); else { E.cloudOn(1); ready=true; if(visible) start(); } })();
      },function(){ /* the poster stays */ });
      E.cv.addEventListener('webglcontextlost',function(ev){ ev.preventDefault(); stop(); E=null; ready=false; box.classList.remove('sx-live','sx-done'); },false);
      if('IntersectionObserver' in window) new IntersectionObserver(function(es){ visible=es[0].isIntersecting; if(visible) start(); else stop(); }).observe(hero||box);
      document.addEventListener('visibilitychange',function(){ if(document.hidden) stop(); else if(visible) start(); });
    });
  }
  function later(){ if(window.requestIdleCallback) requestIdleCallback(boot,{timeout:900}); else setTimeout(boot,120); }
  if(document.readyState==='complete') later(); else addEventListener('load',later);
})();

/* ---------- triptych: compositor-only (transform and opacity), driven by scroll ---------- */
(function(){
  var sec=document.querySelector('.sx-tri'); if(!sec||RM) return;
  var Lc=sec.querySelector('.sx-tri-l'), Rc=sec.querySelector('.sx-tri-r'), C=sec.querySelector('.sx-tri-c'), CI=C.querySelector('img'), S=sec.querySelector('.sx-tri-shade'), Tx=sec.querySelector('.sx-tri-txt');
  var top=0, h=1, W=1, H=1, near=false, G=6;
  function measure(){ W=root.clientWidth; H=innerHeight; var r=sec.getBoundingClientRect(); top=r.top+scrollY; h=r.height; }
  function upd(){ if(!near) return; var p=cl((scrollY-top)/Math.max(1,h-H)), s0=(W/3-G)/W;
    var e=ease(cl((p-.03)/.55)), sx=s0+(1-s0)*e;
    C.style.transform='scaleX('+sx.toFixed(4)+')'; CI.style.transform='scaleX('+(1/sx).toFixed(4)+')';
    var lx=W*(1-sx)/2-W/3-G/2;
    Lc.style.transform='translate3d('+lx.toFixed(1)+'px,0,0)'; Rc.style.transform='translate3d('+(-lx).toFixed(1)+'px,0,0)';
    S.style.opacity=cl((p-.36)/.3).toFixed(3);
    var to=ease(cl((p-.5)/.22)); Tx.style.opacity=to.toFixed(3); Tx.style.transform='translate3d(0,calc(-50% + '+((1-to)*30).toFixed(1)+'px),0)'; }
  addEventListener('resize',function(){ measure(); upd(); });
  if(window.ResizeObserver) new ResizeObserver(function(){ measure(); upd(); }).observe(document.body);
  if('IntersectionObserver' in window) new IntersectionObserver(function(es){ near=es[0].isIntersecting; sec.classList.toggle('sx-anim',near); if(near){ measure(); upd(); } },{rootMargin:'50% 0px'}).observe(sec); else { near=true; measure(); }
  onScrollRaf(upd); upd();
})();

/* ---------- manifesto: each line lights up as it crosses the middle of the screen ---------- */
(function(){
  var hl=[].slice.call(document.querySelectorAll('.sx-hl')); if(!hl.length) return;
  if(RM||!('IntersectionObserver' in window)){ hl.forEach(function(x){ x.classList.add('sx-on'); }); return; }
  var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('sx-on'); io.unobserve(e.target); } }); },{rootMargin:'-40% 0px -40% 0px'});
  hl.forEach(function(x){ io.observe(x); });
})();

/* ---------- one experiment: the measured route is drawn as you scroll ---------- */
(function(){
  var fig=document.querySelector('.sx-chart'); if(!fig) return;
  var routes=[].slice.call(fig.querySelectorAll('.sxc-route')), slip=fig.querySelector('.sx-mk-slip'), near=false;
  function len(pt){ if(!pt._l){ try{ pt._l=pt.getTotalLength(); }catch(e){ pt._l=0; } if(pt._l) pt.style.strokeDasharray=pt._l+' '+pt._l; } return pt._l; }
  if(RM){ if(slip) slip.classList.add('sx-on'); return; }
  var box=fig.querySelector('.sx-chart-box')||fig;
  function upd(){ if(!near) return; var r=box.getBoundingClientRect(), H=innerHeight; var p=cl((H*.82-r.top)/(r.height*.8));
    routes.forEach(function(pt){ var l=len(pt); if(l) pt.style.strokeDashoffset=(l*(1-p)).toFixed(1); });
    if(slip) slip.classList.toggle('sx-on',p>.98); }
  var armed=false; function arm(){ if(armed) return; armed=true; routes.forEach(function(pt){ var l=len(pt); if(l) pt.style.strokeDashoffset=l; }); }
  if(window.requestIdleCallback) requestIdleCallback(arm,{timeout:3000}); else setTimeout(arm,1500);
  if('IntersectionObserver' in window){ new IntersectionObserver(function(es){ if(es[0].isIntersecting) arm(); },{rootMargin:'150% 0px'}).observe(fig);
    new IntersectionObserver(function(es){ near=es[0].isIntersecting; if(near){ arm(); upd(); } },{rootMargin:'10% 0px'}).observe(fig); } else { near=true; arm(); }
  onScrollRaf(upd); addEventListener('resize',upd); upd();
})();

/* ---------- reveal the new blocks as they arrive ---------- */
(function(){
  var els=[].slice.call(document.querySelectorAll('.sx-rv')); if(!els.length) return;
  if(RM||!('IntersectionObserver' in window)){ els.forEach(function(x){ x.classList.add('sx-in'); }); return; }
  var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('sx-in'); io.unobserve(e.target); } }); },{rootMargin:'0px 0px -10% 0px'});
  els.forEach(function(x){ io.observe(x); });
})();
})();
