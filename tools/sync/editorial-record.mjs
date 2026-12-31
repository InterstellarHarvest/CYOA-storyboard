#!/usr/bin/env node
// The final editorial revision record (storyboard docs/162): docs/editorial/EDITORIAL_REVISION_162.json.
//
//   node tools/sync/editorial-record.mjs                                        check the record (exit 1 on any problem)
//   node tools/sync/editorial-record.mjs --build --base <commit> --manifest <MANIFEST.json> [--package <commit>]
//
// The record holds, for every canonical story file the revision changed, its exact bytes before and after (git blobs), the
// line hunks that undo it, and the approved decisions behind each changed node. tools/sync/lib.mjs undoEditorial() uses it to
// rebuild the text every earlier activation, hand-off, sign and artwork record is pinned to, so those proofs still run in full.
import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { EDITORIAL_RECORD, undoEditorial, gitBlob, readJson, writeJson } from './lib.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const arg = (k) => { const i = process.argv.indexOf(k); return i === -1 ? null : process.argv[i + 1]; };
const git = (...a) => execFileSync('git', ['-C', ROOT, ...a], { maxBuffer: 1 << 28 });

// Return copy: the hint a card leaves (chN_return_via) belongs to the decision that wrote the copy of the node it names.
const VIA = /"(ch\d)_return_via":"([a-z_0-9]+)"/g;
const EXTRA = { ch6_food_dinner_challenge: ['ch6_food_dinner_watch'], ch7_taxi_exception: ['ch7_taxi_home'], ch7_taxi_save_ticket: ['ch7_taxi_home'], ch7_mono_connections: ['ch7_mono_assembly'] };
// FR17, extended by the owner on 2026-12-31 (docs/162): using the antidote straight from the open kit says what the inventory
// action says, label read or not. The unread kit nodes have no manifest entry: the decision behind their change is named here.
const EXTENDED = { public_kit_focus: ['FR17'], maintenance_kit_focus: ['FR17'], customs_kit_focus: ['FR17'] };

if (process.argv.includes('--build')) {
  const base = arg('--base'), manifest = readJson(arg('--manifest')).entries, files = {};
  const changed = git('diff', '--name-only', base, '--', 'story').toString().trim().split('\n').filter(Boolean);
  for (const rel of changed) {
    const before = git('show', base + ':' + rel), after = fs.readFileSync(path.join(ROOT, rel));
    const hunks = [];
    let h = null;
    for (const l of git('diff', '--no-color', '--no-ext-diff', '-U0', base, '--', rel).toString().split('\n')) {
      const m = /^@@ -\d+(?:,\d+)? \+(\d+)(?:,(\d+))? @@/.exec(l);
      if (m) { const n = m[2] === undefined ? 1 : +m[2]; h = { line: n ? +m[1] - 1 : +m[1], count: n, before: [] }; hunks.push(h); } else if (h && l.startsWith('-')) h.before.push(l.slice(1));
    }
    const x = JSON.parse(before), y = JSON.parse(after), nodes = {}, own = (n) => [...new Set(manifest.filter((e) => e.source === rel && e.node === n).map((e) => e.id))];
    const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
    if (y.nodes) for (const id of Object.keys(y.nodes)) if (!same(x.nodes[id], y.nodes[id])) {
      const ids = new Set(own(id)), text = JSON.stringify(y.nodes[id]);
      if (!ids.size) {
        const to = [...(EXTRA[id] || []), ...[...text.matchAll(VIA)].map((m) => m[1] + '_' + m[2])];
        to.forEach((n) => own(n).forEach((i) => ids.add(i)));
      }
      if (!ids.size) (EXTENDED[id] || []).forEach((i) => ids.add(i));
      if (!ids.size) throw Error(rel + ' ' + id + ': no approved decision');
      nodes[id] = [...ids].sort();
    }
    const ids = y.nodes ? [] : [...new Set(manifest.filter((e) => e.source === rel).map((e) => e.id))].sort();
    files[rel] = { before: { gitBlob: gitBlob(before) }, after: { gitBlob: gitBlob(after) }, ...(y.nodes ? { nodes } : { decisions: ids }), hunks };
  }
  writeJson(path.join(ROOT, EDITORIAL_RECORD), {
    schema: 1, record: 'final-editorial-revision', doc: 'docs/162_FINAL_EDITORIAL_REVISION.md',
    package: { commit: arg('--package'), manifest: 'docs/final-editorial/MANIFEST.json', decisions: [...new Set(manifest.map((e) => e.id))].sort() },
    base: git('rev-parse', base).toString().trim(),
    hunks: 'Undoing: from the last hunk to the first, replace `count` lines at 0-based `line` of the after file by `before`.',
    files,
  });
  console.log('wrote ' + EDITORIAL_RECORD + ': ' + changed.length + ' files');
}

const rec = readJson(path.join(ROOT, EDITORIAL_RECORD)), problems = [];
let nodes = 0, hunks = 0;
for (const rel of Object.keys(rec.files)) {
  const u = undoEditorial(ROOT, rel, fs.readFileSync(path.join(ROOT, rel)));
  problems.push(...u.problems);
  const a = JSON.parse(u.raw), b = readJson(path.join(ROOT, rel)), f = rec.files[rel];
  hunks += f.hunks.length;
  if (!b.nodes) continue;
  const now = Object.keys(b.nodes).filter((id) => JSON.stringify(a.nodes[id]) !== JSON.stringify(b.nodes[id]));
  nodes += now.length;
  if (JSON.stringify(now) !== JSON.stringify(Object.keys(f.nodes))) problems.push(rel + ': the recorded nodes are not exactly the changed nodes');
  if (JSON.stringify(Object.keys(a.nodes)) !== JSON.stringify(Object.keys(b.nodes))) problems.push(rel + ': a node was added, removed or moved');
  for (const id of now) if (!f.nodes[id]?.length || f.nodes[id].some((i) => !rec.package.decisions.includes(i))) problems.push(rel + ' ' + id + ': no approved decision');
}
problems.forEach((p) => console.log('  x ' + p));
console.log('Editorial revision record: ' + (problems.length ? 'FAIL (' + problems.length + ')' : 'PASS') + ' (' + Object.keys(rec.files).length + ' files, ' + nodes + ' nodes, ' + hunks + ' hunks; ' + rec.package.decisions.length + ' approved decisions)');
process.exitCode = problems.length ? 1 : 0;
