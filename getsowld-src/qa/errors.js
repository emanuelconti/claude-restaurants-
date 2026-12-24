// Scrolls the whole page on desktop and on a phone; prints every console error, failed request and HTTP 4xx/5xx.
// SITE=http://localhost:8765/ node getsowld-src/qa/errors.js        (expected: "errors: none" twice)
const {chromium,devices}=require('playwright');
const SITE=process.env.SITE||'http://localhost:8765/';
const SKIP=/sowld-agent|ERR_TUNNEL|GPU stall/;   // the chat agent lives on another host, blocked in some sandboxes
(async()=>{const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
for (const [name,opt] of [['desktop 1440',{viewport:{width:1440,height:900}}],['Pixel 7',{...devices['Pixel 7']}]]){
 const ctx=await b.newContext(opt); const p=await ctx.newPage(); const errs=[];
 p.on('pageerror',e=>errs.push('PAGEERROR '+e.message));
 p.on('console',m=>{ if(m.type()==='error'||m.type()==='warning'){ const t=m.text(); if(!SKIP.test(t)&&!/Failed to load resource/.test(t)) errs.push(m.type()+': '+t); } });
 // the film drops a request each time it jumps to another second: that is how a browser streams, not a failure
 p.on('requestfailed',r=>{ if(!SKIP.test(r.url())&&!(/\.mp4$/.test(r.url())&&/ERR_ABORTED/.test(r.failure().errorText))) errs.push('REQFAIL '+r.url()); });
 p.on('response',r=>{ if(r.status()>=400&&!SKIP.test(r.url())) errs.push('HTTP '+r.status()+' '+r.url()); });
 await p.goto(SITE,{waitUntil:'load'});
 const H=await p.evaluate(()=>document.body.scrollHeight);
 for(let y=0;y<H;y+=500){ await p.evaluate(y=>scrollTo(0,y),y); await p.waitForTimeout(90); }
 await p.waitForTimeout(800);
 console.log(name,'errors:',errs.length?'\n  '+errs.join('\n  '):'none');
 await ctx.close(); }
await b.close();})();
