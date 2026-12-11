// Captures the demo student's real screens at high resolution, for the film.
// usage: node capture.js desktop|phone
const { chromium, devices } = require('playwright');
const fs = require('fs');
const B = 'https://academia-scribes.netlify.app';
const ID = fs.readFileSync(__dirname + '/project_id.txt', 'utf8').trim();
const S1 = '1f1b521b-553f-4610-bd83-bafe309da4e6', S2 = fs.readFileSync(__dirname + '/session_id_2.txt', 'utf8').trim();
const MODE = process.argv[2] || 'desktop';
const OUT = __dirname + '/shots/' + MODE; fs.mkdirSync(OUT + '/typing', { recursive: true });
const Q = 'Why did I choose purposive sampling?';
(async () => {
  const b = await chromium.launch();
  const opts = MODE === 'phone'
    ? { ...devices['iPhone 13'], storageState: __dirname + '/state.json' }
    : { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, storageState: __dirname + '/state.json' };
  const ctx = await b.newContext(opts);
  const page = await ctx.newPage();
  const go = async (p) => { await page.goto(B + p, { waitUntil: 'networkidle' }); await page.evaluate(() => document.fonts.ready); await page.waitForTimeout(900); };
  const shot = async (name, full = false) => { await page.screenshot({ path: `${OUT}/${name}.png`, fullPage: full }); console.log('  ', name); };
  const step = async (label, fn) => { try { await fn(); } catch (e) { console.log('!! ', label, e.message.split('\n')[0]); } };

  await step('dashboard', async () => { await go('/dashboard'); await shot('dashboard'); await shot('dashboard_full', true); });
  await step('overview', async () => { await go(`/projects/${ID}`); await shot('overview'); await shot('overview_full', true); });
  await step('ask', async () => {
    await go(`/projects/${ID}/ask`); await shot('ask_empty');
    const ta = page.locator('textarea[name=question]');
    await ta.click();
    if (MODE === 'desktop') {
      for (let i = 1; i <= Q.length; i++) { await ta.fill(Q.slice(0, i)); await page.screenshot({ path: `${OUT}/typing/${String(i).padStart(3, '0')}.png` }); }
    } else { await ta.fill(Q); }
    await shot('ask_typed');
    await page.locator('form:has(textarea[name=question]) button[type=submit]').click();
    await page.waitForTimeout(1200); await shot('ask_thinking');
    for (let i = 0; i < 40; i++) { await page.waitForTimeout(2000); if (!(await page.getByText('Asking your project…').count())) break; }
    await page.waitForTimeout(2500); await shot('ask_answer'); await shot('ask_answer_full', true);
  });
  await step('flashcards', async () => {
    await go(`/projects/${ID}/questions`); await shot('flash_page'); await shot('flash_page_full', true);
    const start = page.getByRole('button', { name: /Start|Study|Practise|Practice/ }).first();
    if (await start.count()) { await start.click(); await page.waitForTimeout(1200); }
    await shot('flash_front');
    const card = page.locator('button:has-text("Tap"), button:has-text("flip"), button:has-text("Reveal"), [aria-label*="flip" i], [aria-label*="reveal" i]').first();
    if (await card.count()) await card.click(); else await page.locator('main button').filter({ hasText: /\?/ }).first().click();
    await page.waitForTimeout(900); await shot('flash_back');
  });
  await step('quiz', async () => {
    await go(`/projects/${ID}/quiz`); await shot('quiz_page');
    const start = page.getByRole('button', { name: /Start|Begin|Take/ }).first();
    if (await start.count()) { await start.click(); await page.waitForTimeout(1500); }
    await shot('quiz_question');
    const opt = page.locator('main button').filter({ hasNotText: /Start|Begin|Next|Skip|Finish/ }).nth(1);
    await opt.click(); await page.waitForTimeout(900); await shot('quiz_answered');
  });
  await step('mnemonics', async () => { await go(`/projects/${ID}/mnemonics`); await shot('mnemonics'); await shot('mnemonics_full', true); });
  await step('results', async () => {
    await go(`/projects/${ID}/defense/${S1}`); await shot('result_72'); await shot('result_72_full', true);
    await go(`/projects/${ID}/defense/${S2}`); await shot('result_94'); await shot('result_94_full', true);
  });
  await step('sitting', async () => {
    await go(`/projects/${ID}/defense`); await shot('defense_start');
    const f = page.locator('form:has(select[name=scope])'); await f.locator('select[name=scope]').selectOption('final');
    await Promise.all([page.waitForURL(/defense\/[0-9a-f-]{36}/, { timeout: 120000 }), f.locator('button[type=submit]').click()]);
    await page.waitForTimeout(1500); await shot('sitting_q');
    await page.locator('textarea[name=answer]').fill('We used purposive sampling because we needed traders who met specific criteria: a permanent stall in Bodija Market and at least six months of using mobile money for business.');
    await shot('sitting_typed');
  });
  await ctx.storageState({ path: __dirname + '/state.json' });
  await b.close();
})();
