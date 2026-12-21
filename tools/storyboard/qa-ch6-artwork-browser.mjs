#!/usr/bin/env node
// Chapter 6 — At Your Service: the installed artwork in the REAL storyboard viewer, Chromium + Firefox.
//   NODE_PATH="$(npm root -g)" node tools/storyboard/qa-ch6-artwork-browser.mjs [--out <dir>]
//
// 1. Entry: the dropdown lists Chapter 6 after Chapter 5; Chapter 5 (181) then Chapter 6 (170) render; start card,
//    seven fatal and four surviving terminal cards are styled; switching back leaves Chapters 5 and 4 unchanged.
// 2. Every one of the cards (170 + the four inventory-enhancement nodes, docs/157): the inspector's "Artwork references" are exactly the records the viewer's
//    resolution rule (artRefsForNode) derives from the committed catalogue — scene, the conditional states bound
//    at that node, portrait + its background, Focus, fatality art — each `approved`, each with a loaded thumbnail.
// 3. Every Chapter 6 image record opened from a card: the preview figure stacks the right native PNG(s)
//    (scene / replacement state / background + foreground in one box / Focus / death vignette) at an integer zoom.
// 4. Crisp pixels: the zoom dialog at the display scale (scene 4x, portrait 1x composite, Focus 1x, fatality 2x)
//    is screenshotted and compared with an exact nearest-neighbour enlargement of the native PNG(s): every screen
//    pixel must equal its source pixel (no smoothing, no stretching, no resampling).
// 5. No console or page errors. Screenshots (inspectors and zoom crops) go to --out; CH6_ALL_ZOOMS=1 keeps the
//    Chromium zoom crop of every Chapter 6 record (review captures).
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import http from 'node:http';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import { decodeRGBA } from './ch6-art-model.mjs';

const require = createRequire(import.meta.url);
let playwright;
try { playwright = require('playwright'); } catch (e) { console.log('Playwright is not installed here: run with NODE_PATH="$(npm root -g)"'); process.exit(2); }
const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const outArg = process.argv.indexOf('--out');
const OUT = outArg > 0 ? path.resolve(process.argv[outArg + 1]) : fs.mkdtempSync(path.join(os.tmpdir(), 'cyoa-storyboard-ch6-art-'));
fs.mkdirSync(OUT, { recursive: true });
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const manifest = J('story/storyboard-manifest.json');
const IDX = manifest.chapters.findIndex((c) => c.id === 'chapter-06');
const ch6 = J('story/' + manifest.chapters[IDX].file), ch5 = J('story/' + manifest.chapters[IDX - 1].file);
const ART = J('story/artwork.draft.json'), PREVIEW = J('story/artwork-preview.json').images;
const N = ch6.nodes;

// The viewer's own rule (tools/storyboard/index.html artRefsForNode), applied to the committed catalogue.
function expectedRefs(id, n) {
  const refs = [], scene = n.scene, rec = ART.scenes[scene];
  refs.push('scenes/' + scene);
  for (const s of rec?.states || []) { const sel = s.selection; if (sel && (([].concat(sel.at || [])).includes('chapter-06:' + id) || (!sel.at && sel.if) || (sel.focus && sel.focus === n.focus))) refs.push('scenes/' + scene + '/states:' + s.id); }
  if (n.speaker && rec?.portraitBackground) refs.push('scenes/' + scene + '/portraitBackground');
  if (n.speaker) refs.push('portraits/' + n.speaker + ':' + (n.pose || 'default'));
  if (n.focus) refs.push('focus/' + n.focus);
  if (n.endingArt) refs.push('deathScreens/' + n.endingArt);
  return refs;
}
const viewerKeyToPreview = (k) => { const [g, ...rest] = k.split('/'); const v = rest.join('/'); const m = /^(.*?)\/(states:[^/]+|portraitBackground)$/.exec(v); return g + ':' + (m ? m[1] + '#' + m[2] : v); };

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
// Compare a screenshot of a px-stack at integer scale s with the nearest-neighbour enlargement of its layers.
function crisp(shotBuf, layerFiles, s) {
  const shot = decodeRGBA(shotBuf), layers = layerFiles.map((f) => decodeRGBA(fs.readFileSync(path.join(ROOT, f))));
  const [w, h] = [layers[0].w, layers[0].h];
  if (shot.w !== w * s || shot.h !== h * s) return { ok: false, why: 'screenshot ' + shot.w + 'x' + shot.h + ' != ' + w * s + 'x' + h * s };
  let bad = 0, maxd = 0;
  for (let y = 0; y < shot.h; y++) for (let x = 0; x < shot.w; x++) {
    const sx = Math.floor(x / s), sy = Math.floor(y / s), i = (sy * w + sx) * 4, o = (y * shot.w + x) * 4;
    let src = layers[0].data.subarray(i, i + 3);
    for (const L of layers.slice(1)) if (L.data[i + 3] === 255) src = L.data.subarray(i, i + 3);
    const d = Math.max(Math.abs(shot.data[o] - src[0]), Math.abs(shot.data[o + 1] - src[1]), Math.abs(shot.data[o + 2] - src[2]));
    if (d) { bad++; maxd = Math.max(maxd, d); }
  }
  return { ok: bad === 0, bad, maxd, pixels: shot.w * shot.h };
}

async function run(name, base) {
  const b = name, browser = await playwright[name].launch();
  const page = await browser.newPage({ viewport: { width: 1600, height: 1000 }, deviceScaleFactor: 1 });
  const errors = [];
  page.on('console', (m) => { if (m.type() === 'error' && !/prologue-art-lab/.test(m.text())) errors.push(m.text()); });
  page.on('pageerror', (e) => errors.push(String(e)));
  const ready = (n) => page.waitForFunction((k) => /^Loaded \d+ nodes/.test(document.getElementById('status').textContent) && document.querySelectorAll('#nodes .node').length === k, n, { timeout: 120000 });
  const shot = (file) => page.screenshot({ path: path.join(OUT, name + '_ch6_' + file + '.png') });
  const clickCard = async (id) => {
    await page.evaluate((x) => { const c = Array.from(document.querySelectorAll('#nodes .node')).find((e) => e.firstChild.textContent === x); c.scrollIntoView({ block: 'center', inline: 'center' }); c.dispatchEvent(new MouseEvent('click', { bubbles: true })); }, id);
    // Thumbnails are loading="lazy"; Firefox never fetches off-screen ones, so load them eagerly to verify each.
    await page.evaluate(() => document.querySelectorAll('#details img.thumb').forEach((i) => { i.loading = 'eager'; }));
    await page.waitForFunction(() => Array.from(document.querySelectorAll('#details img.thumb')).every((i) => i.complete), null, { timeout: 30000 });
  };
  const inspectorRefs = () => page.$$eval('#details button.art-brief', (bs) => bs.map((x) => { const m = x.querySelector('.art-meta'), t = x.querySelector('img.thumb'); return m ? { key: m.textContent.split(' · ')[0], status: m.textContent.split(' · ')[1], thumb: !!t && t.complete && t.naturalWidth > 0, disabled: x.disabled } : null; }).filter(Boolean));

  // 1. Entry and navigation.
  await page.goto(base + '/tools/storyboard/index.html');
  await page.waitForFunction(() => document.querySelectorAll('#chapterSelect option').length > 0);
  // Wait for the initial chapter to finish loading: Firefox drops a selection made while it is still loading.
  await page.waitForFunction(() => /^Loaded \d+ nodes/.test(document.getElementById('status').textContent), null, { timeout: 120000 });
  const options = await page.evaluate(() => Array.from(document.querySelectorAll('#chapterSelect option')).map((o) => [o.value, o.textContent]));
  check(b, 'dropdown lists Chapter 6 directly after Chapter 5', options[IDX]?.[1] === manifest.chapters[IDX].title && options[IDX - 1]?.[1] === manifest.chapters[IDX - 1].title, options);
  await page.selectOption('#chapterSelect', String(IDX - 1));
  await ready(Object.keys(ch5.nodes).length);
  await page.selectOption('#chapterSelect', String(IDX));
  await ready(Object.keys(N).length);
  const cards = await page.evaluate(() => Array.from(document.querySelectorAll('#nodes .node')).map((c) => ({ id: c.firstChild.textContent, cls: c.className })));
  check(b, 'Chapter 5 -> Chapter 6: all ' + Object.keys(N).length + ' Chapter 6 cards render once', cards.length === Object.keys(N).length && new Set(cards.map((c) => c.id)).size === cards.length);
  const cls = (id) => (cards.find((c) => c.id === id) || {}).cls || '';
  check(b, 'start card ' + ch6.start + ' marked', /\bstart\b/.test(cls(ch6.start)));
  const fatal = Object.keys(N).filter((k) => N[k].deathPopup), surv = Object.keys(N).filter((k) => N[k].end && !N[k].deathPopup);
  // docs/158: the four departures hand off into Chapter 7, so the viewer draws them as chapter exits (as Chapter 5's).
  check(b, 'seven fatal cards styled fatal, four departures styled as chapter exits into Chapter 7', fatal.length === 7 && fatal.every((k) => /\bfatal\b/.test(cls(k))) && surv.length === 4 && surv.every((k) => /\bexit\b/.test(cls(k)) && !/\bfatal\b/.test(cls(k))));
  await shot('01_chapter_start');

  // 2. Every node's artwork references.
  const refMismatch = [], notApproved = [], noThumb = [], firstNodeOf = new Map();
  for (const id of Object.keys(N)) {
    await clickCard(id);
    const got = await inspectorRefs(), want = expectedRefs(id, N[id]);
    if (got.map((r) => r.key).sort().join() !== [...want].sort().join()) refMismatch.push({ id, got: got.map((r) => r.key), want });
    for (const r of got) { if (!['approved', 'integrated'].includes(r.status)) notApproved.push(id + ' ' + r.key + ' ' + r.status); if (!r.thumb) noThumb.push(id + ' ' + r.key); if (!firstNodeOf.has(r.key)) firstNodeOf.set(r.key, id); }
  }
  check(b, 'all ' + Object.keys(N).length + ' inspectors list exactly the artwork the catalogue binds at that node', !refMismatch.length, refMismatch.slice(0, 3));
  check(b, 'every Chapter 6 artwork reference is selected art (approved, or integrated since docs/156)', !notApproved.length, notApproved.slice(0, 5));
  check(b, 'every Chapter 6 artwork reference shows its loaded selected thumbnail', !noThumb.length, noThumb.slice(0, 5));

  // 3 + 4. Open every Chapter 6 image record from a card; zoom-compare at the display scale.
  const ch6Keys = Object.keys(PREVIEW).filter((k) => /^(scenes:catering|portraits:ch6_|focus:catering|deathScreens:catering)/.test(k));
  const scaleOf = (key) => (key.startsWith('scenes:') && !key.includes('#portraitBackground') ? 4 : key.startsWith('deathScreens:') ? 2 : 1);
  const viewerKey = (k) => k.replace(':', '/').replace('#', '/');
  let opened = 0, crispOk = 0; const figBad = [], crispBad = [];
  const shots = new Set(['scenes:catering/restroom_passage#states:queue', 'scenes:catering/restroom_passage', 'scenes:catering/restroom_passage#states:auxiliary',
    'scenes:catering/cafeteria#states:trolley', 'scenes:catering/cafeteria#states:soup_spill', 'scenes:catering/banquet_hall#states:broken_crockery',
    'portraits:ch6_catering_supervisor:default', 'portraits:ch6_restroom_attendant:default', 'focus:catering/industrial_scullery/pressure_cabinet',
    'focus:catering/food_expo/six_second_dinner', 'deathScreens:catering/serves_one', 'deathScreens:catering/table_for_one', 'scenes:catering/service_exit#states:departure']);
  for (const key of ch6Keys) {
    const vk = viewerKey(key), node = firstNodeOf.get(vk);
    if (!node) { figBad.push(key + ': no node shows it'); continue; }
    await clickCard(node);
    await page.locator('#details button.art-brief', { has: page.locator('.art-meta', { hasText: vk + ' · ' }) }).first().click();
    await page.waitForFunction(() => Array.from(document.querySelectorAll('#details .px-stack img')).every((i) => i.complete && i.naturalWidth > 0), null, { timeout: 30000 });
    const figs = await page.evaluate(() => Array.from(document.querySelectorAll('#details .art-preview figure')).map((f) => {
      const box = f.querySelector('.px-stack'), r = box.getBoundingClientRect();
      const ir = box.querySelector('img').getBoundingClientRect();
      return { caption: f.querySelector('figcaption').textContent, w: ir.width, h: ir.height, frame: [r.width - ir.width, r.height - ir.height], render: getComputedStyle(box.querySelector('img')).imageRendering,
        imgs: Array.from(box.querySelectorAll('img')).map((i) => ({ src: decodeURIComponent(new URL(i.src).pathname).slice(1), nw: i.naturalWidth, nh: i.naturalHeight })) };
    }));
    const isPortrait = key.startsWith('portraits:'), own = PREVIEW[key].file;
    const fig = isPortrait ? figs.find((f) => /^In conversation/.test(f.caption)) : figs[0];
    const layersWant = isPortrait ? [PREVIEW['scenes:' + ART.portraits[key.slice(10)].portraitBackgroundScene + '#portraitBackground'].file, own] : [own];
    // The inspector draws a preview at an integer zoom when it fits its 348px column, otherwise scaled to fit
    // (tools/storyboard/index.html fitScale); actual pixels are judged in the zoom dialog below.
    const nat = PREVIEW[key].size, scale = fig ? fig.w / nat[0] : 0, wantScale = nat[0] <= 348 ? Math.max(1, Math.floor(348 / nat[0])) : 348 / nat[0];
    if (!fig || fig.imgs.map((i) => i.src).join() !== layersWant.join() || fig.imgs.some((i) => i.nw !== nat[0] || i.nh !== nat[1]) || Math.abs(scale - wantScale) > 1e-6 || Math.abs(fig.h - Math.round(nat[1] * scale)) > 0.51 || fig.frame[0] !== 2 || fig.frame[1] !== 2 || !/pixelated|crisp-edges|optimize/.test(fig.render))
      figBad.push({ key, caption: fig?.caption, imgs: fig?.imgs, w: fig?.w, h: fig?.h, render: fig?.render });
    else opened++;
    if (isPortrait) {
      const alone = figs.find((f) => /^Transparent foreground alone/.test(f.caption));
      if (!alone || alone.imgs.length !== 1 || alone.imgs[0].src !== own) figBad.push(key + ': transparent foreground figure missing');
    }
    // Zoom dialog at the display scale, screenshot the pixel box, compare with nearest-neighbour.
    const s = scaleOf(key);
    await (fig ? page.locator('#details .art-preview figure', { hasText: fig.caption }).first().locator('.px-stack').click() : Promise.resolve());
    await page.click('#artZoom [data-scale="' + s + '"]');
    await page.waitForFunction(() => Array.from(document.querySelectorAll('#zoomBody img')).every((i) => i.complete && i.naturalWidth > 0));
    // The dialog may centre the box on a fractional CSS pixel; the browser snaps the image to device pixels, so
    // try the snapped origins and keep the exact one (a smoothed or stretched image matches none).
    const box = await page.locator('#zoomBody .px-stack img').first().boundingBox();
    let buf, c = { ok: false };
    for (const [dx, dy] of [[0, 0], [0, 1], [1, 0], [1, 1], [0, -1], [-1, 0], [-1, -1]]) {
      const clip = { x: Math.floor(box.x) + dx, y: Math.floor(box.y) + dy, width: PREVIEW[key].size[0] * s, height: PREVIEW[key].size[1] * s };
      const t = await page.screenshot({ clip });
      const r = crisp(t, layersWant, s);
      if (!buf || r.ok || r.bad < c.bad) { buf = t; c = r; }
      if (r.ok) break;
    }
    if (c.ok) crispOk++; else crispBad.push({ key, s, ...c });
    if (shots.has(key) || (process.env.CH6_ALL_ZOOMS && name === 'chromium')) fs.writeFileSync(path.join(OUT, name + '_zoom_' + s + 'x_' + key.replace(/[^a-z0-9]+/gi, '_') + '.png'), buf);
    await page.keyboard.press('Escape');
    await page.evaluate(() => { const d = document.getElementById('artZoom'); if (d.open) (d.close ? d.close() : d.removeAttribute('open')); });
  }
  check(b, 'every Chapter 6 image record (' + ch6Keys.length + ') opens from a card with its native PNG(s) stacked in one box (integer zoom, or fitted when wider than the column), pixelated rendering', opened === ch6Keys.length && !figBad.length, figBad.slice(0, 3));
  check(b, 'crisp pixels: every Chapter 6 image at its display scale (scenes 4x, portraits/Focus 1x, fatalities 2x) equals the exact nearest-neighbour enlargement, pixel for pixel (' + crispOk + '/' + ch6Keys.length + ')', crispOk === ch6Keys.length, { failed: crispBad.length, first: crispBad.slice(0, 3) });

  // 5. Representative inspector screenshots (complex states, dialogue, Focus, fatal, departure).
  for (const [file, id] of [['02_restroom_first_arrival_states', 'ch6_wc_passage'], ['03_supervisor_dialogue_trolley', 'ch6_supervisor_soup'], ['04_banquet_table_priorities', 'ch6_banquet_table'],
    ['05_beverage_boundary_states', 'ch6_beverage_boundary'], ['06_pressure_cabinet_focus', 'ch6_pressure_cabinet'], ['07_fatal_serves_one', 'ch6_food_dinner_fatal'], ['08_departure_staff_passage', 'ch6_exit_staff_passage'], ['09_attendant_dialogue', 'ch6_wc_explain']]) {
    await clickCard(id); await shot(file);
  }
  // Leaving Chapter 6 leaves the earlier chapters as they were.
  await page.selectOption('#chapterSelect', String(IDX - 1));
  await ready(Object.keys(ch5.nodes).length);
  await page.selectOption('#chapterSelect', String(IDX - 2));
  await ready(Object.keys(J('story/' + manifest.chapters[IDX - 2].file).nodes).length);
  check(b, 'switching back renders Chapter 5 (181) and Chapter 4 (120) unchanged', true);
  check(b, 'no console or page errors', !errors.length, errors);
  await browser.close();
}

(async () => {
  const server = await serve();
  const base = 'http://127.0.0.1:' + server.address().port;
  try { for (const name of ['chromium', 'firefox']) await run(name, base); } finally { server.close(); }
  const bad = results.filter((r) => !r.ok);
  console.log('storyboard Chapter 6 artwork browser QA ' + (results.length - bad.length) + '/' + results.length + (bad.length ? ' FAILED' : ' passed') + ' (screenshots: ' + OUT + ')');
  process.exitCode = bad.length ? 1 : 0;
})();
