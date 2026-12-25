// Chapter-wide authored graph audit. Fixtures model possible carried items, not proof of prior chapter co-acquisition.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {buildExpanded,build} from './assemble.mjs';
import {inventorySnapshotIds} from './common.mjs';
import {runsFor,checkpointNumbers} from './consolidate.mjs';
import {fileURLToPath} from 'node:url';
import {ch7NarrativeAsBound} from '../../sync/lib.mjs';
const read=p=>JSON.parse(fs.readFileSync(new URL('../../../'+p,import.meta.url),'utf8'));
// The authored narrative: the gameplay activation (docs/158, CH7_ACTIVATION_158.json) undone exactly and proved.
const asBound=ch7NarrativeAsBound(fileURLToPath(new URL('../../../',import.meta.url)));
assert.deepEqual(asBound.problems,[],'Chapter 7 activation record');
const chapter=JSON.parse(asBound.text), compact=chapter.nodes, nodes=buildExpanded().nodes, items=read('story/items.draft.json'), spec=read('docs/chapter-07/CH7_MECHANICS.json'), layout=read('story/storyboard-layout.json');
const all=Object.keys(items).filter(k=>inventorySnapshotIds.includes(k)&&!spec.items.some(i=>i.id===k));
assert.deepEqual([...new Set(chapter.nodes.ch7_arrival.effects.filter(e=>e.if?.has).map(e=>e.if.has))].sort(),[...inventorySnapshotIds].sort(),'pinned arrival tally matches locked narrative, not future chapter items');
const actions=n=>[...n.choices.map(c=>({id:c.id,c,type:'card'})),...['show','use'].flatMap(type=>Object.entries(n[type]||{}).map(([id,c])=>({id,c,type})))];
const adj=new Map(Object.keys(nodes).map(k=>[k,new Set()])), rev=new Map(Object.keys(nodes).map(k=>[k,new Set()]));
for(const [id,n] of Object.entries(nodes))for(const {c} of actions(n))for(const to of [c.to,c.pass?.to,c.fail?.to].filter(Boolean)){assert(nodes[to],id+' -> '+to);adj.get(id).add(to);rev.get(to).add(id);}
function reachable(seeds,edges){const done=new Set(),q=[...seeds];while(q.length){const k=q.pop();if(done.has(k))continue;done.add(k);q.push(...edges.get(k));}return done;}
const endings=Object.keys(nodes).filter(k=>nodes[k].end);
assert.equal(reachable([chapter.start],adj).size,Object.keys(nodes).length);
assert.equal(reachable(endings,rev).size,Object.keys(nodes).length);
assert.equal(endings.length,9);
assert.equal(endings.filter(k=>nodes[k].deathPopup).length,8);
assert.equal(chapter.development.notForGameplay,true);
assert.deepEqual(layout.chapters['chapter-07'].timeline.incidents.flatMap(g=>g.nodes).sort(),Object.keys(compact).sort());
const generated=build(), mapping=read('docs/chapter-07/CH7_CONSOLIDATION_MAP.json');
assert.deepEqual(mapping,{folded:generated.folded,transitions:generated.transitions,sceneAliases:generated.sceneAliases});
assert.deepEqual(read('docs/chapter-07/CH7_GRAPH_COVERAGE.json'),generated.coverage);
assert.deepEqual([...new Set(Object.keys(generated.coverage).flatMap(checkpointNumbers))].sort((a,b)=>a-b),Array.from({length:189},(_,i)=>i+1));
for(const n of Object.values(generated.nodes)){
 if(n.focus&&!n.focus.includes('/'))n.focus='transportation/'+n.focus;
 if(n.deathPopup){const ref='transportation/'+n.deathPopup.artRef.replace(/^transportation\//,'');n.deathPopup.artRef=ref;n.endingArt=ref;}
}
assert.deepEqual(compact,generated.nodes,'registered graph differs from deterministic assembly');
const cadj=new Map(Object.keys(compact).map(k=>[k,new Set()])), crev=new Map(Object.keys(compact).map(k=>[k,new Set()]));
for(const [id,n] of Object.entries(compact))for(const {c} of actions(n))for(const to of [c.to,c.pass?.to,c.fail?.to].filter(Boolean)){
 assert(compact[to],id+' -> '+to);cadj.get(id).add(to);crev.get(to).add(id);
}
assert.equal(reachable([chapter.start],cadj).size,Object.keys(compact).length);
assert.equal(reachable(endings,crev).size,Object.keys(compact).length);
assert.deepEqual(Object.keys(compact).filter(k=>compact[k].end),endings);
for(const [id,n] of Object.entries(compact)){
 const old=nodes[id];
 assert.deepEqual(n.choices.map(({id,kind,text,if:q,check})=>({id,kind,text,if:q,check})),old.choices.map(({id,kind,text,if:q,check})=>({id,kind,text,if:q,check})),id+' cards');
 assert.deepEqual(n.text,old.text,id+' destination text');
 assert.deepEqual(n.effects,old.effects,id+' arrival effects');
 assert.deepEqual(n.deathPopup?.title,old.deathPopup?.title);
 for(const type of ['show','use'])assert.deepEqual(Object.keys(n[type]||{}),Object.keys(old[type]||{}));
}
function matches(q,st){return Object.entries(q||{}).every(([k,v])=>{switch(k){case'flag':return !!st.f[v];case'notFlag':return !st.f[v];case'flagIs':return st.f[v[0]]===v[1];case'has':return st.h.includes(v);case'lacks':return !st.h.includes(v);case'item':return st.m[v[0]]?.includes(v[1]);case'itemNot':return !st.m[v[0]]?.includes(v[1]);default:throw Error(k)}});}
function apply(fx,st){for(const e of Array.isArray(fx)?fx:fx?[fx]:[]){if(!matches(e.if,st))continue;Object.assign(st.f,e.set||{});for(const i of e.take||[]){assert(st.h.includes(i),'take absent '+i+' at '+st.id);st.h=st.h.filter(x=>x!==i);}for(const i of e.give||[]){assert(!st.h.includes(i),'duplicate grant '+i+' at '+st.id);st.h.push(i);}for(const [i,m] of e.mark||[]){st.m[i]??=[];if(!st.m[i].includes(m))st.m[i].push(m);}}}
function seed(inventory,flags={}){const st={id:chapter.start,f:{...flags},h:[...inventory],m:{},depth:0};apply(nodes[st.id].effects,st);return st;}
function step(st,action,die){const {c,type,id}=action;assert(matches(c.if,st));const t={id:st.id,f:{...st.f},h:[...st.h],m:structuredClone(st.m),depth:st.depth+1};let result=c;if(c.check){const bonus=(c.check.mods||[]).filter(m=>matches(m.if,st)).reduce((z,m)=>z+m.add,0);result=die+bonus>=c.check.need?c.pass:c.fail;}
 if(type!=='card'){t.m[id]??=[];const m=type==='show'?'shown':'used';if(!t.m[id].includes(m))t.m[id].push(m);}apply(c.effects,t);if(result!==c)apply(result.effects,t);if(!result.to)return null;t.id=result.to;apply(nodes[t.id].effects,t);return t;}
// Compare each witnessed surviving action (every die face for checks) against the
// original path including all arrival effects and selected prose before the next decision.
const arr=x=>x===undefined?[]:Array.isArray(x)?x:[x];
function selected(text,st){return arr(text).filter(r=>typeof r==='string'||matches(r.if,st)).map(r=>{
 if(typeof r==='string')return r.replace(/\n$/,'');
 const copy=structuredClone(r);delete copy.if;
 for(const k of ['say','act','desc','think'])if(typeof copy[k]==='string')copy[k]=copy[k].replace(/\n$/,'');
 return copy;
});}
let projected=0,projectedCards=0,projectedAliases=0;
function project(st,a,die){
 if(!compact[st.id])return;
 const ca=actions(compact[st.id]).find(x=>x.id===a.id&&x.type===a.type);assert(ca);
 const ref=st.id+'/'+a.type+'/'+a.id;
 assert.deepEqual(ca.c.if,a.c.if,ref+' condition');assert.deepEqual(ca.c.check,a.c.check,ref+' check');
 const resolve=c=>c.check?die+(c.check.mods||[]).filter(m=>matches(m.if,st)).reduce((a,m)=>a+m.add,0)>=c.check.need?c.pass:c.fail:c;
 const oldEdge=resolve(a.c),newEdge=resolve(ca.c);
 const side=a.c.check?(oldEdge===a.c.pass?'pass':'fail'):'direct';
 const trace=mapping.transitions[ref+'/'+side];
 function pre(c,e){
  const t={id:st.id,f:{...st.f},h:[...st.h],m:structuredClone(st.m)};
  if(a.type!=='card'){t.m[a.id]??=[];const m=a.type==='show'?'shown':'used';if(!t.m[a.id].includes(m))t.m[a.id].push(m);}
  apply(c.effects,t);if(e!==c)apply(e.effects,t);return t;
 }
 const t=pre(a.c,oldEdge),u=pre(ca.c,newEdge);
 const expected=selected(oldEdge.result,t);
 let dest=oldEdge.to;
 const mids=[];
 while(dest&&!compact[dest]){
  mids.push(dest);assert(nodes[dest]);dest=nodes[dest].choices[0].to;
 }
 assert.equal(newEdge.to,dest,ref+' target');
 assert.deepEqual(mids,trace?.expanded||[],ref+' mapping');
 for(const mid of mids){
  t.id=mid;apply(nodes[mid].effects,t);
  expected.push(...selected(runsFor(nodes[mid],nodes[dest]),t));
 }
 assert.deepEqual(selected(newEdge.result,u),expected,ref+' selected prose');
 if(dest){t.id=u.id=dest;apply(nodes[dest].effects,t);apply(compact[dest].effects,u);}
 assert.deepEqual(u,t,ref+' post-arrival state');
 projected++;
}
const key=st=>st.id+'|'+JSON.stringify(Object.entries(st.f).sort())+'|'+st.h.slice().sort().join(',')+'|'+JSON.stringify(st.m);
const cache=new Map();function distances(target){if(cache.has(target))return cache.get(target);const d=new Map([[target,0]]),q=[target];for(let i=0;i<q.length;i++)for(const r of rev.get(q[i]))if(!d.has(r)){d.set(r,d.get(q[i])+1);q.push(r);}cache.set(target,d);return d;}
let expansions=0;
function find(target,inventory,predicate=()=>true,flags={},limit=1200,startState=null){const d=distances(target),buckets=[],seen=new Set();const offer=st=>{if(!st||!d.has(st.id))return;const k=key(st);if(seen.has(k))return;seen.add(k);(buckets[st.depth+d.get(st.id)]??=[]).push(st);};offer(startState||seed(inventory,flags));for(let i=0;i<limit;i++){const index=buckets.findIndex(b=>b?.length);if(index<0)return null;const st=buckets[index].pop();expansions++;if(st.id===target&&predicate(st))return st;if(nodes[st.id].end)continue;const opts=actions(nodes[st.id]).filter(a=>matches(a.c.if,st));assert(opts.length,'dead end '+st.id);for(const a of opts){if(a.c.check){offer(step(st,a,6));offer(step(st,a,1));}else offer(step(st,a,6));}}return null;}
// Construct a reachable rich fixture through actual Chapter 7 pickups, not by granting new items.
const traces=new Map();function capture(st){(traces.get(st.id)||traces.set(st.id,[]).get(st.id)).push(st);return st;}
function follow(st,ids){capture(st);for(const x of ids){const [id,raw]=Array.isArray(x)?x:[x,6];const [type,k]=id.includes(':')?id.split(':'):['card',id];const a=actions(nodes[st.id]).find(a=>a.id===k&&a.type===type);assert(a,st.id+'/'+id);st=step(st,a,raw);assert(st);capture(st);}return st;}
const rich=follow(seed(all),['continue','enter','information','show:termination_notice','continue','bus','timetable','continue','back','board','side','take','continue','back','back','transport','sidewalks','business','hat',['use:park_boathook',2],'continue','lost','unclaimed','take','continue','leave','back','back']);
assert.equal(rich.id,'ch7_promenade');for(const i of spec.items)assert(rich.h.includes(i.id));
const baseStates={};for(const [id,path] of Object.entries({car:['walk','bypass','auto'],taxi:['taxi'],mono:['mono'],pneumatic:['pneumatic'],baggage:['baggage'],sidewalk:['sidewalks']})){baseStates[id]=follow(rich,path);baseStates[id].depth=0;}
// Deterministic witness paths from actual preceding chapter-7 nodes.
follow(baseStates.sidewalk,['executive','prepare','use:ch6_educational_wooden_ball','continue','back',['board',4],'stop','over','continue','lost','wood','continue']);
follow(baseStates.car,['salesman','ride','opposite','launch','enjoy','continue','forget','continue','remain','continue','continue','exit','nowhere','continue','toilet','continue','taxi','continue','leave','auto','feedback']);
follow(baseStates.taxi,['approach','driver','back_head','use:ch7_pocket_periscope','continue','continue','back','home','fare','deferred','pay','confirm_deferred','board_deferred','continue','recognized','continue','yes','exchange','continue','residential','continue']);
follow(baseStates.taxi,['approach','other','pedestrian','yes','fare','deferred','pay','confirm_deferred','board_deferred','continue','wait','continue','yes','local','continue','return','enter','transport','taxi','approach','home','fare','show:'+spec.items[0].id,'go','confirm_ticket','board_ticket','direct','yes','exchange','continue','residential','continue']);
follow(baseStates.mono,['structure','machinery','decrease','continue','platform','residential','board','relax','ignore','trim',['hold',1],'continue','decreased',['wedge',4],'continue','panel','use:ch7_pocket_periscope','continue','connections','stop','continue','emergency','pull','safe','continue','video','continue','platform','continue','exit','crates','continue','trolley','continue','conveyor','continue','back_receiving','public','mono','post','tv','continue','stationary','continue','death','continue','back']);
follow(baseStates.mono,['platform','city','board','window','continue','ignore','continue','normal','continue','remain','out','start','continue','back']);
const cpOf=id=>Number(nodes[id].notes.match(/07\.(\d+)/)?.[1]);
function preferred(id){const cp=cpOf(id);return cp>=57&&cp<=113?baseStates.car:cp>=114&&cp<=131?baseStates.taxi:cp>=132&&cp<=150?baseStates.mono:cp>=151&&cp<=168?baseStates.pneumatic:cp>=169&&cp<=176?baseStates.baggage:cp>=20&&cp<=45?baseStates.sidewalk:null;}
function witness(id,predicate=()=>true){const recorded=traces.get(id)?.find(predicate);if(recorded)return recorded;const b=preferred(id);return (b&&find(id,all,predicate,{},1800,b))||find(id,all,predicate,{},1200)||find(id,[],predicate,{},1200);}
const nodeStates=new Map(),missing=[],unwitnessed=[],allActions=[],checks=new Set();let dice=0,card=0,alias=0;
for(const id of Object.keys(nodes)){const st=witness(id);if(st)nodeStates.set(id,st);else missing.push(id);}
console.error('Node witnesses: '+nodeStates.size+' missing '+JSON.stringify(missing));
for(const [id,n] of Object.entries(nodes)){if(n.end)continue;for(const a of actions(n)){
 let st=nodeStates.get(id);
 if(!st||!matches(a.c.if,st))st=witness(id,x=>matches(a.c.if,x));
 if(!st&&a.c.if?.item?.[1]==='read'){const base=find(id,all,x=>x.h.includes(a.c.if.item[0]),{},1200);if(base){base.m[a.c.if.item[0]]=['read'];if(matches(a.c.if,base))st=base;}}
 if(!st){unwitnessed.push(id+'/'+a.type+'/'+a.id);continue;}
 if(a.type==='card')card++;else alias++;
 if(compact[id]){if(a.type==='card')projectedCards++;else projectedAliases++;if(!a.c.check)project(st,a,6);}
 if(a.c.check){assert(!checks.has(a.c.check.id));checks.add(a.c.check.id);
 for(let raw=1;raw<=6;raw++){const t=step(st,a,raw);project(st,a,raw);assert(t);assert(!matches(a.c.if,t),'repeatable check '+id+'/'+a.id);dice++;}
 }
 allActions.push([id,a.type,a.id]);
}}
for(const arrival of ['public_walkway','exhibition_side','staff_passage','dispatch_road']){const st=find('ch7_final_exit',[],()=>true,{ch6_exit_route:arrival});assert(st,'itemless exit '+arrival);assert.equal(st.f.ch6_exit_route,arrival);}
for(const [node,route] of [['ch7_exchange_arrival','transportation_exchange'],['ch7_residential_exit','residential_collection_point'],['ch7_parcel_exit','central_parcel_office']]){const entry=nodeStates.get(node); assert(entry,'missing arrival witness '+node); assert(find('ch7_final_exit',all,x=>x.f.ch7_exit_route===route,{},200,entry),'missing exit '+route);}
assert.equal(projectedCards,Object.values(compact).filter(n=>!n.end).reduce((s,n)=>s+n.choices.length,0));
assert.equal(projectedAliases,alias);
const result={compactNodes:Object.keys(compact).length,compactCards:projectedCards+endings.length,projectedCards,projectedAliases,projectedOutcomes:projected,foldedNodes:Object.keys(mapping.folded).length,nodes:Object.keys(nodes).length,structuralDeadEnds:0,endings:endings.length,reachableNodes:nodeStates.size,cardWitnesses:card,aliasWitnesses:alias,dieTests:dice,expansions,missing,unwitnessed};
console.log(JSON.stringify(result,null,2));if(missing.length||unwitnessed.length)process.exitCode=1;
