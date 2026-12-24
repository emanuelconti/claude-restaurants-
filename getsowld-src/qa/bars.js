// The browser inside an app (LinkedIn, Instagram, WhatsApp): its bars slide while the page is scrolled, so the page's own
// height changes. The Earth and the page must keep one size, and what is pinned (the triptych) must still fill the screen
// once the bars are gone. SITE=http://localhost:8765/ node getsowld-src/qa/bars.js
const {chromium}=require('playwright'); const SITE=process.env.SITE||'http://localhost:8765/';
const UA='Mozilla/5.0 (iPhone; CPU iPhone OS 18_1 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Mobile/15E148 [LinkedInApp]/9.30';
(async()=>{
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}); let bad=0;
 for(const [w,h0] of [[393,659],[390,744],[430,820],[360,600]]){
  const p=await (await b.newContext({viewport:{width:w,height:h0},screen:{width:w,height:h0+193},isMobile:true,hasTouch:true,userAgent:UA})).newPage();
  await p.addInitScript(()=>{ WebGLRenderingContext.prototype.drawArrays=function(){}; });
  await p.goto(SITE,{waitUntil:'load'}); await p.waitForTimeout(1500);
  const read=()=>p.evaluate(()=>{ const g=document.querySelector('.sx-globe').getBoundingClientRect(), t=document.querySelector('.sx-tri').getBoundingClientRect(); return [g.width,g.top+scrollY,document.documentElement.scrollHeight,t.top+scrollY,t.height].map(x=>Math.round(x*10)/10).join(' '); });
  const seen=new Set([await read()]); let band=0;
  for(const d of [31,66,86,-20,0,81]){ await p.setViewportSize({width:w,height:h0+d}); await p.evaluate(()=>scrollBy(0,60)); await p.waitForTimeout(160); seen.add(await read()); band=Math.max(band,await p.evaluate(()=>innerHeight-document.querySelector('.sx-tri-pin').offsetHeight)); }
  console.log(w+'x'+h0, seen.size===1?'one size: '+[...seen][0]:'CHANGES '+[...seen].join(' | '), band>0?'BAND of '+band+' px under the triptych':'no band'); if(seen.size>1||band>0) bad++;
  await p.context().close(); }
 await b.close(); process.exit(bad?1:0); })();
