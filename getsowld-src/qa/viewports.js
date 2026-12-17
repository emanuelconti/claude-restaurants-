// Screenshots the first screen at common sizes and reports anything wider than the screen
// (rows that scroll sideways on purpose, like the cards in #places on tablets, are not counted).
// SITE=http://localhost:8765/ OUT=getsowld-src/qa-out node getsowld-src/qa/viewports.js   (expected: sw equals W, bad [])
const {chromium}=require('playwright'); const fs=require('fs');
const SITE=process.env.SITE||'http://localhost:8765/'; const OUT=process.env.OUT||'getsowld-src/qa-out';
(async()=>{ fs.mkdirSync(OUT,{recursive:true});
 const b=await chromium.launch({args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
 const sizes=[[1920,1080],[1440,900],[1366,768],[1280,720],[1024,768],[768,1024],[414,896],[390,844],[360,740],[320,640]];
 for(const [w,h] of sizes){
  const p=await b.newPage({viewport:{width:w,height:h}});
  const errs=[]; p.on('pageerror',e=>errs.push(e.message));
  await p.goto(SITE,{waitUntil:'load'}); await p.waitForTimeout(2500);
  await p.screenshot({path:`${OUT}/hero-${w}x${h}.png`});
  const ov=await p.evaluate(()=>{const W=document.documentElement.clientWidth;const bad=[];document.querySelectorAll('body *').forEach(e=>{const r=e.getBoundingClientRect(); if(r.width>0&&r.right>W+1&&getComputedStyle(e).position!=='fixed'){let a=e,clipped=false;while(a&&a!==document.body){const cs=getComputedStyle(a);if(a!==e&&(cs.overflowX!=='visible')){clipped=true;break}a=a.parentElement}if(!clipped)bad.push(String(e.className&&e.className.baseVal===undefined?e.className:e.tagName).slice(0,60)+' '+Math.round(r.right))}});return {sw:document.documentElement.scrollWidth,W,bad:bad.slice(0,8)}});
  console.log(w+'x'+h, JSON.stringify(ov), errs.length?('ERR '+errs.join(' | ')):'');
  await p.close(); }
 await b.close(); })();
