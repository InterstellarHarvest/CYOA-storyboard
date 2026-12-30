#!/usr/bin/env node
// Real-browser QA of the assembled Chapter 5 review candidate in the storyboard viewer (Chromium + Firefox).
//   NODE_PATH="$(npm root -g)" node tools/storyboard/qa-ch5-browser.js [--out <dir>]
// Checks, from the rendered DOM: Chapter 5 in the header dropdown after Chapters 0-4; every node rendered once as
// a timeline card with no card overlap; every incident title drawn; the twelve fatal cards styled fatal with their
// popup title, beat and art key, the four nonfatal terminal cards styled as chapter exits into Chapter 6 (docs/156);
// the inspector shows item-gated REQUIRES / NOT IN INVENTORY reasons, hidden-check PASS/FAIL outcomes and the
// CONTINUE hand-off to Chapter 6; switching back to Chapter 4 still renders its 120 nodes; no console or page errors.
// Screenshots (start, middle, end, fatal and terminal inspectors, overview) go to --out or the OS temp folder.
'use strict';

const fs = require('fs');
const os = require('os');
const path = require('path');
const http = require('http');
const ROOT = path.resolve(__dirname, '../..');
let playwright;
try { playwright = require('playwright'); } catch (e) { console.log('Playwright is not installed here: run with NODE_PATH="$(npm root -g)"'); process.exit(2); }
const outArg = process.argv.indexOf('--out');
const OUT = outArg > 0 ? path.resolve(process.argv[outArg + 1]) : fs.mkdtempSync(path.join(os.tmpdir(), 'cyoa-storyboard-ch5-'));
fs.mkdirSync(OUT, { recursive: true });
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const manifest = J('story/storyboard-manifest.json');
const index = manifest.chapters.findIndex((c) => c.id === 'chapter-05');
const ch5 = J('story/' + manifest.chapters[index].file);
const layout = J('story/storyboard-layout.json').chapters['chapter-05'].timeline;
const N = ch5.nodes;
const fatalIds = Object.keys(N).filter((k) => N[k].deathPopup);
const terminalIds = Object.keys(N).filter((k) => N[k].end && !N[k].deathPopup);
const gated = Object.entries(N).map(([k, n]) => [k, (n.choices || []).find((c) => c.missingReason && /REQUIRES/.test(c.missingReason))]).find(([, c]) => c);
const checked = Object.entries(N).map(([k, n]) => [k, (n.choices || []).find((c) => c.check)]).find(([, c]) => c);

const results = [];
function check(browser, name, ok, detail) {
  results.push({ browser, name, ok: !!ok });
  if (!ok) console.log('FAIL [' + browser + '] ' + name, detail === undefined ? '' : JSON.stringify(detail).slice(0, 600));
}
function serve() {
  const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.css': 'text/css' };
  const server = http.createServer((req, res) => {
    const file = path.normalize(path.join(ROOT, decodeURIComponent(req.url.split('?')[0])));
    if (!file.startsWith(ROOT) || !fs.existsSync(file) || fs.statSync(file).isDirectory()) { res.writeHead(404).end(); return; }
    const body = fs.readFileSync(file);
    res.writeHead(200, { 'content-type': types[path.extname(file)] || 'application/octet-stream', 'content-length': body.length, 'cache-control': 'no-store' });
    res.end(body);
  });
  return new Promise((r) => server.listen(0, '127.0.0.1', () => r(server)));
}

async function run(name, base) {
  const b = name;
  const browser = await playwright[name].launch();
  const ctx = await browser.newContext({ viewport: { width: 1600, height: 1000 } });
  const page = await ctx.newPage();
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error' && !/prologue-art-lab/.test(m.text())) errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push(String(e)));
  const ready = (n) => page.waitForFunction((k) => /^Loaded \d+ nodes/.test(document.getElementById('status').textContent) && document.querySelectorAll('#nodes .node').length === k, n, { timeout: 60000 });
  const shot = (file) => page.screenshot({ path: path.join(OUT, name + '_ch5_' + file + '.png') });
  const card = (id) => page.evaluate((x) => { const c = Array.from(document.querySelectorAll('#nodes .node')).find((e) => e.firstChild.textContent === x); return c ? { cls: c.className, text: c.innerText } : null; }, id);
  const clickCard = async (id) => {
    await page.evaluate((x) => { const c = Array.from(document.querySelectorAll('#nodes .node')).find((e) => e.firstChild.textContent === x); c.scrollIntoView({ block: 'center', inline: 'center' }); c.dispatchEvent(new MouseEvent('click', { bubbles: true })); }, id);
    await page.waitForTimeout(120);
    return page.evaluate(() => document.getElementById('details').innerText);
  };

  await page.goto(base + '/tools/storyboard/index.html');
  await page.waitForFunction(() => document.querySelectorAll('#chapterSelect option').length > 0);
  // Let the first chapter finish loading: Firefox drops a selection made while it is still loading, which was the
  // intermittent 60 s ready-wait timeout here (diagnosed in docs/chapter-06/artwork/CH6_STORYBOARD_INTEGRATION_20261209.md O-6).
  await page.waitForFunction(() => /^Loaded \d+ nodes/.test(document.getElementById('status').textContent), null, { timeout: 60000 });
  const options = await page.evaluate(() => Array.from(document.querySelectorAll('#chapterSelect option')).map((o) => [o.value, o.textContent]));
  check(b, 'dropdown: Chapter 5 appended after Chapters 0-4', options.length === manifest.chapters.length && options[5][0] === String(index) && options[5][1] === manifest.chapters[index].title, options);
  await page.selectOption('#chapterSelect', String(index));
  await ready(Object.keys(N).length);
  await page.waitForTimeout(200);
  const cards = await page.evaluate(() => Array.from(document.querySelectorAll('#nodes .node')).map((c) => { const r = c.getBoundingClientRect(); return { id: c.firstChild.textContent, x: r.left, y: r.top, w: r.width, h: r.height, cls: c.className }; }));
  const ids = cards.map((c) => c.id);
  check(b, 'timeline renders every Chapter 5 node exactly once (' + ids.length + ')', ids.length === Object.keys(N).length && new Set(ids).size === ids.length && Object.keys(N).every((k) => ids.includes(k)));
  const over = [];
  for (let i = 0; i < cards.length; i++) for (let j = i + 1; j < cards.length; j++) {
    const a = cards[i], c = cards[j];
    if (a.x < c.x + c.w && c.x < a.x + a.w && a.y < c.y + c.h && c.y < a.y + a.h) over.push([a.id, c.id]);
  }
  check(b, 'no two timeline cards overlap', !over.length, over.slice(0, 5));
  const titles = await page.evaluate(() => Array.from(document.querySelectorAll('text.tl-incident-title')).map((t) => t.dataset.incident));
  check(b, 'all ' + layout.incidents.length + ' incident titles drawn', layout.incidents.every((i) => titles.includes(i.id)), { titles, want: layout.incidents.map((i) => i.id) });
  check(b, 'start card marked', (cards.find((c) => c.id === ch5.start) || {}).cls.includes('start'));
  const fatalCls = fatalIds.map((id) => [id, (cards.find((c) => c.id === id) || {}).cls || '']);
  check(b, 'twelve fatal cards styled fatal', fatalIds.length === 12 && fatalCls.every(([, c]) => /\bfatal\b/.test(c) && /death-node/.test(c)), fatalCls.filter(([, c]) => !/\bfatal\b/.test(c)));
  const termCls = terminalIds.map((id) => [id, (cards.find((c) => c.id === id) || {}).cls || '']);
  // docs/156: each surviving ending now hands off into Chapter 6, so the viewer draws it as a CHAPTER EXIT (as Chapter 4's park exits).
  check(b, 'four nonfatal terminal cards styled as chapter exits into Chapter 6, never fatal', terminalIds.length === 4 && termCls.every(([, c]) => /\bexit\b/.test(c) && !/\bsurvivor\b/.test(c) && !/\bfatal\b/.test(c)), termCls);
  const fc = await card(fatalIds[0]);
  check(b, 'fatal card shows popup beat and art key', fc && fc.text.includes(N[fatalIds[0]].deathPopup.description.slice(0, 30)) && fc.text.includes(N[fatalIds[0]].deathPopup.artRef));
  await shot('1_start');

  // Inspector: fatal, terminal, item-gated and checked cards.
  const fatalText = await clickCard(fatalIds[0]);
  check(b, 'fatal inspector: popup title, beat and artwork identifier', fatalText.includes(N[fatalIds[0]].deathPopup.title) && fatalText.includes(N[fatalIds[0]].deathPopup.artRef) && /fatal terminal/i.test(fatalText), fatalText.slice(0, 400));
  await shot('2_fatal_inspector');
  const termText = await clickCard(terminalIds[0]);
  check(b, 'nonfatal terminal inspector shows its narration with no chapter label (docs/162) and only the CONTINUE into Chapter 6', !termText.includes('END CHAPTER') && termText.includes('Beyond the park, a public footway leads towards the neighbouring buildings.') && termText.includes('CONTINUE') && termText.includes('Chapter 6 — At Your Service (chapter-06)') && !termText.includes('BEGIN AGAIN'), termText.slice(-400));
  await shot('3_terminal_inspector');
  if (gated) {
    const t = await clickCard(gated[0]);
    check(b, 'item-gated card shows its REQUIRES / NOT IN INVENTORY reason (' + gated[0] + ')', t.includes(gated[1].missingReason) && t.includes(gated[1].text), t.slice(0, 500));
  }
  const ct = await clickCard(checked[0]);
  check(b, 'checked card lists PASS and FAIL outcomes with no die rolled (' + checked[0] + ')', /PASS →/.test(ct) && /FAIL →/.test(ct) && /no die rolled/.test(ct), ct.slice(0, 500));
  await shot('4_checked_inspector');
  for (const [file, id] of [['5_middle', 'ch5_property_station'], ['6_end', 'ch5_grounds_service_road']]) {
    await clickCard(id);
    await shot(file);
  }
  await page.click('#fit').catch(() => {});
  await page.waitForTimeout(200);
  await shot('7_overview');

  // Chapter 4 is unaffected by the switch.
  await page.selectOption('#chapterSelect', String(index - 1));
  await ready(Object.keys(J('story/chapters/chapter-04.wip.json').nodes).length);
  check(b, 'switching back renders Chapter 4 unchanged (120 nodes)', (await page.evaluate(() => document.querySelectorAll('#nodes .node').length)) === 120);
  check(b, 'no console or page errors', !errors.length, errors);
  await browser.close();
}

(async () => {
  const server = await serve();
  const base = 'http://127.0.0.1:' + server.address().port;
  try {
    for (const name of ['chromium', 'firefox']) await run(name, base);
  } finally { server.close(); }
  const bad = results.filter((r) => !r.ok);
  console.log('storyboard Chapter 5 browser QA ' + (results.length - bad.length) + '/' + results.length + (bad.length ? ' FAILED' : ' passed') + ' (screenshots: ' + OUT + ')');
  process.exitCode = bad.length ? 1 : 0;
})();
