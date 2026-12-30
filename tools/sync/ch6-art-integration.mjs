#!/usr/bin/env node
// Chapter 6 — At Your Service: canonical storyboard artwork installation (docs/chapter-06/artwork/
// CH6_STORYBOARD_INTEGRATION_20261209.md). Storyboard-only; never touches the game repository.
//
//   node tools/sync/ch6-art-integration.mjs            dry run: validate and report, write nothing
//   node tools/sync/ch6-art-integration.mjs --apply    install (idempotent; a second run changes nothing)
//   node tools/sync/ch6-art-integration.mjs --check    exit 1 unless the committed installation equals a fresh one
//
// Source of truth:
//   WHICH image  docs/chapter-06/artwork/CH6_ARTWORK_REGISTER.json   (owner selections; every file must be a selected path)
//   WHEN shown   docs/chapter-06/artwork/CH6_CANONICAL_BINDINGS_20261209.json
// It writes:
//   story/artwork.draft.json       Chapter 6 records (catering/*): scenes + states + portrait backgrounds, portraits,
//                                  Focus A, death screens; all `approved`, assetPath null (docs/105: the Gameplay PMO
//                                  assigns production paths at integration)
//   story/artwork-preview.json + assets/selected/pending-integration/**   via tools/sync/register-art.mjs (byte-exact)
//   tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-06/**   conditional Focus
//                                  alternates, byte-exact, no artwork key (Chapter 4 docs/152 section 4 precedent)
//   docs/chapter-06/artwork/CH6_INSTALLATION_MANIFEST_20261209.json   source -> destination hash proof
//   docs/chapter-06/artwork/CH6_CONDITIONAL_ART_PROPOSAL_20261209.json  game-owned binding proposal (not consumed)
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { register, previewPath } from './register-art.mjs';
import { artRecords, decodePng, readJson, writeJson, ch6NarrativeAsBound, beforeFinalReleaseArt, restoreFinalReleaseArt } from './lib.mjs';
import { artNow } from './art-layout.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
// The final release corrections (docs/162) sit on top: this tool proves, and rebuilds, the catalog as approved before them.
const earlier = () => beforeFinalReleaseArt(ROOT);
const R = (p) => path.join(ROOT, p);
const BINDINGS = 'docs/chapter-06/artwork/CH6_CANONICAL_BINDINGS_20261209.json';
const MANIFEST = 'docs/chapter-06/artwork/CH6_INSTALLATION_MANIFEST_20261209.json';
const PROPOSAL = 'docs/chapter-06/artwork/CH6_CONDITIONAL_ART_PROPOSAL_20261209.json';
const CHAPTER = 'chapter-06';
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const gitBlob = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
const git = (...a) => execFileSync('git', a, { cwd: ROOT, encoding: 'utf8' }).trim();

export function loadPlan() {
  const B = readJson(R(BINDINGS)), reg = readJson(R(B.register));
  const chapter = readJson(R('story/chapters/chapter-06.draft.json'));
  // The narrative the art was bound for: the current file with the recorded gameplay activation undone (docs/156).
  const bound = ch6NarrativeAsBound(ROOT), narrativeBlob = bound.blob;
  if (bound.problems.length) throw Error('Chapter 6 activation record: ' + bound.problems.join('; '));
  // Every selected review PNG the register names, with any blob / SHA-256 it records for that path.
  const selected = new Map();
  const note = (p, blob, sha) => { const e = selected.get(p) || {}; if (blob) e.blob = blob; if (sha) e.sha = sha; selected.set(p, e); };
  const walkSel = (sel) => {
    if (!sel || typeof sel !== 'object') return;
    for (const [k, v] of Object.entries(sel)) {
      if (typeof v === 'string' && /^docs\/chapter-06\/artwork\/review\/.+\.png$/.test(v)) {
        const blobKey = k === 'repositoryPNG' ? 'repositoryGitBlob' : k + 'GitBlob';
        note(v, typeof sel[blobKey] === 'string' ? sel[blobKey] : null, k === 'repositoryPNG' && sel.nativeSHA256 ? sel.nativeSHA256 : null);
      }
    }
    if (Array.isArray(sel.gitBlobs) && sel.repositoryPNG) note(sel.repositoryPNG, sel.gitBlobs[0]);
  };
  for (const s of reg.scenes) { walkSel(s.selected); for (const v of s.variants || []) walkSel(v.selected); }
  for (const p of reg.portraits) walkSel(p.selected);
  for (const f of reg.focuses) walkSel(f.selected);
  for (const f of reg.fatalities) walkSel(f.selected);
  return { B, reg, chapter, narrativeBlob, selected };
}

// The provenance commit is the last commit that touched the review file. --apply asks git; --check and the dry run
// reuse the committed provenance (CI checkouts are shallow), and the bytes are verified either way.
let COMMITTED = null;
function commitOf(rel) {
  if (MODE === 'apply') return git('log', '-1', '--format=%H', '--', rel);
  COMMITTED = COMMITTED || new Map([...readJson(R(MANIFEST)).records, ...readJson(R(MANIFEST)).conditionalReferences].map((r) => [r.source, r.sourceCommit]));
  return COMMITTED.get(rel) || git('log', '-1', '--format=%H', '--', rel);
}
function source(B, file) {
  const rel = B.reviewDir + file;
  const buf = fs.readFileSync(R(rel));
  return { rel, buf, sha256: sha256(buf), blob: gitBlob(buf), commit: commitOf(rel), png: decodePng(buf) };
}

const nodesOf = (chapter, pred) => Object.entries(chapter.nodes).filter(([, n]) => pred(n)).map(([id]) => id);
const leaf = (id) => id.split('/').slice(1).join('_');

// Build every record and registration entry the plan implies. Pure: reads files, writes nothing.
export function buildInstall() {
  const { B, reg, chapter, narrativeBlob, selected } = loadPlan();
  const problems = [];
  if (narrativeBlob !== B.narrativeBlob) problems.push('narrative blob ' + narrativeBlob + ' != plan ' + B.narrativeBlob);
  const entries = [], manifest = [], refs = [];
  const src = (file, what) => {
    const s = source(B, file), want = selected.get(s.rel);
    if (!want) problems.push(what + ': ' + s.rel + ' is not a register-selected path');
    else {
      if (want.blob && want.blob !== s.blob) problems.push(what + ': git blob ' + s.blob + ' != register ' + want.blob);
      if (want.sha && want.sha !== s.sha256) problems.push(what + ': SHA-256 ' + s.sha256 + ' != register ' + want.sha);
    }
    return s;
  };
  const provenance = (s, reg) => 'SHA-256 ' + s.sha256 + '. Owner-selected ' + reg + ' (docs/chapter-06/artwork/CH6_ARTWORK_REGISTER.json); exact bytes from '
    + B.sourceRepo + '@' + s.commit + ':' + s.rel + ' (git blob ' + s.blob + '). Its production path and integration status follow the canonical pipeline (docs/105; game docs/114, storyboard docs/156).';
  const prompt = (reg, native, scale) => 'Exact owner-selected Chapter 6 ' + reg + '; do not regenerate, redraw, resample or re-encode. Native ' + native + ', displayed at exactly ' + scale + ' nearest-neighbour. Binding: docs/chapter-06/artwork/CH6_CANONICAL_BINDINGS_20261209.json.';
  const records = { scenes: {}, portraits: {}, focus: {}, deathScreens: {} };

  for (const sc of B.scenes) {
    const s = src(sc.file, 'scenes:' + sc.id);
    const nodes = nodesOf(chapter, (n) => n.scene === sc.id);
    const rec = { title: sc.title, kind: 'scene', status: 'not-started', dimensions: '314x206', assetPath: null,
      suggestedFilename: artNow('art/scenes/catering/' + leaf(sc.id) + '.png'), prompt: prompt(sc.register, '314x206 opaque', '4x'),
      notes: 'OWNER-APPROVED CHAPTER 6 SELECTION — ' + provenance(s, sc.register) + ' Nodes (' + nodes.length + '): ' + nodes.join(', ') + '.'
        + (sc.baseDecision ? ' ' + sc.baseDecision : '')
        + (sc.states ? ' Conditional states, in priority order (at most one shows; proved by tools/storyboard/qa-ch6-artwork.mjs): ' + sc.states.map((x) => x.id).join(' > ') + '; otherwise this default.' : '')
        + (sc.reuse || []).map((u) => ' Reuse (' + u.registerVariant + ', ' + u.nodes.join(', ') + '): ' + u.binding + '.').join('')
        + (sc.baseCovers || []).map((u) => ' ' + u.registerVariant + ' (' + u.nodes.join(', ') + '): ' + u.binding + '.').join('')
        + (sc.textCarried || []).map((t) => ' Text-carried: ' + t).join('') };
    entries.push({ key: 'scenes:' + sc.id, s, what: 'scene' });
    if (sc.portraitBackground) {
      const p = sc.portraitBackground, ps = src(p.file, 'scenes:' + sc.id + '#portraitBackground');
      rec.portraitBackground = { title: p.title, kind: 'portrait-background', status: 'not-started', dimensions: '564x278', assetPath: null,
        suggestedFilename: artNow('art/scenes/catering/' + leaf(sc.id) + '_portrait_background.png'), prompt: prompt(p.register + ' background', '564x278 opaque', '1x'),
        notes: 'OWNER-APPROVED CHAPTER 6 SELECTION — ' + provenance(ps, p.register + ' background') + ' Independently authored opaque conversation background behind the separate binary-alpha NPC foreground; the review composite is not installed.' };
      entries.push({ key: 'scenes:' + sc.id + '#portraitBackground', s: ps, what: 'portrait-background' });
    }
    if (sc.states) {
      rec.states = sc.states.map((st, i) => {
        const ss = src(st.file, 'scenes:' + sc.id + '#states:' + st.id);
        for (const a of st.at) if (!chapter.nodes[a] || chapter.nodes[a].scene !== sc.id) problems.push(sc.id + '#' + st.id + ': at ' + a + ' is not a node of this scene');
        const selection = { at: st.at.map((a) => CHAPTER + ':' + a) };
        if (st.if) selection.if = st.if;
        entries.push({ key: 'scenes:' + sc.id + '#states:' + st.id, s: ss, what: 'scene-state' });
        return { id: st.id, title: st.title, kind: 'scene-state', status: 'not-started', dimensions: '314x206', layer: 'replace', selection, assetPath: null,
          suggestedFilename: artNow('art/scenes/catering/states/' + leaf(sc.id) + '_' + st.id + '.png'), prompt: prompt(st.register, '314x206 opaque replacement of the whole scene', '4x'),
          notes: 'OWNER-APPROVED CHAPTER 6 SELECTION — ' + provenance(ss, st.register) + ' Register variant: ' + st.registerVariant + '. Priority ' + (i + 1) + ' of ' + sc.states.length + '. ' + st.decision };
      });
    }
    records.scenes[sc.id] = rec;
  }
  for (const p of B.portraits) {
    const s = src(p.file, 'portraits:' + p.key), speaker = p.key.split(':')[0];
    const nodes = nodesOf(chapter, (n) => n.speaker === speaker);
    if (!B.scenes.find((x) => x.id === p.backgroundScene)?.portraitBackground) problems.push(p.key + ': background scene has no portraitBackground');
    for (const id of nodes) if (chapter.nodes[id].scene !== p.backgroundScene) problems.push(p.key + ': ' + id + ' is in ' + chapter.nodes[id].scene + ', not ' + p.backgroundScene);
    records.portraits[p.key] = { title: p.title, kind: 'portrait', status: 'not-started', dimensions: '564x278', assetPath: null,
      suggestedFilename: artNow('art/portraits/catering/' + speaker + '.png'), foregroundFormat: 'transparent-rgba-png', portraitBackgroundScene: p.backgroundScene,
      prompt: prompt(p.register + ' foreground', '564x278 transparent RGBA, hard 0/255 alpha', '1x'),
      notes: 'OWNER-APPROVED CHAPTER 6 SELECTION — ' + provenance(s, p.register + ' foreground') + ' Shown over scenes:' + p.backgroundScene + '#portraitBackground. Dialogue nodes (' + nodes.length + '): ' + nodes.join(', ') + '.' };
    entries.push({ key: 'portraits:' + p.key, s, what: 'portrait' });
  }
  for (const f of B.focus) {
    const s = src(f.file, 'focus:' + f.id);
    const nodes = nodesOf(chapter, (n) => n.focus === f.id);
    if (!nodes.length) problems.push('focus ' + f.id + ' is not shown by any node');
    const bound = (f.references || []).filter((r) => !r.unbound), unbound = (f.references || []).filter((r) => r.unbound);
    records.focus[f.id] = { title: f.title, kind: 'focus', status: 'not-started', dimensions: '564x278', assetPath: null,
      suggestedFilename: artNow('art/focus/' + f.id + '.png'), prompt: prompt(f.register, '564x278 opaque', '1x'),
      notes: 'OWNER-APPROVED CHAPTER 6 SELECTION — ' + provenance(s, f.register) + ' Focus node: ' + nodes.join(', ') + '. This image is the default.'
        + (bound.length ? ' APPROVED / PRESERVED conditional alternates (no artwork key; game-owned binding, ' + PROPOSAL + '): ' + bound.map((r) => r.id + ' when ' + JSON.stringify(r.if)).join('; ') + '.' : '')
        + (unbound.length ? ' APPROVED / PRESERVED, intentionally UNBOUND: ' + unbound.map((r) => r.id).join(', ') + ' — ' + unbound[0].unbound : '')
        + (f.textCarried || []).map((t) => ' Text-carried: ' + t).join('') };
    entries.push({ key: 'focus:' + f.id, s, what: 'focus' });
    for (const r of f.references || []) {
      const rs = src(r.file, 'reference ' + r.id);
      const dest = B.conditionalReferenceDir + f.id.split('/')[1] + '/' + r.id + '.png';
      if (r.at) for (const a of r.at) if (chapter.nodes[a]?.focus !== f.id) problems.push(r.id + ': ' + a + ' does not show Focus ' + f.id);
      refs.push({ id: r.id, focus: f.id, s: rs, dest, at: r.at || null, if: r.if || null, unbound: r.unbound || null, register: r.register });
    }
  }
  for (const d of B.deathScreens) {
    const s = src(d.file, 'deathScreens:' + d.id), n = chapter.nodes[d.node];
    if (!n || n.endingArt !== d.id || n.deathPopup?.artRef !== d.id) problems.push(d.id + ': node ' + d.node + ' does not name this ending art');
    records.deathScreens[d.id] = { title: d.title, kind: 'death-screen', status: 'not-started', dimensions: '314x206', assetPath: null,
      suggestedFilename: artNow('art/deaths/' + leaf(d.id) + '.png'), prompt: prompt(d.register, '314x206 opaque', '2x (the approved death-popup illustration scale)'),
      notes: 'OWNER-APPROVED CHAPTER 6 SELECTION — ' + provenance(s, d.register) + ' Fatal node ' + d.node + ' (deathPopup "' + (n?.deathPopup?.title || '') + '"). Chapter 6 is consumed by the gameplay integration (docs/156); its owner-approved popup is in the death-popup export.',
      selectedSource: { repository: B.sourceRepo, branch: B.sourceRef, path: s.rel, gitBlob: s.blob, sha256: s.sha256, dimensions: '314x206' } };
    entries.push({ key: 'deathScreens:' + d.id, s, what: 'death-screen' });
  }
  // Reconciliation (docs/156 section 7; docs/105 step 4): a record the game build integration report proves (listed once, at
  // its suggestedFilename, with its approved SHA-256) is built at that production path; a death screen's selectedSource is then
  // the game's file (Chapters 2, 4 and 5 precedent). Every other record stays approved with no path.
  const integ = earlier().integ, reconciled = new Set();
  const recAt = (key) => { const [g, rest] = [key.slice(0, key.indexOf(':')), key.slice(key.indexOf(':') + 1)], [id, v] = rest.split('#'), r = records[g]?.[id];
    if (!v) return r; if (v === 'portraitBackground') return r?.portraitBackground; return (r?.states || []).find((x) => 'states:' + x.id === v); };
  for (const e of entries) {
    const r = recAt(e.key), u = integ.byKey.get(e.key);
    if (!r || !u || u.path !== r.suggestedFilename || u.sha256 !== e.s.sha256) continue;
    r.assetPath = r.suggestedFilename;
    if (r.kind === 'death-screen') r.selectedSource = { repository: integ.game.repo, branch: 'main' /* game main holds this file; a review build changes nothing here (as Chapter 9) */, path: r.assetPath, gitBlob: e.s.blob, sha256: e.s.sha256, dimensions: '314x206' };
    reconciled.add(e.key);
  }
  const previewOf = (key) => { const r = recAt(key); return previewPath({ key, path: reconciled.has(key) ? r.assetPath : null }); };
  return { B, reg, chapter, problems, records, entries, refs, reconciled, previewOf };
}

function mergeRecords(art, records) {
  // Insert or refresh Chapter 6 records; never lower a status that is already higher.
  const RANK = { 'not-started': 0, prompted: 1, generated: 2, approved: 3, integrated: 4, reused: 4 };
  const keep = (old, neu) => { if (old && (RANK[old.status] ?? 0) > (RANK[neu.status] ?? 0)) neu.status = old.status; return neu; };
  for (const group of Object.keys(records)) for (const [id, rec] of Object.entries(records[group])) {
    const old = art[group][id];
    if (old?.states && rec.states) rec.states = rec.states.map((s) => keep(old.states.find((o) => o.id === s.id), s));
    if (old?.portraitBackground && rec.portraitBackground) keep(old.portraitBackground, rec.portraitBackground);
    art[group][id] = keep(old, rec);
  }
}

function run(mode) {
  const plan = buildInstall();
  if (plan.problems.length) { plan.problems.forEach((p) => console.log('  x ' + p)); console.log('RESULT: REFUSED - ' + plan.problems.length + ' problem(s); nothing written.'); return 1; }
  const { B, records, entries, refs, reconciled, previewOf } = plan;
  const art = earlier().art;
  mergeRecords(art, records);
  // A reconciled record's preview was registered by the game's publish (it cites that build): never re-register it.
  const batch = entries.filter((e) => !reconciled.has(e.key)).map((e) => ({ key: e.key, file: R(e.s.rel), status: 'approved', source: { repo: B.sourceRepo, ref: B.sourceRef, commit: e.s.commit, path: e.s.rel } }));
  const manifest = {
    schema: 'ch6-installation-manifest-v1',
    about: 'Storyboard-only proof that every installed Chapter 6 image is the exact owner-selected review PNG. Written by tools/sync/ch6-art-integration.mjs; re-checked by tools/storyboard/qa-ch6-artwork.mjs.',
    bindings: BINDINGS,
    records: entries.map((e) => ({ key: e.key, kind: e.what, source: e.s.rel, sourceCommit: e.s.commit, sourceGitBlob: e.s.blob, sha256: e.s.sha256,
      size: [e.s.png.width, e.s.png.height], destination: previewOf(e.key) })),
    conditionalReferences: refs.map((r) => ({ id: r.id, focus: r.focus, source: r.s.rel, sourceCommit: r.s.commit, sourceGitBlob: r.s.blob, sha256: r.s.sha256,
      size: [r.s.png.width, r.s.png.height], destination: r.dest, ...(r.unbound ? { unbound: true } : {}) }))
  };
  const proposal = {
    schema: 'cyoa-conditional-art-v1',
    status: 'PROPOSAL — storyboard-only, not consumed by any game build. The Gameplay PMO owns conditional art (game issue #27; docs/152 section 4).',
    about: 'Approved Chapter 6 Focus A alternates and when each shows. `path` names a suggested production destination only; the approved bytes are the `source` files under the conditional-production-references directory, proved by `sha256`.',
    references: refs.map((r) => ({ id: r.id, surface: 'focus', base: r.focus, path: 'art/focus/' + r.focus.split('/')[0] + '/' + r.id + '.png', sha256: r.s.sha256, source: r.dest, ...(r.unbound ? { unbound: r.unbound } : {}) })),
    states: Object.fromEntries([...new Set(refs.filter((r) => !r.unbound).map((r) => r.focus))].map((f) => ['focus:' + f,
      refs.filter((r) => r.focus === f && !r.unbound).map((r) => ({ id: r.id, ref: r.id, at: r.at.map((a) => CHAPTER + ':' + a), if: r.if }))]))
  };
  if (mode === 'dry') {
    console.log('  ' + entries.length + ' records to register, ' + refs.length + ' conditional references; register-art dry run:');
    const tmp = earlier().art;
    const before = JSON.stringify(tmp);
    // register() reads the catalog from disk, so a dry run can only verify records that already exist.
    const known = new Set(artRecords(tmp).map((e) => e.key));
    const r = register(batch.filter((b) => known.has(b.key)), { dryRun: true });
    r.errors.forEach((m) => console.log('  x ' + m));
    console.log('RESULT: DRY RUN OK (' + batch.filter((b) => known.has(b.key)).length + ' already catalogued; nothing written)');
    return r.ok && JSON.stringify(tmp) === before ? 0 : 1;
  }
  if (mode === 'check') {
    const errs = [];
    const cur = earlier().art;
    for (const g of Object.keys(records)) for (const [id, rec] of Object.entries(records[g])) {
      const want = JSON.parse(JSON.stringify(art[g][id])), have = cur[g][id];
      const norm = (x) => JSON.stringify(x, (k, v) => (k === 'status' ? undefined : v));
      if (!have) errs.push(g + ':' + id + ' missing'); else if (norm(want) !== norm(have)) errs.push(g + ':' + id + ' differs from a fresh build');
    }
    const prev = earlier().preview;
    for (const e of entries) { const p = prev[e.key]; if (!p || p.sha256 !== e.s.sha256 || p.file !== previewOf(e.key)) errs.push(e.key + ' preview missing or different'); }
    for (const r of refs) { if (!fs.existsSync(R(r.dest)) || sha256(fs.readFileSync(R(r.dest))) !== r.s.sha256) errs.push('reference ' + r.dest + ' missing or different'); }
    if (JSON.stringify(readJson(R(MANIFEST))) !== JSON.stringify(manifest)) errs.push(MANIFEST + ' differs from a fresh build');
    if (JSON.stringify(readJson(R(PROPOSAL))) !== JSON.stringify(proposal)) errs.push(PROPOSAL + ' differs from a fresh build');
    errs.forEach((m) => console.log('  x ' + m));
    console.log(errs.length ? 'RESULT: ' + errs.length + ' DRIFT ERROR(S)' : 'RESULT: OK — committed Chapter 6 installation equals a fresh build (' + entries.length + ' records, ' + refs.length + ' references)');
    return errs.length ? 1 : 0;
  }
  // --apply
  writeJson(R('story/artwork.draft.json'), restoreFinalReleaseArt(ROOT, art));
  const r = register(batch);
  r.log.forEach((l) => console.log('  ' + l));
  if (!r.ok) { r.errors.forEach((m) => console.log('  x ' + m)); console.log('RESULT: REGISTRATION REFUSED'); return 1; }
  for (const ref of refs) { fs.mkdirSync(path.dirname(R(ref.dest)), { recursive: true }); fs.writeFileSync(R(ref.dest), ref.s.buf); }
  writeJson(R(MANIFEST), manifest);
  writeJson(R(PROPOSAL), proposal);
  console.log('RESULT: installed ' + entries.length + ' records (' + reconciled.size + ' integrated by the game) and ' + refs.length + ' conditional references. Next: node tools/sync/check-canon.mjs && node tools/storyboard/qa-ch6-artwork.mjs');
  return 0;
}

const MODE = process.argv.includes('--apply') ? 'apply' : process.argv.includes('--check') ? 'check' : 'dry';
if (process.argv[1] && fs.realpathSync(path.resolve(process.argv[1])) === fs.realpathSync(fileURLToPath(import.meta.url)))
  process.exitCode = run(MODE);
