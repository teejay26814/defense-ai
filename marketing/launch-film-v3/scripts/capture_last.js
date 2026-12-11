const { chromium, devices } = require('playwright');
const fs = require('fs');
const B = 'https://academia-scribes.netlify.app';
const ID = fs.readFileSync(__dirname + '/project_id.txt', 'utf8').trim();
const MODE = process.argv[2] || 'desktop';
const OUT = __dirname + '/shots/' + MODE;
(async () => {
  const b = await chromium.launch();
  const opts = MODE === 'phone' ? { ...devices['iPhone 13'], storageState: __dirname + '/state.json' }
    : { viewport: { width: 1440, height: 900 }, deviceScaleFactor: 2, storageState: __dirname + '/state.json' };
  const ctx = await b.newContext(opts); const page = await ctx.newPage();
  if (MODE === 'phone') {
    await page.goto(`${B}/projects/${ID}/quiz`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(5000);
    await page.screenshot({ path: `${OUT}/quiz_question.png` });
    const opts2 = page.locator('main button').filter({ hasText: /Bodija|traders|stall/i });
    console.log('quiz options found:', await opts2.count());
    if (await opts2.count()) { await opts2.last().click(); await page.waitForTimeout(1000); await page.screenshot({ path: `${OUT}/quiz_answered.png` }); }
  }
  await page.goto(`${B}/projects/${ID}/defense`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000);
  const links = await page.locator('main a').evaluateAll((as) => as.map((a) => [a.innerText.trim().slice(0, 40), a.getAttribute('href')]));
  const open = links.find(([t, h]) => /defense\/[0-9a-f-]{36}/.test(h || '') && /resume|continue|in progress|carry on/i.test(t)) || links.find(([t, h]) => /defense\/[0-9a-f-]{36}/.test(h || ''));
  console.log('sitting link:', open);
  if (open) {
    await page.goto(B + open[1], { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000);
    if (await page.locator('textarea[name=answer]').count()) {
      const q = (await page.locator('main').innerText()).match(/Chapter \d\n\n([^\n]+)/);
      console.log('question:', q && q[1]);
      await page.locator('textarea[name=answer]').fill('It covers traders with permanent stalls in Bodija Market, Ibadan, and how they used mobile money between January and August 2026. Hawkers without a fixed stall are not included.');
      await page.waitForTimeout(400); await page.screenshot({ path: `${OUT}/sitting_typed.png` });
    } else console.log('that sitting has no open question');
  }
  await b.close();
})();
