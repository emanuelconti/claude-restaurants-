
/* The rail of instruments turns by itself: one animation the browser runs on its own, with no work from the page at each
   frame, so it stays even on a phone that is saving its battery. A finger or a mouse takes hold of that same animation and
   moves it along its own time: 1 px is 25 ms. */
(function(){
  var rail=document.querySelector('#lab-rec .lab-rail'); if(!rail) return;
  var track=rail.querySelector('.lab-track'); if(!track.animate) return;
  var rm=matchMedia('(prefers-reduced-motion: reduce)').matches, lite=document.documentElement.classList.contains('sw-lite'), MS=25;
  var A=null, half=0, v=0, raf=0, last=0, rest=0, hover=false, drag=null, seen=false;
  /* .lab-off stops the small lights and lines of the panels off screen. On phones they are still anyway, and the class would
     make the browser work out the style of 1,500 elements again just as the rail arrives.
     The width comes from an observer, so nothing measures the page. The track holds its panels twice: half of it is a turn */
  function size(w){ w/=2; if(!w||Math.abs(w-half)<1) return; var at=A?(A.currentTime||0)/(half*MS):0; if(A) A.cancel(); half=w;
    A=track.animate([{transform:'translate3d(0,0,0)'},{transform:'translate3d(-50%,0,0)'}],{duration:half*MS,iterations:Infinity}); A.currentTime=at*half*MS; if(!turns()) A.pause(); }
  if(window.ResizeObserver) new ResizeObserver(function(es){ var b=es[0].borderBoxSize; size(b&&b.length?b[0].inlineSize:es[0].target.offsetWidth); }).observe(track); else size(track.offsetWidth);
  function turns(){ return seen&&!rm&&!hover&&!drag&&!raf&&!rest&&!document.hidden; }
  function set(){ if(!A) return; if(turns()) A.play(); else A.pause(); }
  /* a turn has no first moment: far from zero there is always room to go back */
  function move(dx){ if(!A) return; var t=(A.currentTime||0)-dx*MS, turn=half*MS; A.currentTime=(t%turn+turn)%turn+turn*4; }
  function wait(ms){ clearTimeout(rest); rest=setTimeout(function(){ rest=0; set(); },ms); }
  function glide(t){ raf=0; var dt=last?Math.min(t-last,50):16; last=t; move(v*dt); v*=Math.pow(.94,dt/16); if(Math.abs(v)>.02&&!drag) raf=requestAnimationFrame(glide); else { v=0; last=0; wait(900); } }
  if('IntersectionObserver' in window) new IntersectionObserver(function(e){ seen=e[e.length-1].isIntersecting; if(!lite) rail.classList.toggle('lab-off',!seen); set(); },{rootMargin:'120px'}).observe(rail); else { seen=true; set(); }
  document.addEventListener('visibilitychange',set);
  rail.addEventListener('pointerenter',function(e){ if(e.pointerType==='mouse'){ hover=true; set(); } });
  rail.addEventListener('pointerleave',function(e){ if(e.pointerType==='mouse'){ hover=false; set(); } });
  rail.addEventListener('pointerdown',function(e){ if(e.button>0) return; drag={id:e.pointerId,sx:e.clientX,sy:e.clientY,lx:e.clientX,lt:e.timeStamp,dir:e.pointerType==='mouse'?'x':null}; v=0; });
  rail.addEventListener('pointermove',function(e){ if(!drag||e.pointerId!==drag.id) return;
    var dx=e.clientX-drag.sx, dy=e.clientY-drag.sy;
    if(!drag.dir){ if(Math.abs(dx)<6&&Math.abs(dy)<6) return; drag.dir=Math.abs(dx)>Math.abs(dy)?'x':'y'; if(drag.dir==='y'){ drag=null; return; } }
    if(!drag.cap){ try{ rail.setPointerCapture(e.pointerId); }catch(_){} drag.cap=1; rail.classList.add('lab-drag'); set(); }
    var d=e.clientX-drag.lx, dt=Math.max(1,e.timeStamp-drag.lt); v=d/dt; drag.lx=e.clientX; drag.lt=e.timeStamp; move(d); });
  function end(e){ if(!drag) return; var held=drag.cap, still=e.timeStamp-drag.lt>80; drag=null; if(!held){ set(); return; } rail.classList.remove('lab-drag'); v=still?0:Math.max(-2.5,Math.min(2.5,v)); last=0; if(v&&!rm) raf=requestAnimationFrame(glide); else wait(1200); }
  rail.addEventListener('pointerup',end); rail.addEventListener('pointercancel',end); rail.addEventListener('lostpointercapture',end);
  rail.addEventListener('dragstart',function(e){ e.preventDefault(); });
  rail.addEventListener('keydown',function(e){ var d=e.key==='ArrowRight'?-320:e.key==='ArrowLeft'?320:0; if(d){ move(d); wait(2500); set(); } });
  rail.addEventListener('wheel',function(e){ if(Math.abs(e.deltaX)>Math.abs(e.deltaY)){ e.preventDefault(); move(-e.deltaX); wait(1200); set(); } },{passive:false});
})();
