/* ===== #learn: two ways to learn how to hold one object =====
   The arithmetic is real and runs here, in the visitor's browser. An object has two edges nobody knows: under the first it
   slips, over the second it is crushed, give or take 3%. Each side keeps what it believes about the two edges (a grid of
   probabilities) and corrects it after every try. One side copies a careful person, whose grips always hold. The other
   picks the grip expected to teach it the most (the mutual information between the result and the two edges): Bayesian
   experimental design, the textbook method. The percentage is the share of all grips, 0 to 20 N, whose result a side can
   tell with 90% certainty. Checked offline on 300 random objects, ten tries each: 90% against 32% (typical range 88-93
   and 28-38), and wrong about 0.2% of the time when sure. qa/learn.mjs repeats that check on this very file.
   The object is simulated and the pictures are renders: the page says so, and the note stays. */
(function(){
var MAX=20, TRIES=10, NOISE=.03, G=48, C=60, SURE=.9, LN=Math.log;
var edge=[], grip=[], S=null, K=null;
function phi(x){ var t=1/(1+.2316419*Math.abs(x)), d=.3989423*Math.exp(-x*x/2), p=d*t*(.3193815+t*(-.3565638+t*(1.781478+t*(-1.821256+t*1.330274)))); return x>0?1-p:p; }
function slips(n,a){ return phi(LN(a/n)/NOISE); }
function crushes(n,b){ return phi(LN(n/b)/NOISE); }
function tables(){ if(S) return; var i,c; for(i=0;i<G;i++) edge.push(MAX*(i+.5)/G); for(c=0;c<C;c++) grip.push(MAX*(c+.5)/C);
  S=grip.map(function(n){ return edge.map(function(a){ return slips(n,a); }); }); K=grip.map(function(n){ return edge.map(function(b){ return crushes(n,b); }); }); }
function h(x){ return x>1e-12?-x*LN(x):0; }

/* what one side believes */
function Mind(){ tables(); var P=new Float64Array(G*G), s=0, i, j; for(i=0;i<G;i++) for(j=0;j<G;j++) if(edge[j]>edge[i]+1.5){ P[i*G+j]=1; s++; } for(i=0;i<G*G;i++) P[i]/=s; this.P=P; this.think(); }
Mind.prototype.think=function(){ var P=this.P, mix=new Float32Array(C*3), known=0, best=-1, next=0, c, i, j;
  for(c=0;c<C;c++){ var m0=0,m1=0,m2=0,cond=0;
    for(i=0;i<G;i++){ var ps=S[c][i]; for(j=i;j<G;j++){ var v=P[i*G+j]; if(v<1e-9) continue; var pc=K[c][j], a=ps, b=(1-ps)*(1-pc), d=(1-ps)*pc; m0+=v*a; m1+=v*b; m2+=v*d; cond+=v*(h(a)+h(b)+h(d)); } }
    var I=h(m0)+h(m1)+h(m2)-cond; if(I>best){ best=I; next=grip[c]; }
    if(Math.max(m0,m1,m2)>=SURE) known++; mix[c*3]=m0; mix[c*3+1]=m1; mix[c*3+2]=m2; }
  this.mix=mix; this.known=known/C; this.next=next; };
Mind.prototype.see=function(n,o){ var P=this.P, Q=new Float64Array(G*G), s=0, i, j; for(i=0;i<G;i++){ var ps=slips(n,edge[i]); for(j=i;j<G;j++){ var v=P[i*G+j]; if(!v) continue; var pc=crushes(n,edge[j]); s+=Q[i*G+j]=v*(o===0?ps:o===2?(1-ps)*pc:(1-ps)*(1-pc)); } }
  if(!(s>1e-200)) return; for(i=0;i<G*G;i++) Q[i]/=s; this.P=Q; this.think(); };

/* one object, and what happens when it is gripped: 0 it slips, 1 it holds, 2 it is crushed */
function thing(rnd){ var a=2.5+rnd()*5; return {a:a,b:a+3.5+rnd()*(13-a)}; }
function gauss(rnd){ return Math.sqrt(-2*LN(1-rnd()))*Math.cos(6.283185*rnd()); }
function test(o,n,rnd){ return n<o.a*Math.exp(NOISE*gauss(rnd))?0:n>o.b*Math.exp(NOISE*gauss(rnd))?2:1; }
function careful(o,rnd){ return o.a+(o.b-o.a)*(.25+.5*rnd()); }
if(typeof window==='undefined'){ globalThis.sowldLearn={Mind:Mind,thing:thing,test:test,careful:careful,TRIES:TRIES}; return; }

var sec=document.getElementById('learn'); if(!sec) return;
var RM=document.documentElement.classList.contains('sw-rm'), PHONE=matchMedia('(max-width: 899px)').matches, DPR=Math.min(2,window.devicePixelRatio||1);
var RES=['slipped','held','crushed'], INK=[13,15,18], RED=[229,83,61], PAPER=[242,240,232];
var res=sec.querySelector('.sxl-res'), again=sec.querySelector('[data-again]'), you=sec.querySelector('[data-you]'), acts=sec.querySelector('.sxl-acts');
var range=sec.querySelector('.sxl-drag'), go=sec.querySelector('.sxl-you button'), read=sec.querySelector('.sxl-you output');

/* the pictures: 56 frames of a render on one sheet, 8 to a row. 33-41 and 53-55 are one fall: it slides out, lands on an edge, tips over */
var COLS=8, sheet=null, fw=0, fh=0;
function run(a,b){ var r=[]; for(;a<b;a++) r.push(a); return r; }
function clip(n,o,ob){ var f=run(0,6); if(o===0) return f.concat(run(6,10),run(33,42),run(53,56)); if(o===2) return f.concat(run(23,26),run(42,53));
  return f.concat(n<ob.b*.42?run(6,14):n<ob.b*.74?run(14,23):run(23,33)); }
function put(x,w,h,k,al){ if(!sheet) return; var sx=(k%COLS)*fw+1, sy=Math.floor(k/COLS)*fh+1, sw=fw-2, sh=fh-2, r=w/h; if(sw/sh>r){ var nw=sh*r; sx+=(sw-nw)*.34; sw=nw; } else { var nh=sw/r; sy+=(sh-nh)*.6; sh=nh; } x.globalAlpha=al; x.drawImage(sheet,sx,sy,sw,sh,0,0,w,h); x.globalAlpha=1; }

function Side(el){ var me=this; this.el=el; this.pic=el.querySelector('.sxl-pic'); this.str=el.querySelector('.sxl-strip'); this.num=el.querySelector('.sxl-num b'); this.cnt=el.querySelector('.sxl-cnt'); this.now=el.querySelector('.sxl-now'); this.why=el.querySelector('.sxl-why'); this.size={}; this.off=document.createElement('canvas'); this.off.width=C; this.off.height=1; this.reset(); }
Side.prototype.reset=function(){ this.mind=new Mind(); this.from=this.mind.mix; this.kfrom=this.mind.known; this.tries=[]; this.k=0; this.last=-1; this.mark=null; this.now.className='sxl-now'; this.cnt.textContent='0 / '+TRIES; this.num.textContent=Math.round(this.mind.known*100)+'%'; this.draw(1); this.paint(0,-1,0); };
Side.prototype.paint=function(k,old,mixed){ var w=this.pic.width, h=this.pic.height; if(!w||!this.size.p) return; var x=this.pic.getContext('2d'); if(old>=0&&mixed<1){ put(x,w,h,old,1); put(x,w,h,k,mixed); } else put(x,w,h,k,1); this.k=k; };
var hatch=null;
function lines(x){ if(hatch) return hatch; var s=Math.round(8*DPR), c=document.createElement('canvas'); c.width=c.height=s; var y=c.getContext('2d'); y.strokeStyle='rgba(188,196,196,.26)'; y.lineWidth=DPR; y.beginPath(); y.moveTo(-1,s+1); y.lineTo(s+1,-1); y.moveTo(-1,1); y.lineTo(1,-1); y.moveTo(s-1,s+1); y.lineTo(s+1,s-1); y.stroke(); return hatch=x.createPattern(c,'repeat'); }
/* the strip: every grip from 0 to 20 N. Hatched, it cannot tell; white, it holds; red, it slips or is crushed */
Side.prototype.draw=function(p){ var c=this.str, W=c.width, H=c.height; if(!W||!this.size.s) return; var x=c.getContext('2d'), a=this.from, b=this.mind.mix, top=7*DPR, hh=H-top-22*DPR, i, j, m=[0,0,0], o=this.off.getContext('2d'), im=o.createImageData(C,1);
  x.clearRect(0,0,W,H); x.fillStyle='#0e151e'; x.fillRect(0,top,W,hh); x.fillStyle=lines(x); x.fillRect(0,top,W,hh);
  var zone=[], cur=null;
  for(i=0;i<C;i++){ for(j=0;j<3;j++) m[j]=a[i*3+j]+(b[i*3+j]-a[i*3+j])*p; var mx=Math.max(m[0],m[1],m[2]), al=Math.max(0,Math.min(1,(mx-.5)/(SURE-.5))), hold=m[1]; al=al*al*(3-2*al); for(j=0;j<3;j++) im.data[i*4+j]=RED[j]+(PAPER[j]-RED[j])*hold; im.data[i*4+3]=al*255;
    var kind=mx>=SURE?m.indexOf(mx):-1; if(cur&&cur.k===kind) cur.b=i+1; else { cur={k:kind,a:i,b:i+1}; zone.push(cur); } }
  o.putImageData(im,0,0); x.imageSmoothingEnabled=true; x.drawImage(this.off,0,0,C,1,0,top,W,hh);
  x.font='500 '+(10.5*DPR)+'px Jost, "Jost Fallback", sans-serif'; x.textAlign='center'; x.textBaseline='middle';
  zone.forEach(function(z){ if(z.k<0) return; var t=['slips','holds','crushes'][z.k], w=(z.b-z.a)/C*W; if(x.measureText(t).width+14*DPR>w) return; x.fillStyle='rgb('+INK+')'; x.fillText(t,(z.a+z.b)/2/C*W,top+hh/2+.5*DPR); });
  this.tries.forEach(function(q,n){ var px=q.n/MAX*W, py=top+hh+(6+(n%2)*8)*DPR; x.beginPath(); x.arc(Math.max(4*DPR,Math.min(W-4*DPR,px)),py,2.8*DPR,0,6.3); if(q.o===1){ x.lineWidth=1.3*DPR; x.strokeStyle='rgb('+PAPER+')'; x.stroke(); } else { x.fillStyle='rgb('+RED+')'; x.fill(); } });
  if(this.mark!==null){ var gx=this.mark/MAX*W; x.fillStyle='#04070d'; x.fillRect(gx-2.5*DPR,0,5*DPR,top+hh); x.fillStyle='#fff'; x.fillRect(gx-.9*DPR,0,1.8*DPR,top+hh); } };

var L=new Side(sec.querySelector('[data-side="copy"]')), R=new Side(sec.querySelector('[data-side="try"]')), both=[L,R];
var ob=null, phase='idle', clock=0, t0=0, prev=0, raf=0, on=false, near=false, manual=false, started=false, rnd=Math.random;

function count(){ return R.tries.length; }
function start(mine){ manual=mine; ob=thing(rnd); hatch=null; both.forEach(function(s){ s.reset(); }); res.textContent=mine?'Drag the handle to set your grip, then press Grip. You learn what the machine learns: whether it held.':''; acts.classList.remove('sxl-end'); you.textContent=mine?'Watch it learn':'Your turn'; again.textContent='Another object'; sec.classList.toggle('sxl-mine',mine); L.el.querySelector('h3').textContent=mine?'You':'It copies a careful person'; L.why.textContent='does what the person did'; L.el.querySelector('.sxl-num span').textContent=mine?'of grips you can predict':'of grips it can predict'; L.mark=mine?+range.value:null; R.why.textContent='starts where it knows least'; go.disabled=false; phase=mine?'wait':'try'; if(!mine) begin(null); kick(); }
/* both sides grip at the same moment */
function begin(n){ var c=count(); [[L,n===null?careful(ob,rnd):n],[R,R.mind.next]].forEach(function(q){ var s=q[0]; s.n=q[1]; s.o=test(ob,s.n,rnd); s.last=s.k; s.f=clip(s.n,s.o,ob); s.mark=0; s.now.className='sxl-now sxl-on'; s.now.firstChild.textContent=s.n.toFixed(1)+' N'; s.now.lastChild.textContent=''; });
  R.why.textContent=c?'next: '+R.n.toFixed(1)+' N, where it knows least':'first: '+R.n.toFixed(1)+' N, in the middle of what it does not know'; phase='try'; t0=clock; }
function learnt(){ both.forEach(function(s){ s.from=s.mind.mix; s.kfrom=s.mind.known; s.mind.see(s.n,s.o); s.tries.push({n:s.n,o:s.o}); s.cnt.textContent=s.tries.length+' / '+TRIES; }); phase='learn'; t0=clock; }
function fails(s){ return s.tries.filter(function(q){ return q.o!==1; }).length; }
function pc(s){ return Math.round(s.mind.known*100); }
function finish(){ phase='end'; if(!manual) L.why.textContent='never went near the edges'; R.why.textContent='went looking for both edges'; both.forEach(function(s){ s.mark=null; s.draw(1); }); var f=fails(R), l=pc(L), r=pc(R), T='<small>What was true: it slips under '+ob.a.toFixed(1)+' N and is crushed over '+ob.b.toFixed(1)+' N.</small>';
  if(manual) res.innerHTML=(l>=r?'<b>You won, '+l+'% to '+r+'%.</b> Few people do. If you enjoyed it, we should talk.':'<b>You: '+l+'%. The machine: '+r+'%.</b> Same object, same ten tries. It went to the edges on purpose.')+T;
  else res.innerHTML='<b>'+(fails(L)?'The copy can predict '+l+'% of grips.':'The copy never failed, and it can predict only '+l+'% of grips.')+'</b> The other failed '+f+(f===1?' time':' times')+' and can predict '+r+'%.'+T;
  acts.classList.add('sxl-end'); again.textContent=manual?'Play again':'Another object'; you.textContent=manual?'Watch it learn':'Your turn'; }

function frame(now){ raf=0; if(!on||document.hidden) return; clock+=prev?Math.min(50,now-prev):16; prev=now; var t=clock-t0, n=count();
  if(phase==='try'){ var dt=n<3||manual?1000/24:1000/38, all=true; both.forEach(function(s){ var i=Math.floor(t/dt), e=s.f.length-1; if(i<e) all=false; i=Math.min(i,e); var mv=Math.min(1,t/(dt*6)); s.mark=s.n*(1-Math.pow(1-mv,3)); if(i===e&&!s.now.lastChild.textContent){ s.now.lastChild.textContent=RES[s.o]; s.now.classList.toggle('sxl-bad',s.o!==1); }
      if(i<3&&s.last>=0) s.paint(s.f[i],s.last,Math.min(1,t/(dt*3))); else { s.last=-1; if(s.k!==s.f[i]) s.paint(s.f[i],-1,1); } s.draw(1); });
    if(all){ phase='rest'; t0=clock; } }
  else if(phase==='rest'){ if(t>(n<3||manual?420:200)) learnt(); }
  else if(phase==='learn'){ var q=Math.min(1,t/(n<4||manual?520:300)), z=q*q*(3-2*q); both.forEach(function(s){ s.draw(z); s.num.textContent=Math.round((s.kfrom+(s.mind.known-s.kfrom)*z)*100)+'%'; });
    if(q===1){ if(n>=TRIES) finish(); else if(manual){ phase='wait'; R.mark=null; R.draw(1); L.mark=+range.value; L.draw(1); go.disabled=false; } else begin(null); } }
  if(phase==='try'||phase==='rest'||phase==='learn') raf=requestAnimationFrame(frame); }
function kick(){ if(!raf&&on&&!document.hidden){ prev=0; raf=requestAnimationFrame(frame); } }
function play(){ if(started||!on||(!sheet&&!late)) return; started=true; if(RM) whole(); else start(false); }
/* asked for less motion: the ten tries at once, and how they end */
function whole(){ ob=thing(rnd); both.forEach(function(s){ s.reset(); }); for(var i=0;i<TRIES;i++) [[L,careful(ob,rnd)],[R,R.mind.next]].forEach(function(q){ var s=q[0]; s.n=q[1]; s.o=test(ob,s.n,rnd); s.mind.see(s.n,s.o); s.tries.push({n:s.n,o:s.o}); });
  both.forEach(function(s){ s.from=s.mind.mix; s.cnt.textContent=TRIES+' / '+TRIES; s.num.textContent=pc(s)+'%'; var f=clip(s.n,s.o,ob); s.paint(f[f.length-1],-1,1); s.now.className='sxl-now sxl-on'+(s.o!==1?' sxl-bad':''); s.now.firstChild.textContent=s.n.toFixed(1)+' N'; s.now.lastChild.textContent=RES[s.o]; }); finish(); }

go.addEventListener('click',function(){ if(phase!=='wait') return; go.disabled=true; begin(+range.value); kick(); });
range.addEventListener('input',function(){ if(+range.value<.5) range.value=.5; read.textContent=(+range.value).toFixed(1)+' N'; if(phase==='wait'){ L.mark=+range.value; L.draw(1); } });
again.addEventListener('click',function(){ if(RM&&!manual) whole(); else start(manual); });
you.addEventListener('click',function(){ if(manual&&RM){ sec.classList.remove('sxl-mine'); manual=false; whole(); } else start(!manual); });
document.addEventListener('visibilitychange',kick);

/* sizes come from an observer, so nothing measures the page */
var ro=new ResizeObserver(function(es){ es.forEach(function(e){ var c=e.target, w=Math.round(e.contentRect.width*DPR), hh=Math.round(e.contentRect.height*DPR); if(!w||(c.width===w&&c.height===hh)) return; c.width=w; c.height=hh; hatch=null; both.forEach(function(s){ if(s.pic===c){ s.size.p=1; s.paint(s.k,-1,1); } if(s.str===c){ s.size.s=1; s.draw(1); } }); }); });
both.forEach(function(s){ ro.observe(s.pic); ro.observe(s.str); });

/* the sheet is fetched when the section is a screen away, or before */
var late=false;
function fetchSheet(){ if(near) return; near=true; var u=sec.getAttribute(PHONE?'data-small':'data-sheet'), V='?v=2'; setTimeout(function(){ late=true; play(); },6000);
  function got(im){ sheet=im; fw=im.width/COLS; fh=im.height/7; both.forEach(function(s){ s.paint(s.k,-1,1); s.el.classList.add('sxl-ready'); }); play(); }
  function plain(s){ var i=new Image(); i.onload=function(){ (i.decode?i.decode():Promise.resolve()).then(function(){ got(i); },function(){ got(i); }); }; i.onerror=function(){ if(s!==u+'.webp'+V) plain(u+'.webp'+V); }; i.src=s; }
  plain(u+'.avif'+V); }
new IntersectionObserver(function(es){ if(es[0].isIntersecting) fetchSheet(); },{rootMargin:'100% 0px'}).observe(sec);
/* or earlier, once the page is up and quiet: it is a big sheet, and unpacking it while the three pictures above slide open
   was one of the things that made them stutter. On a slow line it waits for the section */
(function(){ var net=navigator.connection||{}; if(net.saveData||/2g|3g/.test(net.effectiveType||'')) return; function soon(){ setTimeout(fetchSheet,1800); } if(document.readyState==='complete') soon(); else addEventListener('load',soon); })();
new IntersectionObserver(function(es){ on=es[es.length-1].intersectionRatio>=.2; if(on){ play(); kick(); } },{threshold:[0,.2,.5]}).observe(sec.querySelector('.sxl'));
})();
