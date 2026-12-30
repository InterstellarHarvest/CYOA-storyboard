#!/usr/bin/env node
// The owner-approved final release artwork corrections, FR41-48, FR50-54, FR59, FR60 and FR62-65 (storyboard docs/162; game docs/121).
//
//   node tools/sync/final-release-art.mjs --apply --package <dir>  install from the approved package (docs/artwork-polish of
//                                                                  InterstellarHarvest/out-of-order at the recorded commit)
//   node tools/sync/final-release-art.mjs [--check]                exit 1 unless the committed files are exactly the recorded ones
//
// Source of truth: docs/final-release/FINAL_RELEASE_ART_162.json. Every image must be byte for byte the approved one it names:
// SHA-256, git blob, native size, alpha contract. Comparison sheets and previews of the package are never read.
// It writes:
//   story/artwork.draft.json     14 corrected records, 3 added records (FR41, FR48, FR59), 1 narrowed selection (FR59)
//   story/chapters/chapter-03.reboot-candidate.json   one pose key (FR48)
//   story/artwork-preview.json + assets/selected/**   via tools/sync/register-art.mjs (byte-exact)
//   docs/artwork-history/final-release-2026-12-30/**  the 14 superseded originals, byte-exact
//   tools/prologue-art-lab/assets/approved/conditional-production-references/final-release/**   the 6 conditional images
//   docs/final-release/FINAL_RELEASE_CONDITIONAL_ART_162.json   when they show (the game adds these entries verbatim)
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { register } from './register-art.mjs';
import { artRecords, checkContract, contractFor, decodePng, readJson, writeJson, sha256, FINAL_RELEASE_ART_RECORD, beforeFinalReleaseArt, ch3NarrativeAsBound } from './lib.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const R = (p) => path.join(ROOT, p);
export const PROPOSAL = 'docs/final-release/FINAL_RELEASE_CONDITIONAL_ART_162.json';
const REF_DIR = 'tools/prologue-art-lab/assets/approved/conditional-production-references/final-release/';
const HISTORY_DIR = 'docs/artwork-history/final-release-2026-12-30/';
const gitBlob = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
const walk = (dir) => (fs.existsSync(R(dir)) ? fs.readdirSync(R(dir), { recursive: true }).filter((f) => /\.\w+$/.test(f) && !/\.DS_Store$/.test(f)).map((f) => dir + f.split(path.sep).join('/')).sort() : []);

export function buildProposal(rec) {
  return {
    schema: 'cyoa-conditional-art-v1',
    status: 'PROPOSAL — storyboard-only. The Gameplay PMO owns conditional art (game issue #27; docs/152 section 4); the game adds these entries to art/transportation.conditional-art.json and art/neighborhood.conditional-art.json (game docs/121).',
    about: 'The six approved conditional images of the final release corrections (docs/162) and when each shows. An entry with a region draws only that rectangle, at the same place, over the scene. The conditions of transportation/auto_approach are those of transportation/lost_property. Written by tools/sync/final-release-art.mjs.',
    references: rec.conditional.references.map((r) => ({ id: r.id, surface: r.surface, base: r.base, path: r.path, sha256: r.sha256, source: r.source })),
    states: rec.conditional.states
  };
}

// The recorded state against the committed files.
export function problemsNow() {
  const b = beforeFinalReleaseArt(ROOT), errs = [...b.problems], rec = b.rec;
  if (!rec) return [FINAL_RELEASE_ART_RECORD + ' is missing'];
  const c3 = ch3NarrativeAsBound(ROOT); errs.push(...c3.problems);
  const chapters = Object.fromEntries(readJson(R('story/storyboard-manifest.json')).chapters.map((c) => [c.id, readJson(R('story/' + c.file))]));
  const live = new Map(artRecords(b.live).map((e) => [e.key, e])), previews = readJson(R('story/artwork-preview.json')).images;
  for (const x of [...rec.replacements, ...rec.additions]) {
    const e = live.get(x.key), want = x.sha256 || x.after.sha256; if (!e) continue;
    const buf = fs.readFileSync(R(previews[x.key].file));
    checkContract(e, buf).problems.forEach((m) => errs.push(x.key + ': ' + m));
    if ((/SHA-256[^0-9a-f]{0,3}([0-9a-f]{64})/.exec(e.record.notes || '') || [])[1] !== want) errs.push(x.key + ': its notes do not name the approved SHA-256 first');
    if (!/^docs\/artwork-history\//.test(x.before?.file || 'docs/artwork-history/')) errs.push(x.key + ': its original is not kept in the history');
    const sel = e.record.selection;
    for (const a of (sel?.at || [])) { const [c, n] = a.split(':'); if (chapters[c]?.nodes[n]?.scene !== e.id) errs.push(x.key + ': ' + a + ' is not a node of ' + e.id); }
  }
  // Every node shows at most one whole-frame state of a corrected scene, whatever the flags (FR59: before, taken, restored).
  for (const id of new Set([...rec.additions, ...rec.selections].filter((x) => x.key.includes('#states:')).map((x) => x.key.slice(7).split('#')[0]))) {
    const states = b.live.scenes[id].states.filter((s) => s.layer === 'replace'), flags = [...new Set(states.flatMap((s) => { const c = s.selection.if || {}; return [c.flag, c.notFlag, c.flagIs?.[0]].filter(Boolean); }))];
    for (const node of new Set(states.flatMap((s) => s.selection.at))) for (let m = 0; m < 1 << flags.length; m++) {
      const on = (f) => !!(m >> flags.indexOf(f) & 1), holds = (c = {}) => (!c.flag || on(c.flag)) && (!c.notFlag || !on(c.notFlag)) && (!c.flagIs || on(c.flagIs[0]) === c.flagIs[1]);
      const shown = states.filter((s) => s.selection.at.includes(node) && holds(s.selection.if));
      if (shown.length > 1) errs.push(id + ' at ' + node + ': ' + shown.map((s) => s.id).join(' and ') + ' both hold');
    }
  }
  const surfaces = Object.fromEntries(['scene', 'focus'].map((s) => [s, s === 'scene' ? 'scenes' : 'focus']));
  const refs = new Map(rec.conditional.references.map((r) => [r.id, r]));
  for (const r of rec.conditional.references) {
    const buf = fs.existsSync(R(r.source)) ? fs.readFileSync(R(r.source)) : null;
    if (!buf || sha256(buf) !== r.sha256 || gitBlob(buf) !== r.gitBlob) { errs.push(r.id + ': its reference copy is not the approved image'); continue; }
    const png = decodePng(buf), base = live.get(surfaces[r.surface] + ':' + r.base);
    if (!base || contractFor(base).size.join() !== [png.width, png.height].join() || png.transparent || png.partial) errs.push(r.id + ' is not an opaque image of the size of ' + r.base);
    if (previews && Object.values(previews).some((p) => p.sha256 === r.sha256)) errs.push(r.id + ' duplicates a registered record');
  }
  for (const [surface, list] of Object.entries(rec.conditional.states)) for (const s of list) {
    const [kind, base] = [surface.slice(0, surface.indexOf(':')), surface.slice(surface.indexOf(':') + 1)], r = refs.get(s.ref);
    if (!r || r.surface !== kind || r.base !== base) errs.push(surface + ' ' + s.id + ': ' + s.ref + ' is not a reference of this picture');
    for (const a of s.at) { const [c, n] = a.split(':'); if (chapters[c]?.nodes[n]?.[kind] !== base) errs.push(surface + ' ' + s.id + ': ' + a + ' does not show ' + base); }
  }
  if (JSON.stringify(walk(REF_DIR)) !== JSON.stringify(rec.conditional.references.map((r) => r.source).sort())) errs.push(REF_DIR + ' does not hold exactly the recorded references');
  if (JSON.stringify(walk(HISTORY_DIR)) !== JSON.stringify(rec.replacements.map((x) => x.before.file).sort())) errs.push(HISTORY_DIR + ' does not hold exactly the 14 superseded originals');
  if (!fs.existsSync(R(PROPOSAL)) || JSON.stringify(readJson(R(PROPOSAL))) !== JSON.stringify(buildProposal(rec))) errs.push(PROPOSAL + ' differs from the record');
  return errs;
}

function apply(pkg) {
  const rec = readJson(R(FINAL_RELEASE_ART_RECORD)), errs = [], bytes = new Map();
  const manifestRaw = fs.readFileSync(path.join(pkg, 'manifest.json'));
  if (sha256(manifestRaw) !== rec.approval.manifestSHA256) errs.push('the package manifest is not the approved one');
  const load = (source, sha) => { const f = path.join(pkg, source.path.replace(/^docs\/artwork-polish\//, '')), buf = fs.readFileSync(f); if (sha256(buf) !== sha) errs.push(source.path + ' is not the approved image'); bytes.set(sha, { buf, f }); return f; };
  const art = readJson(R('story/artwork.draft.json')), at = new Map(artRecords(art).map((e) => [e.key, e])), previews = readJson(R('story/artwork-preview.json')).images;
  const batch = [], copies = [];
  for (const x of rec.replacements) {
    const r = at.get(x.key).record, done = previews[x.key].sha256 === x.after.sha256;
    if (!done && previews[x.key].sha256 !== x.before.sha256) errs.push(x.key + ' holds neither the superseded nor the approved bytes');
    for (const c of x.changes) { if (![c.before, c.after].some((v) => JSON.stringify(v) === JSON.stringify(r[c.field] ?? null))) errs.push(x.key + ' ' + c.field + ' is not its recorded earlier value'); r[c.field] = c.after; }
    // A reuse that now has a picture of its own is a selection, no longer a reuse; everything else keeps its status.
    if (!done && r.status === 'reused') r.status = 'approved';
    if (!done) copies.push([x.before.file, fs.readFileSync(R(previews[x.key].file))]);
    batch.push({ key: x.key, file: load(x.after.source, x.after.sha256), status: 'approved', source: x.after.source });
  }
  const insertAfter = (o, after, k, v) => (k in o ? o : Object.fromEntries(Object.entries(o).flatMap((e) => (e[0] === after ? [e, [k, v]] : [e]))));
  for (const a of rec.additions) {
    const group = a.key.slice(0, a.key.indexOf(':')), [id, v] = a.key.slice(a.key.indexOf(':') + 1).split('#');
    if (v) { const host = art[group][id], list = host.states = host.states || []; if (!list.some((s) => s.id === a.record.id)) list.splice(a.after ? list.findIndex((s) => s.id === a.after) + 1 : list.length, 0, a.record); }
    else art[group] = insertAfter(art[group], a.after, id, a.record);
    batch.push({ key: a.key, file: a.record.status === 'reused' ? R('assets/selected/' + a.path) : load(a.source, a.sha256), status: a.record.status, source: a.source });
  }
  for (const c of rec.selections) at.get(c.key).record[c.field] = c.after;
  for (const r of rec.conditional.references) { load(r.review, r.sha256); copies.push([r.source, bytes.get(r.sha256).buf]); }
  const F = R(rec.chapter03.chapter), c3 = rec.chapter03.corrections[0], text = fs.readFileSync(F, 'utf8');
  if (errs.length) { errs.forEach((m) => console.log('  x ' + m)); console.log('RESULT: REFUSED - nothing was written.'); return 1; }
  writeJson(R('story/artwork.draft.json'), art);
  for (const [f, buf] of copies) { fs.mkdirSync(path.dirname(R(f)), { recursive: true }); fs.writeFileSync(R(f), buf); }
  const r = register(batch);
  r.log.forEach((l) => console.log('  ' + l));
  if (!r.ok) { r.errors.forEach((m) => console.log('  x ' + m)); console.log('RESULT: REGISTRATION REFUSED'); return 1; }
  if (text.split(c3.text.before).length === 2 && gitBlob(Buffer.from(text)) === rec.chapter03.narrativeBefore.gitBlob) fs.writeFileSync(F, text.replace(c3.text.before, () => c3.text.after));
  writeJson(R(PROPOSAL), buildProposal(rec));
  return check();
}

function check() {
  const errs = problemsNow();
  errs.forEach((m) => console.log('  x ' + m));
  console.log(errs.length ? 'RESULT: ' + errs.length + ' ERROR(S)' : 'RESULT: OK — the final release artwork is exactly the recorded, approved set: 14 replacements, 3 added records, 6 conditional images, 1 pose key');
  return errs.length ? 1 : 0;
}

if (process.argv[1] && fs.realpathSync(path.resolve(process.argv[1])) === fs.realpathSync(fileURLToPath(import.meta.url))) {
  const i = process.argv.indexOf('--package');
  if (process.argv.includes('--apply')) process.exitCode = i === -1 ? (console.log('--apply needs --package <docs/artwork-polish>'), 2) : apply(path.resolve(process.argv[i + 1]));
  else process.exitCode = check();
}
