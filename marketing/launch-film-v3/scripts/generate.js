// Generates flashcards/quiz questions and memory aids for the demo project.
const { chromium } = require('playwright');
const fs = require('fs');
const B = 'https://academia-scribes.netlify.app';
const ID = fs.readFileSync(__dirname + '/project_id.txt', 'utf8').trim();
const which = process.argv[2] || 'questions';
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, storageState: __dirname + '/state.json' });
  const page = await ctx.newPage();
  await page.goto(`${B}/projects/${ID}/${which}`, { waitUntil: 'networkidle' });
  await page.waitForTimeout(1500);
  const btn = page.getByRole('button', { name: which === 'questions' ? /Generate questions/ : /Build memory aids|Generate|Create/ }).first();
  console.log('button:', await btn.innerText());
  const sc = page.locator('select[name=scope]');
  if (await sc.count()) {
    const opts = await sc.locator('option').evaluateAll((o) => o.map((x) => [x.value, x.textContent]));
    console.log('scopes', JSON.stringify(opts));
    const pick = opts.find(([v, t]) => /final|full|whole/i.test(v + t));
    if (pick) await sc.selectOption(pick[0]);
  }
  await btn.click();
  const t0 = Date.now();
  for (let i = 0; i < 40; i++) {
    await page.waitForTimeout(6000);
    if (i % 3 === 2) await page.reload({ waitUntil: 'networkidle' });
    const txt = (await page.locator('main').innerText()).replace(/\s+/g, ' ');
    const busy = /Generating…|Starting…|Looking…|Writing|in progress|being written/i.test(txt);
    console.log(`${((Date.now() - t0) / 1000).toFixed(0)}s busy=${busy}`, txt.slice(0, 160));
    if (!busy && i > 1) break;
  }
  await page.screenshot({ path: __dirname + `/gen_${which}.png`, fullPage: true });
  await ctx.storageState({ path: __dirname + '/state.json' });
  await b.close();
})();
