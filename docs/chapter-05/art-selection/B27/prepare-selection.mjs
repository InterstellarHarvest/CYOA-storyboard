#!/usr/bin/env node
// Reconstruct a register-art batch from pinned B00-B25 git blobs, never from enlarged review sheets.
// Run at the root of the CYOA-storyboard checkout after fetching origin/ch5art00..25 branches.
// Usage: node docs/chapter-05/art-selection/B27/prepare-selection.mjs [--out /tmp/dir]
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { artRecords, checkContract, readJson, sha256 } from '../../../../tools/sync/lib.mjs';

const dir = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(dir, '../../../../');
const spec = readJson(path.join(dir, 'selection-spec.json'));
const index = new Map(artRecords(readJson(path.join(root, 'story/artwork.draft.json'))).map((r) => [r.key, r]));
const outFlag = process.argv.indexOf('--out');
const out = outFlag >= 0 ? path.resolve(process.argv[outFlag + 1]) : fs.mkdtempSync(path.join(os.tmpdir(), 'cyoa-ch5-b27-'));
fs.mkdirSync(out, { recursive: true });

const git = (...args) => execFileSync('git', args, { cwd: root, maxBuffer: 20 * 1024 * 1024 });
const allRefs = git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/ch5art*').toString().trim().split('\n');
const sources = new Map();
const entries = [];
const sourceIndex = [];

function source(batch, filename) {
  const id = `B${batch}`;
  const key = `${id}/${filename}`;
  if (sources.has(key)) return sources.get(key);
  const matches = allRefs.filter((ref) => ref.startsWith(`origin/ch5art${batch}-`));
  if (matches.length !== 1) throw Error(`${id}: expected one fetched art ref, found ${matches.length}`);
  const remoteRef = matches[0];
  const branch = remoteRef.replace(`origin/ch5art${batch}-`, `art/ch05-b${batch}-`);
  const commit = git('rev-parse', remoteRef).toString().trim();
  const sourcePath = `docs/chapter-05/art-review/${id}/${filename}`;
  const buf = git('show', `${commit}:${sourcePath}`);
  if (!buf.subarray(0, 8).equals(Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]))) throw Error(`${key}: not PNG`);
  const file = path.join(out, key);
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, buf);
  const provenance = { repo: 'InterstellarHarvest/CYOA-storyboard', ref: branch, commit, path: sourcePath };
  const result = { file, provenance };
  sources.set(key, result);
  sourceIndex.push({ source: key, gitBlob: git('rev-parse', `${commit}:${sourcePath}`).toString().trim(), sha256: sha256(buf), bytes: buf.length, ...provenance });
  return result;
}

function add(key, batch, filename, status = 'approved') {
  const record = index.get(key);
  if (!record) throw Error(`${key}: no canonical artwork record`);
  if (record.path) throw Error(`${key}: already has a runtime assetPath; refusing to select a replacement`);
  const s = source(batch, filename);
  const result = checkContract(record, fs.readFileSync(s.file));
  if (result.problems.length) throw Error(`${key}: ${result.problems.join('; ')}`);
  if (result.contract.alpha === 'transparent' && result.png.partial) {
    throw Error(`${key}: ${result.png.partial} partially transparent pixels violate the hard-alpha sprite/slot rule`);
  }
  entries.push({ key, file: s.file, status, source: s.provenance });
}

for (const [slug, [batch, filename]] of Object.entries(spec.sceneAnchors)) {
  add(`scenes:security_park/${slug}`, batch, filename);
}
for (const [alias, anchor] of Object.entries(spec.reusedScenes)) {
  if (!spec.sceneAnchors[anchor]) throw Error(`Alias ${alias} references unknown scene ${anchor}`);
  const [batch, filename] = spec.sceneAnchors[anchor];
  add(`scenes:security_park/${alias}`, batch, filename, 'reused');
}
for (const [slug, [batch, filename]] of Object.entries(spec.portraitBackgrounds)) {
  add(`scenes:security_park/${slug}#portraitBackground`, batch, filename);
}
for (const [slug, [batch, filename]] of Object.entries(spec.portraits)) {
  add(`portraits:${slug}`, batch, filename);
}
for (const [slug, [batch, slot, inspect]] of Object.entries(spec.items)) {
  add(`items:${slug}#slot`, batch, slot);
  add(`items:${slug}#inspect`, batch, inspect);
}
for (const [slug, [batch, filename]] of Object.entries(spec.deathScreens)) {
  add(`deathScreens:security_park/${slug}`, batch, filename);
}

if (Object.keys(spec.sceneAnchors).length !== 33 || Object.keys(spec.reusedScenes).length !== 23 ||
    Object.keys(spec.portraitBackgrounds).length !== 2 || Object.keys(spec.portraits).length !== 2 ||
    Object.keys(spec.items).length !== 5 || Object.keys(spec.deathScreens).length !== 12 ||
    Object.keys(spec.heldSceneExceptions).length !== 7 || entries.length !== 82 || sources.size !== 59) {
  throw Error(`Coverage mismatch: ${entries.length} keys / ${sources.size} unique files; expected 82 / 59`);
}
if (new Set(entries.map((e) => e.key)).size !== 82) throw Error('Duplicate record key');
// Ensure every planned Chapter 5 static scene is accounted for by an anchor or reuse.
const actualScenes = [...index.keys()].filter((key) => key.startsWith('scenes:security_park/') && !key.includes('#'));
const selectedScenes = entries.filter((e) => e.key.startsWith('scenes:security_park/') && !e.key.includes('#'));
if (actualScenes.length !== 56 || selectedScenes.length !== 56 || actualScenes.some((key) => !selectedScenes.some((e) => e.key === key))) {
  throw Error(`Static-scene coverage mismatch: canonical ${actualScenes.length}, selected ${selectedScenes.length}`);
}
fs.writeFileSync(path.join(out, 'batch.json'), JSON.stringify({ entries }, null, 2) + '\n');
fs.writeFileSync(path.join(out, 'source-index.json'), JSON.stringify(sourceIndex, null, 2) + '\n');
console.log(`${out}/batch.json`);
console.log(`Prepared ${entries.length} records from ${sources.size} exact PNG source blobs; 7 review-only extras held.`);
