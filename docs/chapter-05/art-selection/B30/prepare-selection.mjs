#!/usr/bin/env node
// Extract exact native source blobs for seven B30 selection-preview entries.
// B29 palette art comes from the committed B29 review tree; original B07/B14/B17
// review images come from their own Git refs. No runtime path or gameplay edit.
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { artRecords, checkContract, readJson, sha256 } from '../../../../tools/sync/lib.mjs';

const here = path.dirname(fileURLToPath(import.meta.url));
const root = path.resolve(here, '../../../../');
const spec = readJson(path.join(here, 'selection-spec.json'));
const records = new Map(artRecords(readJson(path.join(root, 'story/artwork.draft.json'))).map((r) => [r.key, r]));
const outFlag = process.argv.indexOf('--out');
const out = outFlag >= 0 ? path.resolve(process.argv[outFlag + 1]) : fs.mkdtempSync(path.join(os.tmpdir(), 'cyoa-ch5-b30-'));
fs.mkdirSync(out, { recursive: true });
const git = (...args) => execFileSync('git', args, { cwd: root, maxBuffer: 20 * 1024 * 1024 });
const refs = git('for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/ch5art*').toString().split('\n');
const entries = [];
const lock = [];

for (const item of spec.entries) {
  const record = records.get(item.key);
  if (!record || record.path || record.record.assetPath) throw Error(`${item.key}: missing catalog entry or runtime path already set`);
  const isState = item.key.includes('#states:');
  if ((isState && record.record.status !== 'not-started') || (!isState && record.record.status !== 'approved')) {
    throw Error(`${item.key}: expected B30 preselection status`);
  }
  let source, bytes;
  if (item.batch === '29') {
    const sourcePath = `docs/chapter-05/art-review/B29/${item.filename}`;
    // The GitHub connector's approved B29 review commit has the exact same tree
    // as the local B29 parent; its blob bytes are read from the inherited file.
    bytes = fs.readFileSync(path.join(root, sourcePath));
    source = {
      repo: 'InterstellarHarvest/CYOA-storyboard',
      ref: 'art/ch05-b29-three-exit-palette-calibration-20261130',
      commit: '8713121b18406882835377c7f91f2a63c8555eac',
      path: sourcePath,
    };
    const localBlob = git('rev-parse', `HEAD^:${sourcePath}`).toString().trim();
    const currentBlob = git('hash-object', sourcePath).toString().trim();
    if (!localBlob || localBlob !== currentBlob) throw Error(`${item.key}: inherited B29 bytes differ from approved review blob`);
  } else {
    const matches = refs.filter((ref) => ref.startsWith(`origin/ch5art${item.batch}-`));
    if (matches.length !== 1) throw Error(`B${item.batch}: expected one source ref, found ${matches.length}`);
    const commit = git('rev-parse', matches[0]).toString().trim();
    const sourcePath = `docs/chapter-05/art-review/B${item.batch}/${item.filename}`;
    bytes = git('show', `${commit}:${sourcePath}`);
    source = { repo: 'InterstellarHarvest/CYOA-storyboard', ref: matches[0].replace(`origin/ch5art${item.batch}-`, `art/ch05-b${item.batch}-`), commit, path: sourcePath };
  }
  const contract = checkContract(record, bytes);
  if (contract.problems.length) throw Error(`${item.key}: ${contract.problems.join('; ')}`);
  const staged = path.join(out, item.batch, item.filename);
  fs.mkdirSync(path.dirname(staged), { recursive: true });
  fs.writeFileSync(staged, bytes);
  entries.push({ key: item.key, file: staged, status: 'approved', source });
  lock.push({ key: item.key, sha256: sha256(bytes), bytes: bytes.length, size: [contract.png.width, contract.png.height], ...source });
}

if (entries.length !== 7 || new Set(entries.map((e) => e.key)).size !== 7) throw Error('Seven-entry coverage mismatch');
fs.writeFileSync(path.join(out, 'batch.json'), JSON.stringify({ entries }, null, 2) + '\n');
fs.writeFileSync(path.join(out, 'source-lock.json'), JSON.stringify(lock, null, 2) + '\n');
console.log(`${out}/batch.json`);
console.log('Prepared 7 exact approved native source blobs (6 normal scenes + 1 unbound aftermath state).');
