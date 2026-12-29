// friendlink.mjs DIR FRIEND SENDER: on the guest's own page writes the two names on the tag and gives back the friend's link
import { createRequire } from "module"; import fs from "fs";
const { chromium } = createRequire("/")("playwright");
const [,, dir, friend, sender] = process.argv; const url = fs.readFileSync(`${dir}/claim.txt`, "utf8").trim();
const b = await chromium.launch(); const c = await b.newContext({ storageState: `${dir}/guest.json`, viewport: { width: 393, height: 852 }, isMobile: true, hasTouch: true, locale: "en-GB" });
const p = await c.newPage(); await p.goto(url, { waitUntil: "networkidle" });
const boxes = p.locator("section input[type=text], form input[type=text], input:not([type=hidden])");
console.log(await boxes.evaluateAll((all) => all.map((e) => [e.name, e.placeholder, e.id].join("|"))));
const fill = async (hint, text) => { const i = p.getByPlaceholder(hint).first(); await i.scrollIntoViewIfNeeded(); await i.fill(text); await i.blur(); await p.waitForTimeout(900); };
await fill(/friend/i, friend); await fill(/your name/i, sender); await p.waitForTimeout(1500);
const wa = await p.locator('a[href*="wa.me"]').first().getAttribute("href"); const text = decodeURIComponent(wa.split("text=")[1]); console.log(text);
fs.writeFileSync(`${dir}/friend.txt`, text.match(/https?:\/\/\S+/g).at(-1)); await p.screenshot({ path: `${dir}/tag.png` }); await b.close();
