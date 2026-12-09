// node shoot.js c1 c2 ...  -> png/cN_XX.png (1080x1350 cada slide)
const { chromium } = require('playwright');
const path = require('path'), fs = require('fs');
(async () => {
  const names = process.argv.slice(2);
  fs.mkdirSync(path.join(__dirname, 'png'), { recursive: true });
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 1 });
  for (const n of names) {
    await p.goto('file://' + path.join(__dirname, n + '.html'));
    await p.evaluate(() => document.fonts.ready);
    await p.waitForTimeout(300);
    const slides = await p.$$('.s');
    for (let i = 0; i < slides.length; i++)
      await slides[i].screenshot({ path: path.join(__dirname, 'png', `${n}_${String(i + 1).padStart(2, '0')}.png`) });
    console.log(n, slides.length);
  }
  await b.close();
})();
