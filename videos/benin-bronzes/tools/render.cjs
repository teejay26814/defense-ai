// node render.cjs TEXTURES THREE_BUILD OUT.mp4 FROM TO WIDTH SAMPLES   (frames, 30 a second)
// node render.cjs TEXTURES THREE_BUILD OUT_DIR stills WIDTH SAMPLES t t t ...
const { chromium } = require('playwright'), http = require('http'), fs = require('fs'), path = require('path'), { spawn } = require('child_process');
const [tx, three, out, a, b, ...z] = process.argv.slice(2);
(async () => {
  const srv = http.createServer((q, r) => { const u = decodeURIComponent(q.url.split('?')[0]), f = path.basename(u), p = u.startsWith('/tex/') ? path.join(tx, f) : u.startsWith('/three/') ? path.join(three, f) : path.join(__dirname, f); if (!fs.existsSync(p)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': p.endsWith('.js') ? 'text/javascript' : p.endsWith('.png') ? 'image/png' : 'text/html' }); fs.createReadStream(p).pipe(r); }); await new Promise(k => srv.listen(0, k));
  const br = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] }), pg = await br.newPage(); pg.on('pageerror', e => console.log('ERR ' + e)); pg.on('console', m => m.type() === 'error' && console.log(m.text()));
  const still = a === 'stills', w = still ? +b : +z[0], n = still ? +z[0] : +z[1]; await pg.goto(`http://localhost:${srv.address().port}/${process.env.PAGE || 'film'}.html?w=${w}`); await pg.waitForFunction('window.ready', null, { timeout: 60000 });
  const shot = async t => Buffer.from(await pg.evaluate(async ([t, n]) => { await window.before?.(t); renderAt(t, n); return grab(); }, [t, n]), 'base64');
  if (still) { for (const t of z.slice(1)) fs.writeFileSync(path.join(out, `t${(+t).toFixed(2).padStart(5, '0')}.jpg`), await shot(+t)); }
  else { const ff = spawn('ffmpeg', ['-y', '-v', 'error', '-f', 'image2pipe', '-framerate', '30', '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-preset', 'veryfast', '-threads', '1', '-pix_fmt', 'yuv420p', out], { stdio: ['pipe', 'inherit', 'inherit'] }), end = new Promise(k => ff.on('close', k)); for (let i = +a; i < +b; i++) { const d = await shot(i/30); if (!ff.stdin.write(d)) await new Promise(k => ff.stdin.once('drain', k)); } ff.stdin.end(); await end; console.log('done', a, b); }
  await br.close(); srv.close();
})().catch(e => { console.log('FAIL ' + e); process.exit(1); });
