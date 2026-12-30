#!/usr/bin/env node
// Chapter 9 — Home, Sweet Home: canonical storyboard artwork installation (storyboard docs/161; game docs/119).
//
//   node tools/sync/ch9-art-integration.mjs            dry run: validate and report, write nothing
//   node tools/sync/ch9-art-integration.mjs --apply    install (idempotent; a second run changes nothing)
//   node tools/sync/ch9-art-integration.mjs --check    exit 1 unless the committed installation equals a fresh one
//   node tools/sync/ch9-art-integration.mjs --apply --game <game checkout>    reconciliation step A (docs/161 section 7): each
//                                  record whose approved bytes are installed in the merged game at its suggested path gets that
//                                  path, and its preview moves out of pending-integration/
//
// Source of truth: docs/chapter-09/artwork/integration-handoff/CH9_APPROVED_ART_BINDINGS.json, the owner's approved selection
// of 2026-12-29 (its own SHA-256 is pinned by the activation record, CH9_ACTIVATION_161.json).
//
// The 12 records (home/*: 4 scenes, 2 bathroom states, 5 Focus A, 1 fatality) were published as `approved`, with no production
// path, by storyboard PR #104 (3c353c1d). This tool does not rewrite them. It proves each one is the approved selection: the
// review source, the registered preview and the record's first-named SHA-256 are the same bytes, at native size, opaque. Review
// enlargements, references and the GIF are never read. It writes only:
//   story/artwork.draft.json       the owner's ruling of 2026-12-29 (the fatal node ch9_f01 keeps the drained bathroom: the
//                                  capsule state's selection gains that one node), and at reconciliation the production paths
//                                  the game build integration report proves (docs/105)
//   story/artwork-preview.json + assets/selected/**   at reconciliation only, via tools/sync/register-art.mjs (byte-exact)
//   docs/chapter-09/artwork/CH9_INSTALLATION_MANIFEST_20261229.json       source -> destination hash proof
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { register, previewPath } from './register-art.mjs';
import { decodePng, readJson, writeJson, ch9NarrativeAsBound, gameIntegration, CH9_ACTIVATION_RECORD } from './lib.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const R = (p) => path.join(ROOT, p);
export const BINDINGS = 'docs/chapter-09/artwork/integration-handoff/CH9_APPROVED_ART_BINDINGS.json';
export const MANIFEST = 'docs/chapter-09/artwork/CH9_INSTALLATION_MANIFEST_20261229.json';
const REPO = 'InterstellarHarvest/CYOA-storyboard', REF = 'art/ch09-home-sweet-home-review-20261229', CHAPTER = 'chapter-09';
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const gitBlob = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
const MODE = process.argv.includes('--apply') ? 'apply' : process.argv.includes('--check') ? 'check' : 'dry';
// Reconciliation step A: the merged game checkout whose installed files prove each production path (never needed afterwards:
// the game build integration report then proves the same).
const GAME = process.argv.includes('--game') ? path.resolve(process.argv[process.argv.indexOf('--game') + 1]) : null;
const GAME_REPO = 'InterstellarHarvest/out-of-order';
const KIND = { scenes: 'scene', state: 'scene-state', focus: 'focus', deathScreens: 'death-screen' };
export const keyOf = (a) => a.kind + ':' + a.key + (a.state ? '#states:' + a.state : '');
// A record's current approved selection is the first SHA-256 its notes name (the game importer's own rule).
export const approvedSha = (rec) => { const m = /SHA-256[^0-9a-f]{0,3}([0-9a-f]{64})/.exec(String(rec?.notes || '')); return m ? m[1] : null; };
const RULED = (file) => ' Owner ruling 2026-12-29 (' + file + '): also held behind the fatal node ch9_f01, which the bindings left on the flooded base.';

// The provenance commit is the last commit that touched the review file; --check and the dry run reuse the committed one.
let committed = null;
function commitOf(rel) {
  if (MODE !== 'apply' && fs.existsSync(R(MANIFEST))) {
    if (!committed) committed = new Map(readJson(R(MANIFEST)).records.map((r) => [r.source, r.sourceCommit]));
    if (committed.has(rel)) return committed.get(rel);
  }
  return execFileSync('git', ['log', '-1', '--format=%H', '--', rel], { cwd: ROOT, encoding: 'utf8' }).trim();
}

// The catalog slot of a record: a state lives inside its scene's `states` list.
const hostOf = (art, a) => (a.state ? (art.scenes[a.key]?.states || []).find((s) => s.id === a.state) : art[a.kind]?.[a.key]);

export function buildInstall() {
  const problems = [], entries = [];
  const raw = fs.readFileSync(R(BINDINGS)), B = JSON.parse(raw.toString('utf8'));
  const activation = fs.existsSync(R(CH9_ACTIVATION_RECORD)) ? readJson(R(CH9_ACTIVATION_RECORD)) : null;
  if (!activation || activation.approvedBindingsSHA256 !== sha256(raw)) problems.push('approved bindings SHA-256 ' + sha256(raw) + ' is not the one the activation record pins (' + (activation && activation.approvedBindingsSHA256) + ')');
  if (B.status !== 'owner-approved-binding-pending' || B.approvedOn !== '2026-12-29') problems.push('the bindings are not the owner-approved selection of 2026-12-29');
  if (sha256(fs.readFileSync(R(B.sourceRegister))) !== B.registerSHA256) problems.push('the artwork production register is not the one the bindings pin');
  const bound = ch9NarrativeAsBound(ROOT);
  problems.push(...bound.problems);
  if (bound.blob !== B.chapterGitBlob) problems.push('chapter-09 narrative (activation undone) is ' + bound.blob + ', not the bound narrative ' + B.chapterGitBlob);
  const chapter = readJson(R('story/chapters/chapter-09.draft.json')), art = readJson(R('story/artwork.draft.json')), preview = readJson(R('story/artwork-preview.json')).images;
  const ruling = activation && activation.catalog, at = (n) => CHAPTER + ':' + n, integ = gameIntegration(ROOT);
  // Which nodes each record shows at, as bound: a scene's base is every node on that scene that none of its states names.
  const stateNodes = (key) => B.assets.filter((x) => x.kind === 'scenes' && x.key === key && x.state).flatMap((x) => x.nodes);
  for (const a of B.assets) {
    const key = keyOf(a);
    const buf = fs.readFileSync(R(a.sourcePath)), png = decodePng(buf);
    const s = { rel: a.sourcePath, buf, png, sha256: sha256(buf), blob: gitBlob(buf), commit: commitOf(a.sourcePath) };
    if (s.sha256 !== a.sha256) problems.push(key + ': SHA-256 ' + s.sha256 + ' != approved ' + a.sha256);
    if (s.blob !== a.gitBlob) problems.push(key + ': git blob ' + s.blob + ' != approved ' + a.gitBlob);
    if (png.width + 'x' + png.height !== a.dimensions) problems.push(key + ': ' + png.width + 'x' + png.height + ' != approved ' + a.dimensions);
    if (!a.opaque || png.transparent !== 0) problems.push(key + ': not fully opaque');
    if (a.layer && a.layer !== 'replace') problems.push(key + ': only an opaque replace state is approved');
    for (const n of a.nodes) if (!chapter.nodes[n]) problems.push(key + ': unknown node ' + n);
    const kind = KIND[a.state ? 'state' : a.kind], live = hostOf(art, a);
    if (!live || live.kind !== kind || live.suggestedFilename !== a.suggestedFilename || live.dimensions !== a.dimensions) problems.push(key + ': the published record is missing or names another kind, size or file');
    if (live && !['approved', 'integrated'].includes(live.status)) problems.push(key + ': the published record is ' + live.status + ', not an approved selection');
    if (live && approvedSha(live) !== a.sha256) problems.push(key + ': the published record names ' + approvedSha(live) + ' first, not the approved ' + a.sha256);
    const uses = Object.entries(chapter.nodes).filter(([id, n]) => (a.kind === 'scenes' ? n.scene === a.key && (a.state ? a.nodes.includes(id) : !stateNodes(a.key).includes(id)) : a.kind === 'focus' ? n.focus === a.key : n.endingArt === a.key)).map(([id]) => id);
    if (JSON.stringify(uses.slice().sort()) !== JSON.stringify(a.nodes.slice().sort())) {
      const missing = a.nodes.filter((n) => !uses.includes(n)), extra = uses.filter((n) => !a.nodes.includes(n));
      problems.push(key + ': bound nodes differ from the graph (missing ' + missing.join() + '; extra ' + extra.join() + ')');
    }
    for (const n of a.nodes) { const b = B.byNode[n] || {}; if (a.kind === 'scenes' ? b.scene !== a.key || (b.state || undefined) !== a.state : a.kind === 'focus' ? b.focus !== a.key : b.endingArt !== a.key) problems.push(key + ': byNode disagrees at ' + n); }
    // What this tool may change in the record. The owner's ruling: the capsule state also shows at the fatal node.
    const want = {};
    if (a.state) {
      const boundAt = a.nodes.map(at).sort(), ruled = ruling && key === ruling.record;
      if (ruled && JSON.stringify(boundAt) !== JSON.stringify(ruling.before.slice().sort())) problems.push(key + ': the bound state nodes are not the ruling\'s before list');
      want.selection = { at: ruled ? ruling.after.slice() : live?.selection?.at };
      const now = JSON.stringify((live?.selection?.at || []).slice().sort());
      if (now !== JSON.stringify(boundAt) && !(ruled && now === JSON.stringify(ruling.after.slice().sort()))) problems.push(key + ': the published state selection is neither the bound node list nor the ruled one');
      if (live && JSON.stringify(Object.keys(live.selection || {})) !== '["at"]') problems.push(key + ': a state is selected by its nodes only');
      if (ruled) want.notes = String(live?.notes || '').replace(RULED(CH9_ACTIVATION_RECORD), '') + RULED(CH9_ACTIVATION_RECORD);
    }
    if (a.kind === 'deathScreens' && (uses.length !== 1 || chapter.nodes[uses[0]].deathPopup?.artRef !== a.key)) problems.push(key + ': no fatal node names this ending art');
    // Reconciliation (Chapter 7 and 8 precedent): a record the game build integration report proves is built at its production
    // path. Until then every record stays approved with no path.
    const u = integ.byKey.get(key), installed = GAME && fs.existsSync(path.join(GAME, a.suggestedFilename)) ? fs.readFileSync(path.join(GAME, a.suggestedFilename)) : null;
    if (GAME && (!installed || sha256(installed) !== a.sha256 || gitBlob(installed) !== a.gitBlob)) problems.push(key + ': the game checkout does not hold the approved bytes at ' + a.suggestedFilename);
    const reconciled = (!!u && u.path === a.suggestedFilename && u.sha256 === a.sha256) || (!!installed && sha256(installed) === a.sha256) || (!GAME && live?.assetPath === a.suggestedFilename && ['approved', 'integrated'].includes(live?.status) && preview[key]?.file === 'assets/selected/' + a.suggestedFilename);
    want.assetPath = reconciled ? a.suggestedFilename : null;
    if (a.kind === 'deathScreens') want.selectedSource = reconciled
      ? { repository: (integ.game && integ.game.repo) || GAME_REPO, branch: 'main', path: a.suggestedFilename, gitBlob: s.blob, sha256: s.sha256, dimensions: '314x206' }
      : { repository: REPO, branch: REF, path: s.rel, gitBlob: s.blob, sha256: s.sha256, dimensions: '314x206' };
    const destination = previewPath({ key, path: want.assetPath });
    entries.push({ key, a, s, what: kind, want, reconciled, destination });
  }
  const C = B.counts, n = (f) => entries.filter(f).length;
  if (entries.length !== C.records || n((e) => e.what === 'scene') !== C.scenes || n((e) => e.what === 'scene-state') !== C.sceneStates || n((e) => e.what === 'focus') !== C.focus || n((e) => e.what === 'death-screen') !== C.fatalities || Object.keys(chapter.nodes).length !== C.nodes || Object.keys(B.byNode).length !== C.nodes)
    problems.push('the selection is not ' + C.records + ' records over ' + C.nodes + ' nodes');
  // The popup copy of the bindings is the authored copy, word for word (only the status word differs).
  for (const p of B.popupCopy) { const d = chapter.nodes[p.node]?.deathPopup || {}; for (const k of ['id', 'title', 'description', 'button', 'artRef']) if (d[k] !== p[k]) problems.push(p.node + ' popup ' + k + ' is not the approved copy'); }
  const st = art.scenes[B.reuse.key];
  if (chapter.nodes[B.reuse.node]?.scene !== B.reuse.key || st?.assetPath !== B.reuse.assetPath || !['integrated', 'reused'].includes(st?.status) || !(st.notes || '').includes(B.reuse.sha256)) problems.push('the Chapter 8 front door is not reused as approved');
  const manifest = {
    schema: 'ch9-installation-manifest-v1',
    about: 'Storyboard-only proof that every installed Chapter 9 image is the exact owner-approved native PNG of the approved bindings. Written by tools/sync/ch9-art-integration.mjs; re-checked by tools/storyboard/qa-ch9.mjs.',
    bindings: BINDINGS, bindingsSHA256: sha256(raw),
    records: entries.map((e) => ({ key: e.key, id: e.a.id, version: e.a.version, kind: e.what, source: e.s.rel, sourceCommit: e.s.commit, sourceGitBlob: e.s.blob, sha256: e.s.sha256, size: [e.s.png.width, e.s.png.height], destination: e.destination }))
  };
  return { B, chapter, problems, entries, manifest, preview };
}

// What differs between the published catalog and a fresh installation (nothing, once applied).
function drift(art, preview, entries) {
  const out = [];
  for (const e of entries) {
    const live = hostOf(art, e.a) || {};
    for (const [k, v] of Object.entries(e.want)) if (JSON.stringify(live[k] ?? null) !== JSON.stringify(v ?? null)) out.push({ e, k, v });
    const p = preview[e.key];
    if (!p || p.sha256 !== e.s.sha256 || p.file !== e.destination || !fs.existsSync(R(p.file)) || sha256(fs.readFileSync(R(p.file))) !== e.s.sha256) out.push({ e, k: 'preview' });
  }
  return out;
}

function run(mode) {
  const { problems, entries, manifest, preview } = buildInstall();
  if (problems.length) { problems.forEach((p) => console.log('  x ' + p)); console.log('RESULT: REFUSED - ' + problems.length + ' problem(s); nothing written.'); return 1; }
  const summary = entries.length + ' records (12 approved native files: 4 scenes, 2 bathroom states, 5 Focus A, 1 fatality)';
  const art = readJson(R('story/artwork.draft.json')), todo = drift(art, preview, entries);
  const stale = !fs.existsSync(R(MANIFEST)) || JSON.stringify(readJson(R(MANIFEST))) !== JSON.stringify(manifest);
  if (mode === 'dry') { console.log('RESULT: DRY RUN OK — ' + summary + '; ' + (todo.length + (stale ? 1 : 0)) + ' change(s) pending; nothing written'); return 0; }
  if (mode === 'check') {
    todo.forEach((d) => console.log('  x ' + d.e.key + ' ' + d.k + ' differs from a fresh build'));
    if (stale) console.log('  x ' + MANIFEST + ' differs from a fresh build');
    const n = todo.length + (stale ? 1 : 0);
    console.log(n ? 'RESULT: ' + n + ' DRIFT ERROR(S)' : 'RESULT: OK — committed Chapter 9 installation equals a fresh build: ' + summary);
    return n ? 1 : 0;
  }
  for (const d of todo) if (d.k !== 'preview') hostOf(art, d.e.a)[d.k] = d.v;
  writeJson(R('story/artwork.draft.json'), art);
  // Previews move only at reconciliation: register-art copies the exact review bytes to the production preview path.
  const moved = entries.filter((e) => todo.some((d) => d.e === e && d.k === 'preview'));
  if (moved.length) {
    const r = register(moved.map((e) => ({ key: e.key, file: R(e.s.rel), status: 'approved', source: { repo: REPO, ref: REF, commit: e.s.commit, path: e.s.rel } })));
    if (!r.ok) { r.errors.forEach((m) => console.log('  x ' + m)); console.log('RESULT: REGISTRATION REFUSED'); return 1; }
  }
  // A preview that moved leaves no copy behind in pending-integration/.
  for (const e of moved) { const old = previewPath({ key: e.key, path: null }); if (old !== e.destination && fs.existsSync(R(old))) fs.unlinkSync(R(old)); }
  writeJson(R(MANIFEST), manifest);
  console.log('RESULT: installed ' + summary + '; ' + todo.length + ' record change(s). Next: node tools/sync/check-canon.mjs && node tools/storyboard/qa-ch9.mjs');
  return 0;
}

if (process.argv[1] && fs.realpathSync(path.resolve(process.argv[1])) === fs.realpathSync(fileURLToPath(import.meta.url))) process.exitCode = run(MODE);
