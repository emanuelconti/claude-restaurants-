// Films the first load the way LinkedIn's in-app browser sees it (iPhone, 4x slower CPU, 150 ms latency, 6 Mbps).
// Every frame is saved: look for a white frame once the page shows, a dark disc, a jump between the poster and the
// live globe, text in a fallback font or empty buttons. Header and hero text fade in once, when their fonts are ready.
// SITE=http://localhost:8765/ OUT=getsowld-src/qa-out/film node getsowld-src/qa/film.js
const {chromium,devices}=require('playwright'); const fs=require('fs');
const SITE=process.env.SITE||'http://localhost:8765/'; const OUT=process.env.OUT||'getsowld-src/qa-out/film';
(async()=>{ fs.mkdirSync(OUT,{recursive:true});
const b=await chromium.launch(); const ctx=await b.newContext({...devices['iPhone 13'],deviceScaleFactor:1,userAgent:devices['iPhone 13'].userAgent+' LinkedInApp'});
const p=await ctx.newPage(); const cdp=await ctx.newCDPSession(p);
await cdp.send('Network.emulateNetworkConditions',{offline:false,latency:150,downloadThroughput:6e6/8,uploadThroughput:1e6/8});
await cdp.send('Emulation.setCPUThrottlingRate',{rate:4});
const frames=[]; await cdp.send('Page.startScreencast',{format:'jpeg',quality:60,everyNthFrame:1});
cdp.on('Page.screencastFrame',async f=>{frames.push({t:f.metadata.timestamp,d:f.data}); try{await cdp.send('Page.screencastFrameAck',{sessionId:f.sessionId});}catch(e){}});
const t0=Date.now()/1000; await p.goto(SITE,{waitUntil:'load'}).catch(()=>{});
await new Promise(r=>setTimeout(r,4000)); await cdp.send('Page.stopScreencast');
frames.forEach((f,i)=>fs.writeFileSync(`${OUT}/f-${String(i).padStart(3,'0')}-${Math.round((f.t-t0)*1000)}ms.jpg`,Buffer.from(f.d,'base64')));
const m=await p.evaluate(()=>{const n=performance.getEntriesByType('navigation')[0];const pt=performance.getEntriesByType('paint');return {fcp:Math.round((pt.find(x=>x.name==='first-contentful-paint')||{}).startTime),domReady:Math.round(n.domContentLoadedEventEnd),load:Math.round(n.loadEventEnd)}});
console.log('frames',frames.length,'in',OUT,JSON.stringify(m));
await b.close();})();
