// The CSS purge (purge.py) must drop only rules that can never apply. Every dropped selector, without its :hover,
// :focus, ::before and similar parts, is looked up in the page in each state: every section scrolled into view,
// open menu, FAQ, toggles, tabs, dialog. Expected: "matching an element: 0" on desktop and on phone.
// Run build.py first (it writes qa-out/purged.json), then: SITE=http://localhost:8765/ node getsowld-src/qa/purge.js
const {chromium,devices}=require('playwright'); const fs=require('fs'); const path=require('path');
const SITE=process.env.SITE||'http://localhost:8765/';
const SELS=JSON.parse(fs.readFileSync(path.join(__dirname,'..','qa-out','purged.json'),'utf8'));
const DYN='hover|focus|focus-visible|focus-within|active|visited|link|any-link|target|checked|disabled|enabled|placeholder-shown|invalid|valid|required|optional|read-only|read-write|open|popover-open|user-invalid|user-valid|autofill|default|indeterminate|in-range|out-of-range|playing|paused';
const PE='before|after|placeholder|selection|marker|backdrop|file-selector-button|first-line|first-letter|details-content|-webkit-[a-z-]+|-moz-[a-z-]+';
function base(s){
  s=s.replace(new RegExp('::?('+PE+')(\\([^)]*\\))?','g'),'').replace(new RegExp(':('+DYN+')(?![\\w-])','g'),'').trim();
  s=s.replace(/[>+~]\s*$/,'').trim(); return s||'*'; }
const LIST=[...new Set(SELS.map(base))];
(async()=>{ const b=await chromium.launch(); let total=0;
for(const kind of ['desktop','phone']){
  const ctx=await b.newContext(kind==='phone'?{...devices['iPhone 13']}:{viewport:{width:1440,height:900}});
  const p=await ctx.newPage(); await p.goto(SITE,{waitUntil:'load'}); await p.waitForTimeout(800);
  const hits=new Map(); let bad=0;
  const look=async(state)=>{
    const r=await p.evaluate(L=>{ const h=[]; let bad=0; for(const s of L){ try{ if(document.querySelector(s)) h.push(s); }catch(e){ bad++; } } return {h,bad}; },LIST);
    r.h.forEach(s=>{ if(!hits.has(s)) hits.set(s,state); }); bad=r.bad; };
  await look('initial');
  const H=await p.evaluate(()=>document.documentElement.scrollHeight);
  for(let y=0;y<H;y+=500){ await p.evaluate(y=>scrollTo(0,y),y); await p.waitForTimeout(40); }
  await p.waitForTimeout(500); await look('scrolled'); await p.evaluate(()=>scrollTo(0,0)); await p.waitForTimeout(300);
  if(kind==='phone'){ await p.click('.sx-burger').catch(()=>{}); await p.waitForTimeout(400); await look('menu'); await p.click('.sx-burger').catch(()=>{}); await p.waitForTimeout(300); }
  for(const f of (await p.$$('#faq summary')).slice(0,4)) await f.click().catch(()=>{});
  await look('faq');
  for(const t of (await p.$$('button[aria-pressed="false"]')).slice(0,6)) await t.click().catch(()=>{});
  await look('toggles');
  for(const t of await p.$$('[role=tab]')){ await t.click().catch(()=>{}); await p.waitForTimeout(150); await look('tabs'); }
  await p.click('.sx-ask button').catch(()=>{}); await p.waitForTimeout(200); await look('form with errors');
  await p.click('[data-you]').catch(()=>{}); await p.waitForTimeout(300); await look('your turn');
  await p.evaluate(()=>{ const a=document.querySelector('.sx-open a.sx-pill'); if(a) a.click(); }); await p.waitForTimeout(600); await look('dialog');
  await p.keyboard.press('Escape');
  console.log(kind,'dropped selectors checked:',LIST.length,'(not checkable: '+bad+')','matching an element:',hits.size);
  for(const [s,st] of hits) console.log('   ',st,s);
  total+=hits.size; await ctx.close(); }
await b.close(); process.exit(total?1:0); })();
