const { chromium } = require('playwright');
const fs = require('fs');
const B = 'https://academia-scribes.netlify.app';
const ID = fs.readFileSync(__dirname + '/project_id.txt', 'utf8').trim();
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, storageState: __dirname + '/state.json' });
  const page = await ctx.newPage();
  page.on('dialog', (d) => d.accept());
  await page.goto(`${B}/projects/${ID}`, { waitUntil: 'networkidle' });
  for (let i = 0; i < 10; i++) {
    const n = await page.getByRole('button', { name: /^Remove$/ }).count();
    if (!n) break;
    await page.getByRole('button', { name: /^Remove$/ }).first().click();
    await page.waitForTimeout(4000);
    await page.reload({ waitUntil: 'networkidle' });
  }
  console.log('documents left:', await page.getByRole('button', { name: /^Remove$/ }).count());
  const form = page.locator('form:has(input[name=file])');
  await form.locator('input[name=label]').fill('Full project');
  await form.locator('input[name=file]').setInputFiles(__dirname + '/../demo/Adeyemi_Mobile_Money_Project.docx');
  await form.locator('button[type=submit]').click();
  for (let i = 0; i < 24; i++) {
    await page.waitForTimeout(5000);
    const msg = (await form.innerText()).split('\n')[0];
    if (/uploaded|could not|failed|error/i.test(msg)) { console.log('app says:', msg); break; }
  }
  await ctx.storageState({ path: __dirname + '/state.json' });
  await b.close();
})();
