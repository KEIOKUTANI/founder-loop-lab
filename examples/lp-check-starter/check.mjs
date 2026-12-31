import assert from 'node:assert/strict';
import { chromium } from 'playwright';
import { pathToFileURL } from 'node:url';
import spec from './spec.mjs';

export async function check(url, settings = spec) {
  const target = new URL(url);
  assert(['http:', 'https:'].includes(target.protocol), 'Use an HTTP(S) preview URL.');
  const browser = await chromium.launch();
  const failures = [];
  try {
    for (const width of settings.widths) {
      const context = await browser.newContext({viewport: {width, height: 840}, serviceWorkers: 'block'});
      try {
        await context.route('**/*', route => {
          const req = route.request();
          const localRead = new URL(req.url()).origin === target.origin && ['GET', 'HEAD'].includes(req.method());
          return localRead ? route.continue() : route.abort();
        });
        const page = await context.newPage();
        page.setDefaultTimeout(4000);
        await page.goto(target.href, {waitUntil:'domcontentloaded'});
        if (await page.evaluate(() => document.documentElement.scrollWidth > innerWidth)) {
          failures.push({width, check:'horizontal overflow'});
        }
        const input = page.getByLabel(settings.input, {exact:true});
        await input.waitFor({state:'visible'});
        for (const example of settings.cases) {
          await input.selectOption(example.select);
          await page.getByRole('button', {name:settings.action, exact:true}).click();
          const output = await page.locator(settings.output).innerText();
          const transfer = await page.getByLabel(settings.transfer, {exact:true}).inputValue();
          for (const [check, actual] of Object.entries({output, transfer})) {
            if (actual.trim() !== example.expected) {
              failures.push({width, case:example.select, check, expected:example.expected, actual});
            }
          }
        }
      } finally {
        await context.close();
      }
    }
  } finally {
    await browser.close();
  }
  return failures;
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const url = process.argv[2];
  if (!url) {
    console.error('Usage: npm run check -- http://127.0.0.1:PORT/path');
    process.exitCode = 2;
  } else {
    try {
      const failures = await check(url);
      console.log(JSON.stringify({failures}, null, 2));
      if (failures.length) process.exitCode = 1;
    } catch (error) {
      console.error(error.message);
      process.exitCode = 2;
    }
  }
}
