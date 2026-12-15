// Progressive assembly QA, NOT complete-chapter witness validation. No manifest registration.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import {graph} from './common.mjs';
import {buildExterior} from './exterior.mjs';
import {buildBaggage} from './baggage.mjs';
import {buildPneumatic} from './pneumatic.mjs';
import {spec} from '../ch7-mechanics.mjs';
const g=graph(); buildExterior(g);buildBaggage(g);buildPneumatic(g);
const nodes=g.nodes;
const catalog=JSON.parse(fs.readFileSync(new URL('../../../story/items.draft.json',import.meta.url),'utf8'));
const itemIds=new Set([...Object.keys(catalog),...spec.items.map(i=>i.id)]);
const contract=JSON.parse(fs.readFileSync(new URL('../../../story/sync-contract.json',import.meta.url),'utf8'));
const allowed=(type,value)=>{const keys=new Set([...contract.runtimeFields[type],...(contract.storyboardOnlyFields[type]||[])]);for(const k of Object.keys(value))assert(keys.has(k),type+' unsupported '+k);};
const conditions=(q,st)=>Object.entries(q||{}).every(([k,v])=>{
 switch(k){case 'flag':return !!st.flags[v];case 'notFlag':return !st.flags[v];case 'flagIs':return st.flags[v[0]]===v[1];
 case 'has':return st.inventory.includes(v);case 'lacks':return !st.inventory.includes(v);
 case 'item':return (st.items[v[0]]||[]).includes(v[1]);case 'itemNot':return !(st.items[v[0]]||[]).includes(v[1]);default:throw Error('Unknown condition '+k);}
});
const mark=(st,id,m)=>{const a=st.items[id]??=[];if(!a.includes(m))a.push(m);};
function apply(fx,st){
 for(const e of Array.isArray(fx)?fx:fx?[fx]:[])if(conditions(e.if,st)){
   Object.assign(st.flags,e.set);
   for(const i of e.take||[]){assert(itemIds.has(i));st.inventory=st.inventory.filter(x=>x!==i);}
   for(const i of e.give||[]){assert(itemIds.has(i));if(!st.inventory.includes(i))st.inventory.push(i);}
   for(const [i,m] of e.mark||[])mark(st,i,m);
 }
}
const external=new Set(),checks=new Set();let cards=0,aliases=0; const allowedExternal=new Set(['ch7_exterior','ch7_promenade','ch7_mono_receiving']);
for(const [id,n] of Object.entries(nodes)){
 allowed('node',n);assert(n.choices.length>0,id+' no choices');assert.equal(new Set(n.choices.map(c=>c.id)).size,n.choices.length,id+' duplicate card');
 for(const [type,key,c] of [...n.choices.map(c=>['choice',c.id,c]),...['show','use'].flatMap(verb=>Object.entries(n[verb]||{}).map(([k,c])=>['entry',k,c]))]){
  allowed(type,c);if(type==='entry'){assert.equal(c.if.has,key);assert(itemIds.has(key));aliases++;}else cards++;
  for(const target of [c.to,c.pass?.to,c.fail?.to])if(target&&!nodes[target]){external.add(target);assert(allowedExternal.has(target),'unresolved external '+target);}
  if(c.check){assert(!checks.has(c.check.id),'duplicate '+c.check.id);checks.add(c.check.id);assert(c.pass?.to&&c.fail?.to);assert.equal(c.check.sides,6);assert(c.if.notFlag,'check missing attempt gate');}
 }
}
const completed=new Set();
for(const cp of Object.keys(g.coverage)){
 // Coverage metadata can contain lists and ranges; all main checkpoint numbers are required.
 for(const m of cp.matchAll(/07\.(\d+)(?:[–-](?:07\.)?(\d+))?/g)){
  for(let i=Number(m[1]);i<=(m[2]?Number(m[2]):Number(m[1]));i++)completed.add(i);
 }
}
for(let i=151;i<=189;i++)assert(completed.has(i),'No fragment source coverage for '+i);
let steps=0,rolls=0,scenarioCount=0;
function create(node,held=[],flags={}){
 const st={node,inventory:[...held],flags:{...flags},items:{},history:[]};
 apply(nodes[node].effects,st);return st;
}
function step(st,id,raw=6){
 const n=nodes[st.node];
 const [verb,k]=id.includes(':')?id.split(':'):[null,id];
 const c=verb?n[verb]?.[k]:n.choices.find(x=>x.id===k);
 assert(c,st.node+' missing '+id);
 assert(conditions(c.if,st),st.node+' disabled '+id+' '+JSON.stringify(c.if));
 let result=c;
 if(c.check){
  const bonus=(c.check.mods||[]).filter(m=>conditions(m.if,st)).reduce((a,m)=>a+m.add,0);
  result=raw+bonus>=c.check.need?c.pass:c.fail;
  rolls++;
 }
 const origin=st.node;
 if(verb)mark(st,k,verb==='use'?'used':'shown');
 apply(c.effects,st);if(result!==c)apply(result.effects,st);
 st.node=result.to;st.history.push({origin,id,to:st.node});steps++;
 assert(st.node&&nodes[st.node],origin+' unexpected external '+st.node);
 apply(nodes[st.node].effects,st);
 return st;
}
function go(st,ids){for(const id of ids)Array.isArray(id)?step(st,id[0],id[1]):step(st,id);return st;}
function at(st,id){assert.equal(st.node,id);return st;}
function finish(st,route,approach){at(st,'ch7_final_exit');assert.equal(st.flags.ch7_exit_route,route);assert.equal(st.flags.ch7_exit_approach,approach);scenarioCount++;}
const ticket='ch7_single_journey_ticket',timetable='ch7_route27_timetable',spoon='park_teaspoon',hook='park_boathook',fedora='ch7_brown_fedora',pass='pavilion_temporary_staff_pass';
finish(go(create('ch7_city_road'),['continue','walking','continue','gate','continue','walk','continue','restroom','continue','residential','continue']),'transportation_exchange','walked');
let st=create('ch7_pedestrian_exit',[ticket,timetable]);
go(st,['notice','continue','temporary','wait','continue','town','continue','show:'+ticket]);
assert(st.inventory.includes(ticket));
go(st,['depart','continue','residential','continue']);assert(!st.inventory.includes(ticket));finish(st,'transportation_exchange','bus');
st=create('ch7_pedestrian_exit');
go(st,['display','sit','continue','toilet','open','continue','working','continue','leave','continue','wait','continue','change','depart','continue','residential','continue']);
assert(st.flags.ch7_bus_fare_recorded);finish(st,'transportation_exchange','bus');
st=create('ch7_pedestrian_exit',[ticket,timetable]);
go(st,['timetable','continue','temporary','wait','continue','ticket','leave','continue','residential','continue']);
assert(st.inventory.includes(ticket));finish(st,'transportation_exchange','walked');
st=create('ch7_baggage',[pass,fedora]);
go(st,['intake','use:'+fedora,'continue','demo','continue','away','carousel','collect','continue','enquiries','walk','show:'+pass,'continue','board','continue','residential','continue']);
assert(st.inventory.includes(fedora)&&st.inventory.includes(pass));finish(st,'transportation_exchange','baggage');
st=create('ch7_baggage_receiving_entry',[hook]);
go(st,['continue','conveyor',['use:'+hook,2],'continue','board','continue','residential','continue']);assert(st.inventory.includes(hook));finish(st,'transportation_exchange','baggage');
st=create('ch7_baggage_receiving_entry');
go(st,['continue','conveyor',['jump',1]]);at(st,'ch7_f08');scenarioCount++;
// Shared early pneumatic setup with no knowledge by default.
function launch(st,dest,label,tight=false,secure=false,brace='relax',roll=6){
 go(st,['map',dest,'select','scale','continue',label]);if(tight)go(st,['tighten','continue']);if(secure)go(st,['secure','continue']);
 return go(st,['ready',[brace,roll]]);
}
st=create('ch7_pneumatic',[spoon,ticket]);
go(st,['capsule','lid','continue','leave']);
launch(st,'residential','fragile',true,true,'brace',1);
go(st,['continue','continue','continue','continue',['residential',3],'continue',['use:'+spoon,2],'authorized','residential','leave','walk']);
assert(st.inventory.includes(spoon)&&st.inventory.includes(ticket));finish(st,'residential_collection_point','pneumatic');
st=create('ch7_pneumatic',[fedora,pass]);
launch(st,'exchange','urgent',false,false,'grip',6);
go(st,['continue','ignore','continue','continue','inspection',['reach',6],'central','show:'+pass,'continue','walk']);
assert(st.inventory.includes(pass)&&st.inventory.includes(fedora));finish(st,'central_parcel_office','pneumatic_misdelivery');
st=create('ch7_pneumatic');
launch(st,'exchange','urgent',false,false,'grip',6);
go(st,['continue','continue','continue','continue','urgent',['reach',6],'authorized','exchange','exit','residential','continue']);
finish(st,'transportation_exchange','pneumatic');
st=create('ch7_pneumatic');
launch(st,'residential','upright',false,false,'relax',4);
go(st,['continue','continue','continue','continue',['residential',1],'continue','press','central','both','continue','walk']);
finish(st,'central_parcel_office','pneumatic_misdelivery');
st=create('ch7_pneumatic',[ticket]);
launch(st,'exchange','standard',false,true,'relax',1);at(st,'ch7_f07');assert(st.inventory.includes(ticket));scenarioCount++;
st=create('ch7_pneumatic');
launch(st,'exchange','urgent',false,false,'grip',6);
go(st,['continue','continue','continue','continue','urgent',['reach',1],'continue','out','continue','map','exchange']);
assert(!conditions(nodes[st.node].choices.find(c=>c.id==='select').if,st),'repeat pneumatic dispatch enabled');scenarioCount++;
console.log(JSON.stringify({result:'PASS',scope:'unregistered 07.151–189 fragments; not full chapter QA',nodes:Object.keys(nodes).length,cards,aliases,checks:checks.size,
 externalTargets:[...external],coveredCheckpoints:[...completed].filter(n=>n>=151&&n<=189).length,scenarios:scenarioCount,steps,rolledScenarioChecks:rolls,terminals:Object.keys(nodes).filter(id=>nodes[id].end)},null,2));
