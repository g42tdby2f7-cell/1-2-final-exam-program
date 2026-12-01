const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const [,, dir] = process.argv;
  const b = await chromium.launch();
  for (const i of ['sup_ws_dark','sup_ws_light','sup_ans_dark','sup_ans_light']) {
    const p = await b.newPage();
    await p.goto('file://' + dir + '/' + i + '.html', { waitUntil: 'networkidle' });
    await p.pdf({ path: dir + '/raw_' + i + '.pdf', printBackground: true, preferCSSPageSize: true });
    await p.close();
  }
  await b.close();
})();
