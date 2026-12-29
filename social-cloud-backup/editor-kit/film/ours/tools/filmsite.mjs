// filmsite.mjs OUT_DIR name "what the owner writes" ...   (the site's own agent, filmed full screen, 1080x1920)
import { createRequire } from "module"; import fs from "fs"; import { execFileSync } from "child_process";
const { chromium } = createRequire("/")("playwright");
const [,, dir, ...pairs] = process.argv; const base = process.env.BASE ?? "http://127.0.0.1:3100"; const W=+(process.env.W??400), H=Math.round(W*16/9);
const b = await chromium.launch({args:[`--force-device-scale-factor=${1080/W}`,`--window-size=${W},${H}`,"--hide-scrollbars"]});
for (let i=0;i<pairs.length;i+=2) {
  const name=pairs[i], say=pairs[i+1];
  const c = await b.newContext({ viewport:null, hasTouch:true, locale:"en-GB" });
  await c.addCookies([{name:"socialperks_locale",value:"en",url:base}]);
  const p = await c.newPage(); await p.goto(base+"/#agent",{waitUntil:"domcontentloaded",timeout:50000}); await p.waitForTimeout(1500);
  const box = p.locator("#agent input").first(); await box.scrollIntoViewIfNeeded(); await p.waitForFunction(()=>/when is it quiet/.test(document.querySelector("section#agent")?.innerText.replace(/\s+/g," ")??""),null,{timeout:40000}).catch(()=>console.log("no greeting seen")); await p.waitForTimeout(1500);
  await p.evaluate(() => {
    const input = document.querySelector("#agent input"); let card = input.closest("form").parentElement;
    while (card.parentElement && card.getBoundingClientRect().height < 260) card = card.parentElement;
    window.__card = card; let e = card;
    while (e && e !== document.body) { for (const s of e.parentElement.children) if (s !== e && !["STYLE","SCRIPT","LINK"].includes(s.tagName)) s.style.setProperty("display","none","important"); e = e.parentElement; }
    e = card.parentElement; while (e && e !== document.documentElement) { Object.assign(e.style,{padding:"0",margin:"0",background:"#04070d",maxWidth:"none",border:"0",boxShadow:"none",borderRadius:"0",display:"block",overflow:"visible",contentVisibility:"visible",contain:"none",transform:"none"}); e = e.parentElement; }
    document.documentElement.style.background="#04070d"; document.body.style.padding="0 14px 260px"; card.style.marginTop="196px"; card.style.width="100%"; card.style.zoom="1.06"; window.scrollTo(0,0);
    const top=document.createElement("div"); top.id="film-top"; top.style.cssText="position:fixed;inset:0 0 auto 0;height:186px;z-index:9999;background:linear-gradient(#04070d 92%,rgba(4,7,13,0));font-family:var(--font-geist),sans-serif;color:#fff";
    top.innerHTML='<div style="position:absolute;left:50%;top:62px;transform:translateX(-50%);display:flex;align-items:center;gap:8px;height:38px;padding:0 18px;border-radius:12px;background:#1a1f29;font-size:17px;letter-spacing:-.015em;white-space:nowrap"><svg width="12" height="14" viewBox="0 0 12 14" fill="none" stroke="#9aa3b2" stroke-width="1.6"><rect x="1" y="6" width="10" height="7" rx="1.8"/><path d="M3.4 6V4.2a2.6 2.6 0 0 1 5.2 0V6"/></svg>trysocialperks.com</div><div id="film-say" style="position:absolute;left:0;right:0;top:118px;text-align:center;font-size:31px;font-weight:600;letter-spacing:-.045em;transition:opacity .16s">When are you empty?</div>';
    document.body.append(top);
    const st=document.createElement("style"); st.textContent="nextjs-portal,[role=progressbar],.sp-progress,.fixed{display:none!important} html{scroll-behavior:auto!important} ::-webkit-scrollbar{display:none} *{caret-color:#c2412d}"; document.head.append(st);
  });
  await p.waitForTimeout(400); await p.screenshot({path:`${dir}/${name}-0.png`});
  const s = await c.newCDPSession(p); const f=[]; const tmp=`${dir}/${name}`; fs.mkdirSync(tmp,{recursive:true});
  s.on("Page.screencastFrame", async (e) => { f.push(e.metadata.timestamp); fs.writeFileSync(`${tmp}/${String(f.length-1).padStart(4,"0")}.jpg`, Buffer.from(e.data,"base64")); await s.send("Page.screencastFrameAck",{sessionId:e.sessionId}).catch(()=>{}); });
  await s.send("Page.startScreencast",{format:"jpeg",quality:95,maxWidth:1080,maxHeight:1920,everyNthFrame:1});
  const t0=Date.now(), at=(ms)=>p.waitForTimeout(Math.max(0,ms-(Date.now()-t0)));
  await box.tap(); await at(350); await box.pressSequentially(say,{delay:46}); await p.waitForTimeout(350); const sent=(Date.now()-t0)/1000;
  await p.keyboard.press("Enter"); await p.waitForFunction(()=>/Activate your venue/.test(window.__card.innerText),null,{timeout:15000}); const shown=(Date.now()-t0)/1000;
  await p.evaluate(()=>{ const e=document.querySelector("#film-say"); e.style.opacity=0; setTimeout(()=>{ e.textContent="That\u2019s the plan. Free."; e.style.opacity=1; },170); });
  await p.waitForTimeout(350);
  // down to the message for the friend, as a thumb would
  await p.evaluate(() => { const el=[...window.__card.querySelectorAll("*")].filter(e=>/Hours to fill/.test(e.textContent)).at(-1); const from=scrollY, h=Math.max(0,scrollY+el.getBoundingClientRect().top-222); const a=performance.now(); const go=(n)=>{ const k=Math.min(1,(n-a)/700); scrollTo(0,from+(h-from)*(1-(1-k)**3)); if(k<1) requestAnimationFrame(go); }; requestAnimationFrame(go); });
  await p.waitForTimeout(3600); await s.send("Page.stopScreencast"); await p.screenshot({path:`${dir}/${name}-9.png`});
  let list=""; for (let k=0;k<f.length;k++) list+=`file '${name}/${String(k).padStart(4,"0")}.jpg'\nduration ${(k+1<f.length?Math.max(.001,f[k+1]-f[k]):.5).toFixed(4)}\n`;
  fs.writeFileSync(`${tmp}.txt`,list);
  execFileSync("ffmpeg",["-y","-v","error","-f","concat","-safe","0","-i",`${tmp}.txt`,"-vf","fps=30,scale=1080:1920:flags=lanczos,format=yuv420p","-c:v","libx264","-crf","15","-preset","veryfast",`${dir}/${name}.mp4`]);
  console.log(name,"frames",f.length,"seconds",(f.at(-1)-f[0]).toFixed(1),"sent at",sent.toFixed(2),"plan at",shown.toFixed(2)); await c.close();
}
await b.close();
