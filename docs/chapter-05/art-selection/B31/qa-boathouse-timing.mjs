#!/usr/bin/env node
// B31: prove the approved boathouse payoff is merely split at a presentation beat.
// The review art stays preview-only; neither this QA nor this change installs game assets.
import assert from 'node:assert/strict';
import crypto from 'node:crypto';
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { artRecords } from '../../../../tools/sync/lib.mjs';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../../../..');
const load = (relative) => JSON.parse(fs.readFileSync(path.join(root, relative), 'utf8'));
const chapter = load('story/chapters/chapter-05.draft.json');
const art = load('story/artwork.draft.json');
const previews = load('story/artwork-preview.json').images;
const N = chapter.nodes;

const arrival = N.ch5_boathouse_far_landing;
const impact = N.ch5_boathouse_toilet_collapse;
const aftermath = N.ch5_boathouse_collapse_aftermath;
const exit = N.ch5_boathouse_rear_walk;
assert.ok(arrival && impact && aftermath && exit, 'all four boathouse presentation nodes exist');
for (const node of [arrival, impact, aftermath]) {
  assert.equal(node.mode, 'narrative');
  assert.equal(node.scene, 'security_park/boathouse_restroom');
}
assert.equal(arrival.choices.length, 1);
assert.equal(arrival.choices[0].to, 'ch5_boathouse_toilet_collapse');
assert.equal(impact.choices.length, 1);
assert.deepEqual(impact.choices[0], {
  id: 'continue', kind: 'continue', text: 'CONTINUE', to: 'ch5_boathouse_collapse_aftermath',
});
assert.equal(aftermath.choices.length, 1);
assert.deepEqual(aftermath.choices[0], {
  id: 'continue', kind: 'continue', text: 'CONTINUE', to: 'ch5_boathouse_rear_walk',
});

const incoming = Object.entries(N).flatMap(([id, node]) => {
  const cards = (node.choices || []).flatMap((c) => [c.to, c.pass?.to, c.fail?.to]);
  const itemEntries = ['use', 'show'].flatMap((verb) =>
    Object.values(node[verb] || {}).flatMap((e) => [e.to, e.pass?.to, e.fail?.to]));
  return [...cards, ...itemEntries].filter(Boolean).map((to) => ({ id, to }));
});
assert.deepEqual(incoming.filter((e) => e.to === 'ch5_boathouse_collapse_aftermath').map((e) => e.id),
  ['ch5_boathouse_toilet_collapse'], 'aftermath reachable only after impact');

assert.equal(arrival.effects, undefined);
assert.equal(impact.effects, undefined, 'do not commit destruction before the aftermath card');
assert.deepEqual(aftermath.effects, { set: {
  ch5_boathouse_toilet_destroyed: true,
  ch5_boathouse_rear_exit: true,
} });

assert.ok(Array.isArray(impact.text) && impact.text.length === 1);
assert.ok(Array.isArray(aftermath.text) && aftermath.text.length === 3);
const originalRuns = [impact.text[0] + '\n\n' + aftermath.text[0], ...aftermath.text.slice(1)];
const originalSha = crypto.createHash('sha256').update(JSON.stringify(originalRuns)).digest('hex');
assert.equal(originalSha, '22569f5187deef803d47a56721d1f17bb74ed831e9ee8cbe7b885224ef2e033b',
  'approved Review 42/43 narrative text, voice, and order are byte-identical when rejoined');

// Each record is approved with no runtime path before gameplay integration, or integrated at exactly its
// suggestedFilename with story/game-integration.json listing the key once at that path, with the SHA-256 its
// approval notes name first (game docs/109 section 10). Anything else (an invented path) fails.
const integrationFile = path.join(root, 'story/game-integration.json');
const integration = fs.existsSync(integrationFile) ? load('story/game-integration.json') : null;
const proven = (key, record) => {
  assert.equal(record.assetPath, record.suggestedFilename, key + ': integrated at exactly its suggestedFilename');
  const named = (/SHA-256[^0-9a-f]{0,3}([0-9a-f]{64})/.exec(String(record.notes || '')) || [])[1];
  const used = (integration?.images || []).filter((i) => i.key === key);
  assert.ok(integration?.game?.repo === 'InterstellarHarvest/out-of-order' && /^[0-9a-f]{40}$/.test(integration?.game?.commit || '')
    && used.length === 1 && used[0].path === record.assetPath && used[0].sha256 === named, key + ': the game integration report used exactly its approved bytes at that path');
};
const pendingOrIntegrated = (key, record) => {
  if (record.status === 'approved') { assert.equal(record.assetPath, null, key + ': no invented runtime path'); return; }
  assert.equal(record.status, 'integrated', key + ': approved, or integrated by a game build');
  proven(key, record);
};
const scene = art.scenes['security_park/boathouse_restroom'];
assert.ok(scene);
pendingOrIntegrated('scenes:security_park/boathouse_restroom', scene);
const state = scene.states?.find((s) => s.id === 'collapse_aftermath');
assert.ok(state && state.layer === 'replace');
assert.deepEqual(state.selection, { at: ['chapter-05:ch5_boathouse_collapse_aftermath'] });
pendingOrIntegrated('scenes:security_park/boathouse_restroom#states:collapse_aftermath', state);
const base = previews['scenes:security_park/boathouse_restroom'];
const replacement = previews['scenes:security_park/boathouse_restroom#states:collapse_aftermath'];
assert.ok(base && replacement && base.sha256 !== replacement.sha256,
  'intact base and damaged state are separate, selected preview images');
assert.deepEqual(replacement.size, [314, 206]);
assert.equal(replacement.alpha, 'opaque');
// The approved source is the B07 v02 design: the preview cites it until a game build integrates the state; then the
// preview cites that build (sync.js publish) and the record's notes keep naming the approved B07 source.
assert.match(state.status === 'integrated' ? state.notes : replacement.source.path, /B07\/boathouse_restroom_aftermath_design_v02_314x206\.png/);
if (state.status === 'integrated') assert.equal(replacement.source.path, state.assetPath, 'integrated: the preview cites the game file at its path');
const bytes = fs.readFileSync(path.join(root, replacement.file));
assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'), replacement.sha256,
  'registered aftermath PNG is byte-exact to approved B07 source hash');

assert.equal(Object.values(N).filter((n) => n.deathPopup).length, 12);
assert.equal(Object.values(N).filter((n) => n.end && !n.deathPopup).length, 4);
assert.equal(Object.keys(N).length, 181, 'exactly one extra presentation card');
const totalChoices = Object.values(N).reduce((sum, n) => sum + (n.choices || []).filter((c) => !c.restart).length, 0);
// 300 after B31 (one extra CONTINUE); 294 since the gameplay integration removed the six never-available cards
// (Nate's ruling 2026-12-04; docs/155 section 3, tools/storyboard/qa-ch5-unreachable-removal.mjs).
assert.equal(totalChoices, 294, 'one extra CONTINUE (B31) and six unreachable cards removed (docs/155); no route/check proliferation');

// Final Chapter 5 selection coverage: freeze the exact approved preview package,
// including assets that are referenced only through portrait/item/fatality layers.
const chapterKeys = Object.keys(previews).filter((key) =>
  key.startsWith('scenes:security_park/') || key.startsWith('deathScreens:security_park/') ||
  key.startsWith('portraits:park_') || key.startsWith('items:park_') ||
  key.startsWith('items:ch5_') || key.startsWith('items:broken_property_bits'));
assert.equal(chapterKeys.length, 83, '83 approved Chapter 5 art records');
const records = new Map(artRecords(art).map((r) => [r.key, r.record]));
const groupCounts = { scenes: 0, deathScreens: 0, portraits: 0, items: 0 };
for (const key of chapterKeys) {
  const group = key.split(':')[0];
  groupCounts[group]++;
  const record = records.get(key);
  assert.ok(record, `catalog record exists: ${key}`);
  // Before gameplay integration: approved / reused with no production path. After it (game docs/109 section 10):
  // integrated, or still reused, at exactly its suggestedFilename with the game integration report's proof.
  if (record.assetPath === null) assert.ok(['approved', 'reused'].includes(record.status), `owner-selected status: ${key}`);
  else { assert.ok(['integrated', 'reused'].includes(record.status), `integrated or reused once it has a path: ${key}`); proven(key, record); }
  assert.ok(previews[key].source?.commit && previews[key].source?.path, `source pinned: ${key}`);
  const bytes = fs.readFileSync(path.join(root, previews[key].file));
  assert.equal(crypto.createHash('sha256').update(bytes).digest('hex'), previews[key].sha256,
    `selected native pixels match pinned SHA-256: ${key}`);
}
assert.deepEqual(groupCounts, { scenes: 59, deathScreens: 12, portraits: 2, items: 10 });
assert.equal(new Set(chapterKeys.map((key) => previews[key].sha256)).size, 66,
  '40 unique scenes/states + two portrait backgrounds + two portraits + ten inventory + 12 deaths');
const chapterScenes = new Set(Object.values(N).map((node) => node.scene));
assert.equal(chapterScenes.size, 56, 'all 56 static scene identifiers are used by Chapter 5');
for (const sceneId of chapterScenes) {
  assert.ok(previews['scenes:' + sceneId], `selected preview covers ${sceneId}`);
}
for (const node of Object.values(N)) {
  if (node.endingArt) assert.ok(previews['deathScreens:' + node.endingArt], `selected fatality ${node.endingArt}`);
}

console.log('B31 Chapter 5 finalization QA: PASS — approved prose intact, impact → aftermath correctly timed, 12 deaths/4 exits, 83 exact selected art records (66 distinct PNGs), 56 scene identifiers fully covered, runtime paths only with game integration proof.');
