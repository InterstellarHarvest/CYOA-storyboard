// Chapter 7 reconciliation helpers. Authoring-only; no engine changes.
import fs from 'node:fs';
import assert from 'node:assert/strict';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';
import path from 'node:path';

const read = p => JSON.parse(fs.readFileSync(new URL('../../' + p, import.meta.url), 'utf8'));
export const spec = read('docs/chapter-07/CH7_MECHANICS.json');
export const countBucket = n => n === 0 ? 'none' : n <= 3 ? 'light' : n <= 7 ? 'moderate' : n <= 12 ? 'many' : 'freight';

// Includes every registered inventory ID, never the number of visible slots.
// Each held item increments at most once: evaluate descending tally tests in order.
// Saturate at 13, classify, then eliminate the scratch tally from persistent state.
export function inventoryCountEffects(itemIds, prefix = 'ch7') {
  const ids = [...new Set(itemIds)].sort();
  const tally = prefix + '_inventory_tally';
  const bucket = prefix + '_inventory_bucket';
  const any = prefix + '_has_belongings';
  const list = [{ set: { [tally]: 0, [bucket]: 'none', [any]: false } }];
  for (const id of ids) {
    for (let n = 12; n >= 0; n--) {
      list.push({ if: { has: id, flagIs: [tally, n] }, set: { [tally]: n + 1 } });
    }
  }
  for (let n = 1; n <= 13; n++) {
    list.push({ if: { flagIs: [tally, n] }, set: { [bucket]: countBucket(n), [any]: true } });
  }
  list.push({ set: { [tally]: 0 } });
  return list;
}

// Distinct suffixes for separate node/entry variants, but the caller must gate
// those variants with the same persistent attempt group as specified in JSON.
export function makeCheck(familyId, methodId, suffix = '') {
  const family = spec.families.find(f => f.family === familyId);
  const method = family?.methods.find(m => m.id === methodId);
  assert(method, 'Unknown family/method: ' + familyId + '/' + methodId);
  assert(/^[a-z0-9_]*$/.test(suffix), 'Invalid id suffix');
  const mods = structuredClone(family.modifiers || []);
  if (method.methodBonus) mods.push({ add: method.methodBonus });
  return {
    id: 'ch7_' + familyId + '_' + methodId + (suffix ? '_' + suffix : ''),
    sides: 6, need: method.need,
    ...(mods.length ? { mods } : {}),
    ...(method.certain ? { certain: true } : {})
  };
}
export function faces(check, bonus) {
  return [1,2,3,4,5,6].filter(x => x > (check.fumble || 0) && x + bonus >= check.need);
}
// Enumerate mutually exclusive flagIs alternatives without combining incompatible labels.
function statesFor(mods) {
  const keys = new Map();
  for (const m of mods || []) {
    if (!m.if) continue;
    const entry = m.if.flagIs || (m.if.flag ? [m.if.flag, true] : [m.if.notFlag, false]);
    if (!keys.has(entry[0])) keys.set(entry[0], new Set([undefined]));
    keys.get(entry[0]).add(entry[1]);
  }
  let states = [{}];
  for (const [key, vals] of keys) states = states.flatMap(s => [...vals].map(v => ({ ...s, [key]: v })));
  return states;
}
const holds = (condition, state) => Object.entries(condition || {}).every(([k,v]) =>
  k === 'has' ? state.inventory.includes(v) :
  k === 'flagIs' ? state.flags[v[0]] === v[1] :
  k === 'flag' ? !!state.flags[v] :
  k === 'notFlag' ? !state.flags[v] : false);
function applyEffects(effects, state) {
  for (const e of effects) if (holds(e.if, state)) Object.assign(state.flags,e.set);
}

function qa(optionalRules) {
  const items = read('story/items.draft.json');
  const ids = [...Object.keys(items), ...spec.items.map(i => i.id).filter(id => !items[id])];
  assert.equal(new Set(spec.items.map(i=>i.id)).size,5);
  assert.equal(spec.fatalities.length,8);
  assert.equal(new Set(spec.fatalities.map(f=>f.popup)).size,8);
  const effects = inventoryCountEffects(ids);
  const engineEffects = optionalRules?.applyEffects || applyEffects;
  let countTests = 0, oddsCases = 0, rawTests = 0;
  const fixtures = [
    ...Array.from({length:ids.length+1}, (_,i)=>ids.slice(0,i)),
    ...ids.map(id=>[id]),
    ...Array.from({length:257},(_,i)=>ids.filter((_,j)=>((i*13+j*17)%43)<i%44))
  ];
  const state = { inventory:[], flags:{ prior_flag:'preserve' }, items:{} };
  for (const held of fixtures) {
    state.inventory = [...held];
    engineEffects(effects,state);
    assert.equal(state.flags.ch7_inventory_bucket,countBucket(held.length));
    assert.equal(state.flags.ch7_has_belongings,held.length>0);
    assert.equal(state.flags.ch7_inventory_tally,0);
    assert.equal(state.flags.prior_flag,'preserve');
    assert.deepEqual(state.inventory,held);
    countTests++;
  }
  const checks = [], checkIds = new Set();
  for (const family of spec.families) {
    assert(family.attemptScope && family.checkpoint);
    for (const method of family.methods) {
      assert(method.pass && method.fail);
      if (method.item) assert(ids.includes(method.item),'Unknown tool '+method.item);
      const ck = makeCheck(family.family,method.id);
      assert(!checkIds.has(ck.id),'Duplicate check ID'); checkIds.add(ck.id);
      assert(ck.need>=2 && ck.need<=6 && ck.sides===6);
      const unique = new Set();
      for (const flags of statesFor(ck.mods)) {
        const bonus = (ck.mods || []).filter(m=>holds(m.if,{flags,inventory:[]})).reduce((a,m)=>a+m.add,0);
        unique.add(bonus);
        const win = faces(ck,bonus);
        if (win.length===6) assert(ck.certain, 'Missing certain flag '+ck.id);
        if (optionalRules) assert.equal(optionalRules.chance(ck,bonus),win.length/6);
        oddsCases++; rawTests+=6;
      }
      checks.push({id:ck.id,need:ck.need,odds:[...unique].sort((a,b)=>a-b).map(b=>({bonus:b,naturalSuccess:faces(ck,b),chance:faces(ck,b).length+'/6'}))});
    }
  }
  assert.deepEqual(checks.find(c=>c.id==='ch7_pneumatic_impact_impact').odds.map(x=>x.chance),['2/6','3/6','4/6','5/6','6/6']);
  return {result:'PASS',chapterGraphAssembled:false,mechanicsFamilies:spec.families.length,methods:checks.length,
    fatalityConcepts:spec.fatalities.length,newItemRecords:spec.items.length,inventoryIds:ids.length,inventoryCountFixtures:countTests,
    oddsCases,rawRollExpectations:rawTests,actualGameRulesCompared:!!optionalRules,checks};
}
if (process.argv[1] && path.resolve(process.argv[1])===fileURLToPath(import.meta.url)) {
  const at=process.argv.indexOf('--rules');
  const rules=at<0?null:createRequire(import.meta.url)(path.resolve(process.argv[at+1]));
  const result=qa(rules);
  if (!process.argv.includes('--full')) delete result.checks;
  console.log(JSON.stringify(result,null,2));
}
