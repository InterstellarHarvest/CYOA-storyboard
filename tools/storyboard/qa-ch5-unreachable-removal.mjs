#!/usr/bin/env node
// Chapter 5 unreachable-content removal and the ch5_rest_lens arrival-flag correction (docs/155 section 3; Nate's
// rulings 2026-12-04, game docs/109).
//
// Six choices and two text runs of story/chapters/chapter-05.draft.json could never be shown by any route. They were
// removed on the gameplay integration branch. This check is self-contained (it needs no git history):
//   1. reconstruction  re-inserting the removed elements recorded in docs/chapter-05/integration/
//                      CH5_UNREACHABLE_REMOVAL_155.json, at their recorded positions, rebuilds the pre-removal chapter
//                      byte for byte (its pinned SHA-256): the removal took exactly these eight elements, nothing else.
//   2. proof           on that reconstructed pre-removal chapter, each removed element is structurally unreachable, with
//                      every condition ignored except its own guard:
//                      - "entry sets the guard": the card needs notFlag F (or untried C); every edge into its node sets
//                        F truthy unconditionally (or is the check C itself), and nothing in the chapter ever sets F
//                        false or unsets it (a check is rolled once);
//                      - "no way back": the element needs flag F (or flagIs [F, v]); every place that sets F leads only
//                        to nodes from which its node can never be reached again (graph closure, conditions ignored),
//                        and its node's own arrival does not set F.
//   3. unchanged       the current chapter is the reconstructed one minus exactly those elements: every node, every other
//                      choice and run, every item, check and ending is identical.
// Exit 1 on any failure.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { beforeEditorial, EDITORIAL_RECORD } from '../sync/lib.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const CH = 'story/chapters/chapter-05.draft.json';
const MANIFEST = 'docs/chapter-05/integration/CH5_UNREACHABLE_REMOVAL_155.json';
const man = JSON.parse(fs.readFileSync(path.join(ROOT, MANIFEST), 'utf8'));
let fails = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { fails++; console.log('  x ' + m); } };
// The editorial revision (docs/162) sits on top of everything below and is undone first, byte for byte. Its own additions to
// this chapter are proved at the end.
const today = JSON.parse(fs.readFileSync(path.join(ROOT, CH), 'utf8')), ed = beforeEditorial(ROOT, CH);
ok(ed.problems.length === 0, ed.problems.join('; '));
const cur = JSON.parse(ed.raw);

// 0. Later corrections (the ch5_rest_lens arrival-flag move, also Nate's ruling 2026-12-04), undone first: the chapter
//    before them is exactly the post-removal chapter (its pinned SHA-256). Each correction is proved below.
const postRemoval = JSON.parse(JSON.stringify(cur));
(man.corrections || []).forEach((c) => { postRemoval.nodes[c.node] = c.before; });
// Chapter-metadata corrections (the final title For Your Protection, Nate 2026-12-05): each recorded field holds exactly
// its recorded value now, and is set back to its exact earlier value in place (key order kept) before the hashes below.
for (const c of man.chapterCorrections || []) {
  const keys = c.field.split('.'), last = keys.pop();
  const host = (o) => keys.reduce((x, k) => x && x[k], o);
  ok(host(cur) && host(cur)[last] === c.after, 'chapter ' + c.field + ' is exactly its recorded corrected value');
  if (host(postRemoval)) host(postRemoval)[last] = c.before;
}
// Chapter 5 -> 6 hand-offs (owner authorization 2026-12-09, docs/156): each surviving ending's one BEGIN AGAIN card became
// one CONTINUE into chapter-06 (the Chapter 4 -> 5 precedent, docs/155). Each holds exactly its recorded cards now and is
// set back to its exact earlier cards before the hashes below; nothing else in the node may differ (the hash proves it).
const handoffs = man.handoffCorrections || [];
for (const c of handoffs) {
  const n = cur.nodes[c.node];
  ok(n && JSON.stringify(n.choices) === JSON.stringify(c.after), c.node + ': the hand-off cards are exactly the recorded ones');
  ok(c.before.length === 1 && c.before[0].restart === true && c.before[0].kind === 'system' && c.before[0].text === 'BEGIN AGAIN', c.node + ': the replaced card was its one BEGIN AGAIN');
  ok(c.after.length === 1 && JSON.stringify(c.after[0]) === JSON.stringify({ id: 'continue_to_chapter_06_' + c.node, kind: 'continue', text: 'CONTINUE', chapter: 'chapter-06' }), c.node + ': the new card is one CONTINUE into chapter-06');
  ok(n && n.end === true && !n.deathPopup && n.effects && n.effects.set && n.effects.set.ch5_exit_route === c.route, c.node + ': a surviving ending that records ch5_exit_route=' + c.route);
  if (n) postRemoval.nodes[c.node].choices = c.before;
}
ok(handoffs.length === 0 || JSON.stringify(handoffs.map((c) => c.route).sort()) === JSON.stringify(['canal_towpath', 'dispatch_gate', 'service_pedestrian_gate', 'service_road']), 'the hand-offs are exactly the four surviving endings');
ok(crypto.createHash('sha256').update(JSON.stringify(postRemoval, null, 1) + '\n').digest('hex') === man.postRemoval.sha256, 'undoing the recorded corrections does not rebuild the post-removal chapter');
for (const c of man.corrections || []) {
  const now = cur.nodes[c.node], was = c.before, f = c.flag;
  const strip = (n) => { const x = JSON.parse(JSON.stringify(n)); delete x.effects; x.choices = x.choices.map((ch) => { const y = JSON.parse(JSON.stringify(ch)); const fx = Array.isArray(y.effects) ? y.effects : y.effects ? [y.effects] : [];
    fx.forEach((e) => { if (e.set) delete e.set[f]; }); y.effects = fx.filter((e) => Object.keys(e).some((k) => k !== 'set' || Object.keys(e.set).length)); if (!y.effects.length) delete y.effects; else if (y.effects.length === 1 && !Array.isArray(ch.effects)) y.effects = y.effects[0]; return y; }); return x; };
  ok(JSON.stringify(was.effects) === JSON.stringify({ set: { [f]: true } }) && now.effects === undefined, c.node + ': the arrival set only ' + f + ' and now sets nothing');
  ok(now.choices.length === was.choices.length && now.choices.every((ch) => JSON.stringify(ch.effects || {}).includes('"' + f + '":true')), c.node + ': every outgoing choice now sets ' + f + ' (downstream state unchanged)');
  ok(JSON.stringify(strip(now)) === JSON.stringify(strip(was)), c.node + ': nothing but the placement of ' + f + ' changed (words, conditions, destinations, other effects)');
  // The hand-off nodes are proved separately above (exactly their recorded cards changed).
  ok(Object.entries(cur.nodes).every(([id, n]) => id === c.node || handoffs.some((h) => h.node === id) || JSON.stringify(n) === JSON.stringify(postRemoval.nodes[id])), c.node + ': no other node changed');
}

// 1. Reconstruction --------------------------------------------------------------------------------------------
const pre = JSON.parse(JSON.stringify(postRemoval));
// Re-insert in ascending original index per list so each lands where it was.
const byList = {};
man.removed.forEach((r) => { (byList[r.node + '|' + r.list] = byList[r.node + '|' + r.list] || []).push(r); });
Object.values(byList).forEach((rs) => rs.sort((a, b) => a.index - b.index).forEach((r) => pre.nodes[r.node][r.list].splice(r.index, 0, r.element)));
const preText = JSON.stringify(pre, null, 1) + '\n';
ok(crypto.createHash('sha256').update(preText).digest('hex') === man.preRemoval.sha256, 'reconstruction does not rebuild the pre-removal chapter ' + man.preRemoval.sha256.slice(0, 12));
ok(man.removed.length === 8 && man.removed.filter((r) => r.list === 'choices').length === 6 && man.removed.filter((r) => r.list === 'text').length === 2, 'exactly six choices and two text runs removed');

// 2. Proof on the pre-removal chapter --------------------------------------------------------------------------
const N = pre.nodes;
const fxList = (fx) => (Array.isArray(fx) ? fx : fx ? [fx] : []);
// Every edge: { from, entry, to, effects (entry + outcome), check }.
const edges = [];
for (const [id, n] of Object.entries(N)) {
  const add = (e, label) => {
    const outs = e.check ? ['pass', 'fail'].map((k) => e[k]).filter(Boolean) : [e];
    outs.forEach((o) => { const to = o.to || e.to; if (to) edges.push({ from: id, entry: label, to, effects: fxList(e.effects).concat(o === e ? [] : fxList(o.effects)), check: e.check && e.check.id }); });
  };
  (n.choices || []).forEach((c) => add(c, c.id));
  ['show', 'use'].forEach((v) => Object.entries(n[v] || {}).forEach(([it, e]) => add(e, v + ':' + it)));
}
const setsTruthy = (fxs, f) => fxs.some((e) => !e.if && e.set && Object.prototype.hasOwnProperty.call(e.set, f) && !!e.set[f]);
const setsAnyhow = (fxs, f) => fxs.some((e) => e.set && Object.prototype.hasOwnProperty.call(e.set, f));
const everSetsFalsy = (f) => Object.values(N).some((n) => JSON.stringify(n).match(new RegExp('"' + f + '":(false|null|0|"")')));
const closure = (starts) => {
  const seen = new Set(starts), q = [...starts];
  while (q.length) { const x = q.pop(); edges.filter((e) => e.from === x).forEach((e) => { if (!seen.has(e.to)) { seen.add(e.to); q.push(e.to); } }); }
  return seen;
};
for (const r of man.removed) {
  const where = r.node + ' ' + (r.list === 'choices' ? r.element.id : 'run ' + r.index);
  const g = r.element.if || {};
  if (r.proof === 'entry-sets-guard') {
    const into = edges.filter((e) => e.to === r.node);
    ok(into.length > 0, where + ': has ways in');
    if (g.notFlag) {
      ok(into.every((e) => setsTruthy(e.effects, g.notFlag)), where + ': some way in does not set ' + g.notFlag);
      ok(!everSetsFalsy(g.notFlag) && !setsAnyhow(fxList(N[r.node].effects), g.notFlag), where + ': ' + g.notFlag + ' can be unset');
    } else if (g.untried) {
      ok(into.every((e) => e.check === g.untried), where + ': some way in does not roll ' + g.untried);
    } else ok(false, where + ': no notFlag / untried guard');
  } else if (r.proof === 'no-way-back') {
    const f = g.flag || (g.flagIs && g.flagIs[0]);
    ok(!!f, where + ': no positive flag guard');
    const setterEdges = edges.filter((e) => setsAnyhow(e.effects, f) && fxList(e.effects).some((x) => x.set && x.set[f]));
    const setterNodes = Object.entries(N).filter(([, n]) => fxList(n.effects).some((x) => x.set && x.set[f])).map(([id]) => id);
    ok(setterEdges.length + setterNodes.length > 0, where + ': ' + f + ' is never set');
    ok(!setterNodes.includes(r.node), where + ': its own arrival sets ' + f);
    const reach = closure(setterEdges.map((e) => e.to).concat(setterNodes));
    ok(!reach.has(r.node), where + ': ' + r.node + ' is reachable again after ' + f + ' is set');
  } else ok(false, where + ': unknown proof ' + r.proof);
}

// 3. Nothing else changed --------------------------------------------------------------------------------------
const strip = (ch) => { const c = JSON.parse(JSON.stringify(ch)); man.removed.forEach((r) => { c.nodes[r.node][r.list] = c.nodes[r.node][r.list].filter((x) => JSON.stringify(x) !== JSON.stringify(r.element)); }); return c; };
ok(JSON.stringify(strip(pre)) === JSON.stringify(postRemoval), 'the post-removal chapter is not exactly the pre-removal chapter minus the eight elements');
ok(Object.keys(cur.nodes).length === 181, '181 nodes');
// Player choice cards: not BEGIN AGAIN (restart) and not the Chapter 5 -> 6 hand-off CONTINUE that replaced four of them (docs/156).
const cards = Object.values(cur.nodes).reduce((a, n) => a + (n.choices || []).filter((c) => !c.restart && !c.chapter).length, 0);
ok(cards === man.choicesAfter && man.choicesAfter === 294, 'player choice cards ' + cards + ', expected 294');
// The editorial revision: the same nodes, no removed card or run back, and exactly two more cards, the FR26 return to the bin.
if (fs.existsSync(path.join(ROOT, EDITORIAL_RECORD))) {
  const idOf = (ch) => Object.entries(ch.nodes).flatMap(([id, n]) => (n.choices || []).map((c) => id + '/' + c.id)), was = idOf(cur), now = idOf(today);
  ok(JSON.stringify(Object.keys(today.nodes)) === JSON.stringify(Object.keys(cur.nodes)), 'the editorial revision keeps the 181 nodes');
  ok(was.every((x) => now.includes(x)) && JSON.stringify(now.filter((x) => !was.includes(x)).sort()) === JSON.stringify(['ch5_gate_approach/examine_bin_first', 'ch5_gate_post/examine_bin_first']), 'the editorial revision adds exactly the two return-to-the-bin cards');
  ok(man.removed.every((r) => !(today.nodes[r.node][r.list] || []).some((x) => JSON.stringify(x) === JSON.stringify(r.element))), 'no removed card or run is back');
}
console.log('Chapter 5 unreachable-content removal: ' + (fails ? 'FAIL' : 'PASS') + ' (' + oks + ' checks, ' + fails + ' failed; 6 choices + 2 runs, each structurally unreachable; nothing else changed)');
process.exitCode = fails ? 1 : 0;
