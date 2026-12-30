// Executes the production Vite bundle with actual browser engines.
// Touch/mobile configurations are browser emulation, not physical hardware.
import assert from 'node:assert/strict';
import { spawn } from 'node:child_process';
import { mkdir, writeFile } from 'node:fs/promises';
import { setTimeout as delay } from 'node:timers/promises';
import { chromium, firefox, webkit } from 'playwright';
const engine = process.argv[2];
const engines = {chromium, firefox, webkit};
assert.ok(Object.hasOwn(engines, engine), 'choose chromium, firefox or webkit');
const origin = 'http://127.0.0.1:4173';
const evidence = {engine, revision: process.env.GITHUB_SHA || null, runId: process.env.GITHUB_RUN_ID || null,
  scope: 'real browser engine, emulated viewport/input only; not physical device certification', profiles: []};
await mkdir('platform-browser-evidence', {recursive:true});
const child = spawn(process.execPath, ['node_modules/vite/bin/vite.js','preview','--host','127.0.0.1','--port','4173','--strictPort'], {stdio:'inherit'});
let browser;
const profiles = [
  ['desktop', 1440, 900, false],
  ['tablet-portrait', 820, 1180, true],
  ['tablet-landscape', 1180, 820, true],
  ['phone-portrait', 390, 844, true],
  ['compact-phone', 320, 640, true],
  ['phone-landscape', 844, 390, true],
  ['tv-large-viewport', 1920, 1080, false],
];
try {
  let ready = false;
  for (let i=0; i<60; i++) {
    if (child.exitCode !== null) throw Error('preview exited');
    try { const r = await fetch(origin); if (r.ok) { ready=true; break; } } catch {}
    await delay(500);
  }
  assert.ok(ready, 'production preview did not start');
  browser = await engines[engine].launch();
  evidence.version = browser.version();
  for (const [profile,width,height,touch] of profiles) {
    // Firefox does not support isMobile. It still exercises the responsive
    // viewport and pointer interactions; do not label it mobile OS execution.
    const mobileEmulation = touch && engine !== 'firefox';
    const context = await browser.newContext({viewport:{width,height}, hasTouch:mobileEmulation,
      ...(mobileEmulation ? {isMobile:true, deviceScaleFactor:2} : {})});
    await context.route('**/*', route => new URL(route.request().url()).origin === origin ? route.continue() : route.abort());
    const page = await context.newPage();
    const errors = [];
    page.on('pageerror', e => errors.push(e.name + ': ' + e.message));
    const record = {profile,width,height,touchRequested:touch,touchEmulated:mobileEmulation,status:'failed'};
    evidence.profiles.push(record);
    const press = async locator => mobileEmulation ? locator.tap() : locator.click();
    const inViewport = async locator => {
      const box=await locator.boundingBox();
      assert.ok(box && box.x >= -1 && box.y >= -1 &&
        box.x+box.width <= width+1 && box.y+box.height <= height+1, 'element outside viewport: '+JSON.stringify(box));
    };
    try {
      await page.goto(origin, {waitUntil:'domcontentloaded'});
      const nav = page.getByTitle('Toggle Side Navigation Menu', {exact:true});
      await nav.waitFor({state:'visible'});
      await inViewport(nav);
      assert.ok(await page.locator('html').getAttribute('data-aetherius-build-id'));
      const metrics = await page.evaluate(() => ({innerWidth, innerHeight, documentWidth:document.documentElement.scrollWidth}));
      assert.ok(metrics.documentWidth <= metrics.innerWidth+1, JSON.stringify(metrics));
      await press(nav);
      const calculator = page.locator('aside').getByTitle('Open Calculator', {exact:true});
      await calculator.waitFor({state:'visible'});
      await press(calculator);
      const close = page.getByRole('button',{name:'Close Calculator',exact:true});
      await close.waitFor({state:'visible'});
      await inViewport(close);
      const win = close.locator('xpath=../../..');
      const expected = page.getByRole('status',{name:'Calculator result',exact:true});
      for (const key of ['2','+','3','=']) await press(win.getByRole('button',{name:key,exact:true}));
      assert.equal(await expected.textContent(), '5');
      await inViewport(close);
      await press(close);
      await close.waitFor({state:'detached'});
      // The settings/app menu is not a fake placeholder; exercise the shell
      // mode switch independently of calculator.
      const switcher = page.locator('button[title^="Switch to Mobile"],button[title^="Switch to Advanced"]');
      const previous=await switcher.getAttribute('title');
      await inViewport(switcher);
      await press(switcher);
      assert.notEqual(await switcher.getAttribute('title'),previous);
      assert.deepEqual(errors,[]);
      record.status='passed';
    } catch(e) {
      record.error=String(e);
      record.pageErrors=errors;
      await page.screenshot({path:'platform-browser-evidence/'+profile+'.png'}).catch(()=>{});
    } finally { await context.close(); }
  }
  assert.equal(evidence.profiles.filter(p=>p.status==='passed').length,profiles.length,JSON.stringify(evidence.profiles));
} finally {
  await writeFile('platform-browser-evidence/result.json',JSON.stringify(evidence,null,2)+'\n');
  if (browser) await browser.close();
  child.kill();
}
