// Chapter-wide authored graph audit. Fixtures model possible carried items, not proof of prior chapter co-acquisition.
import assert from 'node:assert/strict';
import fs from 'node:fs';
const read=p=>JSON.parse(fs.readFileSync(new URL('../../../'+p,import.meta.url),'utf8'));
const chapter=read('story/chapters/chapter-07.draft.json'), nodes=chapter.nodes, items=read('story/items.draft.json'), spec=read('docs/chapter-07/CH7_MECHANICS.json'), layout=read('story/storyboard-layout.json');
const all=Object.keys(items).filter(k=>!spec.items.some(i=>i.id===k));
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
assert.deepEqual(layout.chapters['chapter-07'].timeline.incidents.flatMap(g=>g.nodes).sort(),Object.keys(nodes).sort());
function matches(q,st){return Object.entries(q||{}).every(([k,v])=>{switch(k){case'flag':return !!st.f[v];case'notFlag':return !st.f[v];case'flagIs':return st.f[v[0]]===v[1];case'has':return st.h.includes(v);case'lacks':return !st.h.includes(v);case'item':return st.m[v[0]]?.includes(v[1]);case'itemNot':return !st.m[v[0]]?.includes(v[1]);default:throw Error(k)}});}
function apply(fx,st){for(const e of Array.isArray(fx)?fx:fx?[fx]:[]){if(!matches(e.if,st))continue;Object.assign(st.f,e.set||{});for(const i of e.take||[]){assert(st.h.includes(i),'take absent '+i+' at '+st.id);st.h=st.h.filter(x=>x!==i);}for(const i of e.give||[]){assert(!st.h.includes(i),'duplicate grant '+i+' at '+st.id);st.h.push(i);}for(const [i,m] of e.mark||[]){st.m[i]??=[];if(!st.m[i].includes(m))st.m[i].push(m);}}}
function seed(inventory,flags={}){const st={id:chapter.start,f:{...flags},h:[...inventory],m:{},depth:0};apply(nodes[st.id].effects,st);return st;}
function step(st,action,die){const {c,type,id}=action;assert(matches(c.if,st));const t={id:st.id,f:{...st.f},h:[...st.h],m:structuredClone(st.m),depth:st.depth+1};let result=c;if(c.check){const bonus=(c.check.mods||[]).filter(m=>matches(m.if,st)).reduce((z,m)=>z+m.add,0);result=die+bonus>=c.check.need?c.pass:c.fail;}
 if(type!=='card'){t.m[id]??=[];const m=type==='show'?'shown':'used';if(!t.m[id].includes(m))t.m[id].push(m);}apply(c.effects,t);if(result!==c)apply(result.effects,t);if(!result.to)return null;t.id=result.to;apply(nodes[t.id].effects,t);return t;}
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
 if(a.c.check){assert(!checks.has(a.c.check.id));checks.add(a.c.check.id);
 for(let raw=1;raw<=6;raw++){const t=step(st,a,raw);assert(t);assert(!matches(a.c.if,t),'repeatable check '+id+'/'+a.id);dice++;}
 }
 allActions.push([id,a.type,a.id]);
}}
for(const arrival of ['public_walkway','exhibition_side','staff_passage','dispatch_road']){const st=find('ch7_final_exit',[],()=>true,{ch6_exit_route:arrival});assert(st,'itemless exit '+arrival);assert.equal(st.f.ch6_exit_route,arrival);}
for(const [node,route] of [['ch7_exchange_arrival','transportation_exchange'],['ch7_residential_exit','residential_collection_point'],['ch7_parcel_exit','central_parcel_office']]){const entry=nodeStates.get(node); assert(entry,'missing arrival witness '+node); assert(find('ch7_final_exit',all,x=>x.f.ch7_exit_route===route,{},200,entry),'missing exit '+route);}
const result={nodes:Object.keys(nodes).length,structuralDeadEnds:0,endings:endings.length,reachableNodes:nodeStates.size,cardWitnesses:card,aliasWitnesses:alias,dieTests:dice,expansions,missing,unwitnessed};
console.log(JSON.stringify(result,null,2));if(missing.length||unwitnessed.length)process.exitCode=1;
