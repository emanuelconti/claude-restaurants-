// filmshop.mjs OUT_DIR KEY HANDLE COLOUR [KEY HANDLE COLOUR ...]: the real page of a hoodie on goodmessagestudio.com, as on a phone, before and after "Add to cart" (two tall pictures, 1080 wide)
import { createRequire } from "module"; import fs from "fs";
const { chromium } = createRequire("/")("playwright");
const [,, dir, ...jobs] = process.argv; fs.mkdirSync(dir, { recursive: true });
const shop = JSON.parse(await (await fetch("https://goodmessagestudio.com/products.json?limit=250")).text().catch(() => "null") ?? "null") ?? null;
const products = shop?.products ?? JSON.parse(fs.readFileSync(process.env.SHOP, "utf8")).products;
const b = await chromium.launch();
const c = await b.newContext({ viewport: { width: 400, height: 1500 }, deviceScaleFactor: 2.7, isMobile: true, hasTouch: true, locale: "en-SG", userAgent: "Mozilla/5.0 (iPhone; CPU iPhone OS 18_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/18.0 Mobile/15E148 Safari/604.1" });
for (let i = 0; i < jobs.length; i += 3) {
  const [key, handle, colour] = jobs.slice(i, i + 3); const pr = products.find((x) => x.handle === handle);
  const v = pr?.variants.find((x) => (colour === "-" || x.option1 === colour || x.option2 === colour) && [x.option1, x.option2].includes("M"));
  if (!v) { console.log(key, "no such colour in size M"); continue; }
  const p = await c.newPage(); await p.goto(`https://goodmessagestudio.com/products/${handle}?variant=${v.id}`, { waitUntil: "domcontentloaded", timeout: 45000 }); await p.waitForTimeout(4000);
  await p.evaluate(() => window.scrollTo(0, 0)); await p.waitForTimeout(300);
  await p.screenshot({ path: `${dir}/${key}-a.png` });
  const add = p.getByRole("button", { name: /Add to cart/i }).first(); const box = await add.boundingBox(); const size = await p.evaluate(() => { const r = [...document.querySelectorAll("main *")].filter((e) => /^S\$\d+$/.test(e.textContent.trim())).at(0)?.getBoundingClientRect(); return r ? r.top + r.height / 2 : null; });
  await add.click(); let done = false; for (let k = 0; k < 14 && !done; k++) { await p.waitForTimeout(120); const h = await p.evaluate(() => document.querySelector("dialog[open]") !== null); if (h) break; await p.screenshot({ path: `${dir}/${key}-b${k}.png`, clip: { x: 0, y: Math.round(box.y) - 10, width: 400, height: 76 } }); }
  fs.writeFileSync(`${dir}/${key}.json`, JSON.stringify({ key, handle, colour, variant: v.id, price: v.price, button: box, price_y: size, title: pr.title }));
  console.log(key, handle, colour, v.price, JSON.stringify(box), size); await p.close(); await c.clearCookies();
}
await b.close();
