// Isolated story QA for the owner-approved Chapter 3 reboot candidate.
// Since Chapter 3 gameplay integration the manifest activates it (approved for 1.0.0); see the manifest checks.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import path from 'node:path';
import {createHash} from 'node:crypto';
import {fileURLToPath} from 'node:url';
import {ch3NarrativeAsBound,beforeEditorial,readJson,FINAL_RELEASE_ART_RECORD} from '../sync/lib.mjs';

const root=path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..');
const read=(relative)=>JSON.parse(fs.readFileSync(path.join(root,relative),'utf8'));
const candidate=read('story/chapters/chapter-03.reboot-candidate.json');
const ch2=read('story/chapters/chapter-02.draft.json');
const manifest=read('story/storyboard-manifest.json');
const items=read('story/items.draft.json');
const reviewLayout=read('story/chapter-03.reboot-review-layout.json');
const nodes=candidate.nodes;

// Chapter 3 gameplay integration (2026-11-20): the manifest deliberately activates the approved
// reboot file (locked blob 857ffdf; d0591d6 since 2026-11-26, which adds only Nate's approved Temporary Staff Pass
// grant at unauthorized_presenter, docs/153; 36a72dc since game issue #27, which replaces only the seven endings' BEGIN AGAIN
// cards with the CONTINUE hand-off into Chapter 4 recording ch3_exit_route), a draft chapter until the 1.0.0 approval; the legacy graph stays preserved.
assert.equal(manifest.chapters.find(ch=>ch.id==='chapter-03').status,'approved');
assert.equal(manifest.chapters.find(ch=>ch.id==='chapter-03').file,'chapters/chapter-03.reboot-candidate.json');
const gitBlob=(buf)=>createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex');
// Two approved revisions sit on top of it, and each is undone exactly, the later one first (docs/162, both documents):
//   the editorial revision: its recorded hunks undone, the file is the one the artwork correction left;
//   the artwork correction FR48: one pose key (attendant_honest quiet -> quiet_printer) undone, the file is 36a72dc.
const lockedCh3=beforeEditorial(root,'story/chapters/chapter-03.reboot-candidate.json');
assert.deepEqual(lockedCh3.problems,[],'the editorial revision of Chapter 3 is exactly the recorded one');
assert.equal(gitBlob(lockedCh3.raw),readJson(path.join(root,FINAL_RELEASE_ART_RECORD)).chapter03.narrativeAfter.gitBlob,
  'with the editorial revision undone, Chapter 3 is the narrative the artwork correction recorded');
const bound=ch3NarrativeAsBound(root);
assert.deepEqual(bound.problems,[],'the pose correction is exactly the recorded one');
assert.equal(bound.blob,
  '36a72dc0065f5288444bc6b517931561798f1c55','active Chapter 3 is exactly the locked approved narrative plus the recorded pose correction and editorial revision');
assert.ok(fs.readFileSync(path.join(root,'story/chapters/chapter-03.draft.json'))
  .equals(fs.readFileSync(path.join(root,'story/archives/chapter-03-pre-reboot-20261118.json'))),'legacy draft retained unchanged');
const archive=fs.readFileSync(path.join(root,'story/archives/chapter-03-pre-reboot-20261118.json'));
assert.equal(createHash('sha256').update(archive).digest('hex'),
  '02beb009b667f6930408850db91ca078262df6807ecc7236d044a3a4dc0dcbe1');

const inputGroups={
  end_concourse_robot:'public_concourse',
  end_underground_station:'underground_transit',
  end_public:'public_concourse',
  end_maintenance:'service_infrastructure',
  end_customs:'public_concourse'
};
for(const [id,group] of Object.entries(inputGroups)){
  const end=ch2.nodes[id];
  assert.equal(end.end,undefined,id+' hands off instead of ending');
  assert.equal(end.effects?.set?.chapter3_entry_group,group,id);
  assert.equal(end.storyboardNextChapter,undefined,id+' preview hand-off replaced by the runtime transition');
  assert.deepEqual(end.choices,[{id:'continue_to_chapter_03_'+id,kind:'continue',text:'CONTINUE',chapter:'chapter-03'}],id+' continues into Chapter 3');
}
assert.equal(Object.values(ch2.nodes).filter(n=>n.end&&n.deathPopup).length,5);

const seen=new Set(),ends=[],broken=[],cycles=[],checks=new Map(),itemActions=new Map();
const validKinds=new Set(['action','spoken','continue','system']);
function walk(id,stack=[]){
  const node=nodes[id];
  if(!node){broken.push(id);return;}
  if(stack.includes(id)){cycles.push([...stack,id]);return;}
  seen.add(id);
  assert.ok(['narrative','dialogue','focus'].includes(node.mode),id+' valid mode');
  assert.ok(node.scene?.startsWith('pavilion_reboot/'),id+' uses new, isolated scene refs');
  // Sole approved exception (Nate, 2026-11-26, docs/153): the appointment grants the existing Temporary Staff Pass.
  if(id==='unauthorized_presenter')assert.deepEqual(node.effects,{give:['pavilion_temporary_staff_pass']},id+' grants only the approved Temporary Staff Pass');
  else assert.equal(node.effects,undefined,id+' does not mutate inherited state');
  assert.equal(node.deathPopup,undefined,id+' has no unapproved fatal popup');
  assert.equal(node.endingArt,undefined,id+' has no unapproved death art');
  if(node.mode==='dialogue')assert.ok(node.speaker,id+' has a dialogue speaker');
  if(node.mode!=='dialogue')assert.equal(node.speaker,undefined,id+' has no inert speaker');
  if(node.end){
    ends.push(id);
    // Game issue #27: the provisional BEGIN AGAIN became exactly one CONTINUE hand-off into Chapter 4 that records
    // which ending was reached (Chapter 4's hotel_entry_dispatch routes on ch3_exit_route = the ending id).
    assert.equal(node.choices?.length,1,id+' has one end card');
    assert.deepEqual(node.choices[0],{id:'continue_to_chapter_04_'+id,kind:'continue',text:'CONTINUE',effects:{set:{ch3_exit_route:id}},chapter:'chapter-04'},id+' hands off to Chapter 4 with its exit route');
    return;
  }
  assert.ok(node.choices?.length,id+' has a forward action');
  for(const choice of node.choices){
    assert.ok(validKinds.has(choice.kind),id+' valid choice kind');
    assert.equal(choice.effects,undefined,id+' does not mutate earlier chapter state');
    if(choice.kind==='spoken')assert.ok(!choice.text.includes('"'),
      id+' spoken cards must not store literal quote marks');
    if(choice.check){
      const before=checks.get(choice.check.id);
      if(before)assert.deepEqual(choice.check,before,id+' repeat check is identical');
      checks.set(choice.check.id,choice.check);
    }
    const next=[choice.to,choice.pass?.to,choice.fail?.to].filter(Boolean);
    assert.ok(next.length,id+' must route to a destination');
    for(const target of next)walk(target,[...stack,id]);
  }
  for(const verb of ['show','use']){
    for(const [itemId,action] of Object.entries(node[verb]||{})){
      assert.ok(items[itemId],id+' references existing '+itemId);
      assert.equal(action.kind,'action',id+' item action ink');
      assert.ok(action.say,id+' item action includes echo text');
      assert.ok(action.to,id+' item action has a real destination');
      assert.equal(action.if,undefined,id+' is gated by item being held, not an extra arbitrary flag');
      itemActions.set([id,verb,itemId].join(':'),{node:id,verb,itemId,action});
      if(verb==='use'){
        assert.equal(itemId,'red_stapler','only the approved stapler is used');
        assert.deepEqual(action.effects,{take:['red_stapler']},'stapler gets consumed');
      }else{
        assert.equal(action.effects,undefined,id+' SHOW does not consume the item');
      }
      walk(action.to,[...stack,id]);
    }
  }
}
walk(candidate.start);
assert.deepEqual(broken,[],'no dangling edges');
assert.deepEqual(cycles,[],'no unintended loops');
assert.equal(seen.size,Object.keys(nodes).length,'all draft nodes reachable');
assert.equal(ends.length,28,'twelve original routes plus optional held-item variants');
const counts=ends.reduce((acc,id)=>(acc[id]=(acc[id]||0)+1,acc),{});
assert.deepEqual({...counts},{
  backstage_exit:16,
  locomotion_fail:2,
  presenter_help_end:2,
  paper_problem_end:2,
  attendant_honest_end:2,
  door_dash_fail:2,
  door_reverse_end:2
},'six original backstage / six early routes, plus optional key/photo/stapler variants');
assert.equal(itemActions.size,3,'exactly three approved inherited-item interactions');
assert.deepEqual([...itemActions.values()].map(({node,verb,itemId})=>[node,verb,itemId]).sort(),[
  ['attendant_refusal','show','wc_key'],
  ['presenter_verification','show','family_portrait_photo'],
  ['record_choices','use','red_stapler']
].sort());
assert.deepEqual(nodes.attendant_key_callback.choices.map(c=>[c.kind,c.text,c.to]),
  nodes.attendant_refusal.choices.map(c=>[c.kind,c.text,c.to]),
  'key callback preserves the original three chapter-opening options');
assert.equal(nodes.photo_verification_reply.choices[0].to,'backstage_exit');
assert.equal(nodes.stapler_printer_snarl.choices[0].to,'backstage_exit');
assert.equal(checks.size,2,'exactly two approved check definitions');
const leap=checks.get('ch3_locomotion_leap'),dash=checks.get('ch3_restroom_dash');
assert.equal(leap.id,'ch3_locomotion_leap');
assert.equal(leap.sides,6);
assert.equal(leap.need,4);
assert.deepEqual(leap.mods,[{if:{has:'timing_clicker'},add:1}],
  'held timing clicker alone adds one');
assert.ok(items.timing_clicker,'the modifier refers to a real, inherited item');
assert.equal(dash.id,'ch3_restroom_dash');
assert.equal(dash.sides,6);
assert.equal(dash.need,4);
assert.equal(dash.mods,undefined,'door dash has no modifier');
assert.equal(nodes.backstage_exit.mode,'narrative');
assert.equal(nodes.backstage_exit.end,true);
assert.equal(reviewLayout.schema,'cyoa-storyboard-layout-v1');
const preview=reviewLayout.chapters['chapter-03'];
assert.ok(preview.layoutRevision>2,'preview layout revision isolates old cached positions');
const grouped=preview.timeline.incidents.flatMap(group=>group.nodes);
assert.equal(new Set(grouped).size,grouped.length,'each preview card belongs to exactly one incident');
assert.deepEqual(grouped.slice().sort(),Object.keys(nodes).sort(),
  'review-only timeline includes every candidate card and no legacy cards');
const viewer=fs.readFileSync(path.join(root,'tools/storyboard/index.html'),'utf8');
assert.ok(viewer.includes('const ch3Review=reviewMode==="ch3-reboot"'),
  'review URL requires explicit query parameter');
assert.ok(viewer.includes('entry.file="chapters/chapter-03.reboot-candidate.json"'),
  'review URL points at isolated draft rather than archived Chapter 3');
assert.ok(viewer.includes('chapter-03.reboot-review-layout.json'),
  'review URL reads its own incident layout');
assert.ok(viewer.includes('const fatal=!!node.deathPopup,survivor=node.end===true&&!fatal'),
  'review timeline distinguishes fatal popup nodes from living chapter ends');
assert.ok(viewer.includes('SURVIVING ENDING · '),
  'review timeline names living terminal nodes accurately');

console.log('CH3 REBOOT CANDIDATE QA: PASS — '+seen.size+
  ' reachable nodes, '+ends.length+' paths, '+Object.keys(counts).length+
  ' survivor terminals, '+checks.size+' approved checks, '+itemActions.size+
  ' conditional inherited-item actions; old chapter archive preserved; manifest activates the approved reboot.');
