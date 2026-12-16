// Reproducible storyboard-only Chapter 7 assembly. No artwork or gameplay activation.
import fs from 'node:fs';
import {graph} from './common.mjs';
import {buildOpening} from './opening.mjs';
import {buildAutomobile} from './automobile.mjs';
import {buildTaxi} from './taxi.mjs';
import {buildMonorail} from './monorail.mjs';
import {buildPneumatic} from './pneumatic.mjs';
import {buildBaggage} from './baggage.mjs';
import {buildExterior} from './exterior.mjs';
import {spec} from '../ch7-mechanics.mjs';
import {consolidate} from './consolidate.mjs';
export function buildExpanded(){
 const g=graph();for(const fn of [buildOpening,buildAutomobile,buildTaxi,buildMonorail,buildPneumatic,buildBaggage,buildExterior])fn(g);
 return g;
}
export function build(){return consolidate(buildExpanded());}
const read=p=>JSON.parse(fs.readFileSync(new URL('../../../'+p,import.meta.url),'utf8'));
const write=(p,data)=>fs.writeFileSync(new URL('../../../'+p,import.meta.url),JSON.stringify(data,null,2)+'\n');
if(process.argv.includes('--write')){
 const {nodes,coverage,folded,transitions,sceneAliases}=build();
 const chapter={title:'Going Nowhere',start:'ch7_arrival',scene:'transportation/exterior',development:{status:'complete-narrative-draft-review',notForGameplay:true,reviewCheckpoint:'All 189 narrative checkpoints preserved in compact graph; response-only beats folded into choice results. Storyboard review only; no artwork production or gameplay activation.',authority:['docs/chapter-07/CH7_NARRATIVE_CHECKPOINT.md','docs/chapter-07/CH7_RECONCILIATION.md','docs/chapter-07/CH7_MECHANICS.json'],chapter6ExitFlagRead:'ch6_exit_route',terminalEntries:Object.keys(nodes).filter(k=>nodes[k].end),chapter8:{exitFlag:'ch7_exit_route',approachFlag:'ch7_exit_approach',destination:'Actual residential neighborhood; working title The Neighborhood of Tomorrow.'}},nodes};
 const manifest=read('story/storyboard-manifest.json');
 if(!manifest.chapters.some(c=>c.id==='chapter-07'))manifest.chapters.push({id:'chapter-07',title:'Chapter 7 — Going Nowhere',file:'chapters/chapter-07.draft.json',status:'draft'});
 const items=read('story/items.draft.json');
 for(const i of spec.items){items[i.id]={name:i.name,description:i.readText||i.description,slotArt:null,inspectArt:null,...(i.readText?{read:{effects:{mark:[[i.id,'read']]}}}:{})};}
 const layout=read('story/storyboard-layout.json');
 const ranges=[['arrival','Arrival and information desk',1,13],['departures','Departures board',14,19],['sidewalks','Moving sidewalks and controls',20,44],['walk','Manual transportation and lost property',45,56],['automobile','Demonstration automobile',57,113],['taxi','Automatic Taxi Service',114,131],['monorail','Monorail of Tomorrow',132,150],['pneumatic','Pneumatic Express',151,168],['baggage','Automatic Baggage Transportation',169,176],['exterior','Road, pedestrian exit and municipal bus',177,185],['ending','Surviving approaches and neighborhood handoff',186,189]];
 const groups=ranges.map(([id,title,lo,hi])=>({id,title,nodes:Object.keys(nodes).filter(k=>{const cp=Number(nodes[k].notes.match(/07\.(\d+)/)?.[1]);return cp>=lo&&cp<=hi;})}));
 layout.chapters['chapter-07']={positions:{},layoutRevision:2,timeline:{note:'All approved narrative checkpoints preserved; result text is shown on the originating choice. Art and gameplay integration deferred.',incidents:groups}};
 // One compact node per line: deterministic and diffable, avoids repeating enormous
 // pretty-printed inventory tally effects while keeping the source fragments readable.
 const {nodes:chapterNodes,...header}=chapter;
 const art=read('story/artwork.draft.json');
 for(const [k,v] of Object.entries(art.portraits))if(k.startsWith('ch7_')&&v.notes?.startsWith('Chapter 7 future artwork demand'))delete art.portraits[k];
 const demand=(title,kind,dimensions,prompt)=>({title,kind,status:'not-started',dimensions,assetPath:null,prompt,notes:'Chapter 7 future artwork demand only; no artwork generated or selected.'});
 for(const i of spec.items){art.items[i.id]={slot:demand(i.name+' — SLOT','item-slot','96x96',i.description+' Native 96×96 hard-alpha inventory icon; no attempted readable tiny text.'),inspect:demand(i.name+' — INSPECT','item-inspect','565x451',i.description+' Native 565×451 item inspection; match existing item artwork.')};}
 for(const n of Object.values(nodes)){
  const scene=n.scene;art.scenes[scene]??=demand(scene.split('/').at(-1).replaceAll('_',' ').toUpperCase(),'scene','314x206','Future scene demand based on approved Chapter 7 narrative; see source checkpoint references.');
  if(n.focus){if(!n.focus.includes('/'))n.focus='transportation/'+n.focus;art.focus[n.focus]??=demand(n.focus.split('/').at(-1).replaceAll('_',' ').toUpperCase(),'focus','565x451','Future close-up demand; refer to approved scene prose and maintain continuity.');}
  if(n.deathPopup){
   const old=n.deathPopup.artRef,ref='transportation/'+old.replace(/^transportation\//,'');
   n.deathPopup.artRef=ref;n.endingArt=ref;
   art.deathScreens[ref]??=demand(n.deathPopup.title,'death-screen','314x206','Future aftermath art per CH7_RECONCILIATION.md; absolutely no protagonist face or gore; no baked-in UI.');
  }
 }
 // Prune only unselected Chapter 7 future scene/focus demands whose keys are no longer used.
 const scenes=new Set(Object.values(nodes).map(n=>n.scene));
 const focuses=new Set(Object.values(nodes).map(n=>n.focus).filter(Boolean));
 for(const [group,active] of [['scenes',scenes],['focus',focuses]])for(const [key,record] of Object.entries(art[group]))if(key.startsWith('transportation/')&&!active.has(key)&&record.status==='not-started'&&record.notes?.startsWith('Chapter 7 future artwork demand'))delete art[group][key];
 // Emit normalized art refs.
 fs.writeFileSync(new URL('../../../story/chapters/chapter-07.draft.json',import.meta.url),JSON.stringify(header,null,2).slice(0,-2)+',\n  "nodes": {\n'+Object.entries(chapterNodes).map(([k,v])=>'    '+JSON.stringify(k)+': '+JSON.stringify(v)).join(',\n')+'\n  }\n}\n');
 write('story/artwork.draft.json',art);
 write('story/storyboard-manifest.json',manifest);write('story/items.draft.json',items);write('story/storyboard-layout.json',layout);write('docs/chapter-07/CH7_GRAPH_COVERAGE.json',coverage);
 write('docs/chapter-07/CH7_CONSOLIDATION_MAP.json',{folded,transitions,sceneAliases});
}
