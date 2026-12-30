#!/usr/bin/env node
// Chapter 8 — There Goes the Neighborhood: canonical storyboard artwork installation (storyboard docs/159; game docs/117).
//
//   node tools/sync/ch8-art-integration.mjs            dry run: validate and report, write nothing
//   node tools/sync/ch8-art-integration.mjs --apply    install (idempotent; a second run changes nothing)
//   node tools/sync/ch8-art-integration.mjs --check    exit 1 unless the committed installation equals a fresh one
//
// Source of truth: docs/chapter-08/artwork/integration-handoff/CH8_APPROVED_ART_BINDINGS.json, the owner's locked selection
// (its own SHA-256 is pinned by OWNER_APPROVAL_RECEIPT.json). Every file must be byte for byte the one it names: SHA-256, git
// blob, native size, alpha contract. Review enlargements are never read.
// It writes:
//   story/artwork.draft.json       the 38 Chapter 8 records (neighborhood/*, ch8_* items), `approved`, assetPath null (the
//                                  Gameplay PMO assigns production paths at reconciliation, docs/105)
//   story/artwork-preview.json + assets/selected/pending-integration/**   via tools/sync/register-art.mjs (byte-exact)
//   tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-08/**   the one alternate with no
//                                  artwork key of its own (B04a, the emptied bottle return), byte-exact
//   docs/chapter-08/artwork/CH8_INSTALLATION_MANIFEST_20261227.json       source -> destination hash proof
//   docs/chapter-08/artwork/CH8_CONDITIONAL_ART_PROPOSAL_20261227.json    when B04a shows (the game installs it verbatim)
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { register, previewPath } from './register-art.mjs';
import { decodePng, readJson, writeJson, ch8NarrativeAsBound, beforeFinalReleaseArt, restoreFinalReleaseArt } from './lib.mjs';
import { artNow } from './art-layout.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
// The final release corrections (docs/162) sit on top: this tool proves, and rebuilds, the catalog as approved before them.
const earlier = () => beforeFinalReleaseArt(ROOT);
const R = (p) => path.join(ROOT, p);
const HANDOFF = 'docs/chapter-08/artwork/integration-handoff/';
const BINDINGS = HANDOFF + 'CH8_APPROVED_ART_BINDINGS.json';
const RECEIPT = HANDOFF + 'OWNER_APPROVAL_RECEIPT.json';
export const MANIFEST = 'docs/chapter-08/artwork/CH8_INSTALLATION_MANIFEST_20261227.json';
export const PROPOSAL = 'docs/chapter-08/artwork/CH8_CONDITIONAL_ART_PROPOSAL_20261227.json';
const REF_DIR = 'tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-08/';
const REPO = 'InterstellarHarvest/CYOA-storyboard', REF = 'art/ch08-neighborhood-review-20261225';
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const gitBlob = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
const MODE = process.argv.includes('--apply') ? 'apply' : process.argv.includes('--check') ? 'check' : 'dry';
const FORM = { scenes: ['scene', '314x206 opaque', '4x'], focus: ['focus', '564x278 opaque', '1x'], deathScreens: ['death-screen', '314x206 opaque', '2x (the approved death-popup illustration scale)'],
  slot: ['item-slot', '96x96 transparent RGBA, hard 0/255 alpha', '1x'], inspect: ['item-inspect', '565x451 opaque', '1x'] };
// The one alternate: a Focus A close-up state, shown by the game's conditional art (Chapter 6 precedent: focus states).
const ALTERNATE = { id: 'bottle_return_empty', base: 'neighborhood/bottle_return', node: 'ch8_bottle_return', flag: 'ch8_service_token_taken' };

// The provenance commit is the last commit that touched the review file; --check and the dry run reuse the committed one.
let committed = null;
function commitOf(rel) {
  if (MODE !== 'apply' && fs.existsSync(R(MANIFEST))) {
    if (!committed) { const m = readJson(R(MANIFEST)); committed = new Map([...m.records, ...m.conditionalReferences].map((r) => [r.source, r.sourceCommit])); }
    if (committed.has(rel)) return committed.get(rel);
  }
  return execFileSync('git', ['log', '-1', '--format=%H', '--', rel], { cwd: ROOT, encoding: 'utf8' }).trim();
}

export function buildInstall() {
  const problems = [], entries = [], refs = [];
  const raw = fs.readFileSync(R(BINDINGS)), B = JSON.parse(raw.toString('utf8')), receipt = readJson(R(RECEIPT));
  if (sha256(raw) !== receipt.selectionManifestSHA256) problems.push('approved bindings SHA-256 ' + sha256(raw) + ' != receipt ' + receipt.selectionManifestSHA256);
  if (receipt.status !== 'approved' || receipt.artSourceCommit !== B.sourceCommit) problems.push('the owner receipt does not approve this selection');
  const bound = ch8NarrativeAsBound(ROOT);
  problems.push(...bound.problems);
  if (bound.blob !== B.chapterGitBlob) problems.push('chapter-08 narrative (activation undone) is ' + bound.blob + ', not the bound narrative ' + B.chapterGitBlob);
  const chapter = readJson(R('story/chapters/chapter-08.draft.json')), items = readJson(R('story/items.draft.json')), art = earlier().art;
  const records = { scenes: {}, focus: {}, items: {}, deathScreens: {} };
  const label = (a) => path.basename(a.sourcePath, '.png');
  const alternateOf = (a) => a.kind === 'focus' && a.key === ALTERNATE.base && a.when === ALTERNATE.flag && !a.suggestedFilename;
  for (const a of B.assets) {
    const key = a.kind + ':' + a.key + (a.view ? '#' + a.view : '');
    const buf = fs.readFileSync(R(a.sourcePath)), png = decodePng(buf);
    const s = { rel: a.sourcePath, buf, png, sha256: sha256(buf), blob: gitBlob(buf), commit: commitOf(a.sourcePath) };
    if (s.sha256 !== a.sha256) problems.push(key + ': SHA-256 ' + s.sha256 + ' != approved ' + a.sha256);
    if (s.blob !== a.gitBlob) problems.push(key + ': git blob ' + s.blob + ' != approved ' + a.gitBlob);
    if (png.width + 'x' + png.height !== a.dimensions) problems.push(key + ': ' + png.width + 'x' + png.height + ' != approved ' + a.dimensions);
    for (const n of a.nodes) if (!chapter.nodes[n]) problems.push(key + ': unknown node ' + n);
    if (alternateOf(a)) { refs.push({ ...ALTERNATE, s, dest: REF_DIR + 'bottle_return/' + ALTERNATE.id + '.png', path: artNow('art/focus/' + ALTERNATE.base + '/states/' + ALTERNATE.id + '.png') }); continue; }
    const [kind, native, scale] = FORM[a.view || a.kind];
    const old = a.view ? art.items[a.key]?.[a.view] : art[a.kind]?.[a.key];
    if (!old || old.kind !== kind || old.suggestedFilename !== artNow(a.suggestedFilename) || old.dimensions !== a.dimensions) problems.push(key + ': the published brief is missing or names another kind, size or file');
    const uses = Object.entries(chapter.nodes).filter(([, n]) => (a.kind === 'scenes' ? n.scene : a.kind === 'focus' ? n.focus : a.kind === 'deathScreens' ? n.endingArt : null) === a.key).map(([id]) => id);
    if (a.kind !== 'items' && JSON.stringify(uses.slice().sort()) !== JSON.stringify(a.nodes.slice().sort())) {
      const missing = a.nodes.filter((n) => !uses.includes(n)), extra = uses.filter((n) => !a.nodes.includes(n));
      problems.push(key + ': bound nodes differ from the graph (missing ' + missing.join() + '; extra ' + extra.join() + ')');
    }
    if (a.kind === 'items' && !items[a.key]) problems.push(key + ': no such item');
    const rec = { title: old?.title, kind, status: 'not-started', dimensions: a.dimensions, assetPath: null, suggestedFilename: artNow(a.suggestedFilename),
      prompt: 'Exact owner-approved Chapter 8 ' + label(a) + '; do not regenerate, redraw, resample or re-encode. Native ' + native + ', displayed at exactly ' + scale + ' nearest-neighbour. Binding: ' + BINDINGS + '.',
      notes: 'OWNER-APPROVED CHAPTER 8 SELECTION — SHA-256 ' + s.sha256 + '. Owner-approved ' + label(a) + ' (' + BINDINGS + '; approval receipt OWNER_APPROVAL_RECEIPT.json, 2026-12-27); exact bytes from '
        + REPO + '@' + s.commit + ':' + s.rel + ' (git blob ' + s.blob + '). Its production path and integration status follow the canonical pipeline (docs/105; game docs/117, storyboard docs/159).'
        + (a.kind === 'items' ? '' : ' Nodes (' + a.nodes.length + '): ' + a.nodes.join(', ') + '.')
        + (a.key === ALTERNATE.base ? ' This is the default (token on the ledge). APPROVED alternate ' + ALTERNATE.id + ' (B04a, no artwork key; game-owned, ' + PROPOSAL + ') replaces it whenever ' + ALTERNATE.flag + ' is true, also after the token is spent.' : '')
        + (a.key === 'neighborhood/service_footway' ? ' v02 only: v01 showed an incorrect railing and is superseded.' : '')
        + (a.key === 'neighborhood/own_front_door' ? ' Approved exterior continuity reference for the Chapter 9 opening.' : '') };
    if (a.kind === 'deathScreens') {
      if (uses.length !== 1 || chapter.nodes[uses[0]].deathPopup?.artRef !== a.key) problems.push(key + ': no fatal node names this ending art');
      rec.selectedSource = { repository: REPO, branch: REF, path: s.rel, gitBlob: s.blob, sha256: s.sha256, dimensions: '314x206' };
    }
    if (a.view) (records.items[a.key] = records.items[a.key] || {})[a.view] = rec; else records[a.kind][a.key] = rec;
    entries.push({ key, s, what: kind, rec });
  }
  if (entries.length !== B.counts.records || refs.length !== B.counts.additionalFocusStates) problems.push(entries.length + ' records + ' + refs.length + ' alternates, not ' + B.counts.records + ' + ' + B.counts.additionalFocusStates);
  // The popup copy of the receipt is the authored copy, word for word (only the status word differs).
  for (const p of receipt.popupCopy) { const d = chapter.nodes[p.node]?.deathPopup || {}; for (const k of ['id', 'title', 'description', 'button', 'artRef']) if (d[k] !== p[k]) problems.push(p.node + ' popup ' + k + ' is not the approved copy'); }
  const st = art.scenes[B.reuse.key];
  if (chapter.nodes[B.reuse.node]?.scene !== B.reuse.key || st?.assetPath !== artNow(B.reuse.assetPath) || !['integrated', 'reused'].includes(st?.status) || !(st.notes || '').includes(B.reuse.sha256)) problems.push('the Chapter 7 street is not reused as approved');
  // Reconciliation (Chapter 7 precedent, docs/158 section 6): a record the game build integration report proves is built at
  // its production path. Until then every record stays approved with no path.
  const integ = earlier().integ;
  for (const e of entries) {
    const u = integ.byKey.get(e.key);
    if (!u || u.path !== e.rec.suggestedFilename || u.sha256 !== e.s.sha256) continue;
    e.rec.assetPath = e.rec.suggestedFilename; e.reconciled = true;
    if (e.what === 'death-screen') e.rec.selectedSource = { repository: integ.game.repo, branch: 'main' /* game main holds this file; a review build changes nothing here (as Chapter 9) */, path: e.rec.assetPath, gitBlob: e.s.blob, sha256: e.s.sha256, dimensions: '314x206' };
  }
  const proposal = {
    schema: 'cyoa-conditional-art-v1',
    status: 'PROPOSAL — storyboard-only. The Gameplay PMO owns conditional art (game issue #27; docs/152 section 4); the game installs it as art/neighborhood.conditional-art.json (game docs/117).',
    about: 'The one approved Chapter 8 alternate: B04a, the bottle return with the token gone, shown whenever ch8_service_token_taken is true (' + BINDINGS + '). Written by tools/sync/ch8-art-integration.mjs.',
    references: refs.map((r) => ({ id: r.id, surface: 'focus', base: r.base, path: r.path, sha256: r.s.sha256, source: r.dest })),
    states: Object.fromEntries(refs.map((r) => ['focus:' + r.base, [{ id: r.id, ref: r.id, at: ['chapter-08:' + r.node], if: { flag: r.flag } }]]))
  };
  const manifest = {
    schema: 'ch8-installation-manifest-v1',
    about: 'Storyboard-only proof that every installed Chapter 8 image is the exact owner-approved native PNG of the locked bindings. Written by tools/sync/ch8-art-integration.mjs; re-checked by tools/storyboard/qa-ch8.mjs.',
    bindings: BINDINGS, bindingsSHA256: receipt.selectionManifestSHA256,
    records: entries.map((e) => ({ key: e.key, kind: e.what, source: e.s.rel, sourceCommit: e.s.commit, sourceGitBlob: e.s.blob, sha256: e.s.sha256, size: [e.s.png.width, e.s.png.height], destination: previewPath({ key: e.key, path: e.reconciled ? e.rec.assetPath : null }) })),
    conditionalReferences: refs.map((r) => ({ id: r.id, surface: 'focus', base: r.base, source: r.s.rel, sourceCommit: r.s.commit, sourceGitBlob: r.s.blob, sha256: r.s.sha256, size: [r.s.png.width, r.s.png.height], destination: r.dest }))
  };
  return { B, receipt, chapter, items, problems, records, entries, refs, proposal, manifest };
}

function run(mode) {
  const { problems, records, entries, refs, proposal, manifest } = buildInstall();
  if (problems.length) { problems.forEach((p) => console.log('  x ' + p)); console.log('RESULT: REFUSED - ' + problems.length + ' problem(s); nothing written.'); return 1; }
  const summary = entries.length + ' records + ' + refs.length + ' conditional reference (39 approved native files)';
  if (mode === 'dry') { console.log('RESULT: DRY RUN OK — ' + summary + '; nothing written'); return 0; }
  const art = earlier().art;
  const each = (f) => { for (const g of Object.keys(records)) for (const [id, rec] of Object.entries(records[g])) if (g === 'items') for (const [v, r] of Object.entries(rec)) f(g + ':' + id + '#' + v, art.items[id], v, r); else f(g + ':' + id, art[g], id, rec); };
  if (mode === 'check') {
    const errs = [], prev = earlier().preview, norm = (x) => JSON.stringify(x, (k, v) => (k === 'status' ? undefined : v));
    each((key, host, k, rec) => { if (norm(host?.[k]) !== norm(rec)) errs.push(key + ' differs from a fresh build'); });
    manifest.records.forEach((m) => { const p = prev[m.key]; if (!p || p.sha256 !== m.sha256 || p.file !== m.destination) errs.push(m.key + ' preview missing or different'); });
    for (const r of refs) if (!fs.existsSync(R(r.dest)) || sha256(fs.readFileSync(R(r.dest))) !== r.s.sha256) errs.push('reference ' + r.dest + ' missing or different');
    for (const [f, v] of [[MANIFEST, manifest], [PROPOSAL, proposal]]) if (!fs.existsSync(R(f)) || JSON.stringify(readJson(R(f))) !== JSON.stringify(v)) errs.push(f + ' differs from a fresh build');
    errs.forEach((m) => console.log('  x ' + m));
    console.log(errs.length ? 'RESULT: ' + errs.length + ' DRIFT ERROR(S)' : 'RESULT: OK — committed Chapter 8 installation equals a fresh build: ' + summary);
    return errs.length ? 1 : 0;
  }
  const RANK = { 'not-started': 0, prompted: 1, generated: 2, approved: 3, integrated: 4, reused: 4 };
  each((key, host, k, rec) => { if ((RANK[host[k]?.status] ?? 0) > 0) rec.status = host[k].status; host[k] = rec; });
  writeJson(R('story/artwork.draft.json'), restoreFinalReleaseArt(ROOT, art));
  const r = register(entries.filter((e) => !e.reconciled).map((e) => ({ key: e.key, file: R(e.s.rel), status: 'approved', source: { repo: REPO, ref: REF, commit: e.s.commit, path: e.s.rel } })));
  if (!r.ok) { r.errors.forEach((m) => console.log('  x ' + m)); console.log('RESULT: REGISTRATION REFUSED'); return 1; }
  for (const ref of refs) { fs.mkdirSync(path.dirname(R(ref.dest)), { recursive: true }); fs.writeFileSync(R(ref.dest), ref.s.buf); }
  writeJson(R(MANIFEST), manifest);
  writeJson(R(PROPOSAL), proposal);
  console.log('RESULT: installed ' + summary + '. Next: node tools/sync/check-canon.mjs && node tools/storyboard/qa-ch8.mjs');
  return 0;
}

if (process.argv[1] && fs.realpathSync(path.resolve(process.argv[1])) === fs.realpathSync(fileURLToPath(import.meta.url))) process.exitCode = run(MODE);
