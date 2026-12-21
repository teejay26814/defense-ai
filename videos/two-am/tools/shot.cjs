// quick look: node tools/shot.cjs out.png t1 t2 ... (contact sheet; one time = full size)
const { chromium } = require("playwright"); const fs = require("fs"), path = require("path");
(async () => {
  const [out, ...ts] = process.argv.slice(2); const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on("pageerror", (e) => console.log("ERR", e.message));
  await p.goto("file://" + path.resolve(__dirname, "../index.html") + "?raw"); await p.waitForTimeout(500);
  const files = [];
  for (const t of ts) { await p.evaluate((t) => window.__draw(+t), t); await p.waitForTimeout(60); const f = out.replace(".png", `-${t}.png`); await p.screenshot({ path: f }); files.push(f); }
  await b.close(); console.log(files.join(" "));
})();
