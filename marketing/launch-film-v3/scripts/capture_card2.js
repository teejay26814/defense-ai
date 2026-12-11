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
  await page.goto(`${B}/projects/${ID}/questions`, { waitUntil: 'domcontentloaded' }); await page.waitForTimeout(4000);
  const front = page.locator('main button').filter({ hasText: /\?/ }).first();
  await front.scrollIntoViewIfNeeded(); await page.evaluate(() => window.scrollBy(0, -40)); await page.waitForTimeout(500);
  const r = await front.boundingBox();
  const pad = 30, clip = { x: Math.max(0, r.x - pad), y: Math.max(0, r.y - pad), width: r.width + pad * 2, height: r.height + pad * 2 };
  await page.screenshot({ path: `${OUT}/card_front.png`, clip });
  await page.screenshot({ path: `${OUT}/flash_front_view.png` });
  await page.keyboard.press('Space'); await page.waitForTimeout(150);
  if (!(await page.locator('[aria-hidden="false"][class*="rotateY"]').count())) await front.click({ force: true });
  await page.waitForTimeout(1000);
  await page.screenshot({ path: `${OUT}/card_back.png`, clip });
  await page.screenshot({ path: `${OUT}/flash_back_view.png` });
  await b.close();
})();
