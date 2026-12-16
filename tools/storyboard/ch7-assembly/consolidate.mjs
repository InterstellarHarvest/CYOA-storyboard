// Mechanical review-graph compaction. Keep approved text in existing engine choice/outcome
// result fields; preserve check IDs, choices, item entries, effect ordering and terminals.
// The expanded fragments remain the authoring authority. No new engine fields or features.
import assert from 'node:assert/strict';

const KEEP = new Set([
 'ch7_arrival', // incoming chapter flavor and objective
 'ch7_bus_journey', 'ch7_baggage_vehicle', // real moving vehicle / meaningful travel images
 'ch7_street_toilet_cutaway', 'ch7_exchange_restroom', // bathroom temptation reveals
 'ch7_mono_video', // physical revelation behind the fake scenery
 'ch7_pneumatic_impact_survive', // the physical launch/impact experience
 'ch7_mono_rack_death','ch7_mono_wedge_death' // distinct fatal lead-ins before shared popup
]);
// Only obvious same-place backdrops. Focus artwork remains independent. State/action
// variants may still be requested later by the artwork PMO.
export const sceneAliases = Object.fromEntries(Object.entries({
 departures_selector:'departures_panel',
 car_chauffeur:'car_interior',
 car_table:'car_interior',
 car_selector:'car_toilet',
 car_underseat:'car_toilet',
 taxi_fare_sign:'taxi_stand',
 taxi_driver_focus:'taxi_driver',
 taxi_map:'taxi_stand',
 exchange_exterior:'transportation_exchange',
 monorail_pressure:'monorail_underplatform',
 monorail_emergency:'monorail_door',
 exchange_receiving:'transportation_exchange'
}).map(([a,b])=>['transportation/'+a,'transportation/'+b]));

const arr=x=>x===undefined?[]:Array.isArray(x)?x:[x];
const fx=x=>structuredClone(arr(x));
export function edges(n){
 return [...(n.choices||[]).map(c=>({kind:'card',key:c.id,c})),...['show','use'].flatMap(kind=>Object.entries(n[kind]||{}).map(([key,c])=>({kind,key,c})))];
}
const regex=/07\.(\d+)(?:[–-](?:07\.)?(\d+))?/g;
export function checkpointNumbers(cp){
 const result=[];for(const m of cp.matchAll(regex))for(let i=+m[1];i<=+(m[2]||m[1]);i++)result.push(i);return result;
}
function writes(effects){
 const s=new Set();for(const e of arr(effects)){
  Object.keys(e.set||{}).forEach(k=>s.add('f:'+k));for(const k of [...e.give||[],...e.take||[]])s.add('i:'+k);
  for(const [k,m] of e.mark||[])s.add('m:'+k+':'+m);
 }return s;
}
function reads(text){
 const s=new Set();for(const run of arr(text))for(const [k,v] of Object.entries(run?.if||{})){
  if(k==='flag'||k==='notFlag')s.add('f:'+v);
  else if(k==='flagIs')s.add('f:'+v[0]);
  else if(k==='has'||k==='lacks')s.add('i:'+v);
  else if(k==='item'||k==='itemNot')s.add('m:'+v[0]+':'+v[1]);
  else throw Error('Unsupported result condition '+k);
 }return s;
}
function intersect(a,b){return [...a].some(k=>b.has(k));}
function eligible(id,n){
 const c=n.choices?.[0];
 return !KEEP.has(id)&&!n.end&&!n.deathPopup&&!n.objective&&!n.contextAction&&!n.scenePickup&&!n.focus&&!n.show&&!n.use&&
 n.choices?.length===1&&c?.id==='continue'&&c.kind==='action'&&c.text==='CONTINUE.'&&c.to&&
 !c.check&&!c.if&&!c.effects&&!c.once&&!c.result&&!c.restart&&!c.chapter&&!c.back&&
 !arr(n.text).some(r=>r&&typeof r==='object'&&'text' in r);
}
function chainFor(nodes,removed,target){
 const chain=[],visited=new Set();while(removed.has(target)){
  assert(!visited.has(target),'continuation-only cycle '+target);visited.add(target);
  chain.push(target);target=nodes[target].choices[0].to;
 }assert(nodes[target],'unresolved '+target);return {chain,target};
}
// Preserve raw speech roles from dialogue nodes. A narrative sentence placed onto a
// dialogue surface is an explicit direction, not newly invented NPC speech.
export function runsFor(n,dest){
 return arr(n.text).map(r=>{
  if(typeof r==='string'){
   if(n.mode==='dialogue')return {say:r,who:n.speaker};
   if(dest.mode==='dialogue')return {desc:r};
   return r;
  }
  const copy=structuredClone(r);if(copy.say&&!copy.who)copy.who=n.mode==='dialogue'?n.speaker:'you';return copy;
 });
}
export function concatenate(parts){
 const result=[];for(const list of parts.filter(p=>p.length)){
  const next=structuredClone(list);
  if(result.length){const last=result.at(-1);if(typeof last==='string')result[result.length-1]+='\n';else for(const k of ['say','act','desc','think'])if(k in last){last[k]+='\n';break;}}
  result.push(...next);
 }return result;
}
export function consolidate(expanded){
 const original=expanded.nodes, nodes=structuredClone(original);
 const removed=new Set(Object.entries(original).filter(([id,n])=>eligible(id,n)).map(([id])=>id));
 // A result is evaluated after all its moved effects, BEFORE the actual destination arrival.
 // Keep a boundary where a later collapsed arrival would mutate a condition read by earlier prose.
 // Also refuse to move a previously authored result across an arrival writing its read flags.
 let changed=true;while(changed){changed=false;
  for(const [id,n] of Object.entries(original))if(!removed.has(id))for(const {c} of edges(n))for(const edge of c.check?[c.pass,c.fail]:[c]){
   if(!edge?.to)continue;
   const {chain}=chainFor(original,removed,edge.to);
   let prior=edge.result?reads(edge.result):new Set();
   for(const mid of chain){
    if(intersect(prior,writes(original[mid].effects))){removed.delete(mid);changed=true;break;}
    for(const r of reads(original[mid].text))prior.add(r);
   }
  }
 }
 const transitions={},folded={};
 for(const [id,n] of Object.entries(nodes)){
  if(removed.has(id)){delete nodes[id];continue;}
  if(sceneAliases[n.scene])n.scene=sceneAliases[n.scene];
  for(const {kind,key,c} of edges(n))for(const [side,edge] of c.check?[['pass',c.pass],['fail',c.fail]]:[['direct',c]]){
   if(!edge?.to)continue;
   const {chain,target}=chainFor(original,removed,edge.to);
   if(!chain.length)continue;
   const ref=[id,kind,key,side].join('/');
   const dest=original[target];
   const movedEffects=chain.flatMap(mid=>fx(original[mid].effects));
   if(movedEffects.length)edge.effects=[...fx(edge.effects),...movedEffects];
   edge.result=concatenate([arr(edge.result),...chain.map(mid=>runsFor(original[mid],dest))]);
   edge.to=target;
   transitions[ref]={expanded:chain,destination:target};
   for(const mid of chain)(folded[mid]??=[]).push(ref);
  }
 }
 assert.equal(Object.keys(folded).length,removed.size,'unrepresented folded node');
 // Each checkpoint keeps the retained node IDs AND entry points that now carry the result.
 const coverage={};
 for(const [cp,ids] of Object.entries(expanded.coverage)){
  coverage[cp]=[...new Set(ids.flatMap(id=>nodes[id]?[id]:folded[id].map(x=>x.split('/')[0])))];
 }
 return {nodes,coverage,folded,transitions,sceneAliases};
}
