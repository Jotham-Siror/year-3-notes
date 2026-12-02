// Render an SVG figure to a PNG so it can be looked at before it is used.
//
// Needs Node with Playwright and a Chromium it can launch (present in Claude Code
// cloud sessions). Where that is missing, skip this step and say the figure was
// "checked automatically, not visually reviewed".
//
// Usage: node render_preview.js <figure.svg> <out.png> [scale]
//   scale defaults to 1, so the preview shows the figure at its real size.
// Write the PNG to a scratch folder. It is a preview, never a deliverable, and
// this repository does not commit PNG files.
const { chromium } = require('playwright');
const fs = require('fs');

const [input, output, scale = '1'] = process.argv.slice(2);
if (!input || !output) {
  console.error('usage: node render_preview.js <figure.svg> <out.png> [scale]');
  process.exit(2);
}

(async () => {
  const svg = fs.readFileSync(input, 'utf8');
  const browser = await chromium.launch();
  const page = await browser.newPage({ deviceScaleFactor: Number(scale) });
  await page.setContent(`<body style="margin:0;background:#fff">${svg.slice(svg.indexOf('<svg'))}</body>`);
  const figure = await page.$('svg');
  await figure.screenshot({ path: output });
  await browser.close();
  console.log(`wrote ${output}`);
})();
