#!/usr/bin/env node
// Chapter 9 authored-graph audit: every route, item rule, check and the two conditional endings. Since the gameplay activation
// (docs/161) the chapter is consumed by the game; tools/storyboard/qa-ch9.mjs audits the activation and the artwork.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {fileURLToPath} from 'node:url';
const R=path.resolve(path.dirname(fileURLToPath(import.meta.url)),'../..');
const read=p=>JSON.parse(fs.readFileSync(path.join(R,p),'utf8'));
const ch=read('story/chapters/chapter-09.draft.json'), N=ch.nodes;
const ch8=read('story/chapters/chapter-08.draft.json'), items=read('story/items.draft.json');
const contract=read('story/sync-contract.json');
const art=read('story/artwork.draft.json'), layout=read('story/storyboard-layout.json');
assert.equal(ch.development.notForGameplay,false);
assert.equal(ch.start,'ch9_front_door');
assert.equal(N[ch.start].scene,ch8.nodes.ch8_front_door.scene);
assert.equal(ch8.nodes.ch8_arrival_correction.effects.set.ch8_arrival_disputed,true);
assert.deepEqual(Object.entries(N).filter(([,n])=>n.end).map(([id])=>id),['ch9_f01','ch9_ending_private','ch9_ending_frustrated']);
assert.deepEqual(N.ch9_final_clock.choices[0].if,{flag:'ch8_arrival_disputed'});
assert.equal(N.ch9_final_clock.choices[0].to,'ch9_ending_private');
assert.equal(N.ch9_final_clock.choices[1].if,undefined);
assert.equal(N.ch9_final_clock.choices[1].to,'ch9_ending_frustrated');
assert.equal(N.ch9_f01.deathPopup.artRef,'home/ch9_signed_for');
assert.deepEqual(N.ch9_f01.deathPopup,{"id":"ch9_signed_for","title":"SIGNED FOR","description":"Your delivery has reached the correct address.","button":"BEGIN AGAIN","status":"owner-approved","artRef":"home/ch9_signed_for"});
assert.equal(Object.keys(N).length,40);
assert.equal(Object.values(N).reduce((s,n)=>s+n.choices.length,0),66);
const allIds=Object.keys(N);
assert.deepEqual(layout.chapters['chapter-09'].timeline.incidents.flatMap(i=>i.nodes).sort(),allIds.slice().sort());
const allowed=(level,obj)=>Object.keys(obj).forEach(key=>assert.ok([...contract.runtimeFields[level],...(contract.storyboardOnlyFields[level]||[])].includes(key),level+' field '+key));
allowed('chapter',ch);
const subs=new Set(),checkIDs=new Set(),gestureCheckIDs=new Set();
function scan(value){
 if(!value||typeof value!=='object')return;
 if(Array.isArray(value)){value.forEach(scan);return;}
 for(const [key,val] of Object.entries(value)){
  if(key==='to')assert.ok(N[val],'resolved destination '+val);
  if(key==='has'||key==='lacks')assert.ok(items[val],'registered inventory '+val);
  if(key==='give'||key==='take')for(const it of val)assert.ok(items[it],'registered inventory '+it);
  scan(val);
 }
}
for(const [id,n] of Object.entries(N)){
 allowed('node',n);scan(n);assert.ok(art.scenes[n.scene],id+' scene');
 if(n.focus)assert.ok(art.focus[n.focus],id+' focus');
 if(n.endingArt)assert.ok(art.deathScreens[n.endingArt],id+' death art');
 const ids=new Set();
 for(const choice of n.choices){
  allowed('choice',choice);assert.ok(!ids.has(choice.id),id+' duplicate card id');ids.add(choice.id);
  assert.ok(!choice.chapter,id+' no cross-chapter runtime handoff');
  if(choice.check){assert.ok(!checkIDs.has(choice.check.id),'one check ID per choice');checkIDs.add(choice.check.id);assert.equal(choice.check.sides,6);}
 }
 for(const verb of ['use','show'])for(const [item,entry] of Object.entries(n[verb]||{})){
  allowed('entry',entry);assert.ok(items[item],id+' existing '+verb+' item '+item);
  // A gesture's check has its own id (one roll each, the Chapter 8 form); everything else equals its card.
  const twin=x=>JSON.stringify(Object.fromEntries(Object.entries(x).filter(([k])=>!['id','text'].includes(k))),(k,v)=>k==='check'&&v?{...v,id:undefined}:v);
  assert.ok(n.choices.some(c=>twin(c)===twin(entry)),id+' card/gesture parity '+item);
  if(entry.check){assert.ok(!checkIDs.has(entry.check.id)&&!gestureCheckIDs.has(entry.check.id),'one check ID per gesture');gestureCheckIDs.add(entry.check.id);}
  subs.add(id+':'+verb+':'+item);
 }
}
assert.equal(subs.size,9);assert.equal(checkIDs.size,3);
const condition=(test,s)=>!test||Object.entries(test).every(([k,v])=>{
 switch(k){case 'has':return s.inv.includes(v);case 'lacks':return !s.inv.includes(v);case 'flag':return !!s.flags[v];case 'notFlag':return !s.flags[v];case 'flagIs':return s.flags[v[0]]===v[1];default:throw Error('Unsupported condition '+k);}
});
const clone=x=>JSON.parse(JSON.stringify(x));
function effects(e,s){
 if(!e)return;
 if(Array.isArray(e)){e.forEach(v=>effects(v,s));return;}
 if(!condition(e.if,s))return;
 for(const it of e.take||[]){assert.ok(s.inv.includes(it),'take actually held '+it);s.inv=s.inv.filter(i=>i!==it);}
 for(const it of e.give||[]){assert.ok(!s.inv.includes(it),'no duplicate grant '+it);s.inv.push(it);}
 Object.assign(s.flags,e.set||{});s.inv.sort();
}
const key=s=>JSON.stringify([s.id,s.inv,Object.entries(s.flags).sort(([a],[b])=>a.localeCompare(b))]);
const kit=[
 {label:'empty',inv:[],flags:{}},
 {label:'washer',inv:['ch8_household_washer'],flags:{ch8_repair_exchange_done:true}},
 {label:'handle',inv:['ch6_detachable_selector_handle'],flags:{}},
 {label:'screwdriver',inv:['ch7_flathead_screwdriver'],flags:{}},
 {label:'timing',inv:['timing_clicker'],flags:{}},
 {label:'plant/bulletin/token/hook',inv:['desk_plant','ch8_evening_bulletin','ch8_local_service_token','park_boathook'],flags:{plant_named:true,ch8_plant_watered:true}},
 {label:'claim',inv:['property_claim_ticket','ch8_household_washer'],flags:{ch8_property_forward_requested:true,property_record:'stored_all'}},
 {label:'partial claim',inv:['property_claim_ticket','red_stapler','desk_plant'],flags:{ch8_property_forward_requested:true,property_record:'stored_three',retained_item:'desk_plant'}},
 {label:'badge/photo/not-yet',inv:['expo_examiner_badge','family_portrait_photo'],flags:{ch8_arrival_record_seen:true,ch8_arrival_not_yet_pressed:true,ch8_arrival_diagnostic_seen:true,ch8_showroom_photo_verified:true}},
 {label:'prior claim resolved',inv:['property_claim_ticket','ch7_flathead_screwdriver'],flags:{ch8_property_forward_requested:true,property_record:'stored_all',ch5_property_claim_resolved:true}},
 {label:'folded claim',inv:['property_claim_ticket'],flags:{ch8_property_forward_requested:true,property_record:'stored_all',ch5_hat_folded:true,ch5_hat_paper:'property_claim_ticket'}}
];
let stats={scenarios:0,states:0,good:0,bad:0,fatal:0},coverage=new Set(),refills=new Set();
for(const sc of kit)for(const disputed of [false,true]){
 stats.scenarios++;
 const initial={id:ch.start,inv:sc.inv.slice().sort(),flags:{...sc.flags,ch8_arrival_disputed:disputed}};
 const q=[initial],seen=new Set(),links=new Map(),terminal=new Set();
 let good=0,bad=0;
 for(let i=0;i<q.length;i++){
  const s=q[i],k=key(s);if(seen.has(k))continue;seen.add(k);stats.states++;coverage.add(s.id);
  const n=N[s.id];assert.equal(s.flags.ch8_arrival_disputed,disputed,'inherited dispute never rewritten');
  if(n.end){
   terminal.add(k);if(n.deathPopup){stats.fatal++;continue;}
   assert.ok(s.flags.ch9_cistern_ready);refills.add(s.flags.ch9_refill_route);
   if(s.id==='ch9_ending_private'){assert.ok(disputed,'no good without dispute');assert.equal(s.flags.ch9_ending,'private');assert.equal(s.flags.ch9_automatic_services_suspended,true);good++;stats.good++;}
   else {assert.equal(s.id,'ch9_ending_frustrated');assert.equal(s.flags.ch9_ending,'frustrated');assert.ok(!s.flags.ch9_automatic_services_suspended);bad++;stats.bad++;}
   for(const it of ['ch6_detachable_selector_handle','ch7_flathead_screwdriver','ch8_evening_bulletin','park_boathook','expo_examiner_badge','family_portrait_photo'])if(sc.inv.includes(it))assert.ok(s.inv.includes(it),'retained '+it);
   if(s.flags.ch9_washer_installed)assert.ok(!s.inv.includes('ch8_household_washer'));
   if(s.flags.ch9_plant_home)assert.ok(!s.inv.includes('desk_plant'));
   continue;
  }
  const next=[];
  for(const card of n.choices){
   if(!condition(card.if,s))continue;
   const t=clone(s);effects(card.effects,t);
   for(const br of card.check?[card.pass,card.fail]:[card]){
    const u=clone(t);if(card.check)effects(br.effects,u);u.id=br.to;assert.ok(N[u.id]);effects(N[u.id].effects,u);q.push(u);next.push(key(u));
   }
  }
  assert.ok(next.length,'no deadlocked state '+s.id);links.set(k,next);
 }
 assert.ok(bad>0,sc.label+' bad available');assert.equal(good>0,disputed,sc.label+' correct conditional ending');
 const reachable=new Set(terminal);let changed=true;
 while(changed){changed=false;for(const [x,targets] of links)if(!reachable.has(x)&&targets.some(t=>reachable.has(t))){reachable.add(x);changed=true;}}
 assert.equal(reachable.size,seen.size,sc.label+' every state can finish');
}
assert.equal(coverage.size,40);assert.deepEqual([...refills].sort(),['handle','jug','repaired','screwdriver']);
console.log('Chapter 9 narrative QA PASS: '+JSON.stringify({...stats,nodes:coverage.size,refillRoutes:[...refills],cards:66,gestures:9,checks:3}));
