// Read-only probes of the exact game rules blob; never writes game/narrative/art bindings.
// Usage: node .../probe_renderer.cjs /path/to/game/js/rules.js
const fs=require('node:fs'),path=require('node:path'),assert=require('node:assert/strict'),cp=require('node:child_process');
const rulesPath=path.resolve(process.argv[2]||'');
const blob=cp.execFileSync('git',['hash-object',rulesPath],{encoding:'utf8'}).trim();
assert.equal(blob,'6dc8db5c50ee187fc7aebe1bdf2d664423f41d2e','Use the pinned unmodified rules.js');
const Rules=require(rulesPath),O=__dirname;
const draft=JSON.parse(fs.readFileSync('story/chapters/chapter-07.draft.json','utf8'));
const runs=draft.nodes,copy=x=>structuredClone(x),tests=[];
function check(name,f){f();tests.push({name,passed:true});}
function fixture(){
 return {schema:'cyoa-story-v2',id:'taxi_art_audit',version:1,profile:'fixture',save:false,start:'chapter_07',initialState:{flags:{seen:false},inventory:[],items:{}},cast:{},items:{},assets:{scenes:{'transportation/taxi_stand':'art/stand.png'},portraits:{},focus:{'transportation/taxi_map':'art/map.png'}},chapters:{chapter_07:{title:'Taxi artwork audit',start:'intro',scene:'transportation/taxi_stand',nodes:{
  intro:{mode:'narrative',text:['A taxi stand.'],choices:[{id:'map',kind:'action',text:'EXAMINE MAP.',to:'map'}]},
  map:{mode:'focus',focus:'transportation/taxi_map',text:copy(runs.ch7_taxi_map.text),choices:[{id:'button',kind:'action',text:'PRESS BUTTON.',to:'map',effects:{set:{seen:true}},result:copy(runs.ch7_taxi_map.choices.find(c=>c.id==='button').result)},{id:'leave',kind:'action',text:'LEAVE.',to:'end'}]},
  end:{mode:'narrative',text:['Done.'],end:true,choices:[{id:'restart',kind:'system',text:'RESTART.',restart:true}]}
 }}}};
}
const st={id:'expanded',ref:'expanded',path:'art/map-yellow.png',at:['chapter_07:map'],beat:'EXPANDED SERVICE AREA — COMING SOON!',until:'You release the button.'};
check('Unmodified baseline fixture validates',()=>assert.equal(Rules.validateStory(fixture()).ok,true));
check('Map folded-result beats are rejected by current validator',()=>{
 const s=fixture();s.assets.artStates={'focus:transportation/taxi_map':[st]};
 const v=Rules.validateStory(s);assert.equal(v.ok,false);
 assert(v.errors.some(e=>e.includes('beat')&&e.includes('begins no paragraph or run')));
 assert(v.errors.some(e=>e.includes('until')&&e.includes('begins no paragraph or run')));
});
check('Folded result is tagged result, not node text, in actual transcript',()=>{
 const s=fixture();const state=Rules.step(s,Rules.step(s,Rules.begin(s).state,{choice:'map'}).state,{choice:'button'}).state;
 assert(state.transcript.some(e=>e.src==='result'&&e.runs.some(r=>r.text.startsWith('EXPANDED SERVICE AREA'))));
 assert(!state.transcript.some(e=>e.src==='text'&&e.runs.some(r=>r.text.startsWith('EXPANDED SERVICE AREA'))));
});
check('Knowledge-only selector would incorrectly retain yellow after release',()=>{
 const s=fixture();s.assets.artStates={'focus:transportation/taxi_map':[{id:'unsafe',ref:'unsafe',path:'art/map-yellow.png',at:['chapter_07:map'],if:{flag:'seen'}}]};
 const state=Rules.step(s,Rules.step(s,Rules.begin(s).state,{choice:'map'}).state,{choice:'button'}).state;
 assert.equal(Rules.artAt(s,state).focus.id,'unsafe');
});
check('Rear instruction plate is absent from destination node text',()=>{
 assert(!JSON.stringify(runs.ch7_taxi_inspect.text).includes('DO NOT LUBRICATE SMILE'));
 for(const c of ['straight','periscope'])assert(JSON.stringify(runs.ch7_taxi_neck.choices.find(x=>x.id===c).result).includes('DO NOT LUBRICATE SMILE'));
 assert(JSON.stringify(runs.ch7_taxi_neck.use.ch7_pocket_periscope.result).includes('DO NOT LUBRICATE SMILE'));
});
check('Cooperation rotates the head; periscope reveals it without a stated turn',()=>{
 const straight=JSON.stringify(runs.ch7_taxi_neck.choices.find(c=>c.id==='straight').result);
 const periscope=JSON.stringify(runs.ch7_taxi_neck.choices.find(c=>c.id==='periscope').result);
 assert(straight.includes('His head rotates toward the windshield.'));
 assert(!periscope.includes('rotates toward the windshield'));
 assert(periscope.includes('behind his head'));
});
check('Gated rear-plate result cue is also rejected by current validator',()=>{
 const s=fixture();s.cast.ch7_taxi_driver={name:'Model C'};
 s.assets.focus={'transportation/taxi_driver':'art/driver.png'};
 const n=s.chapters.chapter_07.nodes.map;n.focus='transportation/taxi_driver';n.text=copy(runs.ch7_taxi_inspect.text);n.choices[0].result=copy(runs.ch7_taxi_neck.choices.find(c=>c.id==='straight').result);
 s.assets.artStates={'focus:transportation/taxi_driver':[{id:'rear',ref:'rear',path:'art/rear-plate.png',at:['chapter_07:map'],beat:'SERVICE INSTRUCTIONS'}]};
 const v=Rules.validateStory(s);assert.equal(v.ok,false);assert(v.errors.some(e=>e.includes('SERVICE INSTRUCTIONS')&&e.includes('begins no paragraph or run')));
});
const main={schema:'cyoa-story-v2',id:'taxi_main_probe',version:1,profile:'fixture',save:false,start:'chapter_07',initialState:{flags:{},inventory:[],items:{}},cast:{ch7_taxi_driver:{name:'Model C'}},items:{},assets:{scenes:{'transportation/taxi_interior':'art/cabin.png'},portraits:{},focus:{},artStates:{'scene:transportation/taxi_interior':[
 {id:'head_rearward',ref:'rear',path:'art/rear.png',at:['chapter_07:underway'],beat:'The rear passenger door closes.',until:'His head finally rotates toward the windshield.'},
 {id:'stopped_open',ref:'stopped',path:'art/stopped.png',at:['chapter_07:arrival'],beat:'The taxi stops.'}
]}},chapters:{chapter_07:{title:'Main-scene audit',start:'underway',scene:'transportation/taxi_interior',nodes:{
 underway:{mode:'narrative',text:copy(runs.ch7_taxi_underway.text),choices:[{id:'next',kind:'action',text:'CONTINUE.',to:'arrival'}]},
 arrival:{mode:'narrative',text:copy(runs.ch7_taxi_arrival.text),choices:[{id:'leave',kind:'action',text:'LEAVE.',to:'end'}]},
 end:{mode:'narrative',text:['Done.'],end:true,choices:[{id:'restart',kind:'system',text:'RESTART.',restart:true}]}
}}}};
// Conditional prose uses declared flags in the original approved narrative; preserve it verbatim.
main.initialState.flags={ch7_taxi_payment:'ticket',ch7_taxi_nav_result:'success'};
main.chapters.chapter_07.start='intro';
main.chapters.chapter_07.nodes.intro={mode:'narrative',text:['Choose a fixture route.'],choices:[]};
for(const payment of ['ticket','deferred'])for(const nav of ['success','failure','recognized','wait']){
 const choices=main.chapters.chapter_07.nodes.intro.choices;
 choices.push({id:'route'+choices.length,kind:'action',text:'ROUTE '+choices.length+'.',to:'underway',effects:{set:{ch7_taxi_payment:payment,ch7_taxi_nav_result:nav}}});
}
const startMain=()=>Rules.step(main,Rules.begin(main).state,{choice:'route0'}).state;
check('Departure/arrival node-text cues validate with actual Chapter7 prose',()=>{
 const v=Rules.validateStory(main);assert.equal(v.ok,true,JSON.stringify(v.errors));
});
check('Head turn and return select at their node-text beats',()=>{
 const state=startMain();let reached=new Set();const pick=()=>Rules.artAt(main,state,(_node,t)=>reached.has(t)).scene.id;
 assert.equal(pick(),null);reached.add('The rear passenger door closes.');assert.equal(pick(),'head_rearward');reached.add('His head finally rotates toward the windshield.');assert.equal(pick(),null);
});
check('Arrival door remains closed before the stop cue',()=>{
 const state=Rules.step(main,startMain(),{choice:'next'}).state;
 assert.equal(Rules.artAt(main,state,()=>false).scene.id,null);
 assert.equal(Rules.artAt(main,state,(_n,t)=>t==='The taxi stops.').scene.id,'stopped_open');
});
check('Layered portrait default background is independent of main-scene id',()=>{
 const s=fixture();s.cast={driver:{name:'Model C',portrait:'model_c'}};s.assets.portraits.model_c={backgrounds:{cab:'art/cab-bg.png'},poses:{default:'art/driver.png'},background:'cab',pose:'default'};
 s.assets.scenes['transportation/taxi_interior']='art/rear.png';
 for(const [id,scene] of [['talk','transportation/taxi_stand'],['feedback','transportation/taxi_interior']])s.chapters.chapter_07.nodes[id]={mode:'dialogue',speaker:'driver',scene,text:['Hello.'],choices:[{id:'done',kind:'action',text:'LEAVE.',to:'end'}]};
 const state=Rules.begin(s).state;state.node='talk';assert.equal(Rules.view(s,state).portrait.background,'cab');state.node='feedback';assert.equal(Rules.view(s,state).portrait.background,'cab');
});
const result={schema:'ch7-D-renderer-probe-v1',gameCommit:'86870011cfd5a1f547cc30e49b53a5a81ff3f89f',rulesGitBlob:blob,readOnly:true,tests,passed:tests.length,limitations:'Rules-level and pinned-source audit, not Chapter7 browser integration or live activation. Folded-result tests intentionally confirm current validator rejection.'};
fs.writeFileSync(path.join(O,'CH7_D_RENDERER_PROBE.json'),JSON.stringify(result,null,2)+'\n');console.log(JSON.stringify({passed:tests.length,expectedFoldedResultBlockerConfirmed:true}));
