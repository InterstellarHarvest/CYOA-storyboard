#!/usr/bin/env node
// Chapter 8 — There Goes the Neighborhood: artwork, activation and authored-graph QA (storyboard docs/159). Storyboard-only and
// independent of the game's engine; the game repeats the reachability proofs on its own walk (game docs/117).
//
//   node tools/storyboard/qa-ch8.mjs
//
// 1 activation   undoing CH8_ACTIVATION_159.json rebuilds, byte for byte, the narrative the owner approved and the artwork was
//                bound for; Chapter 7 hands off once, into Chapter 8; the four fatal endings keep BEGIN AGAIN and the front door hands
//                off once, into Chapter 9 (docs/161)
// 2 artwork      the 39 approved native files installed exactly once, byte for byte, at native size and alpha contract; each
//                record approved with no production path, or integrated as the game report proves; every node resolves its art
// 3 graph        60 nodes, 140 cards, 19 SHOW / USE entries, 10 checks; every reachable state (every choice, item, die face)
//                explored from an empty and a full inventory: nothing unreachable, no dead end, no duplicate or impossible
//                give / take, each check rolled once, only the four authored items ever leave the inventory
// 4 signs        every standalone sign (a run in capitals only) is its own paragraph, apart from the runs before and after it,
//                whatever conditional runs are shown; the changes are exactly CH8_SIGN_PARAGRAPHS_159.json: blank lines only
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { readJson, artRecords, checkContract, ch8NarrativeAsBound, ch8UndoSignParagraphs, ch8UndoCh9Handoff, beforeEditorial, ch7NarrativeAsBound, beforeFinalReleaseArt, gameIntegration, CH8_ACTIVATION_RECORD } from '../sync/lib.mjs';
import { buildInstall, PROPOSAL } from '../sync/ch8-art-integration.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const R = (p) => path.join(ROOT, p);
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const group = {}; let g = '', fail = 0;
const ok = (cond, msg) => { group[g] = (group[g] || 0) + (cond ? 1 : 0); if (!cond) { fail++; console.log('  x ' + g + ': ' + msg); } };
// The final release corrections (docs/162) sit on top: this suite proves the pictures as approved before them, exactly.
const FR = beforeFinalReleaseArt(ROOT);
const items = readJson(R('story/items.draft.json')), art = FR.art, preview = FR.preview;
const chapter = readJson(R('story/chapters/chapter-08.draft.json')), N = chapter.nodes, ids = Object.keys(N);
const FATAL = ['ch8_f01', 'ch8_f02', 'ch8_f03', 'ch8_f04'], EXIT = 'ch8_front_door';

// 1. Activation ------------------------------------------------------------------------------------------------------------
g = 'activation';
const plan = buildInstall(), { B, receipt, entries, refs, proposal } = plan, act = readJson(R(CH8_ACTIVATION_RECORD));
ok(plan.problems.length === 0, 'installer problems: ' + plan.problems.join('; '));
const b8 = ch8NarrativeAsBound(ROOT), b7 = ch7NarrativeAsBound(ROOT), ch7 = readJson(R('story/chapters/chapter-07.draft.json'));
ok(b8.problems.length === 0 && b8.blob === B.chapterGitBlob, 'the approved narrative is not rebuilt: ' + b8.blob + ' ' + b8.problems.join('; '));
ok(b7.problems.length === 0, 'the Chapter 7 narrative is not rebuilt: ' + b7.problems.join('; '));
ok(chapter.development.notForGameplay === false, 'Chapter 8 is consumed by the gameplay integration');
ok(same(ids.filter((id) => N[id].choices.some((c) => c.chapter)).map((id) => [id, N[id].choices]), [[EXIT, [{ id: 'continue_to_chapter_09_ch8_front_door', kind: 'continue', text: 'CONTINUE', chapter: 'chapter-09' }]]]), 'only the front door leaves Chapter 8, with one CONTINUE into Chapter 9 (docs/161)');
ok(same(ids.filter((id) => N[id].end), FATAL.slice(0, 3).concat(FATAL[3], EXIT).sort((a, b) => ids.indexOf(a) - ids.indexOf(b))), 'the endings are the four fatalities and the front door');
for (const id of FATAL) ok(same(N[id].choices, [{ id: 'begin_again', kind: 'system', text: 'BEGIN AGAIN', restart: true }]) && act.keptBeginAgain.endings.includes(id), id + ' keeps BEGIN AGAIN');
ok(readJson(R('docs/chapter-09/integration/CH9_ACTIVATION_161.json')).chapter08.corrections.some((c) => c.node === EXIT && c.field === 'choices' && same(c.after, N[EXIT].choices)), 'the front door hand-off is the recorded Chapter 9 activation');
ok(same(Object.entries(ch7.nodes).filter(([, n]) => n.choices.some((c) => c.chapter)).map(([id, n]) => [id, n.choices]), [['ch7_final_exit', [{ id: 'continue_to_chapter_08_ch7_final_exit', kind: 'continue', text: 'CONTINUE', chapter: 'chapter-08' }]]]), 'only ch7_final_exit leaves Chapter 7, with one CONTINUE');
for (const p of receipt.popupCopy) { const d = N[p.node]?.deathPopup;
  ok(d && ['id', 'title', 'description', 'button', 'artRef'].every((k) => d[k] === p[k]) && p.status === 'approved' && d.status === 'owner-approved' && N[p.node].endingArt === p.artRef, p.node + ' popup is not the approved copy'); }
ok(same(receipt.popupCopy.map((p) => p.node), FATAL), 'the receipt approves the four popups');

// 2. Artwork ---------------------------------------------------------------------------------------------------------------
g = 'artwork';
const integ = FR.integ, byKey = new Map(artRecords(art).map((e) => [e.key, e]));
ok(B.assets.length === 39 && entries.length === 38 && refs.length === 1, 'counts ' + [B.assets.length, entries.length, refs.length]);
ok(new Set(B.assets.map((a) => a.sha256)).size === 39, 'the 39 approved files are distinct');
for (const e of entries) {
  const live = byKey.get(e.key); ok(!!live, e.key + ' is not registered'); if (!live) continue;
  const r = live.record, u = integ.byKey.get(e.key), proved = r.assetPath === r.suggestedFilename && u?.path === r.assetPath && u?.sha256 === e.s.sha256;
  ok(r.status === 'approved' ? r.assetPath === null : r.status === 'integrated' && proved, e.key + ' status ' + r.status + ' / path ' + r.assetPath);
  const pv = preview[e.key];
  ok(pv && pv.sha256 === e.s.sha256 && sha256(fs.readFileSync(R(FR.file(pv.file)))) === e.s.sha256, e.key + ' preview is not byte-exact');
  const c = checkContract(live, e.s.buf);
  ok(c.problems.length === 0, e.key + ': ' + c.problems.join('; '));
  if (r.kind === 'item-slot') ok(c.png.partial === 0 && c.png.transparent > 0, e.key + ' must have binary alpha');
  ok(r.notes.startsWith('OWNER-APPROVED CHAPTER 8 SELECTION — SHA-256 ' + e.s.sha256), e.key + ' notes name its SHA-256 first');
  ok(!/review|enlarg|@\dx/i.test(path.basename(pv?.file || '')), e.key + ' uses a review enlargement');
}
ok(same(readJson(R(PROPOSAL)), proposal), 'conditional proposal drift (ch8-art-integration --apply)');
ok(refs[0].flag === 'ch8_service_token_taken' && sha256(fs.readFileSync(R(refs[0].dest))) === refs[0].s.sha256, 'B04a is bound to ch8_service_token_taken, byte-exact');
ok(entries.find((e) => e.key === 'scenes:neighborhood/service_footway')?.s.rel.includes('v02'), 'C02 is the v02 correction');
const has = (r) => r && ['approved', 'integrated', 'reused'].includes(r.status);
for (const id of ids) { const n = N[id];
  ok(has(art.scenes[n.scene]), id + ': scene ' + n.scene);
  ok(n.mode === 'focus' ? has(art.focus[n.focus]) : n.mode === 'narrative' && !n.focus, id + ': Focus ' + n.focus);
  if (n.deathPopup) ok(has(art.deathScreens[n.endingArt]), id + ': ending art'); }
ok(same(ids.filter((id) => N[id].scene === 'transportation/residential_street'), ['ch8_arrival']) && art.scenes['transportation/residential_street'].status === 'integrated', 'only the arrival reuses the Chapter 7 street');

// 3. Graph -----------------------------------------------------------------------------------------------------------------
g = 'graph';
const acts = (n) => [...n.choices.filter((c) => !c.restart && !c.chapter).map((c) => ({ k: c.id, c, v: 'card' })), ...['show', 'use'].flatMap((v) => Object.entries(n[v] || {}).map(([k, c]) => ({ k, c, v })))];
ok(ids.length === 60 && ids.reduce((s, id) => s + N[id].choices.length, 0) === 140, 'counts');
ok(ids.reduce((s, id) => s + acts(N[id]).filter((a) => a.v !== 'card').length, 0) === 19, 'SHOW / USE entries');
const targets = (c) => [c.to, c.pass?.to, c.fail?.to].filter(Boolean);
for (const id of ids) for (const a of acts(N[id])) { targets(a.c).forEach((t) => ok(!!N[t], id + '/' + a.k + ' -> ' + t));
  // Every SHOW / USE gesture has a card with the same condition, effects, targets and prose (the check id differs: one roll each).
  if (a.v !== 'card') { const strip = (x) => { const { id: _i, text: _t, ...y } = JSON.parse(JSON.stringify(x)); if (y.check) delete y.check.id; return y; }, S = (x) => JSON.stringify(Object.entries(strip(x)).sort());
    ok(N[id].choices.some((c) => S(c) === S(a.c)), id + '/' + a.v + ' ' + a.k + ' differs from its card'); } }
// Live reads: what any node reachable from here still tests; the search key keeps only that (exact, nothing else can matter).
const reads = {}, KIT = new Set();
const scan = (v, acc) => { if (Array.isArray(v)) return v.forEach((x) => scan(x, acc)); if (!v || typeof v !== 'object') return;
  for (const [k, x] of Object.entries(v)) { if (k === 'flag' || k === 'notFlag') acc.add('f:' + x); else if (k === 'flagIs') acc.add('f:' + x[0]); else if (k === 'has' || k === 'lacks') acc.add('i:' + x);
    else if (k === 'take' || k === 'give') x.forEach((i) => acc.add('i:' + i)); else scan(x, acc); } };
for (const id of ids) { const direct = new Set(); scan(N[id], direct); reads[id] = direct; }
for (let more = true; more;) { more = false; for (const id of ids) for (const a of acts(N[id])) for (const t of targets(a.c)) for (const x of reads[t]) if (!reads[id].has(x)) { reads[id].add(x); more = true; } }
const own = ['ch8_local_service_token', 'ch8_evening_bulletin', 'ch8_household_washer'];
for (const x of reads.ch8_arrival) if (x.startsWith('i:') && !own.includes(x.slice(2))) KIT.add(x.slice(2));
for (const i of [...KIT, ...own]) ok(!!items[i], 'unknown item ' + i);
const holds = (q, s) => Object.entries(q || {}).every(([k, v]) => { if (k === 'flag') return !!s.f[v]; if (k === 'notFlag') return !s.f[v]; if (k === 'flagIs') return s.f[v[0]] === v[1]; if (k === 'has') return s.h.has(v); if (k === 'lacks') return !s.h.has(v); throw new Error('condition ' + k); });
const taken = new Set(), given = new Set(), problems = new Set();
const apply = (fx, s) => { for (const e of Array.isArray(fx) ? fx : fx ? [fx] : []) { if (!holds(e.if, s)) continue; Object.assign(s.f, e.set || {});
  for (const i of e.take || []) { if (!s.h.delete(i)) problems.add('takes absent ' + i); taken.add(i); } for (const i of e.give || []) { if (s.h.has(i)) problems.add('gives held ' + i); s.h.add(i); given.add(i); }
  for (const k of Object.keys(e)) if (!['if', 'set', 'take', 'give'].includes(k)) problems.add('effect ' + k); } };
const key = (s) => s.id + '|' + [...reads[s.id]].sort().map((x) => (x[0] === 'f' ? s.f[x.slice(2)] ?? '' : s.h.has(x.slice(2)) ? 1 : 0)).join(',') + '|' + [...s.rolled].filter((c) => laterChecks[s.id].has(c)).sort();
const laterChecks = Object.fromEntries(ids.map((id) => [id, new Set(acts(N[id]).filter((a) => a.c.check).map((a) => a.c.check.id))]));
for (let more = true; more;) { more = false; for (const id of ids) for (const a of acts(N[id])) for (const t of targets(a.c)) for (const x of laterChecks[t]) if (!laterChecks[id].has(x)) { laterChecks[id].add(x); more = true; } }
const seen = new Map(), used = new Set(), faces = new Map(), q = [];
const offer = (s) => { const k = key(s); if (!seen.has(k)) { seen.set(k, new Set()); q.push(s); } return k; };
for (const [f, h] of [[{}, []], [{ termination_status: 'disputed', ch7_bus_fare_recorded: true }, [...KIT]], [{ termination_status: 'acknowledged' }, [...KIT]]]) offer({ id: chapter.start, f, h: new Set(h), rolled: new Set() });
const finals = [];
for (let i = 0; i < q.length; i++) {
  const s = q[i], n = N[s.id], k = key(s);
  if (n.end) { finals.push(k); q[i] = null; continue; }
  const open = acts(n).filter((a) => holds(a.c.if, s));
  if (!open.some((a) => a.v === 'card')) problems.add('no card at ' + s.id);
  for (const a of open) {
    used.add(s.id + '/' + a.v + '/' + a.k);
    for (const die of a.c.check ? [1, 2, 3, 4, 5, 6] : [0]) {
      const t = { f: { ...s.f }, h: new Set(s.h), rolled: new Set(s.rolled) }; let o = a.c;
      if (a.c.check) { const c = a.c.check; if (s.rolled.has(c.id)) problems.add('second roll of ' + c.id); t.rolled.add(c.id);
        o = die + (c.mods || []).reduce((m, x) => m + (holds(x.if, s) ? x.add : 0), 0) >= c.need ? a.c.pass : a.c.fail;
        faces.set(c.id, (faces.get(c.id) || new Set()).add(o === a.c.pass ? 'pass' : 'fail')); }
      apply(a.c.effects, t); if (o !== a.c) apply(o.effects, t); t.id = o.to; apply(N[t.id].effects, t);
      seen.get(k).add(offer(t));
    }
  }
  q[i] = null;
}
const back = new Map(); for (const [k, to] of seen) for (const t of to) (back.get(t) || back.set(t, []).get(t)).push(k);
const alive = new Set(finals), st = finals.slice(); while (st.length) for (const p of back.get(st.pop()) || []) if (!alive.has(p)) { alive.add(p); st.push(p); }
ok(problems.size === 0, [...problems].join('; '));
ok(ids.every((id) => [...seen.keys()].some((k) => k.startsWith(id + '|'))), 'unreachable node');
const all = ids.flatMap((id) => acts(N[id]).map((a) => id + '/' + a.v + '/' + a.k));
ok(all.every((x) => used.has(x)), 'never offered: ' + all.filter((x) => !used.has(x)).join(', '));
ok([...seen.keys()].every((k) => alive.has(k)), 'a state that cannot finish');
ok(faces.size === 10 && [...faces.values()].every((f) => f.size === 2), 'the ten checks each pass and fail: ' + [...faces].map(([k, v]) => k + ' ' + [...v]).join('; '));
ok(same([...taken].sort(), ['broken_property_bits', 'ch5_foam_release_cartridge', 'ch8_evening_bulletin', 'ch8_local_service_token']), 'consumed: ' + [...taken]);
ok(same([...given].sort(), own.slice().sort()), 'given: ' + [...given]);
// The routes are the flags' own values (they are written, never read: collected from the effects).
const values = {}; JSON.stringify(N, (k, v) => { if (k === 'set') for (const [f, x] of Object.entries(v)) if (/_route$/.test(f)) (values[f] = values[f] || new Set()).add(x); return v; });
ok(same(Object.fromEntries(Object.entries(values).map(([k, v]) => [k, [...v].sort()])), { ch8_opening_route: ['crossing', 'garden_dry', 'garden_wet', 'pavement_shortcut'], ch8_utility_route: ['bridge_run', 'footway', 'handle', 'token'], ch8_refuse_route: ['around', 'bulletin', 'cartridge', 'stapler'], ch8_lighting_route: ['band', 'ordinary'] }), 'route values');

// 4. Signs -----------------------------------------------------------------------------------------------------------------
g = 'signs';
const undone = ch8UndoSignParagraphs(ROOT, ch8UndoCh9Handoff(ROOT, beforeEditorial(ROOT, 'story/chapters/chapter-08.draft.json').raw).raw);
ok(undone.problems.length === 0 && undone.signs.length === 53, 'sign record: ' + undone.signs.length + ' ' + undone.problems.join('; '));
const val = (r) => (typeof r === 'string' ? r : r.desc), isSign = (s) => /[A-Z]/.test(s) && !/[a-z]/.test(s);
// Not signs: machine speech, in quotation marks.
const notSign = (s) => s.startsWith('"');
let signs = 0;
// A first / return variant (docs/162) shows its own text alone: each is checked as a passage of its own.
const passage = (a, at) => { if (!Array.isArray(a)) return;
  if (a.some((r) => r.text !== undefined)) { a.forEach((r, i) => passage([].concat(r.text), at + ' variant ' + (i + 1))); return; }
  const cond = a.map((r, i) => (r.if ? i : -1)).filter((i) => i >= 0);
  a.forEach((r) => { if (isSign(val(r)) && !notSign(val(r))) signs++; });
  for (let m = 0; m < 1 << cond.length; m++) {
    const shown = a.filter((r, i) => !cond.includes(i) || (m >> cond.indexOf(i)) & 1).map(val);
    shown.forEach((s, i) => { if (!isSign(s) || notSign(s)) return;
      ok(i === 0 || /\n$/.test(shown[i - 1]) || /^\n/.test(s), at + ': "' + s.trim() + '" shares a paragraph with the text before it');
      ok(i === shown.length - 1 || /\n$/.test(s) || /^\n/.test(shown[i + 1]), at + ': "' + s.trim() + '" shares a paragraph with the text after it'); });
  } };
const results = (e, at) => { passage(e.result, at); for (const k of ['pass', 'fail']) if (e[k]) passage(e[k].result, at + ' ' + k); };
for (const id of ids) { passage(N[id].text, id); for (const a of acts(N[id])) results(a.c, id + '/' + a.v + ' ' + a.k); }
// 54 bound signs less one the editorial revision joins to its lead-in, and three shown alone on returns (docs/162, FR39).
ok(signs === 56, 'standalone signs: ' + signs);

console.log('Chapter 8 QA: ' + (fail ? fail + ' FAILED; ' : '') + Object.entries(group).map(([k, v]) => k + ' ' + v).join(', ') + ' passed (39 approved files; ' + seen.size + ' distinct states, ' + used.size + ' cards and gestures, 10 checks; kit of ' + KIT.size + ' earlier items)');
process.exitCode = fail ? 1 : 0;
