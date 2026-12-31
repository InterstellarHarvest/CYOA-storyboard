#!/usr/bin/env node
// Chapter 7 artwork QA (storyboard docs/158). Storyboard-only; the game repeats the reachability proofs on its own walk.
//
//   node tools/storyboard/qa-ch7-artwork.mjs              all checks
//   node tools/storyboard/qa-ch7-artwork.mjs --write-map  also (re)write docs/chapter-07/artwork/CH7_NODE_ART_BINDING_MAP_20261219.tsv
//
// Proves: the locked manifest and the bound narrative pin; every approved native source installed exactly once (as a record,
// a shared reuse record, or a conditional reference) byte for byte, at its native size and alpha contract, and no review
// proof installed; every record approved (or reused) with no production path, or at exactly its suggestedFilename as the game
// report proves (integrated, or still reused; docs/158 section 6);
// canonical states only at nodes of their scene, conditions naming real flags / checks / items, and pairwise disjoint
// (contradiction proof per pair with a shared node); every Chapter 7 node has its scene, portrait, Focus or ending art; the
// conditional-art proposal: references byte-exact, every bound reference used, beats beginning authored text uniquely, and
// every region composite exact (each pixel is the frame's approved pixel or the topmost layer's approved delta pixel).
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { readJson, artRecords, checkContract, ch7NarrativeAsBound, beforeFinalReleaseArt } from '../sync/lib.mjs';
import { buildInstall, rgba } from '../sync/ch7-art-integration.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const R = (p) => path.join(ROOT, p);
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const MAP = 'docs/chapter-07/artwork/CH7_NODE_ART_BINDING_MAP_20261219.tsv';
let pass = 0, fail = 0;
const ok = (cond, msg) => { if (cond) pass++; else { fail++; console.log('  x ' + msg); } };

const plan = buildInstall();
ok(plan.problems.length === 0, 'installer problems: ' + plan.problems.join('; '));
const { B, M, chapter, records, entries, refs, proposal } = plan;
// The final release corrections (docs/162) sit on top: this suite proves the pictures as approved before them, exactly.
const FR = beforeFinalReleaseArt(ROOT);
const art = FR.art, preview = FR.preview;
ok(FR.problems.length === 0, 'final release artwork record: ' + FR.problems.join('; '));
const bound = ch7NarrativeAsBound(ROOT);
ok(bound.problems.length === 0 && bound.blob === B.narrativeBlob, 'narrative pin: ' + bound.blob + ' / ' + bound.problems.join('; '));

// 1. Coverage: every approved native path installed; review proofs never.
const native = Object.entries(M.catalog).filter(([, c]) => c.disposition === 'approved-native-source').map(([p]) => p);
const proofs = Object.entries(M.catalog).filter(([, c]) => c.disposition !== 'approved-native-source').map(([p]) => p);
const installed = new Set([...entries.map((e) => e.s.rel), ...refs.map((r) => r.s.rel)]);
ok(native.length === 214 && proofs.length === 9, 'catalog counts ' + native.length + ' + ' + proofs.length);
for (const p of native) ok(installed.has(p), 'approved native source not installed: ' + p);
for (const p of installed) ok(native.includes(p), 'installed file is not an approved native source: ' + p);
const proofHashes = new Set(proofs.map((p) => M.catalog[p].sha256));
for (const [k, v] of Object.entries(preview)) if (k.includes('transportation/') || k.includes(':ch7_')) ok(!proofHashes.has(v.sha256), k + ' preview is a review proof');
for (const r of refs) ok(!proofHashes.has(r.s.sha256), r.id + ' is a review proof');

// 2. Records: approved (or integrated as the game report proves), previews byte-exact, contract holds.
const integ = FR.integ;
const byKey = new Map(artRecords(art).map((e) => [e.key, e]));
for (const e of entries) {
  const live = byKey.get(e.key);
  ok(!!live, e.key + ' missing from artwork.draft.json');
  if (!live) continue;
  const st = live.record.status;
  // Two states (Chapter 6 rule, docs/156 section 7; storyboard docs/158 section 6): approved (or an owner-resolved reuse) with no
  // game path; or at exactly its suggestedFilename with story/game-integration.json listing the key at that path with its
  // approved SHA-256 - integrated, or still reused (a reuse names its target's file; the Chapter 5 reused records).
  const proved = live.record.assetPath === live.record.suggestedFilename && integ.byKey.get(e.key)?.path === live.record.assetPath && integ.byKey.get(e.key)?.sha256 === e.s.sha256;
  ok(st === 'approved' ? live.record.assetPath === null : st === 'reused' ? live.record.assetPath === null || proved : st === 'integrated' && proved, e.key + ' status ' + st + ' / path ' + live.record.assetPath);
  const pv = preview[e.key];
  ok(pv && pv.sha256 === e.s.sha256 && fs.existsSync(R(pv.file)) && sha256(fs.readFileSync(R(FR.file(pv.file)))) === e.s.sha256, e.key + ' preview not byte-exact');
  const c = checkContract(live, e.s.buf);
  ok(c.problems.length === 0, e.key + ': ' + c.problems.join('; '));
  if (live.record.kind === 'portrait' || live.record.kind === 'item-slot') ok(c.png.partial === 0 && c.png.transparent > 0, e.key + ' must have binary alpha (' + c.png.partial + ' partial)');
  ok((live.record.notes || '').startsWith('OWNER-APPROVED CHAPTER 7 SELECTION — SHA-256 ' + e.s.sha256), e.key + ' notes must name its SHA-256 first');
}
// Production paths: unique, except an owner-resolved reuse sharing the exact bytes of its target.
const byPath = new Map();
for (const e of entries) { const r = byKey.get(e.key)?.record; if (!r) continue; const l = byPath.get(r.suggestedFilename) || []; l.push(e); byPath.set(r.suggestedFilename, l); }
for (const [p, l] of byPath) if (l.length > 1) ok(new Set(l.map((e) => e.s.sha256)).size === 1 && l.some((e) => /REUSE: exact bytes/.test(byKey.get(e.key).record.notes)), p + ' is shared by different bytes: ' + l.map((e) => e.key).join(', '));
ok(Object.keys(art.focus).filter((k) => k.startsWith('transportation/')).every((k) => art.focus[k].dimensions === '564x278'), 'Chapter 7 Focus records must be 564x278');

// 3. Canonical states: nodes of their scene; conditions over real names; pairwise disjoint.
const flags = new Set(), checks = new Set(), items = new Set(Object.keys(readJson(R('story/items.draft.json'))));
const walk = (v) => { if (!v || typeof v !== 'object') return; if (Array.isArray(v)) return v.forEach(walk);
  if (v.set) Object.keys(v.set).forEach((f) => flags.add(f)); if (v.check && v.check.id) checks.add(v.check.id);
  for (const k of ['flag', 'notFlag']) if (typeof v[k] === 'string') flags.add(v[k]); if (Array.isArray(v.flagIs)) flags.add(v.flagIs[0]);
  Object.values(v).forEach(walk); };
for (const f of fs.readdirSync(R('story/chapters')).filter((f) => f.endsWith('.json'))) walk(readJson(R('story/chapters/' + f)));
const condOk = (c, where) => { for (const [k, v] of Object.entries(c || {})) {
  if (k === 'flag' || k === 'notFlag') ok(flags.has(v), where + ': unknown flag ' + v);
  else if (k === 'flagIs') ok(flags.has(v[0]), where + ': unknown flag ' + v[0]);
  else if (k === 'passed' || k === 'failed' || k === 'untried') ok(checks.has(v), where + ': unknown check ' + v);
  else if (k === 'has' || k === 'lacks') ok(items.has(v), where + ': unknown item ' + v);
  else ok(false, where + ': unsupported condition key ' + k); } };
// Two conditions contradict when one key pins a flag / check / item the other excludes.
function contradict(a, b) {
  a = a || {}; b = b || {};
  const val = (c) => { const m = new Map(); if (c.flag) m.set(c.flag, 'truthy'); if (c.notFlag) m.set(c.notFlag, 'falsy'); if (c.flagIs) m.set(c.flagIs[0], c.flagIs[1]); return m; };
  const A = val(a), Bv = val(b);
  for (const [f, x] of A) if (Bv.has(f)) { const y = Bv.get(f);
    const tru = (v) => v === 'truthy' || (v !== 'falsy' && !!v), fal = (v) => v === 'falsy' || (v !== 'truthy' && !v);
    if ((x === 'truthy' && fal(y) && y !== 'truthy') || (y === 'truthy' && fal(x) && x !== 'truthy')) return true;
    if ((x === 'falsy' && tru(y) && y !== 'falsy') || (y === 'falsy' && tru(x) && x !== 'falsy')) return true;
    if (x !== 'truthy' && x !== 'falsy' && y !== 'truthy' && y !== 'falsy' && x !== y) return true; }
  const chk = (c) => ({ passed: c.passed, failed: c.failed, untried: c.untried });
  const ca = chk(a), cb = chk(b);
  for (const [k1, k2] of [['passed', 'failed'], ['passed', 'untried'], ['failed', 'untried']]) { if (ca[k1] && ca[k1] === cb[k2]) return true; if (ca[k2] && ca[k2] === cb[k1]) return true; }
  if (a.has && a.has === b.lacks) return true; if (a.lacks && a.lacks === b.has) return true;
  return false;
}
let pairs = 0;
for (const [id, sc] of Object.entries(art.scenes).filter(([k]) => k.startsWith('transportation/'))) {
  const st = sc.states || [];
  for (const s of st) {
    for (const a of s.selection.at) { const n = a.split(':')[1]; ok(a.startsWith('chapter-07:') && chapter.nodes[n]?.scene === id, id + '#' + s.id + ': at ' + a + ' is not a node of this scene'); }
    condOk(s.selection.if, id + '#' + s.id);
  }
  for (let i = 0; i < st.length; i++) for (let j = i + 1; j < st.length; j++) {
    const shared = st[i].selection.at.some((a) => st[j].selection.at.includes(a));
    if (!shared) continue;
    pairs++;
    ok(contradict(st[i].selection.if, st[j].selection.if), id + ': states ' + st[i].id + ' and ' + st[j].id + ' share a node and are not provably disjoint');
  }
}

// 4. Every node's art.
const sceneOk = (id) => art.scenes[id] && ['approved', 'integrated', 'reused'].includes(art.scenes[id].status);
for (const [nid, n] of Object.entries(chapter.nodes)) {
  ok(sceneOk(n.scene), nid + ': scene ' + n.scene + ' has no approved art');
  if (n.mode === 'focus') ok(art.focus[n.focus]?.status === 'approved' || art.focus[n.focus]?.status === 'integrated', nid + ': Focus ' + n.focus);
  if (n.end && n.endingArt) ok(['approved', 'integrated'].includes(art.deathScreens[n.endingArt]?.status), nid + ': ending art ' + n.endingArt);
  if (n.mode === 'dialogue') { const p = art.portraits[n.speaker + ':default']; ok(!!p && ['approved', 'integrated'].includes(p.status), nid + ': speaker ' + n.speaker + ' has no approved portrait');
    if (p && p.format === 'opaque-complete') ok(!!p.views[n.scene], nid + ': opaque view for ' + n.scene); }
}

// 5. Conditional proposal.
const P = proposal;
ok(JSON.stringify(readJson(R('docs/chapter-07/artwork/CH7_CONDITIONAL_ART_PROPOSAL_20261219.json'))) === JSON.stringify(P), 'proposal drift (run ch7-art-integration --apply)');
const refById = new Map(P.references.map((r) => [r.id, r]));
for (const r of P.references) {
  if (r.record) { const e = entries.find((x) => x.key === r.record); ok(e && e.s.sha256 === r.sha256 && byKey.get(r.record).record.suggestedFilename === r.path, r.id + ' does not name its record exactly'); }
  else ok(fs.existsSync(R(r.source)) && sha256(fs.readFileSync(R(r.source))) === r.sha256, r.id + ' reference copy not byte-exact');
}
const usedRefs = new Set(Object.values(P.states).flat().map((s) => s.ref));
for (const r of P.references) ok(r.unbound ? !usedRefs.has(r.id) : usedRefs.has(r.id), r.id + (r.unbound ? ' is unbound but used' : ' is bound but unused'));
// A first / return variant (docs/162) holds its paragraphs in `text`.
const textOf = (nid) => { const out = []; const t = chapter.nodes[nid].text; const each = (x) => { if (typeof x === 'string') out.push(x); else if (Array.isArray(x)) x.forEach(each); else if (x && typeof x === 'object') { ['text', 'say', 'desc', 'act'].forEach((k) => typeof x[k] === 'string' && out.push(x[k])); if (Array.isArray(x.text)) each(x.text); } }; each(t); return out; };
for (const [sk, list] of Object.entries(P.states)) for (const s of list) {
  for (const a of s.at) ok(chapter.nodes[a.split(':')[1]]?.scene === sk.replace('scene:', ''), sk + ' ' + s.id + ': at ' + a);
  condOk(s.if, sk + ' ' + s.id);
  for (const k of ['beat', 'until']) if (s[k] !== undefined) for (const a of s.at) {
    const runs = textOf(a.split(':')[1]), squash = (x) => x.replace(/\s+/g, ''), key = squash(s[k]).slice(0, 12);
    ok(runs.some((r) => r.split(/\n+/).some((pp) => pp.startsWith(s[k])) || r.startsWith(s[k])), sk + ' ' + s.id + ': ' + k + ' "' + s[k] + '" begins no paragraph or run of ' + a);
    const flat = squash(runs.join(' ')); ok(flat.indexOf(key) === flat.lastIndexOf(key), sk + ' ' + s.id + ': ' + k + ' first 12 letters not unique in ' + a);
  }
}
// Region composites: for every scene node, every frame that can be under it, and every subset of the layers holding there
// (minus declared exclusive pairs), the composite equals the frame except on layer-own pixels, where it is the topmost layer.
const img = new Map(), ld = (p) => { if (!img.has(p)) img.set(p, rgba(fs.readFileSync(R(p)))); return img.get(p); };
const fileOfRef = (id) => { const r = refById.get(id); if (r.record) return entries.find((x) => x.key === r.record).s.rel; return refs.find((x) => x.id === (r.alias || id)).s.rel; };
let composites = 0;
for (const [sk, list] of Object.entries(P.states)) {
  const scene = sk.replace('scene:', ''), planScene = B.scenes.find((s) => s.id === scene), planList = B.conditional.states[sk];
  const layers = new Map(); // plan id -> { rects, file, own }
  for (const s of list) if (s.region) { const pid = s.id.replace(/_r\d+$/, ''); const L = layers.get(pid) || { rects: [], at: s.at, ref: s.ref }; L.rects.push(s.region); layers.set(pid, L); }
  if (!layers.size) continue;
  const groups = (B.conditional.exclusive || {})[sk] || [], excl = (a, b) => groups.some((g) => g.includes(a) && g.includes(b));
  const nodes = new Set([...layers.values()].flatMap((l) => l.at));
  for (const node of nodes) {
    const here = [...layers.entries()].filter(([, l]) => l.at.includes(node)).map(([id, l]) => ({ id, ...l, plan: planList.find((x) => x.id === id) }));
    const frames = new Set([planScene.file]);
    for (const s of planScene.states || []) if (s.at.includes(node.split(':')[1])) frames.add(s.file);
    for (const s of list) if (!s.region && s.at.includes(node)) frames.add(fileOfRef(s.ref));
    const subsets = [];
    for (let m = 1; m < 1 << here.length; m++) { const sub = here.filter((_, i) => m & (1 << i)); if (sub.every((a, i) => sub.every((b, j) => i === j || !excl(a.id, b.id)))) subsets.push(sub); }
    for (const f of frames) {
      const F = ld(f);
      for (const sub of subsets) {
        composites++;
        const out = Uint32Array.from(F.px), top = new Int32Array(F.px.length).fill(-1);
        sub.forEach((l, li) => { const L = ld(fileOfRef(l.ref)); for (const [x, y, w, h] of l.rects) for (let yy = y; yy < y + h; yy++) for (let xx = x; xx < x + w; xx++) { out[yy * F.w + xx] = L.px[yy * F.w + xx]; top[yy * F.w + xx] = li; } });
        let bad = 0;
        for (let i = 0; i < out.length; i++) {
          // expected: the last layer in the subset whose own delta contains i, else the frame
          let exp = F.px[i];
          sub.forEach((l) => { const L = ld(fileOfRef(l.ref)), Pp = ld(l.plan.layer.parent), mk = l.plan.layer.mask ? ld(l.plan.layer.mask) : null;
            const own = l.plan.layer.wholeMask ? (mk.px[i] >>> 8) !== 0 : L.px[i] !== Pp.px[i] && (!mk || (mk.px[i] >>> 8) !== 0);
            if (own) exp = L.px[i]; });
          if (out[i] !== exp) bad++;
        }
        ok(bad === 0, sk + ' at ' + node + ' over ' + path.basename(f) + ' with [' + sub.map((l) => l.id).join(', ') + ']: ' + bad + ' pixels differ from the exact composite');
      }
    }
  }
}

// 6. Node map for review.
if (process.argv.includes('--write-map')) {
  const lines = [['node', 'mode', 'scene', 'default', 'canonical states (at this node)', 'conditional art (at this node, priority / draw order)', 'portrait / focus / ending'].join('\t')];
  for (const [nid, n] of Object.entries(chapter.nodes)) {
    const sc = art.scenes[n.scene], at = 'chapter-07:' + nid;
    const states = (sc.states || []).filter((s) => s.selection.at.includes(at)).map((s) => s.id + (s.selection.if ? ' ' + JSON.stringify(s.selection.if) : '')).join('; ');
    const cond = (P.states['scene:' + n.scene] || []).filter((s) => s.at.includes(at)).map((s) => s.id + (s.region ? '[' + s.region.join(',') + ']' : '') + (s.if ? ' ' + JSON.stringify(s.if) : '') + (s.beat ? ' beat "' + s.beat + '"' : '') + (s.until ? ' until "' + s.until + '"' : '')).join('; ');
    const extra = n.mode === 'dialogue' ? 'portrait ' + n.speaker + ':default' : n.mode === 'focus' ? 'focus ' + n.focus : n.endingArt ? 'ending ' + n.endingArt : '';
    lines.push([nid, n.mode, n.scene, sc.suggestedFilename, states, cond, extra].join('\t'));
  }
  fs.writeFileSync(R(MAP), lines.join('\n') + '\n');
  console.log('  wrote ' + MAP);
}
// 7. The hat left behind (FR62 and its owner-approved extension of 2026-12-31, docs/162). The fedora is caught by a card or
// with USE on the boathook from the inventory, each with a check of its own. Every one of them shows the left hat on both
// pictures (Lost Property, and the automobile approach beside it), with the same image at the same place, and nothing else does.
{
  const hat = 'ch7_brown_fedora', catches = [];
  for (const n of Object.values(chapter.nodes)) for (const c of [...(n.choices || []), ...Object.values(n.use || {}), ...Object.values(n.show || {})]) {
    if (c.check && JSON.stringify(c.pass?.effects ?? null).includes('"give":["' + hat + '"]')) catches.push(c.check.id);
  }
  const left = (list) => (list || []).filter((s) => s.if && s.if.lacks === hat);
  const wide = left(readJson(R('docs/final-release/FINAL_RELEASE_ART_162.json')).conditional.states['scene:transportation/auto_approach']);
  ok(catches.length === 3 && new Set(catches).size === 3, 'the fedora is caught by three checks, not ' + catches.join(', '));
  for (const [name, list] of [['lost_property', left(P.states['scene:transportation/lost_property'])], ['auto_approach', wide]]) {
    ok(JSON.stringify(list.map((s) => s.if.passed).sort()) === JSON.stringify([...catches].sort()), name + ': a left-hat state for each way of catching the fedora, and no other (has ' + list.map((s) => s.if.passed).join(', ') + ')');
    ok(new Set(list.map((s) => s.ref + '|' + JSON.stringify(s.region) + '|' + JSON.stringify(s.at))).size === 1, name + ': the same image, place and nodes whichever way it was caught');
    ok(list.every((s) => Object.keys(s.if).sort().join() === 'lacks,passed'), name + ': drawn only when it was caught and is no longer carried');
  }
}
console.log('Chapter 7 artwork QA: ' + pass + ' passed, ' + fail + ' failed (' + entries.length + ' records, ' + refs.length + ' conditional references, ' + pairs + ' state pairs sharing a node proved disjoint, ' + composites + ' region composites checked)');
process.exitCode = fail ? 1 : 0;
