#!/usr/bin/env node
// Chapter 7 — Going Nowhere: canonical storyboard artwork installation (storyboard docs/158; game docs/116).
//
//   node tools/sync/ch7-art-integration.mjs            dry run: validate and report, write nothing
//   node tools/sync/ch7-art-integration.mjs --apply    install (idempotent; a second run changes nothing)
//   node tools/sync/ch7-art-integration.mjs --check    exit 1 unless the committed installation equals a fresh one
//
// Source of truth:
//   WHICH image  docs/chapter-07/artwork/integration-handoff/CH7_APPROVED_ART_BINDINGS.json  (locked owner selection;
//                every file must be an approved native source there, byte for byte: SHA-256, git blob, size, alpha)
//   WHEN shown   docs/chapter-07/artwork/CH7_CANONICAL_BINDINGS_20261219.json
// It writes:
//   story/artwork.draft.json       Chapter 7 records (transportation/*): scenes + states + portrait backgrounds,
//                                  portraits (8 layered + 1 opaque-complete view), Focus A, items, death screens; all
//                                  `approved`, assetPath null (the Gameplay PMO assigns production paths at integration)
//   story/artwork-preview.json + assets/selected/pending-integration/**   via tools/sync/register-art.mjs (byte-exact)
//   tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-07/**   conditional references,
//                                  byte-exact, no artwork key (Chapter 4 docs/152 section 4, Chapter 6 precedent)
//   docs/chapter-07/artwork/CH7_INSTALLATION_MANIFEST_20261219.json      source -> destination hash proof
//   docs/chapter-07/artwork/CH7_CONDITIONAL_ART_PROPOSAL_20261219.json   game-owned conditional art, with the region
//                                  rectangles computed here from the approved pixels (see regionsFor)
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import { register, previewPath } from './register-art.mjs';
import { artRecords, decodePng, readJson, writeJson, ch7NarrativeAsBound, beforeFinalReleaseArt, restoreFinalReleaseArt } from './lib.mjs';
import { artNow } from './art-layout.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
// The final release corrections (docs/162) sit on top: this tool proves, and rebuilds, the catalog as approved before them.
const earlier = () => beforeFinalReleaseArt(ROOT);
const R = (p) => path.join(ROOT, p);
const BINDINGS = 'docs/chapter-07/artwork/CH7_CANONICAL_BINDINGS_20261219.json';
const MANIFEST = 'docs/chapter-07/artwork/CH7_INSTALLATION_MANIFEST_20261219.json';
const PROPOSAL = 'docs/chapter-07/artwork/CH7_CONDITIONAL_ART_PROPOSAL_20261219.json';
const CHAPTER = 'chapter-07';
const DOCS = '(docs/105; game docs/116, storyboard docs/158)';
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const gitBlob = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
const git = (...a) => execFileSync('git', a, { cwd: ROOT, encoding: 'utf8' }).trim();
const leaf = (id) => id.split('/').slice(1).join('_');
const MODE = process.argv.includes('--apply') ? 'apply' : process.argv.includes('--check') ? 'check' : 'dry';

// ---- pixels (RGBA, 8-bit non-interlaced) -------------------------------------------------------------------
export function rgba(buf) {
  let off = 8, w = 0, h = 0, depth = 0, ct = 0, inter = 0, plte = null, trns = null; const idat = [];
  while (off < buf.length) {
    const len = buf.readUInt32BE(off), type = buf.toString('ascii', off + 4, off + 8), data = buf.subarray(off + 8, off + 8 + len);
    if (type === 'IHDR') { w = data.readUInt32BE(0); h = data.readUInt32BE(4); depth = data[8]; ct = data[9]; inter = data[12]; }
    else if (type === 'PLTE') plte = data; else if (type === 'tRNS') trns = data; else if (type === 'IDAT') idat.push(data); else if (type === 'IEND') break;
    off += 12 + len;
  }
  if (depth !== 8 || inter) throw Error('unsupported PNG (depth ' + depth + ', interlace ' + inter + ')');
  const ch = { 0: 1, 2: 3, 3: 1, 4: 2, 6: 4 }[ct], raw = zlib.inflateSync(Buffer.concat(idat)), stride = w * ch, px = Buffer.alloc(stride * h);
  let prev = Buffer.alloc(stride);
  for (let y = 0; y < h; y++) {
    const f = raw[y * (stride + 1)], line = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1)), cur = px.subarray(y * stride, (y + 1) * stride);
    for (let x = 0; x < stride; x++) {
      const a = x >= ch ? cur[x - ch] : 0, b = prev[x], c = x >= ch ? prev[x - ch] : 0; let v = line[x];
      if (f === 1) v += a; else if (f === 2) v += b; else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) { const p = a + b - c, pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c); v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
      cur[x] = v & 255;
    }
    prev = cur;
  }
  const out = new Uint32Array(w * h);
  for (let i = 0; i < w * h; i++) {
    let r, g, b, a = 255;
    if (ct === 2) { r = px[i * 3]; g = px[i * 3 + 1]; b = px[i * 3 + 2]; } else if (ct === 6) { r = px[i * 4]; g = px[i * 4 + 1]; b = px[i * 4 + 2]; a = px[i * 4 + 3]; }
    else if (ct === 0) { r = g = b = px[i]; } else if (ct === 4) { r = g = b = px[i * 2]; a = px[i * 2 + 1]; }
    else { const k = px[i]; r = plte[k * 3]; g = plte[k * 3 + 1]; b = plte[k * 3 + 2]; a = trns && k < trns.length ? trns[k] : 255; }
    out[i] = ((r << 24) | (g << 16) | (b << 8) | a) >>> 0;
  }
  return { w, h, px: out };
}

// ---- plan + sources ------------------------------------------------------------------------------------------
let COMMITTED = null;
function commitOf(rel) {
  // The provenance commit is the last commit that touched the review file (the approval branch history is merged into
  // this branch). --apply asks git; --check and the dry run reuse the committed provenance; bytes are verified either way.
  if (MODE === 'apply' || !fs.existsSync(R(MANIFEST))) return git('log', '-1', '--format=%H', '--', rel);
  if (!COMMITTED) { const m = readJson(R(MANIFEST)); COMMITTED = new Map([...m.records, ...m.conditionalReferences].map((r) => [r.source, r.sourceCommit])); }
  return COMMITTED.get(rel) || git('log', '-1', '--format=%H', '--', rel);
}

export function loadPlan() {
  const B = readJson(R(BINDINGS));
  const manifestBuf = fs.readFileSync(R(B.approvedManifest));
  const M = JSON.parse(manifestBuf.toString('utf8'));
  const problems = [];
  if (sha256(manifestBuf) !== B.approvedManifestSHA256) problems.push('approved manifest SHA-256 ' + sha256(manifestBuf) + ' != locked ' + B.approvedManifestSHA256);
  const bound = ch7NarrativeAsBound(ROOT);
  problems.push(...bound.problems);
  if (bound.blob !== B.narrativeBlob) problems.push('chapter-07 narrative (activation undone) is ' + bound.blob + ', not the bound narrative ' + B.narrativeBlob);
  const chapter = JSON.parse(fs.readFileSync(R('story/chapters/chapter-07.draft.json'), 'utf8'));
  return { B, M, chapter, problems };
}

const SOURCES = new Map();
function source(M, rel, problems, what) {
  if (SOURCES.has(rel)) return SOURCES.get(rel);
  const c = M.catalog[rel];
  if (!c) { problems.push(what + ': ' + rel + ' is not in the approved catalog'); return null; }
  if (c.disposition !== 'approved-native-source') problems.push(what + ': ' + rel + ' is ' + c.disposition + ', not an approved native source');
  const buf = fs.readFileSync(R(rel));
  const s = { rel, buf, sha256: sha256(buf), blob: gitBlob(buf), commit: commitOf(rel), png: decodePng(buf), cat: c };
  if (s.sha256 !== c.sha256) problems.push(what + ': SHA-256 ' + s.sha256 + ' != approved ' + c.sha256);
  if (s.blob !== c.gitBlob) problems.push(what + ': git blob ' + s.blob + ' != approved ' + c.gitBlob);
  if (s.png.width !== c.nativeSize[0] || s.png.height !== c.nativeSize[1]) problems.push(what + ': ' + s.png.width + 'x' + s.png.height + ' != approved ' + c.nativeSize.join('x'));
  SOURCES.set(rel, s);
  return s;
}
const nodesOf = (chapter, pred) => Object.entries(chapter.nodes).filter(([, n]) => pred(n)).map(([id]) => id);

// ---- records -------------------------------------------------------------------------------------------------
export function buildInstall() {
  const { B, M, chapter, problems } = loadPlan();
  const entries = [], records = { scenes: {}, portraits: {}, focus: {}, items: {}, deathScreens: {} };
  const src = (rel, what) => source(M, rel, problems, what);
  const label = (s) => s.cat.registeredRevision || path.basename(s.rel, '.png');
  const provenance = (s) => 'SHA-256 ' + s.sha256 + '. Owner-approved ' + label(s) + ' (docs/chapter-07/artwork/integration-handoff/CH7_APPROVED_ART_BINDINGS.json; approval receipt OWNER_APPROVAL_RECEIPT.json, 2026-12-19); exact bytes from '
    + B.sourceRepo + '@' + s.commit + ':' + s.rel + ' (git blob ' + s.blob + '). Its production path and integration status follow the canonical pipeline ' + DOCS + '.';
  const prompt = (s, native, scale) => 'Exact owner-approved Chapter 7 ' + label(s) + '; do not regenerate, redraw, resample or re-encode. Native ' + native + ', displayed at exactly ' + scale + ' nearest-neighbour. Binding: ' + BINDINGS + '.';
  const sceneIds = new Set(B.scenes.map((s) => s.id));
  const pathOf = {}; // scene/state key -> suggestedFilename (reuse resolves to its target)
  for (const sc of B.scenes) {
    pathOf['scenes:' + sc.id] = artNow('art/scenes/transportation/' + leaf(sc.id) + '.png');
    for (const st of sc.states || []) pathOf['scenes:' + sc.id + '#states:' + st.id] = artNow('art/scenes/transportation/states/' + leaf(sc.id) + '_' + st.id + '.png');
  }
  const target = (ref) => { const k = 'scenes:' + ref.replace('#', '#'); if (!pathOf[k]) problems.push('reuse target ' + ref + ' is not a plan record'); return k; };
  for (const sc of B.scenes) if (sc.reuseOf) pathOf['scenes:' + sc.id] = pathOf[target(sc.reuseOf)];
  for (const sc of B.scenes) for (const st of sc.states || []) if (st.reuseOf) pathOf['scenes:' + sc.id + '#states:' + st.id] = pathOf[target(st.reuseOf)];

  for (const sc of B.scenes) {
    const s = src(sc.file, 'scenes:' + sc.id);
    if (!s) continue;
    const nodes = nodesOf(chapter, (n) => n.scene === sc.id);
    if (!nodes.length) problems.push(sc.id + ': no Chapter 7 node shows this scene');
    const reuse = sc.reuseOf ? ' REUSE: exact bytes of scenes:' + sc.reuseOf + ' (owner-resolved reuse; the same production file).' : '';
    const rec = { title: sc.title, kind: 'scene', status: 'not-started', dimensions: '314x206', assetPath: null, suggestedFilename: pathOf['scenes:' + sc.id],
      prompt: prompt(s, '314x206 opaque', '4x'),
      notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + provenance(s) + reuse + ' Nodes (' + nodes.length + '): ' + nodes.join(', ') + '.'
        + (sc.decision ? ' ' + sc.decision : '')
        + (sc.states ? ' Conditional states (disjoint; proved by tools/storyboard/qa-ch7-artwork.mjs and the game walk): ' + sc.states.map((x) => x.id).join(', ') + '; otherwise this default.' : '') };
    entries.push({ key: 'scenes:' + sc.id, s, what: 'scene' });
    if (sc.portraitBackground) {
      const ps = src(sc.portraitBackground.file, 'scenes:' + sc.id + '#portraitBackground');
      if (ps) {
        rec.portraitBackground = { title: sc.portraitBackground.title, kind: 'portrait-background', status: 'not-started', dimensions: '564x278', assetPath: null,
          suggestedFilename: artNow('art/scenes/transportation/' + leaf(sc.id) + '_portrait_background.png'), prompt: prompt(ps, '564x278 opaque', '1x'),
          notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + provenance(ps) + ' Independently authored opaque conversation background behind the separate binary-alpha NPC foreground; the review composite is not installed.' };
        entries.push({ key: 'scenes:' + sc.id + '#portraitBackground', s: ps, what: 'portrait-background' });
      }
    }
    if (sc.states) {
      rec.states = sc.states.map((st) => {
        const ss = src(st.file, 'scenes:' + sc.id + '#states:' + st.id);
        for (const a of st.at) if (!chapter.nodes[a] || chapter.nodes[a].scene !== sc.id) problems.push(sc.id + '#' + st.id + ': at ' + a + ' is not a node of this scene');
        const selection = { at: st.at.map((a) => CHAPTER + ':' + a) };
        if (st.if) selection.if = st.if;
        if (ss) entries.push({ key: 'scenes:' + sc.id + '#states:' + st.id, s: ss, what: 'scene-state' });
        return { id: st.id, title: st.title, kind: 'scene-state', status: 'not-started', dimensions: '314x206', layer: 'replace', selection, assetPath: null,
          suggestedFilename: pathOf['scenes:' + sc.id + '#states:' + st.id], prompt: ss ? prompt(ss, '314x206 opaque replacement of the whole scene', '4x') : '',
          notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + (ss ? provenance(ss) : '') + (st.reuseOf ? ' REUSE: exact bytes of scenes:' + st.reuseOf + ' (the same production file).' : '') + ' ' + st.decision };
      });
    }
    records.scenes[sc.id] = rec;
  }
  for (const p of B.portraits) {
    const s = src(p.file, 'portraits:' + p.key), speaker = p.key.split(':')[0];
    if (!s) continue;
    const nodes = nodesOf(chapter, (n) => n.mode === 'dialogue' && n.speaker === speaker);
    if (!nodes.length) problems.push(p.key + ': no dialogue node');
    if (!B.scenes.find((x) => x.id === p.backgroundScene)?.portraitBackground) problems.push(p.key + ': background scene has no portraitBackground');
    const elsewhere = nodes.filter((id) => chapter.nodes[id].scene !== p.backgroundScene);
    records.portraits[p.key] = { title: p.title, kind: 'portrait', status: 'not-started', dimensions: '564x278', assetPath: null,
      suggestedFilename: artNow('art/portraits/transportation/' + speaker + '.png'), foregroundFormat: 'transparent-rgba-png', portraitBackgroundScene: p.backgroundScene,
      prompt: prompt(s, '564x278 transparent RGBA, hard 0/255 alpha', '1x'),
      notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + provenance(s) + ' Shown over scenes:' + p.backgroundScene + '#portraitBackground. Dialogue nodes (' + nodes.length + '): ' + nodes.join(', ') + '.'
        + (elsewhere.length ? ' The conversation also continues in ' + [...new Set(elsewhere.map((id) => chapter.nodes[id].scene))].join(', ') + ' (' + elsewhere.join(', ') + ') over the same approved background: the only one selected for this speaker.' : '') };
    entries.push({ key: 'portraits:' + p.key, s, what: 'portrait' });
  }
  for (const p of B.opaquePortraits) {
    const speaker = p.key.split(':')[0];
    const nodes = nodesOf(chapter, (n) => n.mode === 'dialogue' && n.speaker === speaker);
    const views = {};
    for (const [scene, v] of Object.entries(p.views)) {
      const s = src(v.file, 'portraits:' + p.key + '#views:' + scene);
      if (!s) continue;
      for (const id of nodes) if (chapter.nodes[id].scene !== scene) problems.push(p.key + ': ' + id + ' is in ' + chapter.nodes[id].scene + ', which has no view');
      views[scene] = { title: v.title, kind: 'portrait-view', status: 'not-started', dimensions: '564x278', assetPath: null,
        suggestedFilename: artNow('art/portraits/transportation/' + speaker + '_' + leaf(scene) + '.png'), prompt: prompt(s, '564x278 opaque complete conversation view', '1x'),
        notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + provenance(s) + ' Dialogue nodes (' + nodes.length + '): ' + nodes.join(', ') + '.' };
      entries.push({ key: 'portraits:' + p.key + '#views:' + scene, s, what: 'portrait-view' });
    }
    records.portraits[p.key] = { title: p.title, kind: 'portrait', status: 'not-started', dimensions: '564x278', format: 'opaque-complete', assetPath: null, suggestedFilename: null,
      prompt: 'Machine voice: complete opaque conversation view per location (docs/92 section 1). Binding: ' + BINDINGS + '.', notes: p.decision, views };
  }
  const refs = [];
  for (const f of B.focus) {
    const s = src(f.file, 'focus:' + f.id);
    if (!s) continue;
    const nodes = nodesOf(chapter, (n) => n.mode === 'focus' && n.focus === f.id);
    if (!nodes.length) problems.push('focus ' + f.id + ' is not shown by any node');
    records.focus[f.id] = { title: f.title, kind: 'focus', status: 'not-started', dimensions: '564x278', assetPath: null,
      suggestedFilename: artNow('art/focus/' + f.id + '.png'), prompt: prompt(s, '564x278 opaque', '1x'),
      notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + provenance(s) + ' Focus node: ' + nodes.join(', ') + '. This image is the default. Registry dimensions corrected from the obsolete 565x451 placeholder to the Focus A runtime size 564x278 (game/js/stage.js ART_SPEC; storyboard docs/108; Chapter 6 focus policy).'
        + (f.references || []).map((r) => ' APPROVED / PRESERVED alternate ' + r.id + ' (no artwork key; game-owned, ' + PROPOSAL + '): ' + (r.unbound ? 'UNBOUND — ' + r.unbound : 'bound.')).join('') };
    entries.push({ key: 'focus:' + f.id, s, what: 'focus' });
    for (const r of f.references || []) refs.push({ id: r.id, surface: 'focus', base: f.id, file: r.file, unbound: r.unbound || null });
  }
  for (const it of B.items) {
    const rec = {};
    for (const [v, file, kind, size, fmt] of [['slot', it.slot, 'item-slot', '96x96', '96x96 transparent RGBA, hard 0/255 alpha'], ['inspect', it.inspect, 'item-inspect', '565x451', '565x451 opaque']]) {
      const s = src(file, 'items:' + it.id + '#' + v);
      if (!s) continue;
      rec[v] = { title: it.name + ' — ' + v.toUpperCase(), kind, status: 'not-started', dimensions: size, assetPath: null,
        suggestedFilename: artNow('art/items/transportation/' + it.id + '_' + v + '.png'), prompt: prompt(s, fmt, '1x'), notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + provenance(s) };
      entries.push({ key: 'items:' + it.id + '#' + v, s, what: kind });
    }
    records.items[it.id] = rec;
  }
  for (const d of B.deathScreens) {
    const s = src(d.file, 'deathScreens:' + d.id), n = chapter.nodes[d.node];
    if (!s) continue;
    if (!n || n.endingArt !== d.id || n.deathPopup?.artRef !== d.id) problems.push(d.id + ': node ' + d.node + ' does not name this ending art');
    records.deathScreens[d.id] = { title: d.title, kind: 'death-screen', status: 'not-started', dimensions: '314x206', assetPath: null,
      suggestedFilename: artNow('art/deaths/' + leaf(d.id) + '.png'), prompt: prompt(s, '314x206 opaque', '2x (the approved death-popup illustration scale)'),
      notes: 'OWNER-APPROVED CHAPTER 7 SELECTION — ' + provenance(s) + ' Fatal node ' + d.node + ' (deathPopup "' + (n?.deathPopup?.title || '') + '"); no baked popup, no protagonist face.',
      selectedSource: { repository: B.sourceRepo, branch: B.sourceRef, path: s.rel, gitBlob: s.blob, sha256: s.sha256, dimensions: '314x206' } };
    entries.push({ key: 'deathScreens:' + d.id, s, what: 'death-screen' });
  }
  // Conditional references (scene surface) from the plan.
  for (const r of B.conditional.references) refs.push({ id: r.id, surface: 'scene', base: r.base, file: r.file, unbound: r.unbound || null });
  for (const r of refs) {
    r.s = src(r.file, 'reference ' + r.id);
    r.dest = B.conditionalReferenceDir + (r.surface === 'focus' ? r.base.split('/').slice(1).join('/') + '/' : leaf(r.base) + '/') + r.id + '.png';
    r.path = artNow(r.surface === 'focus' ? 'art/focus/' + r.base + '/states/' + r.id + '.png' : 'art/scenes/transportation/conditional/' + r.id + '.png');
    if (!sceneIds.has(r.base) && r.surface === 'scene') problems.push(r.id + ': base ' + r.base + ' is not a plan scene');
  }
  // Reconciliation (Chapter 6 precedent, docs/156 section 7): a record the game build integration report proves is built
  // at its production path. Until then every record stays approved with no path.
  const integ = earlier().integ, reconciled = new Set();
  const recAt = (key) => { const g = key.slice(0, key.indexOf(':')), rest = key.slice(key.indexOf(':') + 1), [id, v] = rest.split('#'), r = records[g]?.[id];
    if (!v) return r; if (v === 'portraitBackground') return r?.portraitBackground; if (v.startsWith('views:')) return r?.views?.[v.slice(6)];
    if (g === 'items') return r?.[v]; return (r?.states || []).find((x) => 'states:' + x.id === v); };
  for (const e of entries) {
    const r = recAt(e.key), u = integ.byKey.get(e.key);
    if (!r || !u || u.path !== r.suggestedFilename || u.sha256 !== e.s.sha256) continue;
    r.assetPath = r.suggestedFilename;
    if (r.kind === 'death-screen') r.selectedSource = { repository: integ.game.repo, branch: 'main' /* game main holds this file; a review build changes nothing here (as Chapter 9) */, path: r.assetPath, gitBlob: e.s.blob, sha256: e.s.sha256, dimensions: '314x206' };
    reconciled.add(e.key);
  }
  const previewOf = (key) => { const r = recAt(key); return previewPath({ key, path: reconciled.has(key) ? r.assetPath : null }); };
  const proposal = buildProposal(B, M, chapter, records, refs, problems);
  return { B, M, chapter, problems, records, entries, refs, reconciled, previewOf, proposal };
}

// ---- conditional art proposal (regions computed from the approved pixels) ----------------------------------
// A layer entry draws its approved image over the surface only inside rectangles. A pixel may be inside a rectangle only
// if it is part of the layer's own approved delta (vs its parent; optionally limited to an approved PMO mask), or if
// drawing it changes nothing: the layer's pixel equals every frame that can be on screen at those nodes (the scene
// default, its canonical states, the replacing conditional states) and every earlier layer rectangle that can cover it.
// So every composite shows, at each pixel, either the frame's approved pixel or the topmost layer's approved delta pixel.
function buildProposal(B, M, chapter, records, refs, problems) {
  const refById = new Map(refs.map((r) => [r.id, r]));
  const img = new Map();
  const load = (rel) => { if (!img.has(rel)) img.set(rel, rgba(fs.readFileSync(R(rel)))); return img.get(rel); };
  const recordFile = (key) => { // a plan record's approved file
    const m = /^scenes:([^#]+)(?:#states:(.+))?$/.exec(key); const sc = m && B.scenes.find((s) => s.id === m[1]);
    if (!sc) { problems.push('record ref ' + key + ' is not a plan scene record'); return null; }
    if (!m[2]) return sc.file; const st = (sc.states || []).find((x) => x.id === m[2]); if (!st) problems.push('record ref ' + key + ' has no such state'); return st && st.file;
  };
  const recordPath = (key) => { const m = /^scenes:([^#]+)(?:#states:(.+))?$/.exec(key); const r = records.scenes[m[1]]; return m[2] ? r.states.find((x) => x.id === m[2]).suggestedFilename : r.suggestedFilename; };
  const refFile = (ref) => ref.startsWith('record:') ? recordFile(ref.slice(7)) : refById.get(ref)?.file;
  const outRefs = new Map(), outStates = {};
  for (const r of refs) outRefs.set(r.id, { id: r.id, surface: r.surface, base: r.base, path: r.path, sha256: r.s.sha256, source: r.dest, ...(r.unbound ? { unbound: r.unbound } : {}) });
  for (const [sk, list] of Object.entries(B.conditional.states)) {
    const scene = sk.replace(/^scene:/, ''), sc = B.scenes.find((s) => s.id === scene);
    if (!sc) { problems.push(sk + ': not a plan scene'); continue; }
    const out = [], drawn = []; // drawn: earlier layer rectangles { id, at, cover, img }
    const groups = (B.conditional.exclusive || {})[sk] || [];
    const excl = (a, b) => groups.some((g) => g.includes(a) && g.includes(b));
    for (const st of list) {
      for (const a of st.at) if (!chapter.nodes[a] || chapter.nodes[a].scene !== scene) problems.push(sk + ' ' + st.id + ': at ' + a + ' is not a node of this scene');
      let refId = st.ref;
      if (st.ref.startsWith('record:')) { // the exact bytes of a canonical record: one shared production file, no second copy
        refId = 'rec_' + st.ref.slice(7).replace(/^scenes:transportation\//, '').replace(/#states:/, '__').replace(/[^a-z0-9_]/g, '_');
        if (!outRefs.has(refId)) { const f = recordFile(st.ref.slice(7)); outRefs.set(refId, { id: refId, surface: 'scene', base: scene, path: recordPath(st.ref.slice(7)), sha256: f ? source(M, f, problems, refId).sha256 : null, record: st.ref.slice(7) }); }
      } else if (!refById.has(st.ref)) { problems.push(sk + ' ' + st.id + ': unknown reference ' + st.ref); continue; }
      else if (refById.get(st.ref).unbound) { problems.push(sk + ' ' + st.id + ': reference ' + st.ref + ' is declared unbound'); continue; }
      else if (refById.get(st.ref).base !== scene) { // the same approved file drawn on another scene of the same camera: an alias reference (same path and bytes)
        refId = st.ref + '_on_' + leaf(scene);
        if (!outRefs.has(refId)) { const o = outRefs.get(st.ref); outRefs.set(refId, { ...o, id: refId, base: scene, alias: st.ref }); }
      }
      const base = { id: st.id, ref: refId, at: st.at.map((a) => CHAPTER + ':' + a) };
      for (const k of ['if', 'beat', 'until', 'after']) if (st[k] !== undefined) base[k] = st[k];
      if (!st.layer) { out.push(base); continue; }
      // Frames that can be under this layer at any of its nodes.
      const at = new Set(st.at), frames = new Set([sc.file]);
      for (const x of sc.states || []) if (x.at.some((a) => at.has(a))) frames.add(x.file);
      for (const x of list) if (!x.layer && x.at.some((a) => at.has(a))) { const f = refFile(x.ref); if (f) frames.add(f); }
      const L = load(refFile(st.ref)), P = load(st.layer.parent), FR = [...frames].map(load), mask = st.layer.mask ? load(st.layer.mask) : null;
      const n = L.w * L.h, own = new Uint8Array(n), ok = new Uint8Array(n);
      for (let i = 0; i < n; i++) {
        own[i] = st.layer.wholeMask ? ((mask.px[i] >>> 8) !== 0 ? 1 : 0) : (L.px[i] !== P.px[i] && (!mask || (mask.px[i] >>> 8) !== 0) ? 1 : 0);
        if (own[i]) { ok[i] = 1; continue; }
        let same = FR.every((F) => F.px[i] === L.px[i]);
        if (same) for (const d of drawn) if (d.at.some((a) => at.has(a)) && !excl(d.id, st.id) && d.cover[i] && d.img.px[i] !== L.px[i]) { same = false; break; }
        ok[i] = same ? 1 : 0;
      }
      const rects = guillotine(own, ok, L.w, L.h);
      const cover = new Uint8Array(n);
      for (const [x, y, w, h] of rects) for (let yy = y; yy < y + h; yy++) for (let xx = x; xx < x + w; xx++) cover[yy * L.w + xx] = 1;
      let missed = 0; for (let i = 0; i < n; i++) if (own[i] && !cover[i]) missed++;
      if (missed) problems.push(sk + ' ' + st.id + ': ' + missed + ' delta pixels not covered');
      if (!rects.length) problems.push(sk + ' ' + st.id + ': empty delta');
      drawn.push({ id: st.id, at: st.at, cover, img: L });
      rects.forEach((rc, i) => out.push({ ...base, id: rects.length === 1 ? st.id : st.id + '_r' + (i + 1), region: rc }));
    }
    outStates[sk] = out;
  }
  const used = new Set(Object.values(outStates).flat().map((s) => s.ref));
  return {
    schema: 'cyoa-conditional-art-v1',
    status: 'PROPOSAL — storyboard-only, not consumed by any game build. The Gameplay PMO owns conditional art (game issue #27; docs/152 section 4); the game installs it as art/transportation.conditional-art.json (game docs/116).',
    about: 'Approved Chapter 7 alternates and when each shows (' + BINDINGS + '). Scene surface: whole-frame replacements in priority order (first holding wins), text-beat moments (beat / until begin authored paragraphs or runs of the node), and region patches ([x, y, w, h] native pixels, drawn in order) computed by tools/sync/ch7-art-integration.mjs from the approved deltas. `path` names a suggested production destination; `source` is the byte-exact copy under the conditional-production-references directory; a `record` reference is the exact file of that canonical record (no second copy). Unbound references are installed and verified but have no on-screen moment.',
    references: [...outRefs.values()].filter((r) => r.unbound || used.has(r.id)),
    states: Object.fromEntries(Object.entries(outStates).sort())
  };
}

// Cover every `own` pixel with few rectangles that contain only `ok` pixels. Greedy maximal rectangles: from the first
// uncovered own pixel (row-major), grow right-then-down and down-then-right within `ok`, keep the one covering more
// uncovered own pixels; repeat until every own pixel is covered. Rectangles may overlap (they draw the same pixels).
// Deterministic.
export function guillotine(own, ok, W, H) {
  const out = [], done = new Uint8Array(W * H);
  const gain = (x0, y0, w, h) => { let g = 0; for (let y = y0; y < y0 + h; y++) for (let x = x0; x < x0 + w; x++) if (own[y * W + x] && !done[y * W + x]) g++; return g; };
  const rowOk = (y, x0, x1) => { for (let x = x0; x <= x1; x++) if (!ok[y * W + x]) return false; return true; };
  const colOk = (x, y0, y1) => { for (let y = y0; y <= y1; y++) if (!ok[y * W + x]) return false; return true; };
  for (let i = 0; i < W * H; i++) {
    if (!own[i] || done[i]) continue;
    const x0 = i % W, y0 = (i / W) | 0;
    // right then down
    let x1 = x0; while (x1 + 1 < W && ok[y0 * W + x1 + 1]) x1++;
    let y1 = y0; while (y1 + 1 < H && rowOk(y1 + 1, x0, x1)) y1++;
    // down then right
    let y2 = y0; while (y2 + 1 < H && ok[(y2 + 1) * W + x0]) y2++;
    let x2 = x0; while (x2 + 1 < W && colOk(x2 + 1, y0, y2)) x2++;
    // also allow growing left within the chosen band (the first own pixel need not be the left edge)
    const pick = gain(x0, y0, x1 - x0 + 1, y1 - y0 + 1) >= gain(x0, y0, x2 - x0 + 1, y2 - y0 + 1) ? [x0, y0, x1, y1] : [x0, y0, x2, y2];
    let [a, b, c, d] = pick;
    while (a - 1 >= 0 && colOk(a - 1, b, d)) a--;
    // trim to the own pixels' bounding box inside it
    let ta = Infinity, tb = Infinity, tc = -1, td = -1;
    for (let y = b; y <= d; y++) for (let x = a; x <= c; x++) if (own[y * W + x]) { if (x < ta) ta = x; if (y < tb) tb = y; if (x > tc) tc = x; if (y > td) td = y; }
    out.push([ta, tb, tc - ta + 1, td - tb + 1]);
    for (let y = tb; y <= td; y++) for (let x = ta; x <= tc; x++) done[y * W + x] = 1;
  }
  return out;
}

function mergeRecords(art, records) {
  const RANK = { 'not-started': 0, prompted: 1, generated: 2, approved: 3, integrated: 4, reused: 4 };
  const keep = (old, neu) => { if (old && (RANK[old.status] ?? 0) > (RANK[neu.status] ?? 0)) neu.status = old.status; return neu; };
  for (const group of Object.keys(records)) for (const [id, rec] of Object.entries(records[group])) {
    const old = art[group][id];
    if (group === 'items') { art.items[id] = Object.fromEntries(Object.entries(rec).map(([v, r]) => [v, keep(old?.[v], r)])); continue; }
    if (old?.states && rec.states) rec.states = rec.states.map((s) => keep(old.states.find((o) => o.id === s.id), s));
    if (old?.portraitBackground && rec.portraitBackground) keep(old.portraitBackground, rec.portraitBackground);
    if (old?.views && rec.views) for (const [k, v] of Object.entries(rec.views)) keep(old.views[k], v);
    art[group][id] = keep(old, rec);
  }
}

function run(mode) {
  const plan = buildInstall();
  if (plan.problems.length) { plan.problems.forEach((p) => console.log('  x ' + p)); console.log('RESULT: REFUSED - ' + plan.problems.length + ' problem(s); nothing written.'); return 1; }
  const { B, records, entries, refs, reconciled, previewOf, proposal } = plan;
  const art = earlier().art;
  mergeRecords(art, records);
  const batch = entries.filter((e) => !reconciled.has(e.key)).map((e) => ({ key: e.key, file: R(e.s.rel), status: 'approved', source: { repo: B.sourceRepo, ref: B.sourceRef, commit: e.s.commit, path: e.s.rel } }));
  const manifest = {
    schema: 'ch7-installation-manifest-v1',
    about: 'Storyboard-only proof that every installed Chapter 7 image is the exact owner-approved native PNG of the locked manifest. Written by tools/sync/ch7-art-integration.mjs; re-checked by tools/storyboard/qa-ch7-artwork.mjs.',
    bindings: BINDINGS, approvedManifest: B.approvedManifest, approvedManifestSHA256: B.approvedManifestSHA256,
    records: entries.map((e) => ({ key: e.key, kind: e.what, source: e.s.rel, sourceCommit: e.s.commit, sourceGitBlob: e.s.blob, sha256: e.s.sha256, size: [e.s.png.width, e.s.png.height], destination: previewOf(e.key) })),
    conditionalReferences: refs.map((r) => ({ id: r.id, surface: r.surface, base: r.base, source: r.s.rel, sourceCommit: r.s.commit, sourceGitBlob: r.s.blob, sha256: r.s.sha256, size: [r.s.png.width, r.s.png.height], destination: r.dest, ...(r.unbound ? { unbound: true } : {}) })),
    notInstalled: B.notInstalled
  };
  const distinct = new Set([...entries.map((e) => e.s.rel), ...refs.map((r) => r.s.rel)]);
  const summary = entries.length + ' records (' + distinct.size + ' distinct approved files with ' + refs.length + ' conditional references), ' + proposal.references.length + ' proposal references, ' + Object.values(proposal.states).flat().length + ' conditional state entries';
  if (mode === 'dry') { console.log('RESULT: DRY RUN OK — ' + summary + '; nothing written'); return 0; }
  if (mode === 'check') {
    const errs = [], cur = earlier().art;
    const norm = (x) => JSON.stringify(x, (k, v) => (k === 'status' ? undefined : v));
    for (const g of Object.keys(records)) for (const id of Object.keys(records[g])) { if (!cur[g][id]) errs.push(g + ':' + id + ' missing'); else if (norm(art[g][id]) !== norm(cur[g][id])) errs.push(g + ':' + id + ' differs from a fresh build'); }
    const prev = earlier().preview;
    for (const e of entries) { const p = prev[e.key]; if (!p || p.sha256 !== e.s.sha256 || p.file !== previewOf(e.key)) errs.push(e.key + ' preview missing or different'); }
    for (const r of refs) if (!fs.existsSync(R(r.dest)) || sha256(fs.readFileSync(R(r.dest))) !== r.s.sha256) errs.push('reference ' + r.dest + ' missing or different');
    if (JSON.stringify(readJson(R(MANIFEST))) !== JSON.stringify(manifest)) errs.push(MANIFEST + ' differs from a fresh build');
    if (JSON.stringify(readJson(R(PROPOSAL))) !== JSON.stringify(proposal)) errs.push(PROPOSAL + ' differs from a fresh build');
    errs.forEach((m) => console.log('  x ' + m));
    console.log(errs.length ? 'RESULT: ' + errs.length + ' DRIFT ERROR(S)' : 'RESULT: OK — committed Chapter 7 installation equals a fresh build: ' + summary);
    return errs.length ? 1 : 0;
  }
  writeJson(R('story/artwork.draft.json'), restoreFinalReleaseArt(ROOT, art));
  const r = register(batch);
  if (!r.ok) { r.errors.forEach((m) => console.log('  x ' + m)); console.log('RESULT: REGISTRATION REFUSED'); return 1; }
  console.log('  registered ' + r.log.length + ' previews');
  for (const ref of refs) { fs.mkdirSync(path.dirname(R(ref.dest)), { recursive: true }); fs.writeFileSync(R(ref.dest), ref.s.buf); }
  writeJson(R(MANIFEST), manifest);
  writeJson(R(PROPOSAL), proposal);
  console.log('RESULT: installed ' + summary + '. Next: node tools/sync/check-canon.mjs && node tools/storyboard/qa-ch7-artwork.mjs');
  return 0;
}

if (process.argv[1] && fs.realpathSync(path.resolve(process.argv[1])) === fs.realpathSync(fileURLToPath(import.meta.url))) process.exitCode = run(MODE);
