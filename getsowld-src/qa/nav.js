// Clicks header and footer links and prints where each section lands (expected: about 96, or 0 to 128).
// Sections far down are drawn lazily (content-visibility), so this catches links that stop short.
// Then, on a phone, opens the menu: the header must stay where it is (it once shared a class with a card, and moved).
// SITE=http://localhost:8765/ node getsowld-src/qa/nav.js
const {chromium}=require('playwright');
const SITE=process.env.SITE||'http://localhost:8765/';
(async()=>{const b=await chromium.launch(); const p=await b.newPage({viewport:{width:1440,height:900}});
await p.goto(SITE,{waitUntil:'load'}); await p.waitForTimeout(800);
const top=h=>p.evaluate(h=>Math.round(document.querySelector(h).getBoundingClientRect().top),h);
for(const h of await p.$$eval('.sx-nav a[href^="#"]',a=>a.map(x=>x.getAttribute('href')))){
  await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(300);
  await p.click(`.sx-nav a[href="${h}"]`); await p.waitForTimeout(2400);
  console.log('header', h, await top(h));
}
await p.evaluate(()=>scrollTo(0,document.body.scrollHeight)); await p.waitForTimeout(500);
await p.click('.sx-ft a[href="#invest"]'); await p.waitForTimeout(2400);
console.log('footer #invest', await top('#invest'));
// addresses people may have kept from the page before 24 December 2026: each lands on the section in its place
for(const h of ['#experiment','#models','#plans','#places','#ambassador-point']){
  await p.goto('about:blank'); await p.goto(SITE+h,{waitUntil:'load'}); await p.waitForTimeout(2200); console.log('address', h, await top(h)); }
const ph=await (await b.newContext({viewport:{width:390,height:754},isMobile:true,hasTouch:true})).newPage(); await ph.goto(SITE,{waitUntil:'load'}); await ph.waitForTimeout(900);
const logo=()=>ph.evaluate(()=>{const r=document.querySelector('.sx-hd .sx-logo').getBoundingClientRect(); return Math.round(r.left)+','+Math.round(r.top)}); const was=await logo();
await ph.locator('.sx-burger').tap(); await ph.waitForTimeout(700); const is=await logo(); console.log('menu', was===is?'the header stays':'THE HEADER MOVES '+was+' to '+is);
await b.close();})();
