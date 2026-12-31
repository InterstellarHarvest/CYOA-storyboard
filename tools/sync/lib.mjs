// Shared, dependency-free helpers for the canonical storyboard sync tools (docs/105).
//
// Record keys name every image record in story/artwork.draft.json, including nested variants:
//   scenes:<id>                     main 314x206 scene
//   scenes:<id>#portraitBackground  opaque 564x278 closer view behind an NPC foreground
//   scenes:<id>#states:<stateId>    conditional scene state (layer replace = opaque, overlay = transparent)
//   portraits:<id>                  transparent 564x278 NPC foreground (or the parent of complete views)
//   portraits:<id>#views:<scene>    opaque-complete 564x278 conversation view (the House)
//   portraits:<id>#layers:<role>    a listed layer of a reused layered portrait
//   items:<id>#slot / #inspect      96x96 inventory slot / 565x451 inspection art
//   focus:<id>                      564x278 Focus A close-up
//   focus:<id>#pages:<n>            one page of a paged Focus A close-up
//   deathScreens:<id>               death / ending vignette
import fs from 'node:fs';
import zlib from 'node:zlib';
import crypto from 'node:crypto';
import path from 'node:path';

export const SELECTED = ['approved', 'integrated', 'reused'];
export const STATUS_VALUES = ['not-started', 'prompted', 'generated', 'approved', 'integrated', 'reused'];
// Presentation formats a record may declare. 'opaque-complete' (docs/92) is an image container;
// the two NO-IMAGE formats (docs/137, Nate 2026-11-24) are owner-approved presentation decisions
// that must never carry an image: 'text-led' scenes keep the previous scene image on screen (C1),
// 'voice-only' speakers lead dialogue in Narrative B without a portrait (C2).
export const FORMATS = { 'opaque-complete': 'portraits', 'text-led': 'scenes', 'voice-only': 'portraits' };
export const NO_IMAGE_FORMATS = ['text-led', 'voice-only'];

export const sha256 = (buf) => crypto.createHash('sha256').update(buf).digest('hex');
export const readJson = (file) => JSON.parse(fs.readFileSync(file, 'utf8'));
export const writeJson = (file, value) => fs.writeFileSync(file, JSON.stringify(value, null, 2) + '\n');

// Every image record, in catalog order. `record` is the live object (mutations write through);
// `path` is the record's production assetPath (layers use `path`).
export function artRecords(art) {
  const out = [];
  const add = (key, record, extra) => out.push({ key, record, path: record.assetPath || record.path || null, ...extra });
  for (const [id, r] of Object.entries(art.scenes || {})) {
    add('scenes:' + id, r, { group: 'scenes', id });
    if (r.portraitBackground) add('scenes:' + id + '#portraitBackground', r.portraitBackground, { group: 'scenes', id, variant: 'portraitBackground', parent: r });
    (r.states || []).forEach((s) => add('scenes:' + id + '#states:' + s.id, s, { group: 'scenes', id, variant: 'states:' + s.id, parent: r }));
  }
  for (const [id, r] of Object.entries(art.portraits || {})) {
    add('portraits:' + id, r, { group: 'portraits', id });
    for (const [scene, v] of Object.entries(r.views || {})) add('portraits:' + id + '#views:' + scene, v, { group: 'portraits', id, variant: 'views:' + scene, parent: r });
    (r.layers || []).forEach((l) => add('portraits:' + id + '#layers:' + l.role, l, { group: 'portraits', id, variant: 'layers:' + l.role, parent: r, layer: true }));
  }
  for (const [id, r] of Object.entries(art.items || {})) {
    for (const v of Object.keys(r)) if (r[v] && typeof r[v] === 'object') add('items:' + id + '#' + v, r[v], { group: 'items', id, variant: v });
  }
  for (const [id, r] of Object.entries(art.focus || {})) {
    add('focus:' + id, r, { group: 'focus', id });
    (r.pages || []).forEach((p, i) => add('focus:' + id + '#pages:' + (i + 1), p, { group: 'focus', id, variant: 'pages:' + (i + 1), parent: r }));
  }
  for (const [id, r] of Object.entries(art.deathScreens || {})) add('deathScreens:' + id, r, { group: 'deathScreens', id });
  return out;
}

// A layer has no status of its own: it inherits its portrait's.
export const statusOf = (entry) => (entry.layer ? entry.parent.status : entry.record.status) || 'not-started';

// Expected kind/size/alpha for an image record. alpha: 'transparent' = must contain transparent
// pixels; 'opaque' = every pixel alpha 255. null = not constrained.
export function contractFor(entry) {
  const r = entry.record;
  const dims = (r.dimensions || (entry.layer ? entry.parent.dimensions : '') || '').match(/^(\d+)x(\d+)$/);
  const size = dims ? [Number(dims[1]), Number(dims[2])] : null;
  let alpha = null;
  const kind = r.kind || (entry.layer ? 'portrait-layer' : '');
  if (kind === 'scene' || kind === 'portrait-background' || kind === 'portrait-view' || kind === 'focus' || kind === 'focus-page' || kind === 'item-inspect' || kind === 'death-screen') alpha = 'opaque';
  if (kind === 'scene-state') alpha = r.layer === 'overlay' ? 'transparent' : 'opaque';
  if (kind === 'portrait') alpha = 'transparent';
  if (kind === 'item-slot') alpha = 'transparent';
  if (entry.layer) alpha = r.role === 'background' ? 'opaque' : 'transparent';
  return { kind, size, alpha };
}

// Minimal PNG decoder (8-bit gray/RGB/RGBA/palette, non-interlaced): enough to prove size and the
// transparency contract without a dependency.
export function decodePng(buf) {
  if (buf.length < 33 || buf.readUInt32BE(0) !== 0x89504e47) throw Error('not a PNG');
  let off = 8, width = 0, height = 0, depth = 0, ctype = 0, interlace = 0, plte = null, trns = null;
  const idat = [];
  while (off < buf.length) {
    const len = buf.readUInt32BE(off), type = buf.toString('ascii', off + 4, off + 8), data = buf.subarray(off + 8, off + 8 + len);
    if (type === 'IHDR') { width = data.readUInt32BE(0); height = data.readUInt32BE(4); depth = data[8]; ctype = data[9]; interlace = data[12]; }
    else if (type === 'PLTE') plte = data;
    else if (type === 'tRNS') trns = data;
    else if (type === 'IDAT') idat.push(data);
    else if (type === 'IEND') break;
    off += 12 + len;
  }
  const info = { width, height, depth, colorType: ctype };
  if (depth !== 8 || interlace) return { ...info, decoded: false };
  const channels = { 0: 1, 2: 3, 3: 1, 4: 2, 6: 4 }[ctype];
  const raw = zlib.inflateSync(Buffer.concat(idat));
  const stride = width * channels, px = Buffer.alloc(stride * height);
  let prev = Buffer.alloc(stride);
  for (let y = 0; y < height; y++) {
    const f = raw[y * (stride + 1)], line = raw.subarray(y * (stride + 1) + 1, (y + 1) * (stride + 1)), cur = px.subarray(y * stride, (y + 1) * stride);
    for (let x = 0; x < stride; x++) {
      const a = x >= channels ? cur[x - channels] : 0, b = prev[x], c = x >= channels ? prev[x - channels] : 0;
      let v = line[x];
      if (f === 1) v += a; else if (f === 2) v += b; else if (f === 3) v += (a + b) >> 1;
      else if (f === 4) { const p = a + b - c, pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c); v += pa <= pb && pa <= pc ? a : pb <= pc ? b : c; }
      cur[x] = v & 255;
    }
    prev = cur;
  }
  let transparent = 0, partial = 0;
  for (let i = 0; i < width * height; i++) {
    let al = 255;
    if (ctype === 6) al = px[i * 4 + 3];
    else if (ctype === 4) al = px[i * 2 + 1];
    else if (ctype === 3 && trns) { const idx = px[i]; al = idx < trns.length ? trns[idx] : 255; }
    if (al === 0) transparent++; else if (al < 255) partial++;
  }
  return { ...info, decoded: true, transparent, partial, pixels: width * height };
}

export function checkContract(entry, buf) {
  const c = contractFor(entry), problems = [];
  let png;
  try { png = decodePng(buf); } catch (e) { return { problems: ['not a readable PNG: ' + e.message] }; }
  if (c.size && (png.width !== c.size[0] || png.height !== c.size[1])) problems.push('is ' + png.width + 'x' + png.height + ', record says ' + c.size.join('x'));
  if (png.decoded && c.alpha === 'opaque' && (png.transparent || png.partial)) problems.push('must be opaque but has ' + (png.transparent + png.partial) + ' non-opaque pixels');
  if (png.decoded && c.alpha === 'transparent' && !png.transparent) problems.push('must be a transparent RGBA foreground/overlay but has no transparent pixels');
  return { problems, png, contract: c };
}

// The final editorial revision (storyboard docs/162) sits on top of every earlier activation, hand-off, sign and artwork
// record: docs/editorial/EDITORIAL_REVISION_162.json undone first, byte for byte. The current file must be the record's
// after-blob and the undone file its before-blob, so a later edit cannot hide behind it. A file the record does not name, or
// a tree without the record: the file unchanged.
export const EDITORIAL_RECORD = 'docs/editorial/EDITORIAL_REVISION_162.json';
export const gitBlob = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
export function undoEditorial(root, rel, raw) {
  const file = path.join(root, EDITORIAL_RECORD), rec = fs.existsSync(file) ? readJson(file).files[rel] : null;
  if (!rec) return { raw, problems: [] };
  const problems = [], lines = raw.toString('utf8').split('\n');
  if (rec.after?.gitBlob !== gitBlob(raw)) problems.push(rel + ' is ' + gitBlob(raw) + ', not the narrative ' + rec.after?.gitBlob + ' the editorial revision record names');
  for (const h of [...(rec.hunks || [])].reverse()) lines.splice(h.line, h.count, ...h.before);
  const before = Buffer.from(lines.join('\n'), 'utf8');
  if (gitBlob(before) !== rec.before?.gitBlob) problems.push('undoing the editorial revision of ' + rel + ' gives ' + gitBlob(before) + ', not the recorded narrative ' + rec.before?.gitBlob);
  return { raw: before, problems };
}
// The file as it stood before the editorial revision.
export const beforeEditorial = (root, rel) => undoEditorial(root, rel, fs.readFileSync(path.join(root, rel)));

// Chapter 6 gameplay activation (docs/156): the chapter file with the recorded activation corrections undone, in place
// (docs/chapter-06/integration/CH6_ACTIVATION_156.json). The artwork was produced and bound for that narrative, so the
// Chapter 6 art tools pin its git blob. Every recorded field must hold exactly its recorded value now, and the record's
// own after-blob must be the current file's: a later narrative edit cannot hide behind the activation.
export function ch6NarrativeAsBound(root) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const current = fs.readFileSync(path.join(root, 'story/chapters/chapter-06.draft.json'));
  const act = path.join(root, 'docs/chapter-06/integration/CH6_ACTIVATION_156.json');
  const problems = [];
  // The Chapter 6 -> 7 hand-off (docs/158) sits on top of everything: undo it first, then the inventory enhancement (docs/157).
  // The editorial revision (docs/162) sits above that.
  const ed = undoEditorial(root, 'story/chapters/chapter-06.draft.json', current), h7 = ch6UndoCh7Handoff(root, ed.raw);
  problems.push(...ed.problems, ...h7.problems);
  const enh = ch6UndoInventoryEnhancement(root, h7.raw);
  problems.push(...enh.problems);
  const raw = enh.raw;
  if (!fs.existsSync(act)) return { blob: gitBlobOf(raw), currentBlob: gitBlobOf(current), problems, corrections: 0, enhancement: enh.summary };
  const rec = readJson(act), ch = JSON.parse(raw.toString('utf8'));
  if (rec.narrativeAfter?.gitBlob !== gitBlobOf(raw)) problems.push('chapter-06 is ' + gitBlobOf(raw) + ', not the activated narrative ' + rec.narrativeAfter?.gitBlob + ' the activation record names');
  for (const c of rec.chapterCorrections || []) {
    const keys = c.field.split('.'), last = keys.pop(), host = keys.reduce((x, k) => x && x[k], ch);
    if (!host || JSON.stringify(host[last]) !== JSON.stringify(c.after)) problems.push('chapter-06 ' + c.field + ' is not its recorded activated value');
    if (host) host[last] = c.before;
  }
  // Popup-status corrections (owner ruling 2026-12-09): only deathPopup.status of the recorded fatal nodes.
  for (const c of (rec.popupCorrections && rec.popupCorrections.nodes) || []) {
    const p = ch.nodes?.[c.node]?.deathPopup;
    if (c.field !== 'deathPopup.status' || !p || p.status !== c.after) problems.push('chapter-06 ' + c.node + ' deathPopup.status is not its recorded value');
    if (p) p.status = c.before;
  }
  const blob = gitBlobOf(Buffer.from(JSON.stringify(ch, null, 2) + '\n'));
  if (blob !== rec.narrativeBefore?.gitBlob) problems.push('undoing the activation gives ' + blob + ', not the recorded narrative ' + rec.narrativeBefore?.gitBlob);
  return { blob, currentBlob: gitBlobOf(current), problems, corrections: (rec.chapterCorrections || []).length, popupCorrections: ((rec.popupCorrections && rec.popupCorrections.nodes) || []).length, enhancement: enh.summary };
}

// Chapter 6 inventory continuity enhancement (storyboard docs/157): the recorded delta
// (docs/chapter-06/integration/CH6_INVENTORY_ENHANCEMENT_157.json) undone in reverse order. The current file must be the
// record's narrativeAfter and the undone file its narrativeBefore (the activated narrative), byte for byte; every
// recorded node, card and text run must still hold exactly its recorded value. Without the record: the file unchanged.
export const CH6_ENHANCEMENT_RECORD = 'docs/chapter-06/integration/CH6_INVENTORY_ENHANCEMENT_157.json';
export function ch6UndoInventoryEnhancement(root, raw) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const file = path.join(root, CH6_ENHANCEMENT_RECORD);
  if (!fs.existsSync(file)) return { raw, problems: [], summary: null };
  const rec = readJson(file), problems = [], same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
  if (rec.narrativeAfter?.gitBlob !== gitBlobOf(raw)) problems.push('chapter-06 is ' + gitBlobOf(raw) + ', not the enhanced narrative ' + rec.narrativeAfter?.gitBlob + ' the enhancement record names');
  const ch = JSON.parse(raw.toString('utf8')), N = ch.nodes || {};
  for (const a of rec.addedNodes || []) {
    if (!same(N[a.id], a.node)) problems.push('enhancement node ' + a.id + ' is not its recorded value');
    delete N[a.id];
  }
  for (const r of [...(rec.insertedTextRuns || [])].reverse()) {
    const t = N[r.node]?.text;
    if (!Array.isArray(t) || !same(t[r.index], r.run)) { problems.push('enhancement text run ' + r.node + '[' + r.index + '] is not its recorded value'); continue; }
    t.splice(r.index, 1);
  }
  for (const r of [...(rec.replacedTextRuns || [])].reverse()) {
    const t = N[r.node]?.text;
    if (!Array.isArray(t) || !same(t[r.index], r.after)) { problems.push('enhancement text run ' + r.node + '[' + r.index + '] is not its recorded replacement'); continue; }
    t[r.index] = r.before;
  }
  for (const c of [...(rec.insertedChoices || [])].reverse()) {
    const list = N[c.node]?.choices;
    if (!Array.isArray(list) || !same(list[c.index], c.choice)) { problems.push('enhancement card ' + c.node + '/' + c.choice?.id + ' is not its recorded value'); continue; }
    list.splice(c.index, 1);
  }
  const before = Buffer.from(JSON.stringify(ch, null, 2) + '\n');
  if (gitBlobOf(before) !== rec.narrativeBefore?.gitBlob) problems.push('undoing the enhancement gives ' + gitBlobOf(before) + ', not the recorded narrative ' + rec.narrativeBefore?.gitBlob);
  return { raw: before, problems, summary: { nodes: (rec.addedNodes || []).map((a) => a.id), items: rec.items || [], flags: rec.flags || [] } };
}

// Chapter 7 gameplay activation (storyboard docs/158): the chapter file with the recorded activation corrections undone
// (docs/chapter-07/integration/CH7_ACTIVATION_158.json), in place. The Chapter 7 artwork was bound for that narrative
// (CH7_CANONICAL_BINDINGS_20261219.json narrativeBlob). Every recorded field must hold exactly its recorded value now, the
// record's after-blob must be the current file, and undoing must give exactly its before-blob. Without the record: the file.
export const CH7_ACTIVATION_RECORD = 'docs/chapter-07/integration/CH7_ACTIVATION_158.json';
export function ch7NarrativeAsBound(root) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const current = fs.readFileSync(path.join(root, 'story/chapters/chapter-07.draft.json'));
  const act = path.join(root, CH7_ACTIVATION_RECORD);
  // The Chapter 7 -> 8 hand-off (docs/159) sits on top of the activation: undo it first.
  // The editorial revision (docs/162) sits above that.
  const ed = undoEditorial(root, 'story/chapters/chapter-07.draft.json', current), h8 = undoTextCorrections(root, 'chapter07', 'chapter-07', ed.raw), raw = Buffer.from(h8.text, 'utf8');
  h8.problems.unshift(...ed.problems);
  if (!fs.existsSync(act)) return { blob: gitBlobOf(raw), currentBlob: gitBlobOf(current), problems: h8.problems, corrections: 0, popupCorrections: 0, text: h8.text };
  const rec = readJson(act).chapter07 || {}, problems = [...h8.problems], ch = JSON.parse(h8.text);
  if (rec.narrativeAfter?.gitBlob !== gitBlobOf(raw)) problems.push('chapter-07 is ' + gitBlobOf(raw) + ', not the activated narrative ' + rec.narrativeAfter?.gitBlob + ' the activation record names');
  // The compact authored layout is kept: every correction is one exact, unique text replacement, and its field must hold
  // exactly its recorded value. Undoing replaces each `after` text (found exactly once) by its `before` text.
  const at = (o, field) => field.split('.').reduce((x, k) => x && x[k], o);
  for (const c of rec.chapterCorrections || []) if (JSON.stringify(at(ch, c.field)) !== JSON.stringify(c.after)) problems.push('chapter-07 ' + c.field + ' is not its recorded activated value');
  for (const c of rec.popupCorrections || []) if (c.field !== 'deathPopup.status' || ch.nodes?.[c.node]?.deathPopup?.status !== c.after) problems.push('chapter-07 ' + c.node + ' deathPopup.status is not its recorded value');
  let text = h8.text;
  for (const c of rec.entryCorrections || []) if (JSON.stringify(c.field.split('.').reduce((x, k) => x && x[k], ch.nodes?.[c.node])) !== JSON.stringify(c.after)) problems.push('chapter-07 ' + c.node + ' ' + c.field + ' is not its recorded value');
  for (const r of rec.runRemovals || []) {
    const res = ch.nodes?.[r.node]?.choices?.find((x) => x.id === r.choice)?.[r.outcome]?.result;
    if (!Array.isArray(res) || res.some((x) => JSON.stringify(x) === JSON.stringify(r.removed))) problems.push('chapter-07 ' + r.node + '/' + r.choice + ' ' + r.outcome + ' still holds the removed run');
  }
  for (const c of [...(rec.chapterCorrections || []), ...(rec.popupCorrections || []), ...(rec.entryCorrections || []), ...(rec.runRemovals || [])]) {
    const i = text.indexOf(c.text?.after);
    if (!c.text || i === -1 || text.indexOf(c.text.after, i + 1) !== -1) { problems.push('chapter-07 correction ' + (c.field || c.node) + ': its activated text is not present exactly once'); continue; }
    text = text.slice(0, i) + c.text.before + text.slice(i + c.text.after.length);
  }
  const blob = gitBlobOf(Buffer.from(text, 'utf8'));
  if (blob !== rec.narrativeBefore?.gitBlob) problems.push('undoing the Chapter 7 activation gives ' + blob + ', not the recorded narrative ' + rec.narrativeBefore?.gitBlob);
  return { blob, currentBlob: gitBlobOf(current), problems, corrections: (rec.chapterCorrections || []).length, popupCorrections: (rec.popupCorrections || []).length, text };
}

// The Chapter 6 -> 7 hand-off (storyboard docs/158): CH7_ACTIVATION_158.json chapter06 undone in place (JSON level; the
// Chapter 6 file is canonically serialized). The current file must be its narrativeAfter, the undone file its
// narrativeBefore. Without the record: the file unchanged.
export function ch6UndoCh7Handoff(root, raw) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const file = path.join(root, CH7_ACTIVATION_RECORD);
  if (!fs.existsSync(file)) return { raw, problems: [] };
  const rec = readJson(file).chapter06 || {}, problems = [];
  if (rec.narrativeAfter?.gitBlob !== gitBlobOf(raw)) problems.push('chapter-06 is ' + gitBlobOf(raw) + ', not the hand-off narrative ' + rec.narrativeAfter?.gitBlob + ' the Chapter 7 activation record names');
  const ch = JSON.parse(raw.toString('utf8'));
  for (const h of rec.handoffCorrections || []) {
    const n = ch.nodes?.[h.node];
    if (!n || JSON.stringify(n.choices) !== JSON.stringify(h.after)) problems.push('chapter-06 ' + h.node + ' is not its recorded hand-off');
    if (n) n.choices = h.before;
  }
  for (const c of rec.chapterCorrections || []) {
    const keys = c.field.split('.'), last = keys.pop(), host = keys.reduce((x, k) => x && x[k], ch);
    if (!host || JSON.stringify(host[last]) !== JSON.stringify(c.after)) problems.push('chapter-06 ' + c.field + ' is not its recorded hand-off value');
    if (host) host[last] = c.before;
  }
  const before = Buffer.from(JSON.stringify(ch, null, 2) + '\n');
  if (gitBlobOf(before) !== rec.narrativeBefore?.gitBlob) problems.push('undoing the Chapter 6 -> 7 hand-off gives ' + gitBlobOf(before) + ', not the recorded narrative ' + rec.narrativeBefore?.gitBlob);
  return { raw: before, problems };
}

// Chapter 8 gameplay activation (storyboard docs/159): CH8_ACTIVATION_159.json. Section `chapter08` holds the activation of
// Chapter 8 itself, section `chapter07` the Chapter 7 -> 8 hand-off. Each correction names a field (within a node, when `node`
// is given) that must hold exactly its recorded `after` value now, and one exact, unique text replacement that undoes it. The
// current file must be the section's narrativeAfter, the undone file its narrativeBefore. Without the record: the file.
export const CH8_ACTIVATION_RECORD = 'docs/chapter-08/integration/CH8_ACTIVATION_159.json';
function undoTextCorrections(root, section, label, current, record = CH8_ACTIVATION_RECORD, what = 'Chapter 8 activation') {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const file = path.join(root, record);
  let text = current.toString('utf8');
  if (!fs.existsSync(file)) return { text, problems: [], corrections: 0 };
  const rec = readJson(file)[section] || {}, problems = [], ch = JSON.parse(text);
  if (rec.narrativeAfter?.gitBlob !== gitBlobOf(current)) problems.push(label + ' is ' + gitBlobOf(current) + ', not the narrative ' + rec.narrativeAfter?.gitBlob + ' the ' + what + ' record names');
  for (const c of rec.corrections || []) {
    const name = label + ' ' + (c.node ? c.node + ' ' : '') + c.field;
    const now = c.field.split('.').reduce((x, k) => x && x[k], c.node ? ch.nodes?.[c.node] : ch);
    if (JSON.stringify(now) !== JSON.stringify(c.after)) problems.push(name + ' is not its recorded value');
    const i = text.indexOf(c.text?.after);
    if (!c.text || i === -1 || text.indexOf(c.text.after, i + 1) !== -1) { problems.push(name + ': its recorded text is not present exactly once'); continue; }
    text = text.slice(0, i) + c.text.before + text.slice(i + c.text.after.length);
  }
  const blob = gitBlobOf(Buffer.from(text, 'utf8'));
  if (blob !== rec.narrativeBefore?.gitBlob) problems.push('undoing the ' + what + ' of ' + label + ' gives ' + blob + ', not the recorded narrative ' + rec.narrativeBefore?.gitBlob);
  return { text, problems, corrections: (rec.corrections || []).length };
}
// The Chapter 8 narrative its artwork was bound for (CH8_APPROVED_ART_BINDINGS.json chapterGitBlob).
export function ch8NarrativeAsBound(root) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  // The editorial revision (docs/162) sits on top of everything: undo it first, then the Chapter 8 -> 9 hand-off (docs/161),
  // then the sign paragraphs, then the activation.
  const current = fs.readFileSync(path.join(root, 'story/chapters/chapter-08.draft.json'));
  const ed = undoEditorial(root, 'story/chapters/chapter-08.draft.json', current), h9 = ch8UndoCh9Handoff(root, ed.raw);
  const p = ch8UndoSignParagraphs(root, h9.raw), u = undoTextCorrections(root, 'chapter08', 'chapter-08', p.raw);
  return { ...u, problems: [...ed.problems, ...h9.problems, ...p.problems, ...u.problems], blob: gitBlobOf(Buffer.from(u.text, 'utf8')), currentBlob: gitBlobOf(current) };
}
// Chapter 9 gameplay activation (storyboard docs/161): CH9_ACTIVATION_161.json, in the form of the Chapter 8 record. Section
// `chapter09` holds the activation of Chapter 9 itself, with the owner's two-word cylinder ruling and the six-second hold of
// ending C; section `chapter08` the Chapter 8 -> 9 hand-off. Without the record: the files unchanged.
export const CH9_ACTIVATION_RECORD = 'docs/chapter-09/integration/CH9_ACTIVATION_161.json';
export function ch8UndoCh9Handoff(root, raw) {
  const u = undoTextCorrections(root, 'chapter08', 'chapter-08', raw, CH9_ACTIVATION_RECORD, 'Chapter 8 -> 9 hand-off');
  return { raw: Buffer.from(u.text, 'utf8'), problems: u.problems, corrections: u.corrections };
}
// The Chapter 9 narrative its artwork was bound for (CH9_APPROVED_ART_BINDINGS.json chapterGitBlob).
export function ch9NarrativeAsBound(root) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const current = fs.readFileSync(path.join(root, 'story/chapters/chapter-09.draft.json')), ed = undoEditorial(root, 'story/chapters/chapter-09.draft.json', current);
  const u = undoTextCorrections(root, 'chapter09', 'chapter-09', ed.raw, CH9_ACTIVATION_RECORD, 'Chapter 9 activation');
  return { ...u, problems: [...ed.problems, ...u.problems], blob: gitBlobOf(Buffer.from(u.text, 'utf8')), currentBlob: gitBlobOf(current) };
}
// The sign paragraphs (docs/159 section 6): CH8_SIGN_PARAGRAPHS_159.json, on top of the activation, undone first. Each recorded
// run must hold exactly its `after` text, which is its `before` text with blank lines at the edges and nothing else. The
// current file must be the record's narrativeAfter, the undone file its narrativeBefore. Without the record: the file unchanged.
export const CH8_SIGN_PARAGRAPHS_RECORD = 'docs/chapter-08/integration/CH8_SIGN_PARAGRAPHS_159.json';
export function ch8UndoSignParagraphs(root, raw) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const file = path.join(root, CH8_SIGN_PARAGRAPHS_RECORD);
  if (!fs.existsSync(file)) return { raw, problems: [], signs: [] };
  const rec = readJson(file), problems = [], ch = JSON.parse(raw.toString('utf8'));
  if (rec.narrativeAfter?.gitBlob !== gitBlobOf(raw)) problems.push('chapter-08 is ' + gitBlobOf(raw) + ', not the narrative ' + rec.narrativeAfter?.gitBlob + ' the sign paragraph record names');
  for (const s of rec.signs || []) {
    const keys = s.path.slice(), last = keys.pop(), host = keys.reduce((x, k) => x && x[k], ch.nodes?.[s.node]), name = 'chapter-08 ' + s.node + ' ' + s.path.join('.');
    if (!host || host[last] !== s.after) { problems.push(name + ' is not its recorded sign paragraph'); continue; }
    if (s.after === s.before || s.after.replace(/^\n\n|\n\n$/g, '') !== s.before) problems.push(name + ' changes more than the blank lines around the sign');
    host[last] = s.before;
  }
  const before = Buffer.from(JSON.stringify(ch, null, 2) + '\n');
  if (gitBlobOf(before) !== rec.narrativeBefore?.gitBlob) problems.push('undoing the sign paragraphs gives ' + gitBlobOf(before) + ', not the recorded narrative ' + rec.narrativeBefore?.gitBlob);
  return { raw: before, problems, signs: rec.signs || [] };
}

// The game build integration report (story/game-integration.json, written by the game's sync.js publish): key -> { path,
// sha256 } of every image that build uses, plus its game provenance. An `integrated` record is proved by appearing here once,
// at its assetPath, with the SHA-256 its approval notes name first (docs/105 step 4; Chapter 6 reconciliation, docs/156).
export function gameIntegration(root) {
  const f = path.join(root, 'story/game-integration.json');
  if (!fs.existsSync(f)) return { game: null, byKey: new Map() };
  const rep = readJson(f), byKey = new Map();
  for (const i of rep.images || []) byKey.set(i.key, byKey.has(i.key) ? null : { path: i.path, sha256: i.sha256 });
  return { game: rep.game || null, byKey };
}

// The final release artwork corrections (storyboard docs/162): FINAL_RELEASE_ART_162.json records every change they made to the
// artwork catalog (new approved bytes, three added records, one narrowed selection) and to Chapter 3 (one pose key).
// beforeFinalReleaseArt gives the catalog, previews and game report as they stood before it, so the earlier chapter proofs keep
// proving, unchanged, exactly the pictures that were approved then; `file(rel)` maps a superseded preview to its kept original.
// Every recorded field must hold exactly its recorded value now, and every kept original its recorded bytes; the production
// path, status and build follow the canonical pipeline (docs/105), so only those may move. Without the record: the files.
export const FINAL_RELEASE_ART_RECORD = 'docs/final-release/FINAL_RELEASE_ART_162.json';
export function beforeFinalReleaseArt(root) {
  const S = (p) => path.join(root, p), same = (a, b) => JSON.stringify(a) === JSON.stringify(b), clone = (x) => JSON.parse(JSON.stringify(x));
  const art = readJson(S('story/artwork.draft.json')), preview = readJson(S('story/artwork-preview.json')).images, integ = gameIntegration(root);
  const kept = new Map(), file = (rel) => kept.get(rel) || rel, problems = [], live = clone(art);
  if (!fs.existsSync(S(FINAL_RELEASE_ART_RECORD))) return { rec: null, art, live, preview, integ, file, problems, keys: new Set() };
  const rec = readJson(S(FINAL_RELEASE_ART_RECORD)), byKey = () => new Map(artRecords(art).map((e) => [e.key, e]));
  const at = byKey();
  // A death screen's selectedSource names the build's branch, which moves from review to main; its bytes and path may not.
  const norm = (c, v) => (c.field === 'selectedSource' ? { ...v, branch: null } : v);
  for (const a of rec.additions) {
    const e = at.get(a.key), p = preview[a.key], u = integ.byKey.get(a.key);
    if (!e || !same({ ...e.record, status: null }, { ...a.record, status: null }) || !SELECTED.includes(e.record.status)) problems.push(a.key + ' is not its recorded addition');
    if (!p || p.sha256 !== a.sha256 || sha256(fs.readFileSync(S(p.file))) !== a.sha256) problems.push(a.key + ': its preview is not the approved bytes');
    if (u && (u.sha256 !== a.sha256 || u.path !== a.path)) problems.push(a.key + ': the game build uses other bytes or another path');
    delete preview[a.key]; integ.byKey.delete(a.key);
    const [group, rest] = [a.key.slice(0, a.key.indexOf(':')), a.key.slice(a.key.indexOf(':') + 1)], [id, v] = rest.split('#');
    if (!v) delete art[group][id];
    else { const host = art[group][id]; host.states = (host.states || []).filter((s) => 'states:' + s.id !== v); if (!host.states.length) delete host.states; }
  }
  for (const c of rec.selections) {
    const r = at.get(c.key)?.record;
    if (!r || !same(r[c.field], c.after)) problems.push(c.key + ' ' + c.field + ' is not its recorded value');
    if (r) r[c.field] = c.before;
  }
  for (const x of rec.replacements) {
    const r = at.get(x.key)?.record, p = preview[x.key], u = integ.byKey.get(x.key);
    if (!r || !p) { problems.push(x.key + ': no such record or preview'); continue; }
    if (r.assetPath !== x.path || !SELECTED.includes(r.status)) problems.push(x.key + ' is not selected at ' + x.path);
    for (const c of x.changes) { if (!same(norm(c, r[c.field]), norm(c, c.after))) problems.push(x.key + ' ' + c.field + ' is not its recorded value'); if (c.before === null) delete r[c.field]; else r[c.field] = c.before; }
    if (p.sha256 !== x.after.sha256 || sha256(fs.readFileSync(S(p.file))) !== x.after.sha256) problems.push(x.key + ': its preview is not the approved correction');
    if (!fs.existsSync(S(x.before.file)) || sha256(fs.readFileSync(S(x.before.file))) !== x.before.sha256) problems.push(x.key + ': its superseded original is not kept at ' + x.before.file);
    if (u && u.path !== x.path) problems.push(x.key + ': the game build uses it at another path');
    r.status = x.before.status; p.sha256 = x.before.sha256; kept.set(p.file, x.before.file);
    // Until a build uses the correction, its preview cites the approved package; before it, the build that used the original.
    if (u && p.source.commit === x.after.source.commit) p.source = { repo: integ.game.repo, ref: integ.game.branch, commit: integ.game.commit, path: x.path };
    if (u) integ.byKey.set(x.key, { path: x.path, sha256: x.before.sha256 });
  }
  return { rec, art, live, preview, integ, file, problems, keys: new Set([...rec.replacements, ...rec.additions, ...rec.selections].map((x) => x.key)) };
}
// Put the recorded corrections back on a catalog rebuilt from the earlier approvals: every recorded record keeps its live value.
export function restoreFinalReleaseArt(root, art) {
  const b = beforeFinalReleaseArt(root);
  if (!b.rec) return art;
  const live = new Map(artRecords(b.live).map((e) => [e.key, e.record])), now = new Map(artRecords(art).map((e) => [e.key, e.record]));
  for (const x of [...b.rec.replacements, ...b.rec.selections]) { const r = now.get(x.key); for (const k of Object.keys(r)) delete r[k]; Object.assign(r, live.get(x.key)); }
  for (const group of new Set(b.rec.additions.map((a) => a.key.slice(0, a.key.indexOf(':'))))) {
    for (const [id, r] of Object.entries(b.live[group])) if (r.states && art[group][id]) art[group][id].states = r.states.map((s) => now.get(group + ':' + id + '#states:' + s.id) || s);
    if (Object.keys(b.live[group]).some((id) => !art[group][id])) art[group] = Object.fromEntries([...Object.keys(b.live[group]), ...Object.keys(art[group]).filter((id) => !b.live[group][id])].map((id) => [id, art[group][id] || b.live[group][id]]));
  }
  return art;
}
// The Chapter 3 narrative before the FR48 pose key (docs/162): the locked approved reboot, byte for byte. The editorial
// revision sits on top of the artwork correction (docs/163), so it is undone first: what is left must be exactly the file
// the artwork record names, and only then is the pose key undone.
export function ch3NarrativeAsBound(root) {
  const gitBlobOf = (b) => crypto.createHash('sha1').update('blob ' + b.length + '\0').update(b).digest('hex');
  const e = beforeEditorial(root, 'story/chapters/chapter-03.reboot-candidate.json'), current = e.raw, u = undoTextCorrections(root, 'chapter03', 'chapter-03', current, FINAL_RELEASE_ART_RECORD, 'final release artwork correction');
  return { ...u, problems: [...e.problems, ...u.problems], blob: gitBlobOf(Buffer.from(u.text, 'utf8')), currentBlob: gitBlobOf(current) };
}
