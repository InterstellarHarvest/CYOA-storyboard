"""Prepare a proposed binding inventory, NOT a runtime binding or an approval."""
from pathlib import Path
from collections import Counter,defaultdict
from PIL import Image
import json,hashlib,subprocess,csv
O=Path(__file__).resolve().parent;ROOT=O.parents[3];ART=O.parent
REG=ART/'CH7_ARTWORK_REGISTER.json';CH=ROOT/'story/chapters/chapter-07.draft.json'
j=json.loads(REG.read_text());chapter=json.loads(CH.read_text());nodes=chapter['nodes'];canon=json.loads((ROOT/'story/artwork.draft.json').read_text())
assert not j.get('finalOwnerSelection'), 'Historical preflight builder: run only against the pre-approval register at dca8b26; do not overwrite the locked selection.'
sourceCommit='4e3f2c4f8aedb608ff5e972efdec9ab61d2c8329'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def blob(p):return subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip()
catalog={};uses=defaultdict(list)
approved={'approved','resolved-approved-reuse','approved-to-proceed'}
def asset(x,context):
 p=x['repositoryPNG'];file=ROOT/p;key=sha(file)
 if p not in catalog:
  im=Image.open(file);im.load()
  assert not x.get('nativeSize') or list(im.size)==x['nativeSize'],p
  assert not x.get('nativeSHA256') or key==x['nativeSHA256'],p
  assert not x.get('repositoryGitBlob') or blob(file)==x['repositoryGitBlob'],p
  pr=x.get('preview');scale=x.get('displayScale')
  if im.mode=='RGBA':assert set(im.getchannel('A').getdata())<={0,255},p
  if pr and scale:
   preview=Image.open(ROOT/pr)
   assert preview.size==(im.width*scale,im.height*scale)
   assert preview.convert('RGBA').tobytes()==im.convert('RGBA').resize(preview.size,Image.Resampling.NEAREST).tobytes(),p
  catalog[p]={'sourcePath':p,'sha256':key,'gitBlob':blob(file),'nativeSize':list(im.size),'mode':im.mode,'registeredRevision':x.get('revision'),'registeredStatus':x.get('status'),'reviewPreview':pr,'displayScale':scale,'selectedForUse':x.get('status') in approved,'use':[]}
 else:assert catalog[p]['sha256']==key
 catalog[p]['use'].append(context)
 return p
def tree(obj,context):
 if not isinstance(obj,dict):return None
 if 'repositoryPNG' in obj:return asset(obj,context)
 result={}
 for k,v in obj.items():
  a=tree(v,context+'/'+k)
  if a is not None:result[k]=a
 return result or None
def overlay(old,new):
 if new is None:return old
 if isinstance(old,dict) and isinstance(new,dict) and 'repositoryPNG' not in old and 'repositoryPNG' not in new:
  return {**old,**{k:overlay(old.get(k),v) for k,v in new.items()}}
 return new
def current(x,context):
 return tree(overlay(x.get('selected'),x.get('proposedCalibrated')),context)
scenes=[];variants=[]
for s in j['scenes']:
 x={'id':s['id'],'productionId':s['productionId'],'registeredStatus':s['status'],'nodes':s['nodes'],'baseCandidates':current(s,s['id']+'/base'),'delivery':s['delivery'],'brief':s['brief'],'variants':[]}
 assert set(s['nodes'])=={k for k,v in nodes.items() if v.get('scene')==s['id']},s['id']
 for k in ('proposedReuse','proposedTravelState','preBellStatusProof'):
  if s.get(k):x[k]=tree(s[k],s['id']+'/'+k)
 for k in ('previewTimingRuling','ownerReuseRuling','exactReuseBeforeAfter'):
  if k in s:x[k]=s[k]
 for v in s['variants']:
  a={k:v[k] for k in ('id','anchors','trigger','brief','priority','status','notes') if k in v}
  context=s['id']+'/variant/'+v['id']
  a['artCandidates']=current(v,context)
  if v.get('proposedReuse'):a['reuseCandidates']=tree(v['proposedReuse'],context+'/reuse')
  if v.get('stateCandidates'):
   a['stateCandidates']=[{'id':t['id'],'anchor':t.get('anchor'),'trigger':t['trigger'],'status':t['status'],'artCandidates':current(t,context+'/'+t['id'])} for t in v['stateCandidates']]
  if not any(a.get(k) for k in ('artCandidates','reuseCandidates','stateCandidates')):
   assert v['id'] in ('underside_view','expanded_service_area');a['noStandaloneAsset']=True
  x['variants'].append(a);variants.append((s['id'],a))
 assert x['baseCandidates'] or x.get('proposedReuse'),s['id']
 scenes.append(x)
portraits=[]
for p in j['portraits']:
 c=current(p,p['id'])
 expect={k for k,v in nodes.items() if v.get('mode')=='dialogue' and v.get('speaker')+':default'==p['id']}
 assert set(p['dialogueNodes'])==expect,p['id']
 if isinstance(c,dict):
  if 'compositeReceipt' in c:c['composite']=c.pop('compositeReceipt')
  if 'composite' not in c and isinstance((p.get('selected') or {}).get('composite'),str):
   proof=p['selected']['composite'];c['composite']=asset({'repositoryPNG':proof,'status':'review-proof-only'},p['id']+'/composite')
  assert set(c)=={'background','foreground','composite'},(p['id'],c)
 else:assert p['kind']=='machine-voice-opaque-complete-candidate'
 portraits.append({'key':p['id'],'kind':p['kind'],'status':p['status'],'backgroundScene':p.get('backgroundScene'),'nodes':p['dialogueNodes'],'layersOrOpaqueCandidate':c,'compositeReviewOnly':isinstance(c,dict),'canonicalPortraitRecordExists':p['id'] in canon['portraits']})
focus=[]
for f in j['focus']:
 c=current(f,f['id'])
 assert set(f['nodes'])=={k for k,v in nodes.items() if v.get('focus')==f['id']}
 focus.append({'id':f['id'],'nodes':f['nodes'],'status':f['status'],'candidates':c,'runtimeRequirement':f.get('runtime'),'canonicalPlaceholderDimensions':canon['focus'][f['id']]['dimensions'],'candidateDimensions':f['dimensions'],'momentaryBindingRuling':f.get('momentaryBindingRuling')})
items=[]
for item in j['items']:
 views=[{'kind':v['kind'],'status':v['status'],'asset':current(v,item['id']+'/'+v['kind'])} for v in item['views']]
 assert {v['kind'] for v in views}=={'slot','inspect'}
 items.append({'id':item['id'],'name':item['name'],'views':views})
deaths=[]
for d in j['deaths']:
 n=nodes[d['node']];assert n['endingArt']==d['id'] and n['deathPopup']['artRef']==d['id']
 deaths.append({'id':d['id'],'node':d['node'],'status':d['status'],'candidate':current(d,d['id']),'popupCopyAsAuthored':n['deathPopup']})
# Actual graph map, including all dialogue and Focus references. Candidate selection predicates deliberately not synthesized from prose.
ns={s['id']:s for s in scenes}
with (O/'CH7_NODE_ART_MAP.tsv').open('w') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['node','mode','scene','portraitKey','focusKey','endingArt','sceneStateFamilyIDs (not selectors)'])
 for k,n in nodes.items():
  w.writerow([k,n.get('mode'),n['scene'],n['speaker']+':default' if n.get('mode')=='dialogue' else '',n.get('focus',''),n.get('endingArt',''),';'.join(v['id'] for v in ns[n['scene']]['variants'])])
# Preserve source paths and proposals, no guessed game path/predicate.
c6=json.loads((ROOT/'story/chapters/chapter-06.draft.json').read_text())
handoffs=[{'node':k,'existingChoices':v['choices'],'effects':v.get('effects')} for k,v in c6['nodes'].items() if v.get('end') and not v.get('endingArt')]
assert len(handoffs)==4
assert set(ns)=={x['scene'] for x in nodes.values()}
assert {p['key'] for p in portraits}=={x['speaker']+':default' for x in nodes.values() if x.get('mode')=='dialogue'}
assert {f['id'] for f in focus}=={x['focus'] for x in nodes.values() if x.get('focus')}
assert {d['id'] for d in deaths}=={x['endingArt'] for x in nodes.values() if x.get('endingArt')}
report={'schema':'ch7-artwork-integration-preflight-1','notForGameplay':True,'status':'draft-preflight-awaiting-owner-explicit-selection-and-popup-copy-approval','sourceCommit':sourceCommit,'sourceRegister':str(REG.relative_to(ROOT)),'registerSHA256':sha(REG),'chapterPath':str(CH.relative_to(ROOT)),'chapterGitBlob':blob(CH),'chapterSHA256':sha(CH),'nodeCount':len(nodes),'counts':{'scenes':len(scenes),'sceneVariantFamilies':len(variants),'portraits':len(portraits),'focus':len(focus),'items':len(items),'itemViews':sum(len(i['views']) for i in items),'fatalities':len(deaths),'currentCandidateAndApprovedPaths':len(catalog),'assetStatusCounts':dict(Counter(a['registeredStatus'] for a in catalog.values()))},'scenes':scenes,'portraits':portraits,'focus':focus,'items':items,'deaths':deaths,'chapter6SurvivingHandoffs':handoffs,'chapter7SurvivingEnding':[{'node':k,'choices':v['choices']} for k,v in nodes.items() if v.get('end') and not v.get('endingArt')],'aliasesAlreadyInNarrative':j['sceneAliasesAlreadyInNarrative'],'integrationRules':j['integrationRules'],'catalog':catalog}
(O/'CH7_PROPOSED_ART_BINDINGS.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
print(report['counts'])
