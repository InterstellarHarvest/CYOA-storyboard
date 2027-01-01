#!/usr/bin/env node
// Whole-chapter route and state audit for the assembled Chapter 5 review candidate.
//
//   node tools/storyboard/qa-ch5-chapter.mjs           full audit, exit 1 on any failure
//   node tools/storyboard/qa-ch5-chapter.mjs --json    machine-readable summary
//
// What it proves, from the committed files alone (dependency-free):
//   structure   every node / choice / USE / SHOW destination resolves; every node is graph-reachable;
//               only runtime or declared storyboard-only fields; text runs carry a role key
//   baseline    the four nonfatal terminal entries, twelve fatal presentations and twenty-one hidden-d6
//               check families of docs/chapter-05/WHOLE_NARRATIVE_COVERAGE_AND_EXIT_AUDIT_69.md
//               (tools/storyboard/qa-fixtures/ch5-acceptance.json), thresholds and +1 variants
//   states      exhaustive exploration of every reachable state from each incoming-state profile, using
//               the game's rule semantics (conditions, ordered conditional effects, check-before-effects,
//               one-shot checks, `once`, SHOW only in dialogue): no nonterminal dead end, no duplicate or
//               restored item, single roll per check, every raw d6 value, preserved earlier state, exact
//               consumption, parcel and paper rules, terminal provenance
//   scenarios   scripted itemless routes and targeted fixtures for the handoff's state rules
//   records     the 51 earlier Chapter 5 records are byte-identical to their preservation manifest
//   registry    manifest / layout / items / artwork registration of Chapter 5; death export unchanged
// This audits the storyboard JSON with a faithful port of the rule semantics, not the private game build.
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
const manifest = J('story/storyboard-manifest.json');
const entry = manifest.chapters.find((c) => c.id === 'chapter-05');
const chapter = entry ? J('story/' + entry.file) : J('story/chapters/chapter-05.draft.json');
const items = J('story/' + manifest.items);
const art = J('story/' + manifest.artwork);
const contract = J('story/sync-contract.json');
const accept = J('tools/storyboard/qa-fixtures/ch5-acceptance.json');
const N = chapter.nodes;

let passed = 0;
const failures = [];
const summary = {};
function ok(cond, msg) { if (cond) passed++; else failures.push(msg); return !!cond; }
function fail(msg) { failures.push(msg); }

// ---------------------------------------------------------------------------------------------
// Rule semantics (port of out-of-order game/js/rules.js holds/test/applyEffects/choiceOpen/openEntry)
const COND = new Set(['flag', 'notFlag', 'flagIs', 'has', 'lacks', 'item', 'itemNot', 'passed', 'failed', 'untried']);
function holds(c, s) {
  if (!c) return true;
  return Object.keys(c).every((k) => {
    const v = c[k];
    switch (k) {
      case 'flag': return !!s.flags[v];
      case 'notFlag': return !s.flags[v];
      case 'flagIs': return s.flags[v[0]] === v[1];
      case 'has': return s.inv.includes(v);
      case 'lacks': return !s.inv.includes(v);
      case 'item': return (s.marks[v[0]] || []).includes(v[1]);
      case 'itemNot': return !(s.marks[v[0]] || []).includes(v[1]);
      case 'passed': return s.checks[v] === true;
      case 'failed': return s.checks[v] === false;
      case 'untried': return !(v in s.checks);
      default: throw new Error('unknown condition ' + k);
    }
  });
}
// Effects return the items given and taken so the audit can watch every change.
function applyFx(fx, s, log) {
  if (!fx) return;
  for (const e of Array.isArray(fx) ? fx : [fx]) {
    if (!holds(e.if, s)) continue;
    for (const k of Object.keys(e)) {
      if (k === 'if' || k === 'objective') continue;
      const v = e[k];
      if (k === 'set') for (const f of Object.keys(v)) { log.sets.push([f, v[f]]); s.flags[f] = v[f]; }
      else if (k === 'give') for (const id of v) { log.gives.push([id, s.inv.includes(id)]); if (!s.inv.includes(id)) s.inv.push(id); }
      else if (k === 'take') for (const id of v) { log.takes.push([id, s.inv.includes(id)]); s.inv = s.inv.filter((x) => x !== id); }
      else if (k === 'mark') for (const [id, m] of v) { const l = s.marks[id] || (s.marks[id] = []); if (!l.includes(m)) l.push(m); }
      else throw new Error('unknown effect ' + k);
    }
  }
}
const clone = (s) => ({ node: s.node, flags: { ...s.flags }, inv: [...s.inv], marks: Object.fromEntries(Object.entries(s.marks).map(([k, v]) => [k, [...v]])), checks: { ...s.checks }, taken: [...s.taken], gone: [...s.gone], bonusSeen: s.bonusSeen });
// State equivalence (exact for future behaviour): at node n only the flags, check results and `once`
// records that can still be read from n onward (backward liveness over the graph) are part of the key.
// Everything else in the state is write-only from here, so two states that agree on the projection
// have identical futures. Inventory, marks and consumed items are always kept.
let LIVE = null;
function key(s) {
  const L = LIVE.get(s.node);
  const f = Object.keys(s.flags).filter((k) => L.flags.has(k)).sort().map((k) => k + '=' + JSON.stringify(s.flags[k])).join(',');
  const m = Object.keys(s.marks).sort().map((k) => k + ':' + [...s.marks[k]].sort().join('+')).join(',');
  const c = Object.keys(s.checks).filter((k) => L.checks.has(k)).sort().map((k) => k + (s.checks[k] ? '1' : '0')).join(',');
  const t = s.taken.filter((k) => L.nodes.has(k.split(':')[0])).sort().join(',');
  return crypto.createHash('md5').update([s.node, f, [...s.inv].sort().join(','), m, c, t, [...s.gone].sort().join(',')].join('|')).digest('base64');
}
function computeLive() {
  const ALWAYS = ['ch5_exit_route', 'ch5_exit_approach'];
  const use = new Map();
  const condFlags = (c, out) => { if (!c) return; for (const [k, v] of Object.entries(c)) { if (k === 'flag' || k === 'notFlag') out.flags.add(v); else if (k === 'flagIs') out.flags.add(v[0]); else if (k === 'passed' || k === 'failed' || k === 'untried') out.checks.add(v); } };
  const fxFlags = (fx, out) => { if (fx) for (const e of Array.isArray(fx) ? fx : [fx]) condFlags(e.if, out); };
  const textFlags = (t, out) => { if (Array.isArray(t)) for (const r of t) if (r && typeof r === 'object') { condFlags(r.if, out); if (r.text) textFlags(r.text, out); } };
  for (const [id, n] of Object.entries(N)) {
    const u = { flags: new Set(ALWAYS), checks: new Set(), nodes: new Set([id]) };
    textFlags(n.text, u); fxFlags(n.effects, u);
    const all = [...(n.choices || []), ...['use', 'show'].flatMap((v) => Object.values(n[v] || {}))];
    for (const c of all) {
      condFlags(c.if, u); fxFlags(c.effects, u);
      if (c.check) { u.checks.add(c.check.id); for (const m of c.check.mods || []) condFlags(m.if, u); fxFlags(c.pass.effects, u); fxFlags(c.fail.effects, u); }
    }
    // item descriptions read flags whenever the item is inspected
    use.set(id, u);
  }
  const itemFlags = { flags: new Set(), checks: new Set() };
  for (const it of Object.values(items)) textFlags(it.description, itemFlags);
  const live = new Map([...use].map(([id, u]) => [id, { flags: new Set([...u.flags, ...itemFlags.flags]), checks: new Set(u.checks), nodes: new Set(u.nodes) }]));
  for (const id of launchIds) for (const l of live.values()) l.checks.add(id);
  let changed = true;
  while (changed) {
    changed = false;
    for (const [id, l] of live) for (const t of edges.get(id) || []) {
      const o = live.get(t);
      for (const k of ['flags', 'checks', 'nodes']) for (const x of o[k]) if (!l[k].has(x)) { l[k].add(x); changed = true; }
    }
  }
  return live;
}
function choiceOpen(c, s) {
  if (!holds(c.if, s)) return false;
  if (c.once && s.taken.includes(s.node + ':' + c.id)) return false;
  if (c.check && c.check.id in s.checks) return false;
  if (c.back) return false;
  return true;
}
function entriesOpen(n, s) {
  const out = [];
  for (const verb of ['use', 'show']) {
    if (verb === 'show' && n.mode !== 'dialogue') continue;
    for (const [id, e] of Object.entries(n[verb] || {})) {
      if (!s.inv.includes(id) || !holds(e.if, s)) continue;
      if (e.once && s.taken.includes(s.node + ':' + verb + ':' + id)) continue;
      if (e.check && e.check.id in s.checks) continue;
      out.push({ ...e, id: verb + ':' + id, verb, item: id });
    }
  }
  return out;
}
function bonus(check, s) {
  let sum = 0;
  for (const m of check.mods || []) if (holds(m.if, s)) sum += m.add;
  return check.cap ? Math.max(-check.cap, Math.min(check.cap, sum)) : sum;
}
const passes = (check, raw, b) => raw > (check.fumble || 0) && raw + b >= check.need;
// One committed step. Returns [{ state, log, outcome }] (two for a check whose roll can go either way).
function step(s0, c) {
  const outs = [];
  const commit = (ok) => {
    const s = clone(s0), log = { sets: [], gives: [], takes: [], from: s0.node, choice: c.id, check: c.check ? c.check.id : null, ok };
    if (c.once) s.taken.push(s0.node + ':' + c.id);
    applyFx(c.effects, s, log);
    let dest = c.to;
    if (c.check) {
      s.checks[c.check.id] = ok;
      const o = ok ? c.pass : c.fail;
      applyFx(o.effects, s, log);
      dest = o.to;
    }
    if (c.restart || c.chapter) return null; // BEGIN AGAIN, or the hand-off into Chapter 6 (docs/156): leaves this chapter
    for (const [id] of log.takes) if (!s.gone.includes(id)) s.gone.push(id);
    s.node = dest;
    const n = N[dest];
    if (!n) { fail('destination missing: ' + s0.node + ' ' + c.id + ' -> ' + dest); return null; }
    applyFx(n.effects, s, log);
    for (const [id] of log.takes) if (!s.gone.includes(id)) s.gone.push(id);
    return { state: s, log };
  };
  if (!c.check) { const r = commit(null); if (r) outs.push(r); return outs; }
  const b = bonus(c.check, s0);
  const raws = [1, 2, 3, 4, 5, 6].map((raw) => passes(c.check, raw, b));
  rawSeen(c.check.id, b, raws);
  if (raws.some((x) => x)) { const r = commit(true); if (r) outs.push(r); }
  if (raws.some((x) => !x)) { const r = commit(false); if (r) outs.push(r); }
  return outs;
}
const rawTable = new Map();
function rawSeen(id, b, raws) {
  const t = rawTable.get(id) || new Map();
  t.set(b, raws);
  rawTable.set(id, t);
}

// ---------------------------------------------------------------------------------------------
// 1. Structure
const allowed = (lvl) => new Set([...(contract.runtimeFields[lvl] || []), ...(contract.storyboardOnlyFields[lvl] || [])]);
const nodeF = allowed('node'), choiceF = allowed('choice'), entryF = allowed('entry');
ok(N[chapter.start], 'start node exists: ' + chapter.start);
// docs/155 (game docs/109): the gameplay integration consumes Chapter 5, as Chapter 4 (docs/154). notForGameplay is stated
// explicitly and is false; the chapter's narrative, checks and art are otherwise unchanged (the rest of this audit).
ok(chapter.development && chapter.development.notForGameplay === false, 'Chapter 5 is consumed by the gameplay integration (notForGameplay stated false, docs/155)');
const ROLE = ['say', 'act', 'desc', 'think'];
function checkText(where, t) {
  if (typeof t === 'string') return ok(t.trim().length > 0, where + ': empty text');
  if (!Array.isArray(t) || !t.length) return fail(where + ': text must be a string or a non-empty list');
  const variants = t.every((r) => r && typeof r === 'object' && 'text' in r);
  if (variants) return t.forEach((v, i) => { if (v.if) Object.keys(v.if).forEach((k) => ok(COND.has(k), where + ' variant ' + i + ': unknown condition ' + k)); checkText(where + ' variant ' + i, v.text); });
  t.forEach((r, i) => {
    if (typeof r === 'string') return;
    ok(r && ROLE.some((k) => k in r), where + ' run ' + i + ': a run object needs say/act/desc/think (a {if,text} run inside a run list is not renderable)');
    if (r && r.if) Object.keys(r.if).forEach((k) => ok(COND.has(k), where + ' run ' + i + ': unknown condition ' + k));
  });
}
function checkCond(where, c) {
  if (!c) return;
  for (const [k, v] of Object.entries(c)) {
    ok(COND.has(k), where + ': unknown condition ' + k);
    if (k === 'item' || k === 'itemNot') ok(Array.isArray(v) && v.length === 2, where + ': ' + k + ' needs [item, mark]');
    if (k === 'flagIs') ok(Array.isArray(v) && v.length === 2, where + ': flagIs needs [flag, value]');
    const it = k === 'has' || k === 'lacks' ? v : k === 'item' || k === 'itemNot' ? v[0] : null;
    if (it) ok(items[it], where + ': unknown item ' + it);
  }
}
function checkFx(where, fx) {
  if (!fx) return;
  for (const e of Array.isArray(fx) ? fx : [fx]) {
    checkCond(where + ' effect if', e.if);
    for (const k of Object.keys(e)) ok(['if', 'set', 'give', 'take', 'mark', 'objective'].includes(k), where + ': unknown effect ' + k);
    for (const id of [...(e.give || []), ...(e.take || [])]) ok(items[id], where + ': unknown item ' + id);
    for (const f of Object.keys(e.set || {})) ok(/^ch5_/.test(f), where + ': Chapter 5 writes only ch5_ flags (earlier state is never overwritten): ' + f);
  }
}
const edges = new Map();
const checkIds = new Map();
for (const [id, n] of Object.entries(N)) {
  for (const k of Object.keys(n)) ok(nodeF.has(k), id + ': field ' + k + ' is not runtime or storyboard-only');
  ok(['narrative', 'dialogue', 'focus'].includes(n.mode), id + ': mode');
  ok(typeof n.scene === 'string' && /^security_park\//.test(n.scene), id + ': scene under security_park/');
  if (n.mode === 'dialogue') ok(n.speaker && n.pose, id + ': dialogue needs speaker and pose');
  checkText(id, n.text);
  checkFx(id, n.effects);
  const out = [];
  (n.choices || []).forEach((c, i) => {
    const w = id + ' choice ' + (c.id || '#' + i);
    for (const k of Object.keys(c)) ok(choiceF.has(k), w + ': field ' + k);
    ok(c.id && c.kind && c.text, w + ': id/kind/text');
    ok(['action', 'spoken', 'continue', 'system'].includes(c.kind), w + ': kind');
    checkCond(w, c.if); checkFx(w, c.effects);
    if (c.check) {
      ok(c.pass && c.fail, w + ': check needs pass and fail');
      ok(c.check.sides === 6, w + ': d6');
      if (checkIds.has(c.check.id)) fail('check id used twice: ' + c.check.id + ' (' + checkIds.get(c.check.id) + ', ' + w + ')');
      checkIds.set(c.check.id, w);
      for (const side of ['pass', 'fail']) { checkFx(w + ' ' + side, c[side] && c[side].effects); if (c[side]) out.push(c[side].to); }
    } else if (c.to) out.push(c.to);
    else ok(c.restart || (c.chapter === 'chapter-06' && c.kind === 'continue'), w + ': a choice without a check needs to, restart or the Chapter 6 hand-off');
    if (c.if && (c.if.has || c.if.item)) ok(c.missingReason || c.displayGroup, w + ': item-gated action needs missingReason (REQUIRES / NOT IN INVENTORY)');
  });
  for (const verb of ['use', 'show']) for (const [it, e] of Object.entries(n[verb] || {})) {
    const w = id + ' ' + verb + ' ' + it;
    ok(items[it], w + ': unknown item');
    for (const k of Object.keys(e)) ok(entryF.has(k), w + ': field ' + k);
    if (verb === 'show') ok(n.mode === 'dialogue', w + ': SHOW needs a dialogue node');
    checkCond(w, e.if); checkFx(w, e.effects);
    if (e.check) { if (checkIds.has(e.check.id)) fail('check id used twice: ' + e.check.id); checkIds.set(e.check.id, w); out.push(e.pass.to, e.fail.to); }
    else out.push(e.to);
  }
  for (const t of out) ok(t && N[t], id + ': destination ' + t + ' exists');
  edges.set(id, out.filter((t) => N[t]));
  // docs/156: a fatal ending offers only BEGIN AGAIN; a surviving ending offers only the CONTINUE into Chapter 6 (checked below).
  if (n.end) ok(!out.length && (n.choices || []).every((c) => (n.deathPopup ? c.restart : c.chapter === 'chapter-06')), id + ': a fatal ending offers only BEGIN AGAIN, a surviving one only the Chapter 6 hand-off');
  else ok(out.length > 0, id + ': nonterminal node has a destination');
}
const seen = new Set([chapter.start]);
const queue = [chapter.start];
while (queue.length) for (const t of edges.get(queue.shift()) || []) if (!seen.has(t)) { seen.add(t); queue.push(t); }
const unreachable = Object.keys(N).filter((id) => !seen.has(id));
ok(!unreachable.length, 'every node graph-reachable; unreachable: ' + unreachable.join(', '));
const text = (n) => JSON.stringify(n.text);
for (const [id, n] of Object.entries(N)) ok(!/TO BE CONTINUED|DRAFT REVIEW STOP|PLACEHOLDER|TODO/i.test(text(n)), id + ': editorial placeholder text');

// ---------------------------------------------------------------------------------------------
// 2. Baseline (audit 69)
const deaths = Object.entries(N).filter(([, n]) => n.deathPopup);
const exits = Object.entries(N).filter(([, n]) => n.end && !n.deathPopup);
summary.nodes = Object.keys(N).length;
summary.choices = Object.values(N).reduce((a, n) => a + (n.choices || []).filter((c) => !c.restart && !c.chapter).length, 0);
summary.useShowEntries = Object.values(N).reduce((a, n) => a + Object.keys(n.use || {}).length + Object.keys(n.show || {}).length, 0);
summary.fatalNodes = deaths.length;
summary.nonfatalTerminalNodes = exits.length;
const titles = deaths.map(([, n]) => n.deathPopup.title).sort();
ok(JSON.stringify(titles) === JSON.stringify([...accept.deaths.map((d) => d.title)].sort()), 'twelve distinct fatal presentations match audit 69: ' + titles.join(' · '));
for (const d of accept.deaths) {
  const hit = deaths.find(([, n]) => n.deathPopup.title === d.title);
  if (!ok(hit, 'fatal presentation present: ' + d.title)) continue;
  const [id, n] = hit;
  ok(n.endingArt && n.endingArt === n.deathPopup.artRef, id + ': endingArt equals deathPopup.artRef');
  ok(n.deathPopup.description && n.deathPopup.status === 'owner-approved' && n.deathPopup.id, id + ': popup id/description/status');
  ok(art.deathScreens && art.deathScreens[n.endingArt], id + ': death art brief registered ' + n.endingArt);
  const into = [...edges.entries()].filter(([, t]) => t.includes(id)).length;
  ok(into >= 1, id + ': reachable fatal');
}
// certain deaths have no check on the committing card; checked deaths only via checks
const incoming = (id) => Object.entries(N).flatMap(([nid, n]) => [
  ...(n.choices || []).flatMap((c) => c.check ? [c.pass.to === id && { nid, c, side: 'pass' }, c.fail.to === id && { nid, c, side: 'fail' }] : [c.to === id && { nid, c }]),
  ...['use', 'show'].flatMap((v) => Object.entries(n[v] || {}).flatMap(([it, e]) => e.check ? [e.fail.to === id && { nid, c: e, side: 'fail' }, e.pass.to === id && { nid, c: e, side: 'pass' }] : [e.to === id && { nid, c: e }]))
].filter(Boolean));
for (const d of accept.deaths) {
  const hit = deaths.find(([, n]) => n.deathPopup.title === d.title); if (!hit) continue;
  const inc = incoming(hit[0]);
  if (d.certain) ok(inc.length && inc.every((x) => !x.c.check), d.title + ': certain death, no d6/risk marker on its committing card');
  else ok(inc.length && inc.every((x) => x.c.check && x.side === 'fail'), d.title + ': reached only by a failed check');
}
const exitRoutes = new Map();
for (const [id, n] of exits) {
  const fx = (Array.isArray(n.effects) ? n.effects : [n.effects || {}]);
  const r = fx.map((e) => e.set && e.set.ch5_exit_route).find(Boolean);
  ok(r, id + ': nonfatal ending records ch5_exit_route');
  ok(!/END CHAPTER|CHAPTER \d COMPLETE/.test(text(n)), id + ': nonfatal ending carries no chapter label (docs/162, FR27)');
  // docs/156 (owner authorization 2026-12-09; the Chapter 4 -> 5 precedent, docs/155): exactly one CONTINUE into chapter-06.
  ok(JSON.stringify(n.choices) === JSON.stringify([{ id: 'continue_to_chapter_06_' + id, kind: 'continue', text: 'CONTINUE', chapter: 'chapter-06' }]), id + ': hands off to Chapter 6 with exactly one CONTINUE');
  exitRoutes.set(r, [...(exitRoutes.get(r) || []), id]);
}
ok(JSON.stringify([...exitRoutes.keys()].sort()) === JSON.stringify([...accept.exits].sort()), 'four nonfatal terminal entries: ' + [...exitRoutes.keys()].sort().join(', '));
summary.exitEntries = Object.fromEntries(exitRoutes);
// checks
const familyOf = new Map();
for (const f of accept.families) for (const v of f.variants) familyOf.set(v.id, { f, v });
for (const [cid, where] of checkIds) ok(familyOf.has(cid), 'check ' + cid + ' (' + where + ') belongs to an audit-69 family');
for (const f of accept.families) for (const v of f.variants) {
  const w = checkIds.get(v.id);
  if (!ok(w, f.family + ': check ' + v.id + ' authored')) continue;
  const [nid] = w.split(' ');
  const n = N[nid];
  const c = [...(n.choices || []), ...['use', 'show'].flatMap((x) => Object.values(n[x] || {}))].find((x) => x.check && x.check.id === v.id);
  ok(c.check.need === f.need, v.id + ': base threshold ' + f.need + ' (audit 69), found ' + c.check.need);
  const maxAdd = (c.check.mods || []).reduce((a, m) => a + (m.add > 0 ? m.add : 0), 0);
  ok(maxAdd === (v.bonus || 0), v.id + ': explicit bonus +' + (v.bonus || 0) + ', found +' + maxAdd);
  ok(!c.check.certain, v.id + ': not marked certain');
  if (f.failDeath) ok(N[c.fail.to] && N[c.fail.to].deathPopup && N[c.fail.to].deathPopup.title === f.failDeath, v.id + ': failure is ' + f.failDeath);
  else ok(N[c.fail.to] && !N[c.fail.to].deathPopup, v.id + ': failure is nonfatal');
  ok(N[c.pass.to] && !N[c.pass.to].deathPopup, v.id + ': success is not fatal');
}
summary.checkFamilies = accept.families.length;
summary.checkIds = checkIds.size;

// ---------------------------------------------------------------------------------------------
// 3. State exploration
const sentinel = { qa_prior_sentinel: 'untouched' };
const LIMIT = 4_000_000;
const coverage = { nodes: new Set(), exits: new Map(), deaths: new Set(), checks: new Map() };
const consumable = new Set(accept.consumable);
const launchIds = (accept.families.find((f) => f.family === accept.launchFamily) || { variants: [] }).variants.map((v) => v.id);
function explore(profile) {
  const s0 = { node: chapter.start, flags: { ...sentinel, ...profile.flags }, inv: [...profile.inv], marks: JSON.parse(JSON.stringify(profile.marks || {})), checks: {}, taken: [], gone: [], bonusSeen: null };
  const startLog = { sets: [], gives: [], takes: [] };
  applyFx(N[chapter.start].effects, s0, startLog);
  const incomingInv = new Set(profile.inv);
  const visited = new Set([key(s0)]);
  const stack = [s0];
  let states = 0;
  while (stack.length) {
    const s = stack.pop();
    states++;
    if (states > LIMIT) { fail(profile.name + ': state space exceeds ' + LIMIT); break; }
    const n = N[s.node];
    coverage.nodes.add(s.node);
    // invariants on every state
    for (const [f, v] of Object.entries(profile.flags)) if (s.flags[f] !== v) { fail(profile.name + ': earlier flag ' + f + ' changed at ' + s.node); break; }
    for (const f of accept.families) if (f.variants.filter((v) => v.id in s.checks).length > 1) fail(profile.name + ': two variants of ' + f.family + ' rolled in one run at ' + s.node);
    if (s.flags.qa_prior_sentinel !== 'untouched') fail(profile.name + ': unrelated sentinel state changed at ' + s.node);
    if (n.end) {
      if (n.deathPopup) coverage.deaths.add(n.deathPopup.title);
      else {
        const r = s.flags.ch5_exit_route;
        const cov = coverage.exits.get(r) || new Set(); cov.add(profile.name + (s.flags.ch5_exit_approach ? ':' + s.flags.ch5_exit_approach : '')); coverage.exits.set(r, cov);
        // every incoming item is still held unless an approved consumption removed it
        for (const it of incomingInv) if (!s.inv.includes(it) && !consumable.has(it)) fail(profile.name + ': incoming ' + it + ' lost without an approved consumption, at ' + s.node);
        for (const it of s.inv) if (!incomingInv.has(it) && !accept.ch5Gains.includes(it) && !(profile.deposited || []).includes(it)) fail(profile.name + ': unexplained item ' + it + ' at ' + s.node);
        if (r === 'service_road') {
          ok(['launched', 'walked'].includes(s.flags.ch5_exit_approach), profile.name + ': service road keeps launch/walk provenance');
          if (s.flags.ch5_exit_approach === 'walked') ok(!launchIds.some((id) => id in s.checks), profile.name + ': walked departure has no launch result');
          if (s.flags.ch5_exit_approach === 'launched') ok(launchIds.some((id) => s.checks[id] === true), profile.name + ': launched departure passed the launch check');
        }
      }
      continue;
    }
    const opts = [...(n.choices || []).filter((c) => choiceOpen(c, s)), ...entriesOpen(n, s)];
    if (!opts.length) { fail(profile.name + ': dead end (no open choice) at ' + s.node + ' inv=' + s.inv.join('+')); continue; }
    if (!(n.choices || []).some((c) => choiceOpen(c, s))) fail(profile.name + ': only item entries open (no card) at ' + s.node);
    for (const c of opts) {
      if (c.check) { const cv = coverage.checks.get(c.check.id) || new Set(); cv.add(bonus(c.check, s)); coverage.checks.set(c.check.id, cv); }
      for (const r of step(s, c)) {
        const t = r.state, log = r.log;
        for (const [id, had] of log.gives) {
          if (had) fail(profile.name + ': give of an already-held ' + id + ' at ' + log.from + ' ' + log.choice);
          const recovery = (accept.placedAndRecovered || []).find((r) => r.item === id && r.recoveredAt === log.from + ' ' + log.choice);
          if (s.gone.includes(id) && !recovery) fail(profile.name + ': ' + id + ' restored after consumption at ' + log.from + ' ' + log.choice);
          if (recovery && !s.gone.includes(id)) fail(profile.name + ': ' + id + ' recovered without having been placed (' + log.from + ')');
          if ((profile.priorGone || []).includes(id)) fail(profile.name + ': ' + id + ' consumed in an earlier chapter reappears at ' + log.from + ' ' + log.choice);
          if (!accept.ch5Gains.includes(id) && !accept.parcelItems.includes(id)) fail(profile.name + ': unapproved item grant ' + id + ' at ' + log.from);
        }
        for (const [id, had] of log.takes) if (!had && !accept.takeIfHeld.includes(id)) fail(profile.name + ': take of an item not held ' + id + ' at ' + log.from + ' ' + log.choice);
        for (const r of accept.placedAndRecovered || []) if (r.recoveredAt === log.from + ' ' + log.choice) t.gone = t.gone.filter((x) => x !== r.item);
        const k = key(t);
        if (!visited.has(k)) { visited.add(k); stack.push(t); }
      }
    }
  }
  return states;
}
LIVE = computeLive();
summary.profiles = {};
for (const p of accept.profiles) summary.profiles[p.name] = explore(p);
const unvisited = Object.keys(N).filter((id) => !coverage.nodes.has(id));
ok(!unvisited.length, 'every node is reached in some explored state; never reached: ' + unvisited.join(', '));
for (const d of accept.deaths) ok(coverage.deaths.has(d.title), 'state exploration reaches ' + d.title);
for (const e of accept.exits) ok(coverage.exits.has(e), 'state exploration reaches exit ' + e);
for (const f of accept.families) for (const v of f.variants) {
  const t = rawTable.get(v.id);
  if (!ok(t, v.id + ': check reached in state exploration')) continue;
  for (const [b, raws] of t) raws.forEach((p, i) => ok(p === (i + 1 + b >= f.need), v.id + ' raw ' + (i + 1) + ' bonus ' + b + ': outcome'));
  ok([...t.keys()].includes(v.bonus || 0), v.id + ': reached with its explicit bonus +' + (v.bonus || 0));
}
summary.exitsByProfile = Object.fromEntries([...coverage.exits].map(([k, v]) => [k, v.size]));

// ---------------------------------------------------------------------------------------------
// 4. Scenarios (scripted routes; forced check outcomes)
function run(profile, script) {
  let s = { node: chapter.start, flags: { ...sentinel, ...profile.flags }, inv: [...profile.inv], marks: JSON.parse(JSON.stringify(profile.marks || {})), checks: {}, taken: [], gone: [], bonusSeen: null };
  applyFx(N[chapter.start].effects, s, { sets: [], gives: [], takes: [] });
  const trail = [];
  for (const stepSpec of script) {
    const [cid, forced] = Array.isArray(stepSpec) ? stepSpec : [stepSpec, undefined];
    const n = N[s.node];
    const c = [...(n.choices || []).filter((x) => choiceOpen(x, s)), ...entriesOpen(n, s)].find((x) => x.id === cid);
    if (!c) return { error: 'choice ' + cid + ' not open at ' + s.node + ' (open: ' + [...(n.choices || []).filter((x) => choiceOpen(x, s)), ...entriesOpen(n, s)].map((x) => x.id).join(', ') + ')', s, trail };
    const rs = step(s, c);
    const r = c.check ? rs.find((x) => x.log.ok === (forced !== false)) : rs[0];
    if (!r) return { error: 'outcome unavailable at ' + s.node + ' ' + cid, s, trail };
    trail.push(s.node + '>' + cid);
    s = r.state;
  }
  return { s, trail };
}
const profileByName = Object.fromEntries(accept.profiles.map((p) => [p.name, p]));
summary.scenarios = {};
for (const sc of accept.scenarios) {
  const r = run(profileByName[sc.profile], sc.script);
  if (!ok(!r.error, sc.name + ': ' + r.error)) { summary.scenarios[sc.name] = 'FAILED'; continue; }
  const s = r.s;
  if (sc.expect.node) ok(s.node === sc.expect.node, sc.name + ': ends at ' + sc.expect.node + ', got ' + s.node);
  for (const [f, v] of Object.entries(sc.expect.flags || {})) ok(s.flags[f] === v, sc.name + ': flag ' + f + ' = ' + JSON.stringify(v) + ', got ' + JSON.stringify(s.flags[f]));
  for (const f of sc.expect.flagsAbsent || []) ok(!(f in s.flags), sc.name + ': flag ' + f + ' never set');
  for (const it of sc.expect.has || []) ok(s.inv.includes(it), sc.name + ': holds ' + it);
  for (const it of sc.expect.lacks || []) ok(!s.inv.includes(it), sc.name + ': does not hold ' + it);
  if (sc.expect.invCount !== undefined) ok(s.inv.length === sc.expect.invCount, sc.name + ': holds ' + sc.expect.invCount + ' items, got ' + s.inv.length);
  for (const cid of sc.expect.checksAbsent || []) ok(!(cid in s.checks), sc.name + ': check ' + cid + ' never rolled');
  if (sc.expect.noChecks) ok(!Object.keys(s.checks).length, sc.name + ': deterministic (no check rolled): ' + Object.keys(s.checks).join(','));
  if (sc.expect.closed) for (const [nid, cid] of sc.expect.closed) {
    const s2 = clone(s); s2.node = nid;
    const c = (N[nid].choices || []).find((x) => x.id === cid);
    ok(c && !choiceOpen(c, s2), sc.name + ': ' + nid + ' ' + cid + ' is closed in this state');
  }
  summary.scenarios[sc.name] = 'ok (' + r.trail.length + ' steps)';
}

// ---------------------------------------------------------------------------------------------
// 5. Earlier records preserved byte-for-byte
const preserved = J('story/review/chapter-05-later-park/preserved-records.json');
let same = 0;
for (const f of preserved.files) {
  const buf = fs.readFileSync(path.join(ROOT, f.path));
  const blob = crypto.createHash('sha1').update('blob ' + buf.length + '\0').update(buf).digest('hex');
  if (ok(blob === f.gitBlob, 'preserved record unchanged: ' + f.path)) same++;
}
summary.preservedRecords = same + '/' + preserved.files.length;

// ---------------------------------------------------------------------------------------------
// 6. Registration
ok(entry && entry.file === 'chapters/chapter-05.draft.json', 'Chapter 5 is in the manifest (review branch)');
ok(manifest.chapters.slice(0, 6).map((c) => c.id).join() === 'prologue-00,chapter-01,chapter-02,chapter-03,chapter-04,chapter-05', 'manifest order preserves Chapters 0-5 before later chapters');
const layout = J('story/storyboard-layout.json');
const tl = layout.chapters['chapter-05'] && layout.chapters['chapter-05'].timeline;
if (ok(tl, 'Chapter 5 timeline layout exists')) {
  const all = tl.incidents.flatMap((g) => g.nodes);
  ok(all.length === new Set(all).size, 'timeline lists each node once');
  ok(JSON.stringify([...all].sort()) === JSON.stringify(Object.keys(N).sort()), 'timeline covers every Chapter 5 node');
  summary.timelineIncidents = tl.incidents.length;
}
for (const id of accept.newItems) {
  ok(items[id] && items[id].name, 'item definition ' + id);
  ok(art.items && art.items[id] && art.items[id].slot && art.items[id].inspect, 'item art demand (slot + inspect) for ' + id);
}
const exp = J('story/death-presentations.export.json');
const ch5Integration = fs.existsSync(path.join(ROOT, 'story/game-integration.json')) ? J('story/game-integration.json') : null;
// docs/155: with notForGameplay false the exporter emits exactly the twelve Chapter 5 fatal popups, each from its node's
// owner-approved deathPopup and its approved 314x206 death-screen record (art pending game integration, or integrated with proof).
{
  const c5 = (exp.entries || []).filter((e) => String(e.id).startsWith('chapter-05:'));
  const fatal = Object.entries(N).filter(([, n]) => n.deathPopup).map(([id]) => 'chapter-05:' + id).sort();
  ok(fatal.length === 12 && JSON.stringify(c5.map((e) => e.id).sort()) === JSON.stringify(fatal), 'death export lists exactly the twelve Chapter 5 fatal popups');
  for (const e of c5) {
    const n = N[e.id.split(':')[1]], p = n.deathPopup, a = art.deathScreens[p.artRef];
    ok(e.title === p.title && e.narrativeBeat === p.description && JSON.stringify(e.body) === JSON.stringify([p.description]) && e.subtitle === p.subtitle, e.id + ': popup copy is the node deathPopup verbatim');
    // Exactly one of two states (game docs/109 section 10; Chapter 4 precedent 643a941): approved with no path before
    // gameplay integration, or integrated at exactly its suggestedFilename with story/game-integration.json listing the
    // key once, at that path, with the SHA-256 its approval notes name first.
    const named = (/SHA-256[^0-9a-f]{0,3}([0-9a-f]{64})/.exec(String(a.notes || '')) || [])[1];
    const used = (ch5Integration?.images || []).filter((i) => i.key === 'deathScreens:' + p.artRef);
    const pending = e.artwork.status === 'approved' && a.status === 'approved' && a.assetPath === null && e.artwork.selectedPath === null;
    const integrated = e.artwork.status === 'integrated' && a.status === 'integrated' && a.assetPath === a.suggestedFilename && e.artwork.selectedPath === a.assetPath
      && ch5Integration?.game?.repo === 'InterstellarHarvest/out-of-order' && /^[0-9a-f]{40}$/.test(ch5Integration?.game?.commit || '')
      && used.length === 1 && used[0].path === a.assetPath && used[0].sha256 === named;
    ok(e.artwork.id === p.artRef && (pending || integrated) && e.artwork.scale === 2, e.id + ': approved art pending integration, or integrated by a game build at its approved bytes; drawn at 2x');
    ok(e.popupStatus === 'owner-approved' && e.readyForGameplay === true, e.id + ': owner-approved popup ready for gameplay');
  }
  ok(!(exp.entries || []).some((e) => !String(e.id).startsWith('chapter-05:') && JSON.stringify(e).includes('security_park/')), 'no earlier chapter entry names Chapter 5 art');
}
for (const n of Object.values(N)) {
  if (n.endingArt) ok(art.deathScreens[n.endingArt], 'death art key resolves ' + n.endingArt);
  ok(art.scenes[n.scene], 'scene art demand registered ' + n.scene);
}

// ---------------------------------------------------------------------------------------------
const result = { ok: !failures.length, passed, failures, summary };
if (process.argv.includes('--json')) console.log(JSON.stringify(result, (k, v) => (v instanceof Set ? [...v] : v), 2));
else {
  console.log('Chapter 5 whole-chapter audit');
  console.log('  ' + summary.nodes + ' nodes, ' + summary.choices + ' choices (+' + summary.useShowEntries + ' USE/SHOW entries), ' + summary.checkIds + ' check ids in ' + summary.checkFamilies + ' families, ' + summary.fatalNodes + ' fatal presentations, ' + summary.nonfatalTerminalNodes + ' nonfatal terminal nodes');
  for (const [p, n] of Object.entries(summary.profiles || {})) console.log('  profile ' + p + ': ' + n + ' distinct states');
  for (const [k, v] of Object.entries(summary.scenarios || {})) console.log('  scenario ' + k + ': ' + v);
  console.log('  preserved records ' + summary.preservedRecords);
  failures.slice(0, 80).forEach((m) => console.log('  x ' + m));
  if (failures.length > 80) console.log('  … ' + (failures.length - 80) + ' more');
  console.log((failures.length ? 'RESULT: ' + failures.length + ' FAILURE(S)' : 'RESULT: OK') + ' (' + passed + ' assertions)');
}
process.exitCode = failures.length ? 1 : 0;
