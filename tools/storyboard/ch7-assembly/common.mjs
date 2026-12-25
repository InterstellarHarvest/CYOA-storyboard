// Chapter 7 graph assembly helpers, authoring only. One checkpoint can produce many nodes.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import { makeCheck, inventoryCountEffects, spec } from '../ch7-mechanics.mjs';
export const F = (flag) => ({flag});
export const NF = (notFlag) => ({notFlag});
export const FI = (flag, value) => ({flagIs:[flag,value]});
export const H = (has) => ({has});
export const L = (lacks) => ({lacks});
export const S = (set) => ({set});
export const say = (who, say, condition) => ({who,say,...(condition?{if:condition}:{})});
export const desc = (desc, condition) => ({desc,...(condition?{if:condition}:{})});
export const act = (act, condition) => ({act,...(condition?{if:condition}:{})});
export const a = (id,text,to,extras={}) => ({id,kind:'action',text,to,...extras});
export const s = (id,text,to,extras={}) => ({id,kind:'spoken',text,to,...extras});
export const next = (to, text='CONTINUE.') => a('continue',text,to);
export const once = (flag, extra={}) => ({if:{notFlag:flag,...extra},effects:S({[flag]:true})});
export const effect = (flags, other={}) => ({effects:{set:flags,...other}});
export const gate = (condition) => ({if:condition});
export const itemEntry = (choice, id, suffix) => {
  const {id:choiceId,text,notes,missingReason,...entry}=structuredClone(choice);
  entry.if={...entry.if,has:id};
  if(entry.check)entry.check.id+='_'+suffix;
  return entry;
};
export function checked(id,text,family,method,group,pass,fail,{kind='action',suffix='',if:condition={},effects=[],passEffects,failEffects}={}){
  return {id,kind,text,if:{...condition,notFlag:group},effects:[S({[group]:true}),...effects],check:makeCheck(family,method,suffix),
    pass:{to:pass,...(passEffects?{effects:passEffects}:{})},fail:{to:fail,...(failEffects?{effects:failEffects}:{})}};
}
// Freeze the inventory catalog used to author the locked Ch7 graph. Later chapter
// item additions must not silently rewrite a historical chapter.
export const inventorySnapshotIds = Object.freeze(JSON.parse(fs.readFileSync(new URL('../../../docs/chapter-07/CH7_INVENTORY_SNAPSHOT_IDS.json',import.meta.url),'utf8')).itemIds);
export function graph(){
  const nodes={},coverage={};
  const catalog=JSON.parse(fs.readFileSync(new URL('../../../story/items.draft.json',import.meta.url),'utf8'));
  for(const id of inventorySnapshotIds)assert(catalog[id]||spec.items.some(x=>x.id===id),'Missing pinned Chapter 7 item: '+id);
  const inventorySnapshot={effects:inventoryCountEffects(inventorySnapshotIds)};
  const add=(id,checkpoint,scene,text,choices,extra={})=>{
    assert(!nodes[id],'Duplicate node '+id);
    assert(id.startsWith('ch7_'),'Bad node id '+id);
    assert(Array.isArray(choices),'Choices required '+id);
    const cp=String(checkpoint);
    const {notes,...rest}=extra;
    nodes[id]={mode:'narrative',scene:'transportation/'+scene,text:Array.isArray(text)?text:[text],choices,
      notes:'CH7 review '+cp+(notes?'. '+notes:''),...rest};
    (coverage[cp]??=[]).push(id);
    return id;
  };
  const reply=(id,cp,scene,who,lines,to,extra={})=>add(id,cp,scene,lines.map(x=>typeof x==='string'?say(who,x):x),[next(to)],{mode:'dialogue',speaker:who,pose:'default',...extra});
  const fatal=(id,cp,scene,text,popup,title,kicker,artRef)=>add(id,cp,scene,text,[{id:'begin_again',kind:'system',text:'BEGIN AGAIN',restart:true}],{
    end:true,deathPopup:{id:popup,title,description:kicker,button:'BEGIN AGAIN',status:'draft',artRef},endingArt:artRef,notes:'Fatality only; no protagonist face; future artwork demand, no selected artwork.'});
  return {nodes,coverage,add,reply,fatal,inventorySnapshot};
}
