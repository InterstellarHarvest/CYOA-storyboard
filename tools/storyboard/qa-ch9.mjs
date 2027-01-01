#!/usr/bin/env node
// Chapter 9 — Home, Sweet Home: activation, owner rulings and artwork QA (storyboard docs/161). Storyboard-only and independent
// of the game's engine; the game repeats the proofs on its own build (game docs/119). The authored graph itself (every route,
// item rule, check and both conditional endings) is audited by tools/storyboard/qa-ch9-narrative.mjs.
//
//   node tools/storyboard/qa-ch9.mjs
//
// 1 activation   undoing CH9_ACTIVATION_161.json rebuilds, byte for byte, the narrative the owner approved and the artwork was
//                bound for; the Chapter 8 front door hands off once, into Chapter 9; the three endings keep BEGIN AGAIN
// 2 rulings      the only differences from the approved narrative are the recorded ones: two words in two cylinder lines, the
//                six-second hold of ending C, the popup status and the chapter metadata; the fatal node keeps the capsule state
// 3 endings      ending C is offered only on ch8_arrival_disputed, which nothing in Chapter 9 can set; accepting always gives D;
//                the exact approved ending text; neither surviving ending has a popup
// 4 artwork      the 12 approved native files (published by storyboard PR #104) installed exactly once, byte for byte, at native
//                size, opaque; each record approved with no production path, or integrated as the game report proves; every
//                node shows the bound image
import fs from 'node:fs';
import path from 'node:path';
import crypto from 'node:crypto';
import { fileURLToPath } from 'node:url';
import { readJson, artRecords, checkContract, ch9NarrativeAsBound, ch8NarrativeAsBound, beforeEditorial, gameIntegration, CH9_ACTIVATION_RECORD } from '../sync/lib.mjs';
import { buildInstall, BINDINGS, approvedSha } from '../sync/ch9-art-integration.mjs';
import { LAYOUT } from '../sync/art-layout.mjs';

const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const R = (p) => path.join(ROOT, p);
const sha256 = (b) => crypto.createHash('sha256').update(b).digest('hex');
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const group = {}; let g = '', fail = 0;
const ok = (cond, msg) => { group[g] = (group[g] || 0) + (cond ? 1 : 0); if (!cond) { fail++; console.log('  x ' + g + ': ' + msg); } };
const items = readJson(R('story/items.draft.json')), art = readJson(R('story/artwork.draft.json')), preview = readJson(R('story/artwork-preview.json')).images;
const manifest = readJson(R('story/storyboard-manifest.json')), contract = readJson(R('story/sync-contract.json'));
const chapters = Object.fromEntries(manifest.chapters.map((c) => [c.id, readJson(R('story/' + c.file))]));
const chapter = chapters['chapter-09'], N = chapter.nodes, ids = Object.keys(N), ch8 = chapters['chapter-08'];
const FATAL = 'ch9_f01', GOOD = 'ch9_ending_private', BAD = 'ch9_ending_frustrated', CLOCK = 'ch9_final_clock', UNLOCK = 'ch8_arrival_disputed';
const BEGIN = [{ id: 'begin_again', kind: 'system', text: 'BEGIN AGAIN', restart: true }];

// 1. Activation ------------------------------------------------------------------------------------------------------------
g = 'activation';
const plan = buildInstall(), { B, entries } = plan, act = readJson(R(CH9_ACTIVATION_RECORD));
ok(plan.problems.length === 0, 'installer problems: ' + plan.problems.join('; '));
const b9 = ch9NarrativeAsBound(ROOT), b8 = ch8NarrativeAsBound(ROOT);
ok(b9.problems.length === 0 && b9.blob === B.chapterGitBlob && sha256(Buffer.from(b9.text, 'utf8')) === B.chapterSHA256, 'the approved narrative is not rebuilt: ' + b9.blob + ' ' + b9.problems.join('; '));
ok(b8.problems.length === 0, 'the Chapter 8 narrative is not rebuilt: ' + b8.problems.join('; '));
ok(act.approvedBindings === BINDINGS && act.approvedBindingsSHA256 === sha256(fs.readFileSync(R(BINDINGS))), 'the activation record does not pin the approved bindings');
ok(chapter.development.notForGameplay === false, 'Chapter 9 is consumed by the gameplay integration');
ok(manifest.chapters.length === 10 && manifest.chapters[9].id === 'chapter-09' && manifest.chapters[9].title === 'Chapter 9 — Home, Sweet Home', 'Chapter 9 is the tenth and last manifest chapter');
ok(same(Object.entries(ch8.nodes).filter(([, n]) => n.choices.some((c) => c.chapter)).map(([id, n]) => [id, n.choices]), [['ch8_front_door', [{ id: 'continue_to_chapter_09_ch8_front_door', kind: 'continue', text: 'CONTINUE', chapter: 'chapter-09' }]]]), 'only the front door leaves Chapter 8, with one CONTINUE');
ok(ch8.nodes.ch8_front_door.end === true && ch8.nodes.ch8_front_door.text.at(-1) === 'For the first time today, the next door you need to open is your own.', 'the front door keeps its narration, with no chapter label (docs/162, FR27)');
ok(chapter.start === 'ch9_front_door' && N[chapter.start].scene === ch8.nodes.ch8_front_door.scene && chapter.scene === 'neighborhood/own_front_door', 'Chapter 9 opens at the same closed door');
ok(ids.every((id) => N[id].choices.every((c) => !c.chapter)), 'a Chapter 9 card leaves the chapter (there is no Chapter 10)');
ok(same(ids.filter((id) => N[id].end), [FATAL, GOOD, BAD]), 'the endings are the fatality and the two surviving endings');
for (const id of [FATAL, GOOD, BAD]) ok(same(N[id].choices, BEGIN) && act.keptBeginAgain.endings.includes(id), id + ' keeps BEGIN AGAIN');
for (const p of B.popupCopy) { const d = N[p.node]?.deathPopup;
  ok(d && ['id', 'title', 'description', 'button', 'artRef'].every((k) => d[k] === p[k]) && p.status === 'approved' && d.status === 'owner-approved' && N[p.node].endingArt === p.artRef, p.node + ' popup is not the approved copy'); }
ok(same(B.popupCopy.map((p) => [p.node, p.title, p.description, p.button]), [[FATAL, 'SIGNED FOR', 'Your delivery has reached the correct address.', 'BEGIN AGAIN']]), 'the bindings approve the one popup, word for word');
for (const id of ids) for (const k of Object.keys(N[id])) ok(contract.runtimeFields.node.includes(k) || contract.storyboardOnlyFields.node.includes(k), id + ' field ' + k + ' is not declared in the sync contract');

// 2. Rulings (and, from the Chapter 8 typography ruling, one sign paragraph) ---------------------------------------------------------------------------------------------------------------
g = 'rulings';
// The editorial revision (docs/162) sits on top and is undone first, byte for byte; `ruled` is the chapter under the rulings.
const ed9 = beforeEditorial(ROOT, 'story/chapters/chapter-09.draft.json');
ok(ed9.problems.length === 0, 'the editorial revision: ' + ed9.problems.join('; '));
const approved = JSON.parse(b9.text), ruled = JSON.parse(ed9.raw), now = JSON.parse(ed9.raw);
const WORDS = [['ch9_capsule', 3, 'lodges across the bowl', 'lodges upright in the bowl'], ['ch9_capsule_focus', 1, 'caught across the white porcelain', 'caught upright in the white porcelain']];
for (const [id, i, was, is] of WORDS) {
  const a = approved.nodes[id].text[i], n = ruled.nodes[id].text[i];
  ok(typeof a === 'string' && a.split(was).length === 2 && n === a.replace(was, is), id + ' paragraph ' + (i + 1) + ' is not the approved line with "across" -> "upright in"');
  ok(!JSON.stringify(N[id].text).includes('across the bowl. You') && !/caught across/.test(JSON.stringify(N[id].text)), id + ' still says across');
  now.nodes[id].text[i] = a;
}
ok(same(chapter.nodes[GOOD].hold, { after: 'Six seconds pass.', ms: 6000 }), 'ending C holds 6000 ms after "Six seconds pass."');
ok(same(ids.filter((id) => N[id].hold !== undefined), [GOOD]), 'only ending C holds');
{ const t = N[GOOD].text, at = t.indexOf(N[GOOD].hold.after);
  ok(N[GOOD].mode === 'narrative' && t.every((p) => typeof p === 'string') && at !== -1 && t.lastIndexOf(N[GOOD].hold.after) === at && at < t.length - 1, 'the hold follows one plain paragraph of the ending, and text follows it'); }
ok(contract.runtimeFields.node.at(-1) === 'hold' && act.contract.added === 'hold', 'the sync contract declares the hold');
// The sign paragraph: blank lines at the end of one sign, nothing else.
{ const a = approved.nodes.ch9_hall_notice.text[2], n = N.ch9_hall_notice.text[2];
  ok(n === a + '\n\n' && !/\n$/.test(a), 'the household notice\'s status lines gain only the blank line after them');
  now.nodes.ch9_hall_notice.text[2] = a; }
delete now.nodes[GOOD].hold; now.nodes[FATAL].deathPopup.status = 'draft';
// The two importer-contract corrections: the USE gesture's own check id, and the redeem result inside both outcomes.
{ const use = now.nodes.ch9_refill_focus.use.ch7_flathead_screwdriver, card = ruled.nodes.ch9_refill_focus.choices.find((c) => c.id === 'screw'), redeem = now.nodes.ch9_home_claim_offer.choices[0];
  ok(card.check.id === 'ch9_refill_screw_turn' && use.check.id === 'ch9_refill_screw_turn_use' && same({ ...use.check, id: card.check.id }, card.check) && same(card.effects, { set: { ch9_refill_screw_attempted: true } }) && same(use.effects, card.effects), 'the screwdriver card and its USE twin roll the same check under their own ids, once between them');
  use.check.id = 'ch9_refill_screw_turn';
  ok(redeem.id === 'redeem' && !redeem.result && same(redeem.pass.result, redeem.fail.result) && same(redeem.pass.result, approved.nodes.ch9_home_claim_offer.choices[0].result), 'the redeem result is the approved line, in both outcomes');
  redeem.result = redeem.pass.result; delete redeem.pass.result; delete redeem.fail.result;
  for (const k of ['pass', 'fail']) redeem[k] = Object.fromEntries(Object.keys(approved.nodes.ch9_home_claim_offer.choices[0][k]).map((x) => [x, redeem[k][x]]));
  now.nodes.ch9_home_claim_offer.choices[0] = Object.fromEntries(Object.keys(approved.nodes.ch9_home_claim_offer.choices[0]).map((x) => [x, redeem[x]])); } now.nodes[FATAL].notes = approved.nodes[FATAL].notes; now.development = approved.development;
ok(same(now, approved), 'the chapter differs from the approved narrative in more than the recorded corrections');
ok(act.chapter09.corrections.length === 10 && same(act.chapter09.corrections.map((c) => (c.node || '') + ':' + c.field), [':development.notForGameplay', ':development.reviewCheckpoint', 'ch9_capsule:text.3', 'ch9_capsule_focus:text.1', FATAL + ':deathPopup.status', FATAL + ':notes', 'ch9_hall_notice:text.2', 'ch9_refill_focus:use.ch7_flathead_screwdriver.check.id', 'ch9_home_claim_offer:choices.0', GOOD + ':hold']), 'the activation record lists exactly the ten corrections');
{ const cks = []; JSON.stringify(N, (k, v) => { if (k === 'check' && v && v.id) cks.push(v.id); return v; });
  ok(same(cks.sort(), ['ch9_capsule_pull', 'ch9_forwarded_parcel', 'ch9_refill_screw_turn', 'ch9_refill_screw_turn_use']) , 'three hidden checks, and the screwdriver\'s USE twin: ' + cks); }
ok(act.publishedBefore.pullRequest === 104 && act.chapter09.corrections.filter((c) => /PR #104/.test(c.ruling)).map((c) => c.field).join() === 'deathPopup.status,notes', 'the two changes storyboard PR #104 published are named as such');
ok(act.chapter08.corrections.length === 2 && same(act.chapter08.corrections.map((c) => c.node + ':' + c.field), ['ch8_front_door:choices', 'ch8_front_door:notes']), 'the hand-off record lists exactly the two corrections');
const bath = art.scenes['home/bathroom'], capsule = bath.states.find((s) => s.id === 'capsule'), clear = bath.states.find((s) => s.id === 'clear');
ok(act.catalog.record === 'scenes:home/bathroom#states:capsule' && same(capsule.selection, { at: act.catalog.after }) && capsule.notes.includes(CH9_ACTIVATION_RECORD) && !clear.notes.includes('ruling') && same(act.catalog.after, act.catalog.before.concat('chapter-09:' + FATAL)), 'the capsule state gains exactly the fatal node');
ok(same(B.assets.find((a) => a.state === 'capsule').nodes.map((n) => 'chapter-09:' + n).sort(), act.catalog.before.slice().sort()), 'the ruling starts from the bound capsule nodes');

// Every standalone sign (a run in capitals only) is its own paragraph, whichever conditional runs are shown (the Chapter 8 rule).
{ const val = (r) => (typeof r === 'string' ? r : r.desc), isSign = (s) => /[A-Z]/.test(s) && !/[a-z]/.test(s) && s.trim()[0] !== '"'; let signs = 0;
  // A first / return variant (docs/162) shows its own text alone: each is checked as a passage of its own.
  const passage = (a, at) => { if (!Array.isArray(a)) return;
    if (a.some((r) => r.text !== undefined)) { a.forEach((r, i) => passage([].concat(r.text), at + ' variant ' + (i + 1))); return; }
    const cond = a.map((r, i) => (r.if ? i : -1)).filter((i) => i >= 0);
    a.forEach((r) => { if (isSign(val(r))) signs++; });
    for (let m = 0; m < 1 << cond.length; m++) {
      const shown = a.filter((r, i) => !cond.includes(i) || (m >> cond.indexOf(i)) & 1).map(val);
      shown.forEach((s, i) => { if (!isSign(s)) return;
        ok(i === 0 || /\n$/.test(shown[i - 1]) || /^\n/.test(s), at + ': "' + s.trim() + '" shares a paragraph with the text before it');
        ok(i === shown.length - 1 || /\n$/.test(s) || /^\n/.test(shown[i + 1]), at + ': "' + s.trim() + '" shares a paragraph with the text after it'); });
    } };
  for (const id of ids) { passage(N[id].text, id); for (const e of [...N[id].choices, ...Object.values(N[id].show || {}), ...Object.values(N[id].use || {})]) { passage(e.result, id + '/' + (e.id || 'gesture')); for (const k of ['pass', 'fail']) if (e[k]) passage(e[k].result, id + '/' + (e.id || 'gesture') + ' ' + k); } }
  // 32 bound signs, and the panel alone on a return to the clock (docs/162, FR39).
  ok(signs === 33, 'standalone signs: ' + signs); }

// 3. Endings ---------------------------------------------------------------------------------------------------------------
g = 'endings';
const [suspend, accept] = N[CLOCK].choices;
ok(N[CLOCK].choices.length === 2 && suspend.id === 'suspend' && accept.id === 'accept', 'the final clock offers suspend and accept');
ok(same(suspend.if, { flag: UNLOCK }) && suspend.to === GOOD && !suspend.check, 'ending C needs ' + UNLOCK + ' and nothing else');
ok(accept.if === undefined && accept.to === BAD && !accept.check, 'accepting is always available and always gives ending D');
const into = (t) => ids.flatMap((id) => [...N[id].choices, ...Object.values(N[id].show || {}), ...Object.values(N[id].use || {})].filter((c) => [c.to, c.pass?.to, c.fail?.to].includes(t)).map((c) => id + '/' + (c.id || 'gesture')));
ok(same(into(GOOD), [CLOCK + '/suspend']) && same(into(BAD), [CLOCK + '/accept']), 'each surviving ending has exactly one way in');
ok(same(into(FATAL), ['ch9_capsule_commit/pull']) && N.ch9_capsule_commit.choices[0].fail.to === FATAL, 'the fatality is only the failed pull');
const setters = []; for (const [cid, ch] of Object.entries(chapters)) for (const [id, n] of Object.entries(ch.nodes)) JSON.stringify(n, (k, v) => { if (k === 'set' && v && Object.prototype.hasOwnProperty.call(v, UNLOCK)) setters.push(cid + ':' + id); return v; });
ok(same(setters, ['chapter-08:ch8_arrival_correction']), UNLOCK + ' is set only by the Chapter 8 correction request: ' + setters);
ok(same(N[GOOD].text, ['You go back to the bathroom.', 'You step inside and close the door behind you.', 'Six seconds pass.', 'No bells. No instructions.', 'Nobody applauds.']), 'ending C is not the approved text');
ok(N[BAD].text.at(-1) === 'You no longer have a place of employment.' && N[BAD].text.length === 7 && same(N[BAD].text, approved.nodes[BAD].text), 'ending D is not the approved text');
for (const id of [GOOD, BAD]) ok(!N[id].deathPopup && !N[id].endingArt && N[id].end === true, id + ' is a surviving ending with no popup');
ok(N[GOOD].scene === 'home/entrance_hall' && N[BAD].scene === 'home/bathroom', 'ending C stays in the hall, ending D returns to the bathroom');

// 4. Artwork ---------------------------------------------------------------------------------------------------------------
g = 'artwork';
const integ = gameIntegration(ROOT), byKey = new Map(artRecords(art).map((e) => [e.key, e]));
ok(B.assets.length === 12 && entries.length === 12 && new Set(B.assets.map((a) => a.sha256)).size === 12, 'the 12 approved files are distinct');
for (const e of entries) {
  const live = byKey.get(e.key); ok(!!live, e.key + ' is not registered'); if (!live) continue;
  const r = live.record, u = integ.byKey.get(e.key), proved = r.assetPath === r.suggestedFilename && u?.path === r.assetPath && u?.sha256 === e.s.sha256;
  ok(r.status === 'approved' ? r.assetPath === null : r.status === 'integrated' && proved, e.key + ' status ' + r.status + ' / path ' + r.assetPath);
  const pv = preview[e.key];
  ok(pv && pv.sha256 === e.s.sha256 && sha256(fs.readFileSync(R(pv.file))) === e.s.sha256, e.key + ' preview is not byte-exact');
  const c = checkContract(live, e.s.buf);
  ok(c.problems.length === 0 && c.png.transparent === 0 && c.png.partial === 0, e.key + ': ' + c.problems.join('; '));
  ok(approvedSha(r) === e.s.sha256 && r.notes.includes(BINDINGS), e.key + ' notes name its SHA-256 first, and the bindings');
  ok(/^art\/(scenes|focus|deaths)\/Ch9_home_sweet_home\//.test(r.suggestedFilename) && !/review|_v0\d|@\dx|4x/i.test(path.basename(pv?.file || '') + r.suggestedFilename), e.key + ' is not filed under the Chapter 9 folder');
  ok(/_314x206\.png$|_564x278\.png$/.test(e.s.rel), e.key + ' is not a native file');
}
ok(same(artRecords(art).filter((e) => /^(scenes|focus|deathScreens|portraits):home\//.test(e.key)).map((e) => e.key).sort(), entries.map((e) => e.key).sort()), 'the home/ records are exactly the 12 approved ones');
ok(!Object.keys(items).some((k) => k.startsWith('ch9_')) && !Object.keys(art.items || {}).some((k) => k.startsWith('ch9_')) && !Object.keys(art.portraits || {}).some((k) => k.startsWith('home/')), 'Chapter 9 adds no item and no portrait');
ok(LAYOUT.chapters.length === 10 && LAYOUT.chapters[9] === 'Ch9_home_sweet_home', 'the art layout map names the Chapter 9 folder');
for (const s of bath.states) ok(s.layer === 'replace' && same(Object.keys(s.selection), ['at']) && s.selection.at.every((n) => N[n.replace('chapter-09:', '')]?.scene === 'home/bathroom'), 'state ' + s.id + ' replaces the bathroom at its own nodes only');
ok(capsule.selection.at.every((n) => !clear.selection.at.includes(n)), 'the two bathroom states never share a node');
ok(Object.entries(art.scenes).filter(([k]) => k.startsWith('home/') && k !== 'home/bathroom').every(([, r]) => !r.states), 'only the bathroom has states');
// What each node shows, from the catalog alone, against the approved per-node bindings (with the one ruled exception).
const shown = (id) => { const n = N[id], st = (art.scenes[n.scene].states || []).find((s) => s.selection.at.includes('chapter-09:' + id));
  return { scene: n.scene, ...(st ? { state: st.id } : {}), ...(n.focus ? { focus: n.focus } : {}), ...(n.endingArt ? { endingArt: n.endingArt } : {}) }; };
const selected = (r) => r && ['approved', 'integrated', 'reused'].includes(r.status);
for (const id of ids) { const want = id === FATAL ? { ...B.byNode[id], state: 'capsule' } : B.byNode[id], got = shown(id), n = N[id];
  ok(same(Object.entries(got).sort(), Object.entries(want).sort()), id + ' shows ' + JSON.stringify(got) + ', bound ' + JSON.stringify(want));
  ok(selected(art.scenes[n.scene]) && (n.mode === 'focus' ? selected(art.focus[n.focus]) : !n.focus) && (!n.endingArt || selected(art.deathScreens[n.endingArt])), id + ' does not resolve its art'); }
ok(same(shown(BAD), { scene: 'home/bathroom' }) && same(shown(GOOD), { scene: 'home/entrance_hall' }), 'ending D shows the flooded base and ending C the hall');
ok(same(shown('ch9_cistern_ready'), { scene: 'home/bathroom', state: 'clear' }) && same(shown('ch9_capsule_commit'), { scene: 'home/bathroom', state: 'capsule' }), 'the states hold at the nodes before the endings');
const door = art.scenes[B.reuse.key], dp = preview['scenes:' + B.reuse.key];
ok(same(ids.filter((id) => N[id].scene === B.reuse.key), [B.reuse.node]) && door.status === 'integrated' && door.assetPath === B.reuse.assetPath && dp?.sha256 === B.reuse.sha256 && sha256(fs.readFileSync(R(dp.file))) === B.reuse.sha256, 'only the opening reuses the Chapter 8 front door, byte for byte');

console.log('Chapter 9 QA: ' + (fail ? fail + ' FAILED; ' : '') + Object.entries(group).map(([k, v]) => k + ' ' + v).join(', ') + ' passed (12 approved files over 40 nodes; 2 cylinder words, 1 hold, 1 state node, 1 sign paragraph, 2 importer-contract corrections recorded)');
process.exitCode = fail ? 1 : 0;
