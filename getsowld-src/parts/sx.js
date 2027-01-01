/* ===== Sowld 2026-12: hero Earth, header, film, triptych, manifesto, the investors' form, reveal ===== */
(function(){
var root=document.documentElement, LITE=root.classList.contains('sw-lite'), RM=root.classList.contains('sw-rm');
function cl(x){ return x<0?0:x>1?1:x; }
/* the screen's height as the page was laid out with it (parts/viewport.js), not as an app's bars leave it now */
function screenH(){ return parseFloat(root.style.getPropertyValue('--sp-vh'))*100||innerHeight; }
function ease(x){ return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2; }
/* true where the style sheet moves a block along the scroll by itself, with this range */
function tied(range){ return !!(window.CSS&&CSS.supports&&CSS.supports('animation-range',range)); }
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
  var L=[['The film','#film'],['Watch it learn','#learn'],['The first cell','#cell'],['The plan','#plan'],['Team','#team'],['Questions','#faq'],['Careers','#agent']];
  p.innerHTML='<nav aria-label="Menu">'+L.map(function(l,i){ return '<a href="'+l[1]+'" style="--i:'+i+'">'+l[0]+'</a>'; }).join('')+'</nav><a class="sx-pill sx-pill-l" href="#invest">Investor relations</a>';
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

/* ---------- hero: the Earth. The poster is the same frame at t = 0, drawn at the same size: the swap is invisible ----------
   It turns on the screen's own beat, about 60 frames a second on a phone and on a computer, the page moving or not. A timer
   used to let one frame in two through and did not always fall on the same one: the coastlines moved in small uneven steps.
   A device that cannot keep up first draws a smaller picture, then exactly every second frame: slower, never uneven. */
(function(){
  var box=document.querySelector('.sx-globe'); if(!box||!window.sxEarth) return;
  var hero=box.closest('.sx-hero')||box, E=null, ready=false, run=false, raf=0, visible=true, booted=false, lastScroll=-1e9;
  /* B: the poster this screen shows (860 or 1400 px). The canvas never draws smaller than it, with the same dot scale,
     nor larger than 1800 px, which is what the 4k maps hold */
  var B=matchMedia('(max-width: 899px)').matches?860:1400, D=window.sxEarthDot[B], DPR=Math.min(window.devicePixelRatio||1,2);
  var gs=0, sL=-1e9, sR=1e9, small=false; /* the globe's box and the screen's edges, from the globe's left edge: read by an observer */
  function res(){ return LITE||small?B:Math.min(1800,Math.max(B,Math.round((gs||B)*DPR))); }
  function moving(ms){ return performance.now()-lastScroll<ms; }
  addEventListener('scroll',function(){ lastScroll=performance.now(); },{passive:true});

  /* the names, each beside its light (window.sxCities, the same order as in the page) and travelling with it. A name shows
     while its city faces us, while it is whole on the screen and while it touches no other name or the title */
  var T=0, words=0, taken=[], GAP=B===860?6:8, HALF=4; /* T: seconds of turning; words: the title's right edge */
  var names=[].map.call(box.querySelectorAll('[data-city]'),function(el){ return {el:el,c:window.sxCities[+el.getAttribute('data-city')],left:el.getAttribute('data-side')==='l',dy:+el.getAttribute('data-dy'),w:0,on:false}; });
  function place(lon){ if(!gs) return; taken.length=0;
    var from=Math.max(sL+8,words,2), to=Math.min(sR-8,gs-2);
    names.forEach(function(n){ var m=window.sxSpot(n.c,lon), l=m.x*gs+(n.left?-GAP-n.w:GAP), r=l+n.w, y=m.y*gs+n.dy, t=y-HALF, b=y+HALF, a=n.on?0:6;
      /* a name that shows asks for a little less than one that is coming, so none flickers on the border */
      var show=n.w>0&&m.z>(n.on?.2:.26)&&l-a>from&&r+a<to&&!taken.some(function(q){ return l-a<q.r&&r+a>q.l&&t<q.b&&b>q.t; });
      if(show) taken.push({l:l,t:t,r:r,b:b});
      /* it keeps travelling while it fades out: a name that stops as it goes reads as a slip */
      if(show||m.z>0) n.el.style.transform='translate3d('+l.toFixed(2)+'px,'+y.toFixed(2)+'px,0)';
      if(show!==n.on){ n.on=show; n.el.classList.toggle('sx-on',show); } }); }
  function facing(){ return window.sxHome-2*Math.PI/100*T; } /* what faces us now: the same turn as in earth.js */
  if(window.ResizeObserver){ var title=hero.querySelector('.sx-h1'), ro=new ResizeObserver(function(es){ es.forEach(function(e){
      if(e.target===box){ gs=e.contentRect.width; var l=box.getBoundingClientRect().left, R=document.createRange(); sL=-l; sR=root.clientWidth-l; words=0;
        if(B!==860&&title){ R.selectNodeContents(title); words=[].reduce.call(R.getClientRects(),function(m,q){ return Math.max(m,q.right); },0)-l+16; } return; }
      names.forEach(function(n){ if(n.el===e.target) n.w=e.contentRect.width; }); }); place(facing()); });
    ro.observe(box); names.forEach(function(n){ ro.observe(n.el); }); }
  if(RM) return; /* the names stand on the still picture too; what follows is only for the globe that turns */

  function img(s){ return new Promise(function(ok,ko){ var i=new Image(); i.decoding='async'; i.onload=function(){ if(i.decode) i.decode().then(function(){ok(i);},function(){ok(i);}); else ok(i); }; i.onerror=ko; i.src=s; }); }
  /* decoded off the main thread where the browser can, fetched behind what the page needs first */
  function load(s){ if(!window.createImageBitmap||!window.fetch) return img(s);
    return fetch(s,{priority:'low'}).then(function(r){ if(!r.ok) throw r.status; return r.blob(); }).then(function(b){ return createImageBitmap(b); }).catch(function(){ return img(s); }); }
  function idle(f){ if(window.requestIdleCallback) requestIdleCallback(f,{timeout:400}); else setTimeout(f,40); }

  var born=0, prev=0, warm=0, gaps=[], beat=0, every=1, half=1, again=true, n=0, seen=0, late=0;
  function frame(now){ raf=0; if(!run||!E) return; raf=requestAnimationFrame(frame);
    var gap=prev?now-prev:0; prev=now;
    /* the screen's own beat, from its first frames: 60, 90 or 120 a second, or 30 with the battery low */
    if(!beat&&gap){ gaps.push(gap); if(gaps.length>=14){ beat=Math.max(4,gaps.sort(function(a,b){ return a-b; })[4]); every=Math.max(1,Math.round(15/beat)); } }
    /* it holds still while it takes the poster's place, then starts to turn, gently. It is where the clock says, however
       late a frame is; only a long sleep does not count */
    if(born){ var k=cl((now-born-800)/1400); T+=Math.min(gap,250)/1000*k*k*(3-2*k);
      if(beat&&k===1){ seen++; if(gap>beat*1.6) late++;
        if(seen>=(half<2?120:900)){
          if(half<2&&late>30){ if(!LITE&&!small&&res()>B) small=true; else half=2; }
          else if(half>1&&again&&late<20){ half=1; again=false; }
          seen=late=0; } } }
    if(n++%(every*half)) return;
    E.draw(T); place(facing());
    /* drawn three times out of sight first: a card builds its program on the first, and that one is slow */
    if(!born&&++warm>3){ born=now; box.classList.add('sx-live','sx-ready'); setTimeout(function(){ box.classList.add('sx-done'); },900); } }
  function start(){ if(run||!E||!ready||document.hidden||!visible) return; run=true; prev=0; seen=late=0; raf=requestAnimationFrame(frame); }
  function stop(){ run=false; if(raf) cancelAnimationFrame(raf); raf=0; }
  if('IntersectionObserver' in window) new IntersectionObserver(function(es){ visible=es[0].isIntersecting; if(visible) start(); else stop(); }).observe(hero);
  document.addEventListener('visibilitychange',function(){ if(document.hidden) stop(); else start(); });
  function boot(){
    if(booted) return;
    /* on a phone the context is made, and the maps go to the graphics card, between strokes of the thumb */
    if(LITE&&moving(250)) return void setTimeout(boot,150);
    booted=true;
    window.sxEarth(box,{px:res,dot:function(px){ return D*px/B; }},function(e){
      if(!e) return; E=e;
      /* the same maps the poster was rendered with: 4k for the 1400 px poster, 2k for the 860 px one */
      var src=B>1000&&E.big()?['img/earth-day-4k.webp','img/earth-night-4k.webp','img/earth-clouds-2k.webp']:['img/earth-day-2k.webp','img/earth-night-2k.webp','img/earth-clouds-1k.webp'];
      Promise.all(src.map(load)).then(function(im){
        var k=0; (function up(){ if(!E) return; if(LITE&&moving(150)) return void setTimeout(up,120);
          E.tex(k,im[k]); if(im[k].close) im[k].close(); k++; if(k<3) idle(up); else { E.cloudOn(1); ready=true; start(); } })();
      },function(){ /* the poster stays */ });
      E.cv.addEventListener('webglcontextlost',function(ev){ ev.preventDefault(); stop(); E=null; ready=false; box.classList.remove('sx-live','sx-done'); place(window.sxHome); },false);
    });
  }
  /* right after the poster is here, in idle time: the rest of the page is not waited for */
  function later(){ if(window.requestIdleCallback) requestIdleCallback(boot,{timeout:900}); else setTimeout(boot,120); }
  var still=box.querySelector('img');
  if(!still||still.complete||document.readyState==='complete') later(); else { still.addEventListener('load',later); addEventListener('load',later); }
})();

/* ---------- the film: silent and by itself while it is on the screen; with its sound, from the start, when asked ----------
   Nothing of it is fetched before it shows, so the page opens as fast as without it. The still under it is its frame at
   3.00 s, where the silent film starts. No film by itself with less motion, on a slow line or with data saving on. */
(function(){
  var sec=document.getElementById('film'); if(!sec) return;
  var box=sec.querySelector('.sx-film-box'), v=box.querySelector('video'), go=sec.querySelector('.sx-film-go'), hold=sec.querySelector('.sx-film-hold');
  var net=navigator.connection||{}, alone=!RM&&!net.saveData&&!/2g|3g/.test(net.effectiveType||'')&&'IntersectionObserver' in window;
  var loud=false, held=false, on=false, asked=-1e9, STILL=3;
  function src(at){ if(v.getAttribute('src')) return; v.src=go.getAttribute(matchMedia('(max-width: 899px)').matches?'data-small':'href')+at; }
  function run(back){ var p=v.play(); if(p&&p.catch) p.catch(function(){ if(back) back(); }); }
  function silent(){ if(loud||held||!alone||!on||document.hidden) return; src('#t='+STILL); v.muted=true; v.loop=true; run(); }
  /* asked for: play() runs inside the tap, or an iPhone gives no sound */
  function sound(){ asked=performance.now(); loud=true; held=false; sec.classList.add('sx-loud'); src(''); v.loop=false; v.muted=false; v.controls=true;
    try{ v.currentTime=0; }catch(e){} run(function(){ if(loud&&v.paused) calm(); }); }
  function calm(){ loud=false; sec.classList.remove('sx-loud'); v.pause(); v.controls=false; v.muted=true; try{ v.currentTime=STILL; }catch(e){} silent(); }
  function mark(){ hold.classList.toggle('sx-held',held); hold.setAttribute('aria-label',held?'Play the film without sound':'Pause the film'); }
  v.addEventListener('playing',function(){ sec.classList.add('sx-run'); });
  v.addEventListener('ended',function(){ if(!loud) return;
    if(v.webkitDisplayingFullscreen&&v.webkitExitFullscreen) v.webkitExitFullscreen(); else if(document.fullscreenElement&&document.exitFullscreen) document.exitFullscreen();
    go.querySelector('span').textContent='Watch again'; calm(); });
  go.addEventListener('click',function(e){ if(e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey) return; e.preventDefault(); sound(); });
  box.addEventListener('click',function(){ if(!loud) sound(); });
  hold.addEventListener('click',function(){ held=!held; mark(); if(held) v.pause(); else { on=true; silent(); } });
  document.addEventListener('click',function(e){ if(e.button||e.metaKey||e.ctrlKey||e.shiftKey||e.altKey) return; if(e.target.closest&&e.target.closest('[data-film]')&&!loud) sound(); },true);
  document.addEventListener('visibilitychange',function(){ if(loud) return; if(document.hidden) v.pause(); else silent(); });
  if('IntersectionObserver' in window) new IntersectionObserver(function(es){ var r=es[es.length-1].intersectionRatio; on=r>=.35;
    if(!loud){ if(on) silent(); else v.pause(); }
    else if(!r&&performance.now()-asked>3000&&!v.webkitDisplayingFullscreen&&!document.fullscreenElement) v.pause(); },{threshold:[0,.35,.7]}).observe(box);

  /* on a computer the picture opens as it arrives. The style sheet does it with a view timeline; this is for browsers without */
  if(LITE||RM||tied('cover 0% cover 50%')) return;
  var stage=box.parentNode, top=0, h=1, H=1, near=false;
  function measure(){ var r=stage.getBoundingClientRect(); top=r.top+scrollY; h=r.height; H=screenH(); }
  function upd(){ if(!near) return; var p=cl((scrollY+H-top)/((H+h)/2)); p=1-(1-p)*(1-p); box.style.transform=p===1?'none':'scale('+(.84+.16*p).toFixed(4)+')'; }
  addEventListener('resize',function(){ measure(); upd(); });
  if('IntersectionObserver' in window) new IntersectionObserver(function(es){ near=es[0].isIntersecting; sec.classList.toggle('sx-anim',near); if(near){ measure(); upd(); } },{rootMargin:'30% 0px'}).observe(stage);
  onScrollRaf(upd);
})();

/* ---------- the four behaviours (#models): one clip at a time, silent, among those on the screen ----------
   A card rests on a still that keeps the trace of its movement. The clip ends on the still's own last position, so at the
   end only the trace comes in. A tap plays one from the start; the mouse over one keeps it going. Nothing is fetched before
   they are near. No clip by itself with less motion, on a slow line or with data saving on, and an iPhone saving battery
   refuses it: there the stills tell the four movements, and a tap still plays one. */
(function(){
  var list=document.querySelector('.sx-mv'); if(!list) return;
  var sec=list.closest('.sx-moves'), it=[].slice.call(list.children), N=it.length, hold=sec.querySelector('.sx-hold'), net=navigator.connection||{};
  var alone=!RM&&!net.saveData&&!/2g|3g/.test(net.effectiveType||'')&&'IntersectionObserver' in window;
  var seen=it.map(function(){ return false; }), vid=it.map(function(li){ return li.querySelector('video'); }), now=-1, over=-1, held=false, wait=0;
  function stop(){ clearTimeout(wait); wait=0; }
  function later(f,ms){ stop(); wait=setTimeout(function(){ wait=0; f(); },ms); }
  function load(i){ var v=vid[i]; if(!v.getAttribute('src')){ v.preload='auto'; v.src=it[i].getAttribute('data-clip'); } return v; }
  function rest(i){ vid[i].pause(); it[i].classList.remove('sx-on'); }
  function off(i){ alone=false; stop(); sec.classList.remove('sx-run'); rest(i); }
  function run(i){ var p=load(i).play(); if(p&&p.catch) p.catch(function(e){ if(!e||e.name!=='AbortError') off(i); }); }
  function start(i){ stop(); if(now>=0&&now!==i) rest(now); now=i; var v=load(i); if(v.readyState) v.currentTime=0; run(i); if(alone) load((i+1)%N); }
  /* goes on with the clip that was cut short, or with the next one that can be seen */
  function go(){ stop(); if(!alone||held||document.hidden) return;
    if(now>=0&&seen[now]&&!vid[now].ended) return run(now);
    for(var k=1;k<=N;k++){ var j=(now+k+N)%N; if(seen[j]) return start(j); } }
  it.forEach(function(li,i){ var v=vid[i];
    v.addEventListener('playing',function(){ if(now===i){ li.classList.add('sx-on'); if(alone) sec.classList.add('sx-run'); } });
    v.addEventListener('ended',function(){ li.classList.remove('sx-on'); if(now===i) later(function(){ if(over===i&&alone&&!held) start(i); else go(); },over===i?1100:750); });
    li.querySelector('button').addEventListener('click',function(){ start(i); });
    li.addEventListener('pointerenter',function(e){ if(e.pointerType!=='mouse'||!alone||held) return; over=i; if(now!==i||v.ended) later(function(){ if(over===i) start(i); else go(); },140); });
    li.addEventListener('pointerleave',function(){ if(over===i) over=-1; }); });
  hold.addEventListener('click',function(){ held=!held; hold.classList.toggle('sx-held',held); hold.setAttribute('aria-label',held?'Play the clips':'Pause the clips');
    if(held){ stop(); if(now>=0) vid[now].pause(); } else go(); });
  if(!alone) return;
  document.addEventListener('visibilitychange',function(){ if(document.hidden){ stop(); if(now>=0) vid[now].pause(); } else go(); });
  new IntersectionObserver(function(es,o){ if(es[es.length-1].isIntersecting){ o.disconnect(); load(0); } },{rootMargin:'60% 0px'}).observe(list);
  var eye=new IntersectionObserver(function(es){ var was=now>=0&&seen[now];
    es.forEach(function(e){ seen[it.indexOf(e.target.parentNode)]=e.intersectionRatio>=.6; });
    if(was&&!seen[now]) vid[now].pause();
    if(now<0||!seen[now]||vid[now].paused&&!wait) go(); },{threshold:[0,.6]});
  it.forEach(function(li){ eye.observe(li.firstElementChild); });
})();

/* ---------- triptych: the style sheet ties it to the scroll (a view timeline). Where the browser has none, the same moves by script ---------- */
(function(){
  var sec=document.querySelector('.sx-tri'); if(!sec||RM||tied('exit-crossing 0% exit-crossing 50%')) return;
  var pin=sec.querySelector('.sx-tri-pin'), Lc=sec.querySelector('.sx-tri-l'), Rc=sec.querySelector('.sx-tri-r'), S=sec.querySelector('.sx-tri-shade'), Tx=sec.querySelector('.sx-tri-txt'), Cp=sec.querySelector('.sx-tri-cap');
  var top=0, h=1, H=1, near=false, was=-1;
  function wave(x){ return .5-Math.cos(Math.PI*cl(x))/2; }
  function measure(){ var r=sec.getBoundingClientRect(); H=pin.offsetHeight; top=r.top+scrollY; h=r.height; }
  function upd(){ if(!near) return; var p=cl((scrollY-top)/Math.max(1,h-H)); if(p===was) return; was=p;
    var x=(100*wave((p-.03)/.57)).toFixed(2), t=wave((p-.5)/.22);
    Lc.style.transform='translate3d(-'+x+'%,0,0)'; Rc.style.transform='translate3d('+x+'%,0,0)';
    S.style.opacity=cl((p-.36)/.3).toFixed(3); Cp.style.opacity=Tx.style.opacity=t.toFixed(3); Tx.style.transform='translate3d(0,calc(-50% + '+((1-t)*30).toFixed(1)+'px),0)'; }
  if('IntersectionObserver' in window) new IntersectionObserver(function(es){ near=es[es.length-1].isIntersecting; if(near){ measure(); upd(); } },{rootMargin:'50% 0px'}).observe(sec); else { near=true; measure(); }
  addEventListener('resize',function(){ if(near){ measure(); upd(); } });
  onScrollRaf(upd);
})();

/* ---------- manifesto: each line lights up as it crosses the middle of the screen ---------- */
(function(){
  var hl=[].slice.call(document.querySelectorAll('.sx-hl')); if(!hl.length) return;
  if(RM||!('IntersectionObserver' in window)){ hl.forEach(function(x){ x.classList.add('sx-on'); }); return; }
  var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('sx-on'); io.unobserve(e.target); } }); },{rootMargin:'-40% 0px -40% 0px'});
  hl.forEach(function(x){ io.observe(x); });
})();

/* ---------- the investors' form: sent like the dialog's (sowldSend, in orig.html) ---------- */
(function(){
  var f=document.querySelector('.sx-ask'); if(!f) return;
  var q=function(n){ return f.querySelector('[name="'+n+'"]'); }, btn=f.querySelector('button'), st=f.querySelector('.sx-ask-st'), MAIL=/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/;
  function bad(i,no){ i.setAttribute('aria-invalid',no?'true':'false'); return no; }
  f.addEventListener('input',function(e){ if(e.target.getAttribute('aria-invalid')==='true'){ bad(e.target,false); st.textContent=''; } });
  f.addEventListener('submit',function(e){ e.preventDefault();
    var n=q('name'), m=q('email'), a=bad(n,!n.value.trim()), b=bad(m,!MAIL.test(m.value.trim()));
    if(a||b){ st.textContent=a?'Please enter your name'+(b?' and a valid email address.':'.'):'Please enter a valid email address.'; (a?n:m).focus(); return; }
    var d={name:n.value.trim(),email:m.value.trim(),company:q('company').value.trim(),topic:'Investors',message:'Investor access request.\nInvesting as: '+q('kind').value,honey:q('botcheck').checked,source:'Investor form'};
    btn.disabled=true; btn.textContent='Sending\u2026'; st.textContent='';
    window.sowldSend(d).then(function(){
      var ok=document.createElement('div'); ok.className='sx-ask sx-asked'; ok.tabIndex=-1; ok.innerHTML='<p class="sx-eyebrow">Request received</p><h3></h3><p></p><p>Until then, see in one minute how the machine learns.</p><a class="sx-pill sx-pill-l" href="#learn">Watch it learn</a>';
      ok.querySelector('h3').textContent='Thank you, '+d.name.split(' ')[0]+'.'; ok.querySelectorAll('p')[1].textContent='The founders have your request and will reply to '+d.email+'.';
      f.replaceWith(ok); ok.focus({preventScroll:true}); /* shorter than the form: on a phone it could end above the screen */
      if(ok.getBoundingClientRect().top<90) ok.scrollIntoView({behavior:RM?'auto':'smooth',block:'center'});
    },function(){ btn.disabled=false; btn.textContent='Try again'; st.innerHTML='It could not be sent. Please try again, or <a>write to us by email</a>.'; st.querySelector('a').href=window.sowldMail(d); });
  });
})();

/* ---------- reveal the new blocks as they arrive ---------- */
(function(){
  var els=[].slice.call(document.querySelectorAll('.sx-rv')); if(!els.length) return;
  if(RM||!('IntersectionObserver' in window)){ els.forEach(function(x){ x.classList.add('sx-in'); }); return; }
  var io=new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting){ e.target.classList.add('sx-in'); io.unobserve(e.target); } }); },{rootMargin:LITE?'0px 0px 6% 0px':'0px 0px -10% 0px'});
  els.forEach(function(x){ io.observe(x); });
})();

/* ---------- the pictures further down: fetched and decoded one after the other once the page is up, so that none is met for
   the first time under the thumb. Not on a slow line, nor with data saving on: there each waits its turn, as written ---------- */
(function(){
  var net=navigator.connection||{}; if(net.saveData||/2g|3g/.test(net.effectiveType||'')) return;
  var list=[].slice.call(document.querySelectorAll('main img[loading="lazy"]'));
  function next(){ var i=list.shift(); if(!i) return; var on=function(){ setTimeout(next,20); };
    var got=function(){ if(i.decode) i.decode().then(on,on); else on(); };
    if(i.complete&&i.naturalWidth) return void got();
    i.addEventListener('load',got,{once:true}); i.addEventListener('error',on,{once:true}); i.loading='eager'; }
  function soon(){ setTimeout(next,900); }
  if(document.readyState==='complete') soon(); else addEventListener('load',soon);
})();
})();
