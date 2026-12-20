"""One-time owner selection finalization from the immutable preflight; no runtime changes."""
from pathlib import Path
from collections import Counter
import copy, json, hashlib, subprocess
from PIL import Image

O=Path(__file__).resolve().parent
ROOT=O.parents[3]
REG=O.parent/'CH7_ARTWORK_REGISTER.json'
PRE=O/'CH7_PROPOSED_ART_BINDINGS.json'
OUT=O/'CH7_APPROVED_ART_BINDINGS.json'
RECEIPT=O/'OWNER_APPROVAL_RECEIPT.json'
parent='dca8b26d38f124c0f40578842885199b6072e991'
approval='Approved: all Chapter 7 artwork including final revisions, all eight fatality popup messages, and gameplay integration on review branches. Finalize the approval register and handoff.'
approval_ref='docs/chapter-07/artwork/integration-handoff/OWNER_APPROVAL_RECEIPT.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def blob(p):return subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip()
def dump(p,obj):p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
j=json.loads(REG.read_text());p=json.loads(PRE.read_text())
assert sha(REG)==p['registerSHA256'], 'Run only against the original preflight register'
assert p['sourceCommit']=='4e3f2c4f8aedb608ff5e972efdec9ab61d2c8329'
cat=p['catalog']
proofs={a['layersOrOpaqueCandidate']['composite'] for a in p['portraits'] if a['compositeReviewOnly']}
proofs|={s['preBellStatusProof'] for s in p['scenes'] if s.get('preBellStatusProof')}
assert len(proofs)==9
for path,a in cat.items():
 f=ROOT/path
 assert sha(f)==a['sha256'] and blob(f)==a['gitBlob'],path
 with Image.open(f) as im:
  assert list(im.size)==a['nativeSize'] and im.mode==a['mode'],path
  if im.mode=='RGBA':assert set(im.getchannel('A').getdata())<={0,255},path
  if a['reviewPreview'] and a['displayScale']:
   with Image.open(ROOT/a['reviewPreview']) as pr:
    assert pr.size==(im.width*a['displayScale'],im.height*a['displayScale']),path
    assert pr.convert('RGBA').tobytes()==im.convert('RGBA').resize(pr.size,Image.Resampling.NEAREST).tobytes(),path
 a['preflightRegisteredStatus']=a['registeredStatus']
 a['registeredStatus']='approved-review-proof-only' if path in proofs else 'approved'
 a['selectedForUse']=path not in proofs
 a['approvalReceipt']=approval_ref
 a['disposition']='optional-pre-bell-proof' if path in {s.get('preBellStatusProof') for s in p['scenes']} else 'portrait-composite-proof' if path in proofs else 'approved-native-source'
def overlay(old,new):
 if new is None:return copy.deepcopy(old)
 if isinstance(old,dict) and isinstance(new,dict) and 'repositoryPNG' not in old and 'repositoryPNG' not in new:
  return {**copy.deepcopy(old),**{k:overlay(old.get(k),v) for k,v in new.items()}}
 return copy.deepcopy(new)
found=set()
def mark(x):
 if not isinstance(x,dict):return x
 if 'repositoryPNG' in x:
  path=x['repositoryPNG'];assert path in cat,path; found.add(path)
  status=cat[path]['registeredStatus']
  if x.get('status') not in ('approved','resolved-approved-reuse') or status=='approved-review-proof-only':
   x['statusBeforeFinalApproval']=x.get('status')
   x['status']=status
   x['finalApprovalReceipt']=approval_ref
  return x
 return {k:mark(v) for k,v in x.items()}
def select(x,reuse=False):
 old=x.get('selected');new=x.get('proposedCalibrated')
 if new is not None and old is not None:x['priorSelectionAtFinalApproval']=copy.deepcopy(old)
 val=overlay(old,new)
 if val is None and x.get('proposedReuse'):val=copy.deepcopy(x['proposedReuse']);reuse=True
 if val is not None:
  x['selected']=mark(val)
  if isinstance(val,dict) and 'repositoryPNG' not in val and 'status' in val:
   x['selected']['status']='approved'
  # Legacy P01 composite is a string, not an asset receipt.
  if isinstance(val,dict) and isinstance(val.get('composite'),str):
   found.add(val['composite'])
 x['statusBeforeFinalApproval']=x.get('status')
 if x.get('status') not in ('approved-no-unique-camera-required','resolved-approved-reuse'):
  x['status']='resolved-approved-reuse' if reuse else 'approved'
 x['finalApprovalReceipt']=approval_ref
 return x
for s in j['scenes']:
 select(s,bool(s.get('proposedReuse')))
 for k,newkey in [('proposedTravelState','selectedTravelState'),('preBellStatusProof','approvedPreBellStatusProof')]:
  if s.get(k):s[newkey]=mark(copy.deepcopy(s[k]))
 for v in s['variants']:
  select(v,bool(v.get('proposedReuse')) or s['id']=='transportation/pneumatic_receiving')
  if v['id']=='expanded_service_area':v['status']='approved-cue-only-in-focus'
  for t in v.get('stateCandidates',[]):select(t)
for x in j['portraits']+j['focus']+j['deaths']:select(x)
for x in j['items']:
 for v in x['views']:select(v)
assert found==set(cat),(set(cat)-found,found-set(cat))
for b in j['batches']:
 b['statusBeforeFinalApproval']=b['status'];b['status']='artwork-review-complete-binding-pending';b['finalApprovalReceipt']=approval_ref
j['scope']='Final owner-approved review selections; authorized for isolated gameplay integration. Canonical narrative, artwork registry, game, manifest and deployment remain untouched. selected, selectedTravelState and approvedPreBellStatusProof supersede historical proposals; proof images are not runtime layers.'
j['finalOwnerSelection']={'date':'2026-12-19','receipt':approval_ref,'manifest':str(OUT.relative_to(ROOT)),'artSourceCommit':p['sourceCommit'],'preflightCommit':parent,'status':'approved-binding-pending','nativePaths':len(cat),'approvedNativeSourcePaths':len(cat)-len(proofs),'reviewProofPaths':len(proofs),'reviewBranchIntegrationAuthorized':True,'mergePublishDeployAuthorized':False}
j['stats']['sceneVariantWorkPackages']=p['counts']['sceneVariantFamilies']
dump(REG,j)
# Preserve the preflight unchanged; convert its exact selected path tree to the locked manifest.
for s in p['scenes']:
 s['registeredStatus']='resolved-approved-reuse' if s.get('proposedReuse') or s['registeredStatus']=='resolved-approved-reuse' else 'approved'
 s['selectedBase']=s.pop('baseCandidates')
 for a,b in [('proposedTravelState','selectedTravelState'),('proposedReuse','selectedReuse'),('preBellStatusProof','approvedPreBellStatusProof')]:
  if a in s:s[b]=s.pop(a)
 for v in s['variants']:
  v['status']='approved-no-unique-camera-required' if v['id']=='underside_view' else 'approved-cue-only-in-focus' if v['id']=='expanded_service_area' else 'resolved-approved-reuse' if v.get('reuseCandidates') or s['id']=='transportation/pneumatic_receiving' else 'approved'
  v['selectedArt']=v.pop('artCandidates')
  if 'reuseCandidates' in v:v['selectedReuse']=v.pop('reuseCandidates')
  for t in v.get('stateCandidates',[]):t['status']='approved';t['selectedArt']=t.pop('artCandidates')
for a in p['portraits']:
 a['status']='approved';a['selectedLayersOrOpaque']=a.pop('layersOrOpaqueCandidate')
for a in p['focus']:
 a['status']='approved';a['selectedArt']=a.pop('candidates')
for a in p['items']:
 for v in a['views']:v['status']='approved'
for a in p['deaths']:
 a['status']='approved';a['selectedArt']=a.pop('candidate')
 a['popupCopyApproved']={**a['popupCopyAsAuthored'],'status':'approved'}
 assert a['popupCopyAsAuthored']['status']=='draft'
chapter=ROOT/p['chapterPath'];assert sha(chapter)==p['chapterSHA256'] and blob(chapter)==p['chapterGitBlob']
p.update(schema='ch7-artwork-approved-selection-1',status='owner-approved-binding-pending',approvalReceipt=approval_ref,registerSHA256=sha(REG),preflightCommit=parent,reviewBranchIntegrationAuthorized=True,mergePublishDeployAuthorized=False)
p['counts']['assetStatusCounts']=dict(Counter(a['registeredStatus'] for a in cat.values()))
p['counts']['approvedNativeSourcePaths']=len(cat)-len(proofs)
p['counts']['approvedReviewProofPaths']=len(proofs)
p['counts']['currentApprovedAndProofPaths']=p['counts'].pop('currentCandidateAndApprovedPaths')
dump(OUT,p)
receipt={'schema':'ch7-owner-approval-receipt-1','owner':'Nate','date':'2026-12-19','verbatimOwnerApproval':approval,'artSourceCommit':p['sourceCommit'],'preflightCommit':parent,'preflightSHA256':sha(PRE),'selectionManifest':str(OUT.relative_to(ROOT)),'selectionManifestSHA256':sha(OUT),'registerSHA256':sha(REG),'scope':'Latest consolidated selection including 13 final replacements; superseded candidates excluded; legacy approvals preserved; 9 proofs approved for review only. No runtime changes.','counts':p['counts'],'popupCopy':[{'node':d['node'],**d['popupCopyApproved']} for d in p['deaths']],'reviewBranchIntegrationAuthorized':True,'mergePublishDeployAuthorized':False,'canonicalChapterSHA256Unchanged':p['chapterSHA256']}
dump(RECEIPT,receipt)
print(p['counts'])
