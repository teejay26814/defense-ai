// quick look: node tools/shot.cjs out.png t1 t2 ...
const { chromium } = require("playwright"); const fs = require("fs"), path = require("path"), http = require("http");
const root = path.resolve(__dirname, ".."), mime = { ".html": "text/html", ".js": "text/javascript", ".png": "image/png", ".jpg": "image/jpeg", ".woff2": "font/woff2" };
(async () => {
  const srv = http.createServer((q, r) => { const f = path.join(root, decodeURIComponent(q.url.split("?")[0])); if (!f.startsWith(root) || !fs.existsSync(f)) return r.writeHead(404).end(); r.writeHead(200, { "content-type": mime[path.extname(f)] || "application/octet-stream" }); fs.createReadStream(f).pipe(r); }).listen(0, "127.0.0.1");
  await new Promise((r) => srv.once("listening", r));
  const [out, ...ts] = process.argv.slice(2), b = await chromium.launch(), p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
  p.on("pageerror", (e) => console.log("ERR", e.message));
  await p.goto(`http://127.0.0.1:${srv.address().port}/index.html`); await p.waitForTimeout(1500);
  for (const t of ts) { await p.evaluate((t) => window.__draw(+t), t); await p.screenshot({ path: out.replace(".png", `-${t}.png`) }); }
  await b.close(); srv.close();
})();
