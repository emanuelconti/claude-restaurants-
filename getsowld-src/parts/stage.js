/* #learn, second half: words and buttons around the live stage. The stage itself (three.js, the arm, the contact model) is a
   file of its own, stage/stage.js: it is fetched when the section is near, never on a slow line, never for reduced motion. */
(function(){
var box=document.querySelector('.sxs'); if(!box||document.documentElement.classList.contains('sw-rm')) return;
var view=box.querySelector('.sxs-view'), say=box.querySelector('.sxs-say'), res=box.querySelector('.sxs-res'), chain=box.querySelector('.sxs-chain'), feel=box.querySelector('.sxs-feel'), pad=feel.querySelector('canvas'), num=feel.querySelector('.sxs-n b'), sub=feel.querySelector('.sxs-n span');
var segs=box.querySelectorAll('.sxs-seg button'), objs=box.querySelectorAll('.sxs-obj [data-t]'), rows={}, how=chain.children[1], api=null, asked=false, seen=false, mine=false, idle=0, cur={t:'pouch',l:1};
var PHONE=matchMedia('(max-width: 899px)').matches, STORY=[['pouch',false],['pouch',true],['refill',true],['cup',true]];
[].forEach.call(box.querySelectorAll('.sxs-know li'),function(li){ rows[li.getAttribute('data-s')]=li; });
['a','b'].forEach(function(k){ var d=document.createElement('i'); d.className='sxs-dot sxs-dot-'+k; how.appendChild(d); });
function flat(){ box.classList.add('sxs-flat'); }
function press(list,at,v){ [].forEach.call(list,function(b){ b.setAttribute('aria-pressed',String(b.getAttribute(at)===String(v))); }); }
function line(t,pill,bad){ say.firstChild.textContent=t; say.lastChild.textContent=pill||''; say.lastChild.className=bad?'sxs-bad':''; }
function light(i){ [].forEach.call(chain.children,function(li,n){ li.classList.toggle('sxs-act',i.indexOf(n)>=0); }); }
function run(k){ how.classList.remove('sxs-go-'+k); requestAnimationFrame(function(){ requestAnimationFrame(function(){ how.classList.add('sxs-go-'+k); }); }); }
function knows(s,mu){ var li=rows[s]; li.classList.add('sxs-has'); li.querySelector('output').textContent=mu.toFixed(2); var w=li.querySelector('i'); w.style.setProperty('--at','calc('+(mu*100).toFixed(0)+'% - 7px)'); }
function told(m){ var o=api&&api.THINGS[m.thing]||{};
  if(m.step==='new'){ cur={t:m.thing,l:m.layer?1:0}; press(objs,'data-t',m.thing); press(segs,'data-l',cur.l); chain.classList.toggle('sxs-off',!m.layer); light([]); how.classList.remove('sxs-go-a','sxs-go-b'); for(var k in rows) rows[k].classList.remove('sxs-use'); line(!m.layer?'The grasp model, on its own.':m.known?'An object it has never held.':'Now with Sowld in between.'); }
  else if(m.step==='where'){ light([0]); line('The model says where to hold it.'); if(m.layer) run('a'); }
  else if(m.step==='one'){ light([0,2]); line('One squeeze for everything: '+m.N.toFixed(0)+' N.'); }
  else if(m.step==='slipped'){ line('Not enough for this one.','slipped',1); res.textContent=o.name+', grasp model alone: slipped.'; }
  else if(m.step==='crushed'){ line('Too much for this one.','crushed',1); res.textContent=o.name+', grasp model alone: crushed.'; }
  else if(m.step==='touch'){ light([1]); line('A light touch.'); }
  else if(m.step==='tug'){ line('A small tug, still on the table.'); }
  else if(m.step==='felt'){ knows(o.surf,m.mu); line('The first hint of a slip. That is the friction.'); }
  else if(m.step==='knows'){ light([1]); rows[o.surf].classList.add('sxs-use'); line('But it knows this surface. No test needed.'); }
  else if(m.step==='follow'){ light([1,2]); run('b'); line('The grip follows the weight.'); }
  else if(m.step==='held'){ light(m.layer?[0,1,2]:[0,2]); line(!m.layer?'Here one squeeze is enough.':m.first?'Held at '+m.N.toFixed(1)+' N, first try.':'Held at '+m.N.toFixed(1)+' N.','held'); res.textContent=o.name+(m.layer?', with Sowld: held at '+m.N.toFixed(1)+' newtons.':', grasp model alone: held.'); } }

/* the fingertip. Where the pressure is low the skin lets go first: the ring that slides grows from the edge inwards */
var X=pad.getContext('2d'), D=Math.min(2,window.devicePixelRatio||1), f0=null; pad.width=108*D; pad.height=168*D;
function felt(s){ var live=s.N>.2; feel.classList.toggle('sxs-act',live); var key=[s.N.toFixed(1),s.use.toFixed(2),s.bad].join(); if(key===f0||!live) return; f0=key;
  var w=pad.width, h=pad.height, nx=9, ny=14, stick=Math.pow(Math.max(0,1-s.use),1/3), i, j; X.clearRect(0,0,w,h); X.fillStyle='rgba(10,15,23,.78)'; X.beginPath(); if(X.roundRect) X.roundRect(0,0,w,h,12*D); else X.rect(0,0,w,h); X.fill();
  var grow=Math.min(1,.34+Math.pow(s.N/16,1/3)*.62);
  for(j=0;j<ny;j++) for(i=0;i<nx;i++){ var x=(i+.5)/nx*2-1, y=(j+.5)/ny*2-1, r=Math.sqrt(x*x+y*y)/1.06/grow, p=r<1?Math.sqrt(1-r*r):0, go=r<1&&(r>stick||s.bad); X.beginPath(); X.arc((8+(i+.5)/nx*92)*D,(8+(j+.5)/ny*152)*D,(1.1+3.3*p*Math.min(1,.45+s.N/18))*D,0,6.3); X.fillStyle=!p?'rgba(188,196,196,.20)':go?'#e5533d':'#f2f0e8'; X.fill(); }
  num.textContent=s.N.toFixed(1)+' N'; sub.textContent=s.bad?(s.crush?'crushing':'sliding'):s.use>.9?'about to slide':'holding'; sub.className=s.bad||s.use>.9?'sxs-bad':''; }

function story(){ if(mine||!api) return; api.forget(); for(var k in rows){ rows[k].classList.remove('sxs-has'); rows[k].querySelector('output').textContent='?'; } api.play(STORY); }
function done(){ clearTimeout(idle); if(!mine) idle=setTimeout(function(){ if(api&&api.on) story(); else mine||(idle=0); },5200); }
function pick(t,l){ mine=true; clearTimeout(idle); cur={t:t,l:l?1:0}; press(objs,'data-t',t); press(segs,'data-l',cur.l); api.play([[t,!!l]]); }
[].forEach.call(segs,function(b){ b.addEventListener('click',function(){ if(api) pick(cur.t,+b.getAttribute('data-l')); }); });
[].forEach.call(objs,function(b){ b.addEventListener('click',function(){ if(api) pick(b.getAttribute('data-t'),cur.l); }); });
box.querySelector('[data-forget]').addEventListener('click',function(){ if(!api) return; api.forget(); for(var k in rows){ rows[k].classList.remove('sxs-has','sxs-use'); rows[k].querySelector('output').textContent='?'; } pick(cur.t,1); });

function get(){ if(asked) return; asked=true; var net=navigator.connection||{}; if(net.saveData||/2g|3g/.test(net.effectiveType||'')) return flat();
  import(new URL(box.getAttribute('data-src'),location.href).href).then(function(m){ return m.mount(view,{phone:PHONE,idle:1,shift:.0,say:told,feel:felt,done:done,lost:flat}); }).then(function(a){ if(!a) return flat(); api=window.sxStage=a; box.classList.add('sxs-on'); a.on=seen; if(seen) begin(); }).catch(flat); }
var begun=false; function begin(){ if(begun) return; begun=true; setTimeout(story,900); }
new ResizeObserver(function(e){ var r=e[0].contentRect; if(api&&r.width) api.size(Math.round(r.width),Math.round(r.height)); }).observe(view);
new IntersectionObserver(function(e){ if(e[0].isIntersecting) get(); },{rootMargin:'90% 0px'}).observe(view);
new IntersectionObserver(function(e){ seen=e[e.length-1].intersectionRatio>=.25; if(!api) return; api.on=seen; if(seen){ begin(); if(!api.busy&&!idle) done(); } },{threshold:[0,.25,.6]}).observe(view);
})();
