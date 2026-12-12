#!/usr/bin/env node
// Chapter 6 inventory continuity enhancement QA (storyboard docs/157). Dependency-free, read-only.
//
//   node tools/storyboard/qa-ch6-inventory.mjs     exit 1 on any failure
//
// Exact model of the authored rules (flags, items, checks; node effects on entry; conditional effects), independent
// of the browser and the game. A goal-directed search finds REAL playthroughs; static proofs cover every state.
//
// A  record: the narrative is exactly the bound narrative + the recorded delta (tools/sync/lib.mjs); the delta adds no
//    check, ending, fatality, take, restart or popup; four items with their schema; artwork demands not-started at
//    art/items/catering/<id>_{slot,inspect}.png, 96x96 and 565x451, no assetPath
// B  once only (static, every state): each item is given only by its pickup node, which sets its flag on entry; every
//    card into a pickup node is gated notFlag <flag> + lacks <item>; nothing clears a pickup flag or takes the item
// C  acquisition without carried inventory: from each of the five arrivals with NO item, a playthrough reaches each
//    pickup and holds the item
// D  coexistence and departures: from each arrival with no item, one playthrough collects all four and leaves by each
//    of the four surviving departures holding all four; no Chapter 6 effect takes any of them
// E  no duplication in play: after each pickup, revisiting its location offers no pickup card
// F  selector handle: the keep card is never open before the pressure is restored (static over every card into the
//    keep node); both retrieval methods unchanged; the cabinet text is consistent in every reachable combination
//    (handle missing / installed / restored / kept): never "installed" or "back in place" once kept
// G  voucher: each of the five registrations (ONE, TWO, FOUR, photo, ring) offers it; the registered reception
//    machine offers it on a revisit, including a pre-enhancement save (registered, no voucher flag)
// H  pre-enhancement saves: a state carrying only pre-enhancement flags at each pickup location offers the pickup
// I  unchanged: seven fatalities, the ten check families (18 check ids), four departures
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';
import { ch6NarrativeAsBound, CH6_ENHANCEMENT_RECORD } from '../sync/lib.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const J = (p) => JSON.parse(fs.readFileSync(path.join(ROOT, p), 'utf8'));
let passed = 0; const failures = [];
const ok = (c, m) => { if (c) passed++; else failures.push(m); return !!c; };

const ch = J('story/chapters/chapter-06.draft.json'), N = ch.nodes, ids = Object.keys(N);
const items = J('story/items.draft.json'), art = J('story/artwork.draft.json');
const rec = J(CH6_ENHANCEMENT_RECORD);
const PICK = {
  ch6_educational_wooden_ball: { node: 'ch6_digestive_ball', flag: 'ch6_wooden_ball_taken', name: 'EDUCATIONAL WOODEN BALL' },
  ch6_concentrated_emergency_dinner: { node: 'ch6_food_emergency_dinner', flag: 'ch6_emergency_dinner_taken', name: 'CONCENTRATED EMERGENCY DINNER' },
  ch6_detachable_selector_handle: { node: 'ch6_pressure_handle_keep', flag: 'ch6_selector_handle_taken', name: 'DETACHABLE SELECTOR HANDLE' },
  ch6_complimentary_dinner_voucher: { node: 'ch6_banquet_voucher', flag: 'ch6_dinner_voucher_taken', name: 'COMPLIMENTARY DINNER VOUCHER' },
};
const ITEMS = Object.keys(PICK);
const ARRIVALS = [{ ch5_exit_route: 'service_pedestrian_gate' }, { ch5_exit_route: 'dispatch_gate' }, { ch5_exit_route: 'canal_towpath' },
  { ch5_exit_route: 'service_road', ch5_exit_approach: 'walked' }, { ch5_exit_route: 'service_road', ch5_exit_approach: 'launched' }];
const DEPARTURES = ids.filter((id) => N[id].end && !N[id].deathPopup);

// ---- exact rules ------------------------------------------------------------------------------------------------
const holds = (c, s) => !c || Object.entries(c).every(([k, v]) => {
  switch (k) {
    case 'flag': return !!s.flags[v];
    case 'notFlag': return !s.flags[v];
    case 'flagIs': return s.flags[v[0]] === v[1];
    case 'has': return s.inv.includes(v);
    case 'lacks': return !s.inv.includes(v);
    case 'passed': return s.checks[v] === true;
    case 'failed': return s.checks[v] === false;
    case 'untried': return !(v in s.checks);
    default: throw new Error('unknown condition ' + k);
  }
});
const apply = (fx, s) => { for (const e of Array.isArray(fx) ? fx : fx ? [fx] : []) { if (!holds(e.if, s)) continue;
  Object.assign(s.flags, e.set || {}); for (const id of e.take || []) s.inv = s.inv.filter((x) => x !== id); for (const id of e.give || []) if (!s.inv.includes(id)) s.inv.push(id); } };
const clone = (s) => ({ node: s.node, flags: { ...s.flags }, inv: [...s.inv], checks: { ...s.checks }, path: s.path });
const enter = (s, to, via) => { const t = clone(s); t.node = to; t.path = [...s.path, via + '>' + to]; apply(N[to].effects, t); return t; };
const actions = (n) => [...n.choices.map((c) => ({ kind: 'card', key: c.id, c })), ...['show', 'use'].flatMap((v) => Object.entries(n[v] || {}).map(([key, c]) => ({ kind: v, key, c })))];
function successors(s) {
  const out = [];
  for (const { kind, key, c } of actions(N[s.node])) {
    if (!holds(c.if, s)) continue;
    const base = clone(s); apply(c.effects, base);
    if (c.check) for (const pass of [true, false]) {
      const t = clone(base); t.checks[c.check.id] = pass; const r = pass ? c.pass : c.fail; apply(r.effects, t);
      if (r.to) out.push(enter(t, r.to, s.node + '/' + key + (pass ? ':pass' : ':fail')));
    } else if (c.to) out.push(enter(base, c.to, s.node + '/' + (kind === 'card' ? key : kind + ':' + key)));
  }
  return out;
}
const start = (flags, inv = []) => { const s = { node: ch.start, flags: { ...flags }, inv: [...inv], checks: {}, path: [] }; apply(N[ch.start].effects, s); return s; };
const reverse = new Map(ids.map((k) => [k, []]));
for (const id of ids) for (const { c } of actions(N[id])) for (const to of [c.to, c.pass?.to, c.fail?.to].filter(Boolean)) reverse.get(to).push(id);
const distCache = new Map();
function dist(target) {
  if (distCache.has(target)) return distCache.get(target);
  const d = new Map([[target, 0]]), q = [target];
  for (let i = 0; i < q.length; i++) for (const x of reverse.get(q[i])) if (!d.has(x)) { d.set(x, d.get(q[i]) + 1); q.push(x); }
  distCache.set(target, d); return d;
}
const key = (s) => s.node + '|' + JSON.stringify(Object.entries(s.flags).sort()) + '|' + [...s.inv].sort().join(',') + '|' + JSON.stringify(Object.entries(s.checks).sort());
// Best-first exact search to a node where `goal` holds (never through a terminal node).
function find(from, target, goal = () => true, limit = 200000) {
  const d = dist(target), buckets = [], seen = new Set();
  const push = (s) => { if (!d.has(s.node)) return; const k = key(s); if (seen.has(k)) return; seen.add(k); (buckets[s.path.length + d.get(s.node)] ??= []).push(s); };
  push(from);
  for (let n = 0; n < limit; n++) {
    const i = buckets.findIndex((b) => b?.length); if (i < 0) return null;
    const s = buckets[i].pop();
    if (s.node === target && goal(s)) return s;
    if (N[s.node].end) continue;
    successors(s).forEach(push);
  }
  return null;
}
const cardInto = (node, target) => N[node].choices.filter((c) => [c.to, c.pass?.to, c.fail?.to].includes(target));

// ---- A: record and schema -----------------------------------------------------------------------------------------
{
  const b = ch6NarrativeAsBound(ROOT);
  ok(!b.problems.length, 'bound narrative + recorded delta: ' + b.problems.join('; '));
  ok(b.blob === '76728a7116b77e1b246dad71e15668abf350259b', 'undoing the enhancement and the activation rebuilds the narrative the art was bound for');
  const delta = JSON.stringify({ n: rec.addedNodes, c: rec.insertedChoices, r: rec.insertedTextRuns, x: rec.replacedTextRuns });
  for (const bad of ['"check"', '"end"', '"deathPopup"', '"take"', '"restart"', '"endingArt"']) ok(!delta.includes(bad), 'the delta adds no ' + bad);
  ok(JSON.stringify(rec.items) === JSON.stringify(ITEMS), 'the record names the four items');
  for (const id of ITEMS) {
    const it = items[id], a = art.items[id];
    ok(it && it.name === PICK[id].name && typeof it.description === 'string' && it.slotArt === null && it.inspectArt === null, id + ': item record (name, description, art from the registry)');
    for (const [side, dim] of [['slot', '96x96'], ['inspect', '565x451']]) {
      const r = a?.[side];
      ok(r && r.status === 'not-started' && r.assetPath === null && r.dimensions === dim && r.kind === 'item-' + side
        && r.suggestedFilename === 'art/items/catering/' + id + '_' + side + '.png', id + ' ' + side + ': not-started demand at its catering path, ' + dim);
    }
  }
}

// ---- B: once only (static) ---------------------------------------------------------------------------------------
const everyFx = [];
for (const id of ids) {
  everyFx.push({ where: id, fx: N[id].effects });
  for (const { key: k, c } of actions(N[id])) everyFx.push({ where: id + '/' + k, fx: c.effects }, { where: id + '/' + k + ':pass', fx: c.pass?.effects }, { where: id + '/' + k + ':fail', fx: c.fail?.effects });
}
const fxList = (fx) => (Array.isArray(fx) ? fx : fx ? [fx] : []);
for (const id of ITEMS) {
  const P = PICK[id];
  const givers = everyFx.filter((e) => fxList(e.fx).some((x) => (x.give || []).includes(id))).map((e) => e.where);
  ok(givers.length === 1 && givers[0] === P.node && N[P.node].effects?.set?.[P.flag] === true, id + ': given only by ' + P.node + ', which sets ' + P.flag + ' on entry (' + givers.join(', ') + ')');
  ok(!everyFx.some((e) => fxList(e.fx).some((x) => (x.take || []).includes(id))), id + ': no Chapter 6 effect takes it');
  ok(!everyFx.some((e) => fxList(e.fx).some((x) => x.set && P.flag in x.set && x.set[P.flag] !== true)), P.flag + ': never cleared');
  const into = ids.flatMap((n) => actions(N[n]).filter(({ c }) => [c.to, c.pass?.to, c.fail?.to].includes(P.node)).map(({ c }) => ({ n, c })));
  ok(into.length > 0 && into.every(({ c }) => c.if?.notFlag === P.flag && c.if?.lacks === id && !c.check), P.node + ': every card into it (' + into.length + ') is gated notFlag ' + P.flag + ' + lacks ' + id);
}

// ---- C / E: acquisition with no carried inventory; no duplication on revisit ---------------------------------------
// ch6_digestive_watch is once-only by authored design (WATCH is gated notFlag ch6_digestive_watched), so it is never
// revisited; its pickup card is covered by the static proof B.
const REVISIT = { ch6_educational_wooden_ball: ['ch6_digestive_toilet'], ch6_concentrated_emergency_dinner: ['ch6_food_presenter'],
  ch6_detachable_selector_handle: ['ch6_pressure_cabinet'], ch6_complimentary_dinner_voucher: ['ch6_banquet_reception'] };
let acquisitions = 0;
for (const A of ARRIVALS) for (const id of ITEMS) {
  const s = find(start(A), PICK[id].node);
  if (!ok(s && s.inv.includes(id) && s.inv.length === 1, JSON.stringify(A) + ': ' + id + ' acquired with no carried inventory')) continue;
  acquisitions++;
  if (A === ARRIVALS[0]) for (const loc of REVISIT[id]) {
    const back = find(s, loc);
    if (!ok(back, id + ': its location ' + loc + ' can be revisited')) continue;
    ok(!actions(N[loc]).some(({ c }) => c.to === PICK[id].node && holds(c.if, back)), id + ': revisiting ' + loc + ' offers no second pickup');
    ok(back.inv.filter((x) => x === id).length === 1, id + ': held exactly once');
  }
}

// ---- D: all four together, through each departure ----------------------------------------------------------------
const ORDERS = [['ch6_concentrated_emergency_dinner', 'ch6_educational_wooden_ball', 'ch6_detachable_selector_handle', 'ch6_complimentary_dinner_voucher'],
  ['ch6_detachable_selector_handle', 'ch6_complimentary_dinner_voucher', 'ch6_concentrated_emergency_dinner', 'ch6_educational_wooden_ball'],
  ['ch6_educational_wooden_ball', 'ch6_concentrated_emergency_dinner', 'ch6_complimentary_dinner_voucher', 'ch6_detachable_selector_handle']];
const witnessRoutes = {};
let fullRoutes = 0;
for (const A of ARRIVALS) for (const dep of DEPARTURES) {
  let done = null;
  for (const order of ORDERS) {
    let s = start(A);
    for (const id of order) { s = s && find(s, PICK[id].node); }
    const end = s && find(s, dep, (x) => ITEMS.every((i) => x.inv.includes(i)));
    if (end) { done = end; break; }
  }
  if (ok(done && ITEMS.every((i) => done.inv.includes(i)) && done.inv.length === 4, JSON.stringify(A) + ': all four collected in one playthrough and kept through departure ' + dep)) {
    fullRoutes++;
    if (A === ARRIVALS[0]) witnessRoutes[dep] = done.path;
  }
}

// ---- F: the selector handle ---------------------------------------------------------------------------------------
{
  const K = 'ch6_pressure_handle_keep';
  const into = ids.flatMap((n) => cardInto(n, K).map((c) => ({ n, c })));
  ok(into.every(({ n, c }) => c.if?.flag === 'ch6_handwasher_restored' || N[n].effects?.set?.ch6_handwasher_restored === true),
    'every card into the keep node needs the restored pressure (its condition, or a node that sets it on entry): ' + into.map((x) => x.n).join(', '));
  ok(into.map((x) => x.n).sort().join() === 'ch6_pressure_cabinet,ch6_pressure_restore', 'the handle is offered at the restored cabinet and right after restoring');
  const restoreInto = ids.flatMap((n) => cardInto(n, 'ch6_pressure_restore').map((c) => ({ n, c })));
  ok(restoreInto.every(({ c }) => c.if?.flag === 'ch6_pressure_handle_retrieved'), 'restoring needs the retrieved handle');
  const step = cardInto('ch6_pressure_cabinet', 'ch6_pressure_handle_step'), hook = cardInto('ch6_pressure_cabinet', 'ch6_pressure_handle_hook');
  ok(step.length === 1 && step[0].if?.notFlag === 'ch6_pressure_handle_retrieved' && N.ch6_pressure_handle_step.effects.set.ch6_pressure_handle_retrieved === true, 'retrieval by the maintenance step unchanged');
  ok(hook.length === 1 && hook[0].if?.has === 'park_boathook' && N.ch6_pressure_cabinet.use?.park_boathook?.to === 'ch6_pressure_handle_hook' && N.ch6_pressure_handle_hook.effects.set.ch6_pressure_handle_retrieved === true, 'retrieval by the boathook (card and USE) unchanged');
  ok(!actions(N.ch6_pressure_cabinet).some(({ c }) => (c.to === 'ch6_pressure_leave' || c.to === 'ch6_pressure_restore') && !(c.if?.notFlag === 'ch6_handwasher_restored')), 'nothing can return the selector to dishwasher priority after restoring');
  const runs = N.ch6_pressure_cabinet.text;
  const shown = (s) => runs.filter((r) => typeof r === 'string' || holds(r.if, s)).map((r) => (typeof r === 'string' ? r : r.desc));
  const CASES = [{ name: 'handle missing', f: {} }, { name: 'handle installed', f: { ch6_pressure_handle_retrieved: true } },
    { name: 'restored, handle in place', f: { ch6_pressure_handle_retrieved: true, ch6_handwasher_restored: true } },
    { name: 'restored, handle kept', f: { ch6_pressure_handle_retrieved: true, ch6_handwasher_restored: true, ch6_selector_handle_taken: true } }];
  for (const c of CASES) {
    const t = shown({ flags: c.f, inv: [], checks: {} }).join(' ');
    const kept = !!c.f.ch6_selector_handle_taken, restored = !!c.f.ch6_handwasher_restored, retrieved = !!c.f.ch6_pressure_handle_retrieved;
    ok(/missing/.test(t) === !retrieved, 'cabinet (' + c.name + '): "missing" exactly while not retrieved');
    ok(/back in place/.test(t) === (retrieved && !restored), 'cabinet (' + c.name + '): "back in place" only between retrieval and restoration');
    ok(/HANDWASHER PRIORITY/.test(t.replace(/two positions: DISHWASHER PRIORITY and HANDWASHER PRIORITY/, '')) === restored, 'cabinet (' + c.name + '): the HANDWASHER PRIORITY reading exactly when restored');
    ok(/socket is empty/.test(t) === kept, 'cabinet (' + c.name + '): the empty socket exactly when kept');
    ok(shown({ flags: c.f, inv: [], checks: {} }).filter((x) => /The selector is set to HANDWASHER PRIORITY/.test(x)).length === (restored ? 1 : 0), 'cabinet (' + c.name + '): one restored description at most');
  }
  // The real states: each case is reached in play (the kept case after the keep node).
  const s0 = find(start(ARRIVALS[0]), K);
  const back = s0 && find(s0, 'ch6_pressure_cabinet');
  ok(back && back.flags.ch6_selector_handle_taken && back.inv.includes('ch6_detachable_selector_handle') && /socket is empty/.test(shown(back).join(' ')) && !/back in place/.test(shown(back).join(' ')),
    'in play: the cabinet revisited after keeping the handle describes the empty socket');
  ok(back && !actions(N.ch6_pressure_cabinet).some(({ c }) => holds(c.if, back) && ['ch6_pressure_handle_step', 'ch6_pressure_handle_hook', 'ch6_pressure_restore', 'ch6_pressure_leave', K].includes(c.to)),
    'in play: after keeping, the cabinet offers no retrieval, restoring, dishwasher priority or second handle');
}

// ---- G: the voucher -----------------------------------------------------------------------------------------------
{
  const REG = { ch6_banquet_one: [], ch6_banquet_two: [], ch6_banquet_four: [], ch6_banquet_photo: ['family_portrait_photo'], ch6_banquet_ring: ['wedding_ring_lot31'] };
  for (const [node, inv] of Object.entries(REG)) {
    const s = find(start(ARRIVALS[0], inv), node);
    const card = N[node].choices.find((c) => c.to === 'ch6_banquet_voucher');
    if (!ok(s && card && holds(card.if, s), node + ': the registration offers the voucher' + (inv.length ? ' (carrying only ' + inv.join() + ')' : ' (no item)'))) continue;
    const v = find(s, 'ch6_banquet_voucher');
    ok(v && v.inv.includes('ch6_complimentary_dinner_voucher') && v.flags.ch6_banquet_registration === s.flags.ch6_banquet_registration, node + ': taking it gives the voucher (registration ' + s.flags.ch6_banquet_registration + ')');
    const re = find(s, 'ch6_banquet_reception');
    ok(re && actions(N.ch6_banquet_reception).some(({ c }) => c.to === 'ch6_banquet_voucher' && holds(c.if, re)), node + ': the registered machine still offers it on a revisit');
  }
  const pre = { node: 'ch6_banquet_reception', flags: { ch5_exit_route: 'dispatch_gate', ch6_banquet_registered: true, ch6_banquet_party: 2, ch6_banquet_registration: 'two' }, inv: [], checks: {}, path: [] };
  ok(actions(N.ch6_banquet_reception).some(({ c }) => c.to === 'ch6_banquet_voucher' && holds(c.if, pre)), 'a pre-enhancement save at the registered machine is offered the voucher');
  const unreg = find(start(ARRIVALS[0]), 'ch6_banquet_reception');
  ok(unreg && !actions(N.ch6_banquet_reception).some(({ c }) => c.to === 'ch6_banquet_voucher' && holds(c.if, unreg)), 'the unregistered machine offers no voucher');
}

// ---- H: pre-enhancement saves at each pickup location -------------------------------------------------------------
{
  const PRE = [
    { node: 'ch6_digestive_toilet', flags: {} }, { node: 'ch6_digestive_watch', flags: { ch6_digestive_watched: true } },
    { node: 'ch6_food_presenter', flags: { ch6_food_dinner_finished: true, ch6_food_foam_released: true, ch6_food_dinner_outcome: 'foam_release' } },
    { node: 'ch6_food_presenter', flags: { ch6_food_dinner_finished: true, ch6_food_dinner_outcome: 'won' } },
    { node: 'ch6_pressure_cabinet', flags: { ch6_pressure_handle_retrieved: true, ch6_handwasher_restored: true } },
    { node: 'ch6_pressure_restore', flags: { ch6_pressure_handle_retrieved: true, ch6_handwasher_restored: true } },
  ];
  for (const p of PRE) {
    const s = { node: p.node, flags: { ch5_exit_route: 'canal_towpath', ...p.flags }, inv: [], checks: {}, path: [] };
    ok(N[p.node].choices.some((c) => Object.values(PICK).some((x) => x.node === c.to) && holds(c.if, s)), 'pre-enhancement save at ' + p.node + ' ' + JSON.stringify(p.flags) + ' is offered its pickup');
  }
  ok(!N.ch6_pressure_cabinet.choices.some((c) => c.to === 'ch6_pressure_handle_keep' && holds(c.if, { flags: { ch6_pressure_handle_retrieved: true }, inv: [], checks: {} })), 'a pre-enhancement save with the handle installed but not restored is not offered the handle');
}

// ---- I: unchanged structure ---------------------------------------------------------------------------------------
{
  const fatal = ids.filter((id) => N[id].deathPopup).sort(), checks = [];
  for (const id of ids) for (const { key: k, c } of actions(N[id])) if (c.check) checks.push(c.check.id);
  ok(fatal.length === 7, 'seven fatalities (' + fatal.join(', ') + ')');
  ok(checks.length === 18 && new Set(checks).size === 18, '18 hidden check ids');
  ok(DEPARTURES.length === 4, 'four surviving departures (' + DEPARTURES.join(', ') + ')');
}

const result = { result: failures.length ? 'FAIL' : 'PASS', passed, failed: failures.length, nodes: ids.length, items: ITEMS.length, acquisitions, fullRoutes, departures: DEPARTURES, witnessRoutes };
failures.slice(0, 40).forEach((m) => console.log('FAIL ' + m));
console.log(JSON.stringify(result, null, 2));
process.exitCode = failures.length ? 1 : 0;
