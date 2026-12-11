// Sits the mock defense as the demo student, answering from the sample project.
const { chromium } = require('playwright');
const fs = require('fs');
const B = 'https://academia-scribes.netlify.app';
const ID = fs.readFileSync(__dirname + '/project_id.txt', 'utf8').trim();
const SID = fs.readFileSync(__dirname + '/session_id.txt', 'utf8').trim();
const BANK = [
  [/what problem|problem .*address|statement of the problem/i, 'Mobile money agents are now visible in almost every Nigerian market, yet adoption among traders is uneven and poorly documented. Earlier studies looked at salaried workers, students or farmers using national survey data, which cannot show how adoption works inside a large urban market. Without that evidence, operators and regulators risk designing products and charges that do not suit traders.'],
  [/define adoption|definition of adoption|adoption .*defin/i, 'We defined adoption as a trader who has registered for a mobile money service and uses it to receive or make business payments at least once a week. We defined it that way to separate genuine adopters from traders who opened an account but no longer use it.'],
  [/scope|cover|boundar/i, 'The study covers traders with permanent stalls in Bodija Market, Ibadan, and looks at how they used mobile money between January and August 2026. It does not cover hawkers without a fixed stall, and it does not cover transfers made through conventional banking apps.'],
  [/purposive|sampling technique|why .*sampl/i, 'We used purposive sampling because we needed respondents who met specific criteria: a permanent stall in the market and at least one business use of mobile money in the six months before the study. A random sample of all traders would have included many people who had never used the service, so they could not answer the questions.'],
  [/sample size|how many (traders|respondents)|population/i, 'The population was the 2,140 registered permanent stall holders in Bodija Market. We used a sample of 150 traders, selected across the grains, tubers, pepper and vegetables, provisions and livestock sections, and 138 questionnaires were returned, a 92 percent response rate.'],
  [/objective|aim/i, 'The main objective was to examine the adoption of mobile money among traders in Bodija Market. The specific objectives were to determine the extent of use, to identify the factors that influence adoption, and to examine the challenges traders face when using the services.'],
  [/research question/i, 'We had three research questions: to what extent traders use mobile money, what factors influence their adoption of it, and what challenges they face in using it.'],
  [/hypothes|chi-square|chi square|significan/i, 'The null hypothesis was that there is no significant relationship between perceived ease of use and adoption. The Chi-square test gave a calculated value of 21.47 against a critical value of 9.49 at four degrees of freedom and the 0.05 level, so we rejected the null hypothesis. Ease of use is significantly related to adoption.'],
  [/design|approach|method/i, 'We adopted a descriptive survey design because we wanted to describe the extent of use and the factors associated with it as they exist, without manipulating any variable, and a survey let us reach many traders within a short fieldwork period.'],
  [/instrument|questionnaire|collect/i, 'We used a structured questionnaire, the Mobile Money Adoption Questionnaire. Section A covered demographics, Section B the extent of use, Section C the factors influencing adoption on a four-point Likert scale, and Section D the challenges.'],
  [/valid|reliab|pilot|cronbach/i, 'Face and content validity were checked by my supervisor and two lecturers in the department. A pilot test with 20 traders in Oje Market gave a Cronbach alpha of 0.81, so the instrument was reliable.'],
  [/analys|analyz|spss|statistic/i, 'We used frequencies, percentages and mean scores to answer the research questions, and the Chi-square test of independence at the 0.05 level to test the hypothesis, using SPSS version 27.'],
  [/theor|framework|technology acceptance|tam\b/i, 'The study is anchored on the Technology Acceptance Model by Davis. It says adoption depends mainly on perceived usefulness and perceived ease of use, which fits because each trader makes an individual decision to adopt, and both beliefs can be measured with a questionnaire.'],
  [/challenge|problem|barrier/i, 'The main challenges were network failure during peak market hours, reported by 81.2 percent of traders, followed by charges on small payments at 67.4 percent, delayed reversal of failed transactions, and fear of fraud.'],
  [/finding|result|extent|how often|use mobile money/i, 'We found that 71 percent of traders use mobile money at least once a day, mainly to receive payments from customers. Ease of use had the highest mean score at 3.42, followed by trust in agents and usefulness, while transaction cost worked against adoption.'],
  [/factor|influence|determin/i, 'Perceived ease of use had the highest mean score, 3.42, followed by trust in the agent network at 3.18 and perceived usefulness at 3.11. Transaction cost had the lowest mean, 2.21, so traders saw charges as discouraging adoption.'],
  [/recommend/i, 'We recommended that operators reduce or remove charges on small payments, that providers strengthen network capacity in large markets during peak hours, that failed transactions be reversed faster, and that market associations work with operators on fraud training.'],
  [/limitation|weakness/i, 'The main limitations were the limited time for fieldwork during market hours and the reluctance of some traders to disclose their daily transaction values. The study also covers only one market, so the results may not generalise to every market.'],
  [/gap|literature|previous|existing/i, 'Most existing studies looked at salaried workers, students or rural farmers, or used national survey data. Very few studied traders inside one large urban market, and none focused on Bodija, so that is the gap this study fills.'],
  [/significan|benefit|importan|contribut/i, 'The findings help operators design charges and services for high-volume, low-value trade, help the Central Bank assess financial inclusion in urban markets, and add Nigerian market evidence to the technology adoption literature.'],
  [/conclu/i, 'Mobile money has become part of daily trade in Bodija Market, but unreliable service at peak times and charges on small payments limit its benefits. Traders adopt it when it is easy to use and when they trust the agents around them.'],
  [/problem statement|statement of the problem|why .*study/i, 'Agents are visible in almost every market, but adoption among traders is uneven and poorly documented. Without evidence from markets like Bodija, operators risk designing products and charges that do not suit traders.'],
];
const answerFor = (q) => (BANK.find(([re]) => re.test(q)) || [0, 'From my project, the key point is that most traders in Bodija use mobile money daily, ease of use and trust drive adoption, and network failure and charges are the main challenges, as shown in Chapter Four.'])[1];
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 1440, height: 900 }, storageState: __dirname + '/state.json' });
  const page = await ctx.newPage();
  await page.goto(`${B}/projects/${ID}/defense/${SID}`, { waitUntil: 'networkidle' });
  for (let i = 0; i < 10; i++) {
    const main = await page.locator('main').innerText();
    const m = main.match(/Question (\d+) of (\d+)[\s\S]*?Chapter \d\n\n([^\n]+)/);
    if (!m) { console.log('no question on page; done?', main.slice(0, 200).replace(/\n/g, ' | ')); break; }
    const q = m[3]; const a = answerFor(q);
    console.log(`Q${m[1]}/${m[2]}: ${q}\n   -> ${a.slice(0, 90)}…`);
    await page.locator('textarea[name=answer]').fill(a);
    await page.locator('form:has(textarea[name=answer]) button[type=submit]').click();
    for (let k = 0; k < 30; k++) {
      await page.waitForTimeout(3000);
      const t = await page.locator('main').innerText();
      if (!t.includes(`Question ${m[1]} of`) || /readiness|Your result|results/i.test(t)) break;
      if (k % 5 === 4) await page.reload({ waitUntil: 'networkidle' });
    }
  }
  await page.waitForTimeout(5000);
  await page.reload({ waitUntil: 'networkidle' });
  await page.screenshot({ path: __dirname + '/defense_done.png', fullPage: true });
  console.log((await page.locator('main').innerText()).slice(0, 500).replace(/\n/g, ' | '));
  await ctx.storageState({ path: __dirname + '/state.json' });
  await b.close();
})();
