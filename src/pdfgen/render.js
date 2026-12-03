const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
(async () => {
  const dir = process.argv[2]; const only = process.argv[3];
  const files = fs.readdirSync(dir).filter(f => f.endsWith('.html') && (!only || f.startsWith(only)));
  const b = await chromium.launch(); const p = await b.newPage();
  for (const f of files) {
    await p.goto('file://' + dir + '/' + f, { waitUntil: 'load' }); await p.waitForFunction(() => document.body.dataset.done == 1, null, {timeout: 60000});
    const bad = await p.evaluate(() => [...document.querySelectorAll('.katex-error')].map(e => e.title || e.textContent).slice(0, 3));
    if (bad.length) console.log('KATEX', f, bad);
    await p.pdf({ path: dir + '/' + f.replace('.html', '.pdf'), preferCSSPageSize: true, printBackground: true, displayHeaderFooter: true,
      headerTemplate: '<span></span>', footerTemplate: '<div style="width:100%;text-align:center;font-size:8px;color:#444">- <span class="pageNumber"></span> / <span class="totalPages"></span> -</div>' });
  }
  await b.close();
})();
