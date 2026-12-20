"""Apply owner-authorized local curtain calibration to review selections.

Historical assets and receipts are read-only. Rebuild from the audit snapshot;
refuse to overwrite a register that has subsequently changed independently.
"""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import json,hashlib,subprocess,copy,itertools

O=Path(__file__).resolve().parent; ROOT=O.parents[4]; R=O.parent; ART=O.parents[1]
REG=ART/'CH7_ARTWORK_REGISTER.json'
SNAPSHOT='54f53471181d87cb19e8a4b9147f97c188771c37'
ACCEPT=O/'CH7_CURTAIN_CALIBRATION_APPROVAL_AND_PROPAGATION.json'
D=O/'dependent-revisions'; Q=O/'implementation-qa'; D.mkdir(exist_ok=True); Q.mkdir(exist_ok=True)
def rel(p):return str(Path(p).resolve().relative_to(ROOT))
def path(s):return ROOT/s
def openrgb(p):return np.array(Image.open(p).convert('RGB'))
def loadmask(p):return np.array(Image.open(p).convert('L'))>0
def meta(p):
 p=Path(p); return dict(path=rel(p),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip())
def save(a,p):
 Image.fromarray(a).save(p,optimize=True);return p
def save_mask(m,p):return save((m*255).astype('uint8'),p)
def verify_old(rec):
 p=path(rec['repositoryPNG']); prev=path(rec['preview'])
 for p_,sha,blob in [(p,rec['nativeSHA256'],rec['repositoryGitBlob']),(prev,rec['previewSHA256'],rec['previewGitBlob'])]:
  m=meta(p_);assert m['sha256']==sha and m['gitBlob']==blob,p_
 im=Image.open(p); assert im.size==(314,206) and im.mode=='RGB'
 assert Image.open(prev).convert('RGB').tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
def parent_path(v):
 p=path(v)
 if p.exists():return p
 matches=list(R.rglob(v))
 assert len(matches)==1,(v,matches)
 return matches[0]
orig_bytes=subprocess.check_output(['git','show',f'{SNAPSHOT}:{rel(REG)}'],cwd=ROOT)
if REG.read_bytes()!=orig_bytes:
 raise SystemExit('Register differs from audit snapshot; do not overwrite later register changes.')
reg=json.loads(orig_bytes);before=copy.deepcopy(reg)
audit=json.loads((O/'CH7_CURTAIN_MATERIAL_REVISION_RECEIPT.json').read_text())
approved_map={f['previous']['path']:f for f in audit['frames']}
base=path('docs/chapter-07/artwork/review/cabin-control-fix/C03_toilet_reveal_v02_end_panel_314x206.png')
base_a=openrgb(base);mask=loadmask(O/'qa/open_fabric_allowed_mask.png')
overlay=np.array(Image.open(O/'qa/open_fabric_overlay.png').convert('RGBA'))
assert np.array_equal(overlay[:,:,3]>0,mask)
closed_mask=loadmask(O/'qa/closed_fabric_allowed_mask.png')
closed_overlay=np.array(Image.open(O/'qa/closed_fabric_overlay.png').convert('RGBA'))
assert np.array_equal(closed_overlay[:,:,3]>0,closed_mask)
# Select only exact approved leaves and calibrated wide proposals; old pending
# selections (different styles/cameras) intentionally remain historical.
leaves={};refs={}
def walk(x,ctx,which=None):
 if isinstance(x,dict):
  if 'repositoryPNG' in x:
   p=x['repositoryPNG']
   eligible=(p in approved_map and which=='selected' and x['status']=='approved') or (which=='proposedCalibrated' and any('/'+s+'/' in p for s in ['c03-states-calibrated','c03-c04-consistency','c05-suspension']))
   if eligible:
    leaves.setdefault(p,copy.deepcopy(x));refs.setdefault(p,[]).append((x,ctx))
  for k,v in x.items():walk(v,ctx+'/'+k,k if k in ('selected','proposedCalibrated') else which)
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,ctx+'/'+str(i),which)
for sc in reg['scenes']:
 if sc['productionId'] in ('C02','C03','C04','C05'):walk(sc,'scenes/'+sc['productionId'])
assert set(approved_map).issubset(leaves)
assert len(leaves)==21
new={};record={};skipped=[]
for p,rec in leaves.items():
 verify_old(rec); src=path(p);old=openrgb(src)
 if 'underseat_mechanism' in p:
  # The underseat close-up has no visible curtain. Never paste a wide-camera mask.
  assert int(np.all(old[mask]==base_a[mask],axis=1).sum())==29
  skipped.append(dict(path=p,reason='Independent underseat camera; no visible curtain to correct.',status=rec['status']))
  continue
 if p in approved_map:
  f=approved_map[p]; native=O/f['candidate']['path'];preview=O/f['preview']['path'];mat=f['material']
  expected=closed_mask if mat=='closed' else mask
  ov=closed_overlay if mat=='closed' else overlay
  after=openrgb(native);assert np.array_equal(after[expected],ov[expected,:3])
  assert meta(native)['sha256']==f['candidate']['sha256'] and meta(preview)['sha256']==f['preview']['sha256']
 else:
  # C05 right/both raised overlap the curtain by 61 pixels. Retain the
  # foreground seat-overlap pixels; exact matching proves unoccluded cloth.
  expected=mask & np.all(old==base_a,axis=2)
  miss=int(mask.sum()-expected.sum())
  if 'right_raised' in p or 'both_raised' in p:assert miss==61,p
  else:assert miss==0,p
  after=old.copy();after[expected]=overlay[expected,:3]
  stem=src.stem.removesuffix('_314x206')
  native=save(after,D/f'{stem}_sage_calibrated_314x206.png')
  preview=D/f'{stem}_sage_calibrated_4x.png'
  Image.fromarray(after).resize((1256,824),Image.Resampling.NEAREST).save(preview,optimize=True)
 diff=np.any(old!=after,2);assert np.array_equal(diff,expected),p
 assert Image.open(native).mode=='RGB' and Image.open(native).size==(314,206)
 assert Image.open(preview).convert('RGB').tobytes()==Image.fromarray(after).resize((1256,824),Image.Resampling.NEAREST).tobytes()
 # Reference already-written authoritative masks where they are identical.
 if np.array_equal(expected,mask):mm=O/'qa/open_fabric_allowed_mask.png'
 elif np.array_equal(expected,closed_mask):mm=O/'qa/closed_fabric_allowed_mask.png'
 else:
  mm=Q/'right_raised_visible_fabric_mask.png';save_mask(expected,mm)
 new[p]=native
 record[p]=dict(previous=copy.deepcopy(rec),native=meta(native),preview=meta(preview),repairMask=meta(mm),changedPixels=int(diff.sum()),unchangedOutsideRepairMask=True,exactNearestNeighbor4x=True,registrationPaths=[ctx for _,ctx in refs[p]])
# Rebase the state-delta metadata to the newly selected parents, not the
# material-revision mask. Reuse historical mask PNGs if exact bytes agree.
for p,row in record.items():
 rec=leaves[p];oldparent=parent_path(rec['deltaParent'])
 olddiff=np.any(openrgb(path(p))!=openrgb(oldparent),2)
 assert int(olddiff.sum())==rec['deltaPixels'] and np.array_equal(olddiff,loadmask(path(rec['deltaMask']))),p
 parent=new.get(rel(oldparent),oldparent)
 newdiff=np.any(openrgb(new[p])!=openrgb(parent),2)
 exact=np.array_equal(olddiff,newdiff); 
 if exact:dm=path(rec['deltaMask'])
 else:dm=save_mask(newdiff,Q/f'{Path(p).stem}_rebased_state_delta.png')
 # same-camera state masks must match, except base/closed-curtain and
 # coincidental equality in an intentionally occluding state.
 if p not in approved_map and not any(s in p for s in ['right_raised','both_raised']):assert exact,p
 if not exact:
  changed_mask=loadmask(path(row['repairMask']['path']))
  if rel(oldparent) in record:changed_mask|=loadmask(path(record[rel(oldparent)]['repairMask']['path']))
  assert not np.any((olddiff!=newdiff)&~changed_mask),p
 row['stateDelta']=dict(previousParent=rel(oldparent),parent=rel(parent),previousPixels=int(olddiff.sum()),pixels=int(newdiff.sum()),mask=meta(dm),sameAsHistoricalStateMask=exact)
 # Selections and proposals retain own status; only 8 already-approved frames
 # are owner-authorized for the corrective replacement.
 n,pv,delta=row['native'],row['preview'],row['stateDelta']
 for obj,ctx in refs[p]:
  obj.update(revision=Path(n['path']).stem,repositoryPNG=n['path'],repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=pv['path'],previewGitBlob=pv['gitBlob'],previewSHA256=pv['sha256'],deltaMask=delta['mask']['path'],deltaMaskGitBlob=delta['mask']['gitBlob'],deltaMaskSHA256=delta['mask']['sha256'],deltaPixels=delta['pixels'],deltaParent=delta['parent'],scope=obj['scope']+' Source-derived sage fabric calibration only; previous revision preserved.')
  obj['materialCorrectionReceipt']=rel(ACCEPT)
  if p in approved_map:
   obj['approval']='Nate, 2026-12-19: “make changes reqired” (retrospective curtain palette correction). Historical scene approval retained.'
   obj['approvalReceipt']=rel(ACCEPT)
# Every alias updated; other leaf/status unchanged, incl old pending selections.
assert sum(1 for p in record if p in approved_map)==8
assert sum(1 for p in record if p not in approved_map)==12
# Verify pairwise wide-state masks globally (excluding closed curtain and
# comparing only states not affected by intentionally different seat overlap).
ordinary=[p for p in new if 'curtain_closed' not in p and not any(k in p for k in ('right_raised','both_raised'))]
for a,b in itertools.combinations(ordinary,2):
 assert np.array_equal(np.any(openrgb(path(a))!=openrgb(path(b)),2),np.any(openrgb(new[a])!=openrgb(new[b]),2)),(a,b)
rule='Owner material-palette gate 2026-12-19: compare source materials and native game pixels independently of global palette count. Preserve coherent source-derived hue/highlight/shadow ramps; use bounded local material fixes rather than blanket quantization. Carry accepted shared material changes to every compatible state, preserve occlusions and prior revisions, and keep unrelated pending approval status.'
reg['integrationRules'].append(rule)
# Verify no non-scene field changed apart from appended integration gate.
assert {k:v for k,v in reg.items() if k not in ('scenes','integrationRules')}=={k:v for k,v in before.items() if k not in ('scenes','integrationRules')}
for orig,updated in zip(before['scenes'],reg['scenes']):
 assert orig['id']==updated['id'] and orig['status']==updated['status']
 if orig['productionId'] not in ('C02','C03','C04','C05'):assert orig==updated
# Produce a compact sheet of 12 pending corrected wide candidates, not an approval.
pending=[p for p in record if p not in approved_map]
sheet=Image.new('RGB',(4*322+8,3*230+8),'#24292b');dr=ImageDraw.Draw(sheet)
for i,p in enumerate(pending):
 x=8+(i%4)*322;y=8+(i//4)*230
 dr.text((x,y),Path(p).stem.split('_v0')[0][:42],fill='white')
 sheet.paste(Image.open(new[p]),(x,y+16))
sheetpath=O/'CH7_DEPENDENT_CURTAIN_STATES_1x.png';sheet.save(sheetpath,optimize=True)
result=dict(schema='ch7-accepted-material-calibration-v1',snapshot=SNAPSHOT,date='2026-12-19',ownerAuthorization='make changes reqired',scope='Review branch only; eight previously approved corrected revisions selected. Twelve dependent pending wide candidates recalibrated without new approval. Historical files and prior approval receipts retained. No narrative, canonical art binding, merge or deploy.',approvedReplacements=8,pendingRevisions=12,registeredReferencesUpdated=sum(len(v['registrationPaths']) for v in record.values()),skippedIndependentCameras=skipped,allNativeAnd4xChecked=True,allStateDeltasVerified=True,ordinaryPairwiseStateMasksUnchanged=True,reviewSheet=meta(sheetpath),frames=list(record.values()))
ACCEPT.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
REG.write_text(json.dumps(reg,indent=2,ensure_ascii=False)+'\n')
print({k:result[k] for k in ('approvedReplacements','pendingRevisions','registeredReferencesUpdated','skippedIndependentCameras')})
for x in record.values():
 if not x['stateDelta']['sameAsHistoricalStateMask']:print('rebased state delta:',Path(x['native']['path']).name,x['stateDelta']['previousPixels'],'->',x['stateDelta']['pixels'])
