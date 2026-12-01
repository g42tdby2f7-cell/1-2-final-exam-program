const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async () => {
  const [,, inp, outp] = process.argv;
  const b = await chromium.launch(); const p = await b.newPage();
  await p.goto('file://' + inp, { waitUntil: 'networkidle' });
  await p.pdf({ path: outp, printBackground: false, width: '210mm', height: '297mm', margin: {top:'0',bottom:'0',left:'0',right:'0'} });
  await b.close();
})();
