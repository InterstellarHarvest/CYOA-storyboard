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
// Every EARLIER item any Chapter 6 condition names is held from the start. The items Chapter 6 itself gives (the
// inventory enhancement, docs/157) start absent and are tracked exactly through give / take. `lacks` is tested only on
// items Chapter 6 gives (chapterItems throws otherwise), so no condition is closed by holding more earlier items: every
// path open to a smaller arrival inventory is open here too.
import zlib from 'node:zlib';

// Full PNG decode to RGBA (8-bit gray / RGB / palette / gray-alpha / RGBA, non-interlaced).
export function decodeRGBA(buf) {
  let off = 8, w = 0, h = 0, depth = 0, ct = 0, il = 0, plte = null, trns = null; const idat = [];
  while (off < buf.length) {
    const len = buf.readUInt32BE(off), type = buf.toString('ascii', off + 4, off + 8), d = buf.subarray(off + 8, off + 8 + len);
    if (type === 'IHDR') { w = d.readUInt32BE(0); h = d.readUInt32BE(4); depth = d[8]; ct = d[9]; il = d[12]; }
    else if (type === 'PLTE') plte = d; else if (type === 'tRNS') trns = d; else if (type === 'IDAT') idat.push(d); else if (type === 'IEND') break;
    off += 12 + len;
  }
  if (depth !== 8 || il) throw Error('unsupported PNG (depth ' + depth + ', interlace ' + il + ')');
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
  const out = Buffer.alloc(w * h * 4);
  for (let i = 0; i < w * h; i++) {
    let r, g, b, al = 255;
    if (ct === 2) { r = px[i * 3]; g = px[i * 3 + 1]; b = px[i * 3 + 2]; }
    else if (ct === 6) { r = px[i * 4]; g = px[i * 4 + 1]; b = px[i * 4 + 2]; al = px[i * 4 + 3]; }
    else if (ct === 3) { const k = px[i]; r = plte[k * 3]; g = plte[k * 3 + 1]; b = plte[k * 3 + 2]; if (trns && k < trns.length) al = trns[k]; }
    else if (ct === 0) { r = g = b = px[i]; }
    else { r = g = b = px[i * 2]; al = px[i * 2 + 1]; }
    out[i * 4] = r; out[i * 4 + 1] = g; out[i * 4 + 2] = b; out[i * 4 + 3] = al;
  }
  return { w, h, ct, data: out };
}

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
  const items = new Set(), lacked = new Set(), given = new Set();
  const cond = (c) => { for (const [k, v] of Object.entries(c || {})) { if (k === 'has' || k === 'lacks') items.add(v); if (k === 'lacks') lacked.add(v); } };
  const gives = (fx) => { for (const e of Array.isArray(fx) ? fx : fx ? [fx] : []) { cond(e.if); for (const id of e.give || []) given.add(id); } };
  for (const n of Object.values(chapter.nodes)) {
    gives(n.effects);
    for (const t of Array.isArray(n.text) ? n.text : []) cond(t?.if);
    for (const c of [...(n.choices || []), ...['show', 'use'].flatMap((v) => Object.values(n[v] || {}))]) {
      cond(c.if); gives(c.effects); gives(c.pass?.effects); gives(c.fail?.effects); for (const m of c.check?.mods || []) cond(m.if);
    }
  }
  const unsound = [...lacked].filter((id) => !given.has(id));
  if (unsound.length) throw new Error('lacks on an item Chapter 6 does not give (the full-kit start would be unsound): ' + unsound.join(', '));
  return [...items].filter((id) => !given.has(id)).sort();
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
