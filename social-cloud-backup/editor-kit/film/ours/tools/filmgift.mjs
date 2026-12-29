// filmgift.mjs DIR OUT_NAME [SECONDS_BEFORE] [SECONDS_AFTER]: the friend's phone while the gift opens, one frame at a time (1080x1920, 30 a second)
import { createRequire } from "module"; import fs from "fs"; import { execFileSync } from "child_process";
const { chromium } = createRequire("/")("playwright");
const [,, dir, name, before = "1.2", after = "5.5"] = process.argv; const here = process.env.FILM ?? "/tmp/film"; const clock = new URL("./clock.js", import.meta.url).pathname;
const link = fs.readFileSync(`${dir}/friend.txt`, "utf8").trim().replace(/^https?:\/\/[^/]+/, process.env.BASE ?? "http://127.0.0.1:3000");
const tmp = `${here}/w/frames-${name}`; fs.mkdirSync(tmp, { recursive: true }); for (const f of fs.readdirSync(tmp)) fs.unlinkSync(`${tmp}/${f}`);
const b = await chromium.launch(); const c = await b.newContext({ viewport: { width: 400, height: 711 }, deviceScaleFactor: 2.7, isMobile: true, hasTouch: true, locale: "en-GB" });
await c.addInitScript({ path: clock });
const p = await c.newPage(); p.on("pageerror", (e) => console.log("error", e.message.slice(0, 200)));
await p.goto(link, { waitUntil: "domcontentloaded" }); await p.waitForSelector(".gift-live", { timeout: 40000 }); await p.waitForTimeout(3500);
const s = await c.newCDPSession(p); let n = 0; const t0 = Date.now();
const frame = async () => { await p.evaluate(() => { window.__step(1000 / 30); return new Promise((r) => { const m = new MessageChannel(); m.port1.onmessage = () => r(); m.port2.postMessage(0); }); }); const { data } = await s.send("Page.captureScreenshot", { format: "jpeg", quality: 94 }); fs.writeFileSync(`${tmp}/${String(n++).padStart(4, "0")}.jpg`, Buffer.from(data, "base64")); };
await p.addStyleTag({ content: '*:focus,*:focus-visible{outline:none!important}' });
await p.evaluate(() => window.__hold());
for (let i = 0; i < Math.round(before * 30); i++) await frame();
// the finger: a soft circle that lands on the button
await p.evaluate(() => { const e = [...document.querySelectorAll("button")].find((x) => /Pull the ribbon/.test(x.innerText)); const r = e.getBoundingClientRect(); const d = document.createElement("div"); d.id = "finger"; d.style.cssText = `position:fixed;z-index:99999;left:${r.left + r.width * .62 - 27}px;top:${r.top + r.height / 2 - 27}px;width:54px;height:54px;border-radius:50%;background:rgba(255,255,255,.42);box-shadow:0 0 0 1.5px rgba(255,255,255,.75),0 6px 18px rgba(0,0,0,.28);pointer-events:none;opacity:0;transform:scale(1.5)`; document.body.append(d); });
for (let i = 1; i <= 7; i++) { await p.evaluate((k) => { const d = document.getElementById("finger"); d.style.opacity = String(Math.min(1, k * 1.4)); d.style.transform = `scale(${1.5 - .6 * k})`; }, i / 7); await frame(); }
await p.evaluate(() => { [...document.querySelectorAll("button")].find((x) => /Pull the ribbon/.test(x.innerText)).click(); }); const tap = n;
for (let i = 0; i < Math.round(after * 30); i++) { if (i <= 8) await p.evaluate((k) => { const d = document.getElementById("finger"); d.style.opacity = String(1 - k); d.style.transform = `scale(${.9 + .5 * k})`; }, i / 8); await frame(); if (i === 20) console.log("ms a frame", Math.round((Date.now() - t0) / n)); }
await b.close();
const make = (out, extra, crf) => execFileSync("ffmpeg", ["-y", "-v", "error", "-framerate", "30", "-i", `${tmp}/%04d.jpg`, "-vf", `scale=${extra}:flags=lanczos,format=yuv420p`, "-c:v", "libx264", "-crf", crf, "-preset", "veryfast", out]);
make(`${here}/clips/${name}.mp4`, "1080:1920", "15"); make(`${here}/clips360/${name}.mp4`, "360:640", "26");
console.log(name, "frames", n, "seconds", (n / 30).toFixed(2), "tap at", (tap / 30).toFixed(2));
