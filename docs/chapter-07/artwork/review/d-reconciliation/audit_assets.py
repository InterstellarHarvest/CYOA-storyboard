"""Read-only D demand/source audit. Writes review evidence only, never artwork/bindings."""
from pathlib import Path
import hashlib,json,subprocess,itertools
from PIL import Image
import numpy as np

O=Path('docs/chapter-07/artwork/review/d-reconciliation')
SNAPSHOT='950829154661ed47e8fa0b0f97bc3144c4667084'
REG='docs/chapter-07/artwork/CH7_ARTWORK_REGISTER.json'
raw=subprocess.check_output(['git','show',SNAPSHOT+':'+REG]);reg=json.loads(raw)
def blob(p):return subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def im(p):return np.array(Image.open(p))
def records(x,trail=''):
 if isinstance(x,dict):
  if 'repositoryPNG' in x:yield trail,x
  else:
   for k,v in x.items():yield from records(v,trail+'/'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):yield from records(v,trail+'/'+str(i))
demands=[];assets={}
def add(group,d,id=None):
 props=list(records(d.get('proposedCalibrated',{})))
 for role,a in props:
  p=Path(a['repositoryPNG']);img=Image.open(p);pixels=np.array(img)
  assert img.size==tuple(a['nativeSize']) and p.suffix=='.png'
  assert sha(p)==a['nativeSHA256'] and blob(p)==a['repositoryGitBlob'],p
  if 'RGBA' in a['format']:
   assert img.mode=='RGBA' and set(np.unique(pixels[:,:,3]))=={0,255}
   assert not np.any(pixels[:,:,:3][pixels[:,:,3]==0]),p
  else:assert img.mode=='RGB',p
  preview=Path(a['preview']);z=im(preview)
  assert np.array_equal(z,pixels.repeat(4,0).repeat(4,1)),preview
  if 'previewSHA256' in a:assert sha(preview)==a['previewSHA256']
  if 'previewGitBlob' in a:assert blob(preview)==a['previewGitBlob']
  if 'preview2x' in a:assert np.array_equal(im(a['preview2x']),pixels.repeat(2,0).repeat(2,1))
  if 'deltaParent' in a:
   delta=np.any(pixels!=im(a['deltaParent']),axis=2)
   assert int(delta.sum())==a['deltaPixels']
   assert np.array_equal(delta,im(a['deltaMask'])>0)
  assets[str(p)]=dict(path=str(p),sha256=sha(p),gitBlob=blob(p),dimensions=list(img.size),mode=img.mode,paletteColors=len(np.unique(pixels.reshape(-1,pixels.shape[-1]),axis=0)),exactNN4x=True,role='composite-proof-only' if role=='/composite' else 'production-candidate')
 conditional=d.get('priority')=='cue-review'
 demands.append(dict(id=id or group+':'+d['id'],status=d['status'],coverage='candidate-files-present-pending-approval' if props else 'deferred-until-validated-result-cue-binding',required=not conditional,files=sorted(set(a['repositoryPNG'] for _,a in props)),approved=False))

for group in ['scenes','portraits','focus']:
 for d in reg[group]:
  if d.get('batch')!='D':continue
  add(group,d,d.get('productionId') or group+':'+d['id'])
  for v in d.get('variants',[]):add(group,v,d.get('productionId',d['id'])+'/'+v['id'])
assert len(demands)==11 and sum(x['required'] for x in demands)==10
assert all(x['files'] for x in demands if x['required'])
assert len(assets)==15

# Hash every byte-receipt reference in the six current package receipts, including masks/proofs.
checked=set()
packages=['taxi-stand-pilot','taxi-driver-pilot','taxi-driver-portrait','taxi-driver-focus','taxi-rear-cabin/v02','taxi-map-focus']
def receiptfiles(x,parent):
 if isinstance(x,dict):
  if all(k in x for k in ['path','sha256','gitBlob']):
   p=parent/x['path'];assert sha(p)==x['sha256'] and blob(p)==x['gitBlob'],p;checked.add(str(p))
  else:
   for v in x.values():receiptfiles(v,parent)
 elif isinstance(x,list):
  for v in x:receiptfiles(v,parent)
for pkg in packages:
 parent=O.parent/pkg
 for p in parent.glob('*RECEIPT.json'):receiptfiles(json.loads(p.read_text()),parent)

portrait=next(p for p in reg['portraits'] if p.get('batch')=='D')['proposedCalibrated']
bg=Image.open(portrait['background']['repositoryPNG']).convert('RGBA');fg=Image.open(portrait['foreground']['repositoryPNG'])
assert np.array_equal(np.array(Image.alpha_composite(bg,fg).convert('RGB')),im(portrait['composite']['repositoryPNG']))

d03=next(x for x in reg['scenes'] if x.get('productionId')=='D03');parent=O.parent/'taxi-rear-cabin/v02'
receipt=json.loads((parent/'CH7_D03_REAR_CABIN_RECEIPT.json').read_text());master=im(parent/receipt['artwork'][0]['native']['path']);masks=[]
for record in receipt['artwork']:
 p=parent/record['native']['path'];z=im(p);diff=np.any(master!=z,axis=2);allowed=im(parent/record['allowedMask']['path'])>0
 assert not np.any(diff&~allowed);assert int(diff.sum())==record['deltaPixels']
 assert np.array_equal(im(parent/record['preview']['path']),z.repeat(4,0).repeat(4,1))
 if record['role']=='composition-QA-only':qa=dict(path=str(p),sha256=sha(p),gitBlob=blob(p),dimensions=[314,206],role='composition-QA-only',exactNN4x=True)
for r in receipt['independentMasks'].values():masks.append(im(parent/r['path'])>0)
for a,b in itertools.combinations(masks,2):assert not np.any(a&b)

mapdir=O.parent/'taxi-map-focus';a=im(mapdir/'F03a_taxi_map_authorized_v01_564x278.png');b=im(mapdir/'F03b_taxi_map_expanded_held_v01_564x278.png')
allowed=im(mapdir/'qa/momentary_expansion_allowed_mask_564x278.png')>0
assert not np.any(np.any(a!=b,axis=2)&~allowed)
assert (mapdir/'qa/released_returns_to_authorized_564x278.png').read_bytes()==(mapdir/'F03a_taxi_map_authorized_v01_564x278.png').read_bytes()
mr=json.loads((mapdir/'CH7_TAXI_MAP_FOCUS_RECEIPT.json').read_text());home=tuple(mr['semanticCoordinates']['home']);exchange=tuple(mr['semanticCoordinates']['exchange'])
g=Image.open(mapdir/'qa/authorized_green_region_564x278.png');y=Image.open(mapdir/'qa/expanded_yellow_region_564x278.png')
assert g.getpixel(home)==0 and y.getpixel(home)==255 and g.getpixel(exchange)==255

# Verify approved narrative/canonical art have not changed from the register's authority.
for p in ['story/chapters/chapter-07.draft.json','story/artwork.draft.json','docs/chapter-07/CH7_CONSOLIDATION_MAP.json']:assert blob(p)==reg['sources'][p]['gitBlob']
probe=json.loads((O/'CH7_D_RENDERER_PROBE.json').read_text());assert probe['passed']==11 and all(t['passed'] for t in probe['tests'])
r=dict(schema='ch7-D-demand-reconciliation-v1',date='2026-12-18',registerSnapshotCommit=SNAPSHOT,registerSHA256=hashlib.sha256(raw).hexdigest(),scope='Review source and pinned-renderer audit only; no approval or canonical/runtime binding.',demandCount=len(demands),requiredDemandCount=10,requiredDemandsWithCandidates=10,conditionalMainVariantDeferred=1,allRequiredDemandsHaveCandidates=True,allRegisteredDemandsHaveArt=False,uniqueProposedNativeCount=len(assets),productionCandidateNativeCount=14,compositeProofCount=1,additionalCompositionQACount=1,receiptReferencedFilesVerified=len(checked),demands=demands,verifiedAssets=list(assets.values()),additionalQA=qa,checks=dict(nativeDimensionsAndHashes=True,exactNN4x=True,binaryForegroundAlphaAndHiddenRGBZero=True,exactLayerComposite=True,disjointD03StateMasks=True,D03DeltasConfinedToAllowedMasks=True,exactMapReleasePNG=True,houseOutsideGreenInsideYellow=True,approvedNarrativeAndCanonicalCatalogUntouched=True),remainingGates=[
 dict(id='D-G01',kind='binding-blocker',finding='Map expansion and release are folded choice-result text; pinned rules validator accepts beat/until only in node text. Two map cue selectors rejected by read-only probe.',requiredAction='Integration consultant must establish validated result-scoped beat support and release/reset/restore semantics before any yellow Focus binding. Never substitute knowledge flag.'),
 dict(id='D-G02',kind='binding-blocker',finding='Rear service instructions are folded cooperation/periscope results returning to front inspection Focus. Same validator limitation; cannot safely bind by neck-known knowledge flag.',requiredAction='Validated gated result presentation required for F02b and matching D02 head pose. Never show plate at initial eye-tracking node or persist it solely from knowledge.'),
 dict(id='D-G03',kind='binding-qa',finding='Node-text cues support D03 head turn/return and post-stop rear door in pinned engine; eleven read-only probes pass.',requiredAction='Actual Chapter7 integration must verify typewriter, skip, save/restore, replay and settled states in browser. Door stays closed until stop cue; do not select stopped frame for entire arrival node.'),
 dict(id='D-G04',kind='binding-qa',finding='Pinned engine resolves a layered portrait by node.backdrop or cast default, independently of main-scene id.',requiredAction='Reuse P05 layers through explicit portrait background registration at initial and feedback scenes; verify converter/catalog association and context. Do not generate an extra camera merely because main-scene IDs differ.'),
 dict(id='D-G05',kind='cross-batch-art-review',finding='D03 arrival exterior is generic municipal frontage; Exchange and local pedestrian-stop contexts need comparison with later E-H location art.',requiredAction='Check route-specific exterior plausibility when those locations are produced; use exact local window mask if a correction is needed. Do not invent home arrival.'),
 dict(id='D-G06',kind='conditional-production',finding='D01 expanded_service_area main variant remains cue-review planned, with no source file. Pinned applyArt still draws the main scene during Focus, so its small map should track the expansion if that result cue is later supported.',requiredAction='After validated folded-result cue support exists, verify visibility and produce a matching yellow local map delta for D01, synchronized with F03b and the exact green reset. Do not call this demand complete or use a Focus crop as main art.'),
 dict(id='D-G07',kind='binding-catalog-correction',finding='Canonical Chapter7 Focus placeholders still565x451, while verified game Focus class and native F02/F03 are564x278.',requiredAction='Art-registry-only dimensions/paths correction during authorized integration; never rescale natives into item-inspection size.'),
 dict(id='D-G09',kind='pose-branch-fidelity',finding='Cooperation explicitly turns the head toward the windshield; periscope reveals the rear plate without a stated turn.',requiredAction='Use D02b only for the cooperation head-turn result. Periscope can reveal F02b while retaining the unturned main pose; give-up returns to front inspection without rear plate.'),
 dict(id='D-G08',kind='owner-visual-review',finding='Every D image remains a proposal. Small MODEL C badge and calmer D03 v02 are latest owner-directed revisions.',requiredAction='Keep all historical bytes and pending states; cont is not approval. D03 QA/composite proof are not independent narrative demands.')],nextProduction='E monorail batch from register, while D visual approvals and binding gates remain open. No narrative, activation, merge or deployment.')
(O/'CH7_D_DEMAND_RECONCILIATION.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({k:r[k] for k in ['demandCount','requiredDemandsWithCandidates','conditionalMainVariantDeferred','uniqueProposedNativeCount','productionCandidateNativeCount','receiptReferencedFilesVerified']},indent=2))
