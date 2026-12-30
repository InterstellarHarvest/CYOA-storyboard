#!/usr/bin/env node
// Chapter 6 — At Your Service: storyboard artwork integration QA (dependency-free; docs/chapter-06/artwork/
// CH6_STORYBOARD_INTEGRATION_20261209.md). Read-only unless --write-map.
//
//   node tools/storyboard/qa-ch6-artwork.mjs              all checks; exit 1 on any failure
//   node tools/storyboard/qa-ch6-artwork.mjs --write-map  also (re)write docs/chapter-06/artwork/CH6_NODE_ART_MAP_20261209.tsv
//
// A  register coverage: 18 scene families, 34 variant demands (29 selected + 5 reuse), 6 portraits, 13 Focus groups
//    with their states, 7 fatalities; every installed source is a register-selected native PNG; no preview,
//    enlargement, composite or superseded candidate is installed
// B  hash chain: register file -> manifest -> assets/selected preview / conditional reference, SHA-256 and git blob
// C  pixel contracts: native sizes; scenes, states, backgrounds, Focus and death art fully opaque; NPC foregrounds
//    binary alpha (0/255 only), no hidden RGB under alpha 0, independent of the background (review composite =
//    background + foreground, every pixel)
// D  records: approved with no path, or integrated (docs/156) at exactly suggestedFilename as the game report proves; notes name the approved SHA-256 first (the game's approvedSha rule), scene
//    states use only importer keys, selections only at/if over known Chapter 6 flags/checks and nodes of that scene
// E  all nodes resolve (the 170 the art was bound for + the recorded inventory-enhancement nodes, docs/157): scene,
//    portrait + its background, Focus, fatality art; four departures
// F  exclusivity: for every reachable state (sound over-approximation, tools/storyboard/ch6-art-model.mjs) at most one
//    scene state and at most one Focus alternate holds; restored-system states take precedence where they exist
// G  witnesses: seeded exact playthroughs show every scene state and every bound Focus alternate at least once;
//    the six-second-dinner Focus is never shown after the demonstration (its three alternates are unbound)
// H  narrative untouched (Chapter 6 blob pin; notForGameplay); node map TSV matches a fresh derivation
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { abstractStates, holds, randomPlays, decodeRGBA as rgba } from './ch6-art-model.mjs';
import { ch6NarrativeAsBound, beforeFinalReleaseArt } from '../sync/lib.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const R = (p) => path.join(ROOT, p);
const J = (p) => JSON.parse(fs.readFileSync(R(p), 'utf8'));
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const gitBlob = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
const NARRATIVE_BLOB = '76728a7116b77e1b246dad71e15668abf350259b';
const MAP = 'docs/chapter-06/artwork/CH6_NODE_ART_MAP_20261209.tsv';

let passed = 0; const failures = [];
const ok = (c, msg) => { if (c) passed++; else failures.push(msg); return !!c; };

const B = J('docs/chapter-06/artwork/CH6_CANONICAL_BINDINGS_20261209.json');
const reg = J(B.register);
const M = J('docs/chapter-06/artwork/CH6_INSTALLATION_MANIFEST_20261209.json');
// The final release corrections (docs/162) sit on top: this suite proves the pictures as approved before them, exactly.
const FR = beforeFinalReleaseArt(ROOT);
const art = FR.art, preview = FR.preview;
ok(!FR.problems.length, 'final release artwork record: ' + FR.problems.join('; '));
const chRaw = fs.readFileSync(R('story/chapters/chapter-06.draft.json'));
const ch = JSON.parse(chRaw.toString('utf8'));
const N = ch.nodes, nodeIds = Object.keys(N);
const INTEG = FR.integ;
const SELECTED = (r) => r && ['approved', 'integrated'].includes(r.status);

// H (first): the narrative is the one the art was produced and bound for.
// docs/156: the gameplay activation changed chapter metadata only. Undoing exactly the recorded activation corrections
// rebuilds the bound narrative byte for byte; the activated file is the one the record names.
const BOUND = ch6NarrativeAsBound(ROOT);
// Inventory continuity enhancement (docs/157): nodes recorded on top of the bound narrative, each after its anchor node.
const ENH = BOUND.enhancement ? J('docs/chapter-06/integration/CH6_INVENTORY_ENHANCEMENT_157.json').addedNodes.map((a) => ({ id: a.id, after: a.after })) : [];
{ const b = BOUND;
  ok(!b.problems.length, 'Chapter 6 activation record: ' + b.problems.join('; '));
  ok(b.corrections === 2 && b.popupCorrections === 7 && b.blob === NARRATIVE_BLOB, 'Chapter 6 narrative blob changed: ' + b.blob + ' with the activation undone (expected ' + NARRATIVE_BLOB + ')'); }
ok(ch.development?.notForGameplay === false, 'Chapter 6 is consumed by the gameplay integration (notForGameplay stated false, docs/156)');
ok(reg.nodes.length === 170 && nodeIds.length === 170 + ENH.length && nodeIds.every((id) => reg.nodes.some((r) => r.id === id) || ENH.some((e) => e.id === id)),
  '170 register nodes; the narrative is exactly those plus the ' + ENH.length + ' recorded enhancement nodes (' + nodeIds.length + ')');
for (const rn of reg.nodes) ok(N[rn.id] && N[rn.id].scene === rn.scene && N[rn.id].mode === rn.mode, 'register node ' + rn.id + ' matches the narrative scene and mode');

// ---- A: register coverage -----------------------------------------------------------------------------------
const installed = [...M.records.map((r) => ({ ...r, ref: false })), ...M.conditionalReferences.map((r) => ({ ...r, ref: true }))];
const installedSources = new Set(installed.map((r) => r.source));
const sceneB = new Map(B.scenes.map((s) => [s.id, s]));
ok(reg.scenes.length === 18 && B.scenes.length === 18, '18 scene families');
let selectedVariants = 0, reuseVariants = 0;
for (const rs of reg.scenes) {
  const bs = sceneB.get(rs.id);
  if (!ok(bs, 'scene family ' + rs.id + ' bound')) continue;
  if (rs.selected?.repositoryPNG) ok(B.reviewDir + bs.file === rs.selected.repositoryPNG, rs.id + ': base is the register-selected ' + rs.selected.repositoryPNG);
  for (const v of rs.variants) {
    if (v.status === 'resolved-reuse') {
      reuseVariants++;
      ok((bs.reuse || []).some((u) => u.registerVariant === v.id), rs.id + '/' + v.id + ': owner-resolved reuse is recorded in the binding plan');
      continue;
    }
    selectedVariants++;
    const file = v.selected.repositoryPNG;
    const asState = (bs.states || []).find((s) => B.reviewDir + s.file === file && s.registerVariant.split(/[ +]/).includes(v.id));
    const asBase = B.reviewDir + bs.file === file && (bs.registerVariant === v.id || (bs.baseCovers || []).some((c) => c.registerVariant === v.id));
    ok(asState || asBase, rs.id + '/' + v.id + ': selected variant ' + file + ' is installed as a state or is the identical base');
    if (v.selected.standby) ok((bs.states || []).some((s) => B.reviewDir + s.file === v.selected.standby), rs.id + '/' + v.id + ': selected standby view installed');
  }
}
ok(selectedVariants === 29 && reuseVariants === 5 && selectedVariants + reuseVariants === reg.counts.variantDemands, 'variant demands: 29 selected + 5 reuse = 34 (got ' + selectedVariants + ' + ' + reuseVariants + ')');
ok(reg.portraits.length === 6 && B.portraits.length === 6, 'six dialogue portraits');
for (const p of reg.portraits) {
  const key = p.speaker + ':' + p.pose, bp = B.portraits.find((x) => x.key === key);
  if (!ok(bp, 'portrait ' + key + ' bound')) continue;
  ok(B.reviewDir + bp.file === p.selected.foreground && bp.backgroundScene === p.backgroundScene, key + ': register foreground and background scene');
  ok(B.reviewDir + sceneB.get(p.backgroundScene).portraitBackground.file === p.selected.background, key + ': register background installed on ' + p.backgroundScene);
}
ok(reg.focuses.length === 13 && B.focus.length === 13, '13 Focus groups');
for (const f of reg.focuses) {
  const bf = B.focus.find((x) => x.id === f.id);
  if (!ok(bf, 'Focus ' + f.id + ' bound')) continue;
  const files = Object.entries(f.selected).filter(([k, v]) => typeof v === 'string' && v.endsWith('.png') && !/preview/i.test(k)).map(([, v]) => v).filter((v) => !/_1128x556\.png$/.test(v));
  const bound = [B.reviewDir + bf.file, ...(bf.references || []).map((r) => B.reviewDir + r.file)];
  ok(files.length >= 1 && files.every((x) => bound.includes(x)) && bound.every((x) => files.includes(x)), 'Focus ' + f.id + ': every selected state is installed (' + files.length + ' state(s))');
}
ok(reg.fatalities.length === 7 && B.deathScreens.length === 7, 'seven fatalities');
for (const f of reg.fatalities) ok(B.deathScreens.some((d) => d.id === f.id && d.node === f.node && B.reviewDir + d.file === f.selected.repositoryPNG), 'fatality ' + f.id + ' bound to its register PNG and node');
// Exclusions: nothing installed but native selected artwork.
for (const r of installed) {
  ok(r.source.startsWith(B.reviewDir) && !/(_4x|_1256x824|_1128x556|_628x412|composite)\.png$/.test(r.source), 'installed source is a native PNG, not a preview/enlargement/composite: ' + r.source);
  ok(/^(314x206|564x278)$/.test(r.size.join('x')), 'installed source has a native size: ' + r.source);
}
// The inventory enhancement (docs/157) adds one approved conditional reference (the handle-removed cabinet); its item images are
// registered from the inventory register (CH6_INVENTORY_ARTWORK_REGISTER_157.json, checked by qa-ch6-inventory.mjs), not this manifest.
const INV_REG = J('docs/chapter-06/artwork/CH6_INVENTORY_ARTWORK_REGISTER_157.json');
const ENH_REFS = INV_REG.demands.filter((d) => d.kind === 'focus-state').map((d) => d.id), REFS = 10 + ENH_REFS.length;
ok(ENH_REFS.length === 1 && ENH_REFS.every((id) => M.conditionalReferences.some((r) => r.id === id)), 'the enhancement adds exactly its one register reference (' + ENH_REFS.join(', ') + ')');
ok(installed.length === 76 + REFS && new Set(installed.map((r) => r.destination)).size === 76 + REFS, (76 + REFS) + ' installed images (76 records + ' + REFS + ' conditional references), unique destinations');
const superseded = fs.readdirSync(R(B.reviewDir)).map((f) => B.reviewDir + f).filter((f) => !installedSources.has(f) && /_(314x206|564x278)\.png$|_v\d\d\.png$|_(foreground|background)\.png$/.test(f) && !/composite/.test(f));
for (const f of superseded) ok(!Object.values(preview).some((p) => p.source?.path === f), 'superseded or rejected candidate not installed: ' + f);

// ---- B: hash chain ------------------------------------------------------------------------------------------
for (const r of installed) {
  const src = fs.readFileSync(R(r.source)), dst = fs.existsSync(R(r.destination)) ? fs.readFileSync(R(FR.file(r.destination))) : null;
  ok(sha256(src) === r.sha256 && gitBlob(src) === r.sourceGitBlob, r.source + ': source bytes match the manifest');
  ok(dst && sha256(dst) === r.sha256 && Buffer.compare(src, dst) === 0, r.destination + ': destination is byte-identical to its source');
  if (!r.ref) {
    const p = preview[r.key];
    // Approved: the preview cites its review source. Integrated (docs/156): it cites the game build that uses it, at the production path.
    const cites = p && ((p.source.path === r.source && p.source.commit === r.sourceCommit && p.source.repo === B.sourceRepo)
      || (INTEG.game && p.source.repo === INTEG.game.repo && p.source.commit === INTEG.game.commit && 'assets/selected/' + p.source.path === r.destination));
    ok(p && p.file === r.destination && p.sha256 === r.sha256 && cites, r.key + ': artwork-preview provenance');
  }
}
for (const [k, p] of Object.entries(preview)) if (/(catering\/|ch6_)/.test(k)) ok(installed.some((r) => r.key === k) || INV_REG.demands.some((d) => d.key === k && d.sha256 === p.sha256), 'every Chapter 6 preview is in the installation manifest or the inventory register: ' + k);
const refDir = R(B.conditionalReferenceDir);
const refFiles = fs.readdirSync(refDir, { recursive: true }).filter((f) => f.endsWith('.png')).map((f) => B.conditionalReferenceDir + f.split(path.sep).join('/'));
ok(refFiles.length === REFS && refFiles.every((f) => M.conditionalReferences.some((r) => r.destination === f)), 'conditional reference directory holds exactly the ' + REFS + ' manifest references');

// ---- C: pixel contracts -------------------------------------------------------------------------------------
const pixels = new Map();
for (const r of installed) {
  let img;
  try { img = rgba(fs.readFileSync(R(r.destination))); } catch (e) { ok(false, r.destination + ': not a decodable PNG (' + e.message + ')'); continue; }
  pixels.set(r.source, img);
  const want = r.kind === 'portrait' || r.kind === 'portrait-background' || r.kind === 'focus' || r.ref ? [564, 278] : [314, 206];
  ok(img.w === want[0] && img.h === want[1], r.destination + ': native ' + want.join('x') + ' (got ' + img.w + 'x' + img.h + ')');
  let a0 = 0, a255 = 0, partial = 0, hidden = 0;
  for (let i = 0; i < img.w * img.h; i++) { const al = img.data[i * 4 + 3]; if (al === 255) a255++; else if (al === 0) { a0++; if (img.data[i * 4] || img.data[i * 4 + 1] || img.data[i * 4 + 2]) hidden++; } else partial++; }
  if (r.kind === 'portrait') {
    ok(partial === 0 && a0 > 0 && a255 > 0, r.destination + ': binary alpha foreground (0/255 only; ' + partial + ' partial)');
    ok(hidden === 0, r.destination + ': no hidden RGB under alpha 0 (' + hidden + ')');
  } else ok(a255 === img.w * img.h, r.destination + ': fully opaque');
}
for (const p of B.portraits) {
  const sc = sceneB.get(p.backgroundScene), fg = pixels.get(B.reviewDir + p.file), bg = pixels.get(B.reviewDir + sc.portraitBackground.file);
  if (!ok(fg && bg, p.key + ': foreground and background decoded')) continue;
  const comp = rgba(fs.readFileSync(R(B.reviewDir + p.file.replace('_foreground.png', '_composite.png'))));
  let diff = 0, same = 0;
  for (let i = 0; i < fg.w * fg.h; i++) {
    const src = fg.data[i * 4 + 3] === 255 ? fg : bg;
    for (let c = 0; c < 3; c++) if (comp.data[i * 4 + c] !== src.data[i * 4 + c]) { diff++; break; }
    if (fg.data[i * 4 + 3] === 255 && bg.data[i * 4] === fg.data[i * 4] && bg.data[i * 4 + 1] === fg.data[i * 4 + 1] && bg.data[i * 4 + 2] === fg.data[i * 4 + 2]) same++;
  }
  ok(diff === 0, p.key + ': installed background + foreground reproduce the approved review composite exactly (' + diff + ' differing pixels)');
  ok(same < fg.w * fg.h * 0.05, p.key + ': foreground is independent of its background (' + same + ' coincident opaque pixels)');
}

// ---- D: records ---------------------------------------------------------------------------------------------
const STATE_KEYS = ['id', 'title', 'kind', 'status', 'dimensions', 'layer', 'selection', 'assetPath', 'suggestedFilename', 'prompt', 'notes'];
const flagsKnown = new Set(), checksKnown = new Set();
const scanC = (c) => { for (const [k, v] of Object.entries(c || {})) if (k === 'flag' || k === 'notFlag') flagsKnown.add(v); else if (k === 'flagIs') flagsKnown.add(v[0]); };
for (const n of Object.values(N)) {
  for (const e of [].concat(n.effects || [])) { scanC(e.if); Object.keys(e.set || {}).forEach((f) => flagsKnown.add(f)); }
  for (const c of [...n.choices, ...['show', 'use'].flatMap((v) => Object.values(n[v] || {}))]) {
    scanC(c.if); if (c.check) checksKnown.add(c.check.id);
    for (const e of [c.effects, c.pass?.effects, c.fail?.effects].flatMap((x) => [].concat(x || []))) { scanC(e.if); Object.keys(e.set || {}).forEach((f) => flagsKnown.add(f)); }
  }
}
const condOk = (c) => Object.entries(c || {}).every(([k, v]) => (k === 'flag' || k === 'notFlag') ? flagsKnown.has(v) : k === 'flagIs' ? flagsKnown.has(v[0]) : ['passed', 'failed', 'untried'].includes(k) ? checksKnown.has(v) : ['has', 'lacks'].includes(k));
const firstSha = (r) => (/SHA-256[^0-9a-f]{0,3}([0-9a-f]{64})/.exec(String(r.notes || '')) || [])[1];
// Exactly one of two states (docs/156 section 7; the Chapter 5 rule, game docs/109 section 10): approved with no game path, or
// integrated at exactly its suggestedFilename with story/game-integration.json listing the key once, at that path, with the
// SHA-256 its notes name first.
const stateOk = (key, r) => (r.status === 'approved' && r.assetPath === null)
  || (r.status === 'integrated' && r.assetPath === r.suggestedFilename && INTEG.byKey.get(key)?.path === r.assetPath && INTEG.byKey.get(key)?.sha256 === firstSha(r));
const checkRecord = (key, r, kind, dims) => {
  ok(r && r.kind === kind && r.dimensions === dims && stateOk(key, r) && /^art\/[A-Za-z0-9_./-]+\.png$/.test(r.suggestedFilename || ''), key + ': ' + kind + ' ' + dims + ', approved with no path or integrated at its suggestedFilename (game report), production-style suggestedFilename');
  ok(r && firstSha(r) === preview[key]?.sha256, key + ': notes name the approved SHA-256 first (game approvedSha rule)');
};
for (const sc of B.scenes) {
  const rec = art.scenes[sc.id]; checkRecord('scenes:' + sc.id, rec, 'scene', '314x206');
  if (sc.portraitBackground) checkRecord('scenes:' + sc.id + '#portraitBackground', rec?.portraitBackground, 'portrait-background', '564x278');
  ok((rec?.states || []).length === (sc.states || []).length, sc.id + ': state count');
  for (const st of rec?.states || []) {
    const key = 'scenes:' + sc.id + '#states:' + st.id; checkRecord(key, st, 'scene-state', '314x206');
    ok(Object.keys(st).every((k) => STATE_KEYS.includes(k)) && st.layer === 'replace' && /^[a-z0-9_]+$/.test(st.id), key + ': importer state keys, replace layer, lower-case id');
    const sel = st.selection;
    ok(sel && Object.keys(sel).every((k) => ['at', 'if'].includes(k)) && Array.isArray(sel.at) && sel.at.length, key + ': selection names nodes (at) and optionally a condition (if)');
    ok((sel?.at || []).every((a) => a.startsWith('chapter-06:') && N[a.slice(11)]?.scene === sc.id), key + ': every at-node is a Chapter 6 node of ' + sc.id);
    ok(condOk(sel?.if), key + ': condition uses only known Chapter 6 flags / checks');
  }
}
for (const p of B.portraits) { const r = art.portraits[p.key]; checkRecord('portraits:' + p.key, r, 'portrait', '564x278'); ok(r?.portraitBackgroundScene === p.backgroundScene && r?.foregroundFormat === 'transparent-rgba-png', p.key + ': paired background scene'); }
for (const f of B.focus) checkRecord('focus:' + f.id, art.focus[f.id], 'focus', '564x278');
for (const d of B.deathScreens) { const r = art.deathScreens[d.id]; checkRecord('deathScreens:' + d.id, r, 'death-screen', '314x206'); ok(r?.selectedSource?.sha256 === preview['deathScreens:' + d.id]?.sha256, d.id + ': selectedSource names the approved bytes'); }

// ---- E: every node resolves ----------------------------------------------------------------------------------
let resolvedNodes = 0;
for (const [id, n] of Object.entries(N)) {
  let good = ok(SELECTED(art.scenes[n.scene]) && preview['scenes:' + n.scene], id + ': scene ' + n.scene + ' has approved art');
  if (n.speaker) {
    const pk = n.speaker + ':' + (n.pose || 'default');
    good = ok(SELECTED(art.portraits[pk]) && preview['portraits:' + pk], id + ': portrait ' + pk) && good;
    good = ok(art.portraits[pk]?.portraitBackgroundScene === n.scene && preview['scenes:' + n.scene + '#portraitBackground'], id + ': portrait background for ' + n.scene) && good;
  }
  if (n.mode === 'focus') good = ok(SELECTED(art.focus[n.focus]) && preview['focus:' + n.focus], id + ': Focus ' + n.focus) && good;
  if (n.endingArt || n.deathPopup) good = ok(n.endingArt === n.deathPopup?.artRef && SELECTED(art.deathScreens[n.endingArt]) && preview['deathScreens:' + n.endingArt], id + ': fatality art ' + n.endingArt) && good;
  if (good) resolvedNodes++;
}
ok(resolvedNodes === nodeIds.length, 'all ' + nodeIds.length + ' nodes resolve their artwork (' + resolvedNodes + ')');
const departures = Object.entries(N).filter(([, n]) => n.end && !n.deathPopup).map(([id]) => id).sort();
ok(JSON.stringify(departures) === JSON.stringify(B.departures.map((d) => d.node).sort()), 'four nonfatal departures bound: ' + departures.join(', '));
ok(Object.values(N).filter((n) => n.deathPopup).length === 7, 'seven fatal nodes');

// ---- F: exclusivity (sound over-approximation) ---------------------------------------------------------------
const condFlags = (c) => Object.entries(c || {}).filter(([k]) => ['flag', 'notFlag', 'flagIs'].includes(k)).map(([k, v]) => (k === 'flagIs' ? v[0] : v));
const condChecks = (c) => Object.entries(c || {}).filter(([k]) => ['passed', 'failed', 'untried'].includes(k)).map(([, v]) => v);
const shownState = (sc, s) => (sc.states || []).filter((st) => st.at.includes(s.node) && holds(st.if, s, null));
const shownRef = (f, s) => (f.references || []).filter((r) => r.at && r.at.includes(s.node) && holds(r.if, s, null));
const families = [
  ...B.scenes.filter((s) => s.states).map((sc) => ({ name: 'scene ' + sc.id, conds: sc.states.map((x) => x.if), nodes: new Set(nodeIds.filter((id) => N[id].scene === sc.id)), count: (s) => shownState(sc, s).length })),
  ...B.focus.filter((f) => (f.references || []).some((r) => !r.unbound)).map((f) => ({ name: 'Focus ' + f.id, conds: f.references.map((r) => r.if), nodes: new Set(nodeIds.filter((id) => N[id].focus === f.id)), count: (s) => shownRef(f, s).length })),
];
let abstractTotal = 0;
for (const fam of families) {
  // Track the family's own condition flags plus every gate flag on its nodes' choices (precision only: the walk is sound either way).
  const track = new Set(fam.conds.flatMap(condFlags));
  for (const id of fam.nodes) for (const c of N[id].choices) condFlags(c.if).forEach((f) => track.add(f));
  const states = abstractStates(ch, [...track], fam.conds.flatMap(condChecks));
  abstractTotal += states.length;
  const clash = states.filter((s) => fam.nodes.has(s.node) && fam.count(s) > 1);
  ok(!clash.length, fam.name + ': at most one conditional image holds in every reachable state (' + states.length + ' abstract states)' + (clash.length ? ' — clash at ' + clash[0].node + ' ' + JSON.stringify(clash[0].flags) : ''));
}
// Restored-system precedence: once the handwasher is restored, the restored variant is what shows.
{
  const RESTORED = { 'catering/restroom_passage': ['auxiliary'], 'catering/dish_return': ['diverted'], 'catering/industrial_scullery': ['standby', 'maintenance_landing_standby'] };
  const states = abstractStates(ch, ['ch6_handwasher_restored', 'ch6_pressure_handle_retrieved', 'ch6_scullery_tray_unavailable', 'ch6_wc_key_unavailable', 'ch6_public_wc_seen'], []);
  for (const [sid, ids] of Object.entries(RESTORED)) {
    const sc = sceneB.get(sid);
    const bad = states.filter((s) => N[s.node].scene === sid && s.flags.ch6_handwasher_restored && !shownState(sc, s).some((x) => ids.includes(x.id)));
    ok(!bad.length, sid + ': after the handwasher is restored every node shows ' + ids.join(' / ') + (bad.length ? ' — not at ' + [...new Set(bad.map((s) => s.node))].join(', ') : ''));
  }
}

// ---- G: exact witnesses ---------------------------------------------------------------------------------------
const RUNS = 6000, SEED = 20261209;
const seenState = new Map(), seenRef = new Map(), witnessed = new Map(), visits = new Set();
let dinnerFocusAfter = 0;
randomPlays(ch, RUNS, SEED, (s) => {
  const n = N[s.node]; visits.add(s.node);
  const sc = sceneB.get(n.scene), st = shownState(sc, s);
  const img = st.length ? st[0].id : '(default)';
  (witnessed.get(s.node) || witnessed.set(s.node, new Set()).get(s.node)).add(img);
  for (const x of st) seenState.set(n.scene + '#' + x.id, (seenState.get(n.scene + '#' + x.id) || 0) + 1);
  if (n.mode === 'focus') { const f = B.focus.find((x) => x.id === n.focus); for (const r of shownRef(f, s)) seenRef.set(r.id, (seenRef.get(r.id) || 0) + 1); }
  if (s.node === 'ch6_food_dinner_focus' && s.flags.ch6_food_dinner_finished) dinnerFocusAfter++;
});
ok(visits.size === nodeIds.length, 'seeded exact playthroughs reach all ' + nodeIds.length + ' nodes (' + visits.size + ')');
for (const sc of B.scenes) for (const st of sc.states || []) ok(seenState.get(sc.id + '#' + st.id) > 0, 'scene state ' + sc.id + '#' + st.id + ' is shown in a real playthrough');
for (const f of B.focus) for (const r of f.references || []) if (!r.unbound) ok(seenRef.get(r.id) > 0, 'Focus alternate ' + r.id + ' is shown in a real playthrough');
{
  const states = abstractStates(ch, ['ch6_food_dinner_finished'], []);
  ok(states.filter((s) => s.node === 'ch6_food_dinner_focus').every((s) => !s.flags.ch6_food_dinner_finished) && dinnerFocusAfter === 0, 'six-second-dinner Focus is only reachable before the demonstration finishes (C06b-d unbound by narrative)');
}

// ---- H: node map ---------------------------------------------------------------------------------------------
const regLabel = (sc, st) => (st ? st.register : sc.register);
const rows = [['node', 'mode', 'incident', 'scene', 'sceneDefault', 'conditionalSceneStates', 'witnessedScene', 'speaker', 'portrait', 'portraitBackground', 'focus', 'focusAlternates', 'endingArt', 'deathPopup', 'terminal'].join('\t')];
// Register nodes in order, each enhancement node right after its anchor (in the anchor's incident).
const mapNodes = reg.nodes.flatMap((rn) => [rn, ...ENH.filter((e) => e.after === rn.id).map((e) => ({ id: e.id, incident: rn.incident }))]);
for (const rn of mapNodes) {
  const id = rn.id, n = N[id], sc = sceneB.get(n.scene);
  const conds = (sc.states || []).filter((st) => st.at.includes(id)).map((st) => st.id + '=' + st.register + (st.if ? ' if ' + JSON.stringify(st.if) : ''));
  const wit = [...(witnessed.get(id) || [])].sort().map((x) => (x === '(default)' ? 'default:' + sc.register : x + ':' + sc.states.find((s) => s.id === x).register));
  const pk = n.speaker ? n.speaker + ':' + (n.pose || 'default') : '';
  const bp = pk ? B.portraits.find((p) => p.key === pk) : null;
  const f = n.mode === 'focus' ? B.focus.find((x) => x.id === n.focus) : null;
  const falt = f ? (f.references || []).map((r) => r.id + '=' + r.register + (r.unbound ? ' UNBOUND' : r.at.includes(id) ? ' if ' + JSON.stringify(r.if) : '')).join('; ') : '';
  const d = n.endingArt ? B.deathScreens.find((x) => x.id === n.endingArt) : null;
  rows.push([id, n.mode, rn.incident || '', n.scene, regLabel(sc), conds.join('; '), wit.join('; '), pk, bp ? bp.register : '', bp ? sceneB.get(bp.backgroundScene).portraitBackground.register : '',
    f ? f.id + '=' + f.register : '', falt, d ? d.id + '=' + d.register : '', n.deathPopup ? n.deathPopup.title : '', n.end ? (n.deathPopup ? 'fatal' : 'departure:' + n.effects.set.ch6_exit_route) : ''].join('\t'));
}
const tsv = rows.join('\n') + '\n';
if (process.argv.includes('--write-map')) fs.writeFileSync(R(MAP), tsv);
ok(fs.existsSync(R(MAP)) && fs.readFileSync(R(MAP), 'utf8') === tsv, MAP + ' matches a fresh derivation (run with --write-map after an intended change)');

const result = { result: failures.length ? 'FAIL' : 'PASS', passed, failed: failures.length, nodes: nodeIds.length, installed: installed.length,
  sceneStates: B.scenes.reduce((z, s) => z + (s.states || []).length, 0), focusReferences: M.conditionalReferences.length, abstractStates: abstractTotal, witnessRuns: RUNS };
failures.slice(0, 40).forEach((m) => console.log('FAIL ' + m));
console.log(JSON.stringify(result, null, 2));
process.exitCode = failures.length ? 1 : 0;
