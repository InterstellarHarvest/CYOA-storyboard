// Chapter 6 artwork state model (storyboard-only; docs/chapter-06/artwork/CH6_STORYBOARD_INTEGRATION_20261209.md).
//
// Rule semantics follow the game (game/js/rules.js `test` / `holds` / `apply`, read-only reference): a node's effects
// apply on entry, before anything is shown; a choice's effects apply before its check; a check records
// checks[id] = pass/fail and applies that side's effects. A condition is one AND-object of flag / notFlag / flagIs /
// has / lacks / passed / failed / untried.
//
// Two walks:
//
//  abstractStates(chapter, track, checks)  SOUND OVER-APPROXIMATION for exclusivity proofs. Only the flags in `track`
//    and the check results in `checks` are modelled; a condition part on any other flag is treated as "may hold", so every choice
//    that could be open is taken. The result contains every reachable (node, tracked-flags, checks) combination, and
//    possibly some unreachable ones: if no two images claim one surface in this superset, none ever can.
//
//  randomPlays(chapter, n, seed)   EXACT playthroughs (all flags, all choices uniformly at random) used as
//    witnesses that each binding is really shown in some reachable state.
//
// Every item any Chapter 6 condition names is held from the start. Chapter 6 never gives an item and never tests
// `lacks`, so every path open to a smaller inventory is open here too.

export function holds(c, s, track) {
  if (!c) return true;
  return Object.entries(c).every(([k, v]) => {
    const f = k === 'flagIs' ? v[0] : v;
    if (track && (k === 'flag' || k === 'notFlag' || k === 'flagIs') && !track.has(f)) return true; // unknown: may hold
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
}

function apply(fx, s, track) {
  for (const e of Array.isArray(fx) ? fx : fx ? [fx] : []) {
    // A conditional effect whose condition is unknown may or may not apply; the abstract walk forks on it.
    if (!holds(e.if, s, track)) continue;
    for (const [k, v] of Object.entries(e.set || {})) if (!track || track.has(k)) s.flags[k] = v;
    for (const id of e.take || []) s.inv = s.inv.filter((x) => x !== id);
    for (const id of e.give || []) if (!s.inv.includes(id)) s.inv.push(id);
  }
}

export function chapterItems(chapter) {
  const items = new Set();
  const cond = (c) => { for (const [k, v] of Object.entries(c || {})) if (k === 'has' || k === 'lacks') items.add(v); };
  for (const n of Object.values(chapter.nodes)) for (const c of [...(n.choices || []), ...['show', 'use'].flatMap((v) => Object.values(n[v] || {}))]) { cond(c.if); for (const m of c.check?.mods || []) cond(m.if); }
  return [...items].sort();
}

const actionsOf = (n) => [...(n.choices || []), ...['show', 'use'].flatMap((v) => Object.values(n[v] || {}))];
// Unknown-conditioned effects make the abstract walk fork: with and without the effect.
const unknownFx = (fx, s, track) => (Array.isArray(fx) ? fx : fx ? [fx] : []).some((e) => e.if && track && Object.entries(e.if).some(([k, v]) => ['flag', 'notFlag', 'flagIs'].includes(k) && !track.has(k === 'flagIs' ? v[0] : v)) && Object.keys(e.set || {}).some((f) => track.has(f)));

function successors(chapter, s, track, trackChecks) {
  const record = (checks, id, ok) => (!track || trackChecks.has(id) ? { ...checks, [id]: ok } : { ...checks });
  const N = chapter.nodes, out = [];
  const enter = (node, from) => {
    const t = { node, flags: { ...from.flags }, inv: [...from.inv], checks: { ...from.checks } };
    const variants = [t];
    if (unknownFx(N[node].effects, t, track)) { const u = { ...t, flags: { ...t.flags }, inv: [...t.inv], checks: { ...t.checks } }; variants.push(u); apply(N[node].effects, t, track); return variants; }
    apply(N[node].effects, t, track); return variants;
  };
  for (const c of actionsOf(N[s.node])) {
    if (!holds(c.if, s, track)) continue;
    const base = { flags: { ...s.flags }, inv: [...s.inv], checks: { ...s.checks } };
    const bases = [base];
    if (unknownFx(c.effects, base, track)) bases.push({ flags: { ...s.flags }, inv: [...s.inv], checks: { ...s.checks } });
    apply(c.effects, base, track);
    for (const b of bases) {
      if (c.check) {
        const add = (c.check.mods || []).filter((m) => holds(m.if, b, track)).reduce((z, m) => z + m.add, 0);
        const outcomes = new Set();
        for (let raw = 1; raw <= (c.check.sides || 6); raw++) outcomes.add(raw > (c.check.fumble || 0) && raw + add >= c.check.need);
        if (track) { outcomes.add(true); outcomes.add(false); } // modifiers on unknown flags: both sides possible
        for (const ok of outcomes) {
          const side = ok ? c.pass : c.fail; if (!side?.to) continue;
          const t = { flags: { ...b.flags }, inv: [...b.inv], checks: record(b.checks, c.check.id, ok) };
          apply(side.effects, t, track);
          out.push(...enter(side.to, t).map((x) => ({ state: x, via: c })));
        }
      } else if (c.to) out.push(...enter(c.to, b).map((x) => ({ state: x, via: c })));
    }
  }
  return out;
}

export function abstractStates(chapter, trackFlags, trackCheckIds = [], startFlags = {}) {
  const track = new Set(trackFlags), trackChecks = new Set(trackCheckIds);
  const key = (s) => s.node + '|' + [...track].filter((f) => f in s.flags).sort().map((f) => f + '=' + JSON.stringify(s.flags[f])).join(',')
    + '|' + [...s.inv].sort().join(',') + '|' + Object.keys(s.checks).sort().map((c) => c + '=' + s.checks[c]).join(',');
  const seen = new Map(), queue = [];
  const push = (s) => { const k = key(s); if (!seen.has(k)) { seen.set(k, s); queue.push(s); } };
  const start = { node: chapter.start, flags: { ...startFlags }, inv: chapterItems(chapter), checks: {} };
  apply(chapter.nodes[chapter.start].effects, start, track);
  push(start);
  while (queue.length) { const s = queue.shift(); if (chapter.nodes[s.node].end) continue; for (const { state } of successors(chapter, s, track, trackChecks)) push(state); }
  return [...seen.values()];
}

// Deterministic PRNG (mulberry32) so witness runs are reproducible.
function rng(seed) { let a = seed >>> 0; return () => { a = (a + 0x6D2B79F5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

// Exact playthroughs. visit(state) is called for every node presented (after its entry effects).
export function randomPlays(chapter, runs, seed, visit, maxSteps = 400) {
  const rand = rng(seed);
  for (let r = 0; r < runs; r++) {
    const s = { node: chapter.start, flags: {}, inv: chapterItems(chapter), checks: {} };
    apply(chapter.nodes[s.node].effects, s);
    visit(s);
    let cur = s;
    for (let step = 0; step < maxSteps && !chapter.nodes[cur.node].end; step++) {
      const next = successors(chapter, cur, null, null);
      if (!next.length) throw new Error('dead end at ' + cur.node);
      // A check offers its pass and fail successors: pick a choice first, then a side, so checks are not over-weighted.
      const byChoice = new Map(); for (const x of next) (byChoice.get(x.via) || byChoice.set(x.via, []).get(x.via)).push(x.state);
      const opts = [...byChoice.values()], pick = opts[Math.floor(rand() * opts.length)];
      cur = pick[Math.floor(rand() * pick.length)];
      visit(cur);
    }
  }
}
