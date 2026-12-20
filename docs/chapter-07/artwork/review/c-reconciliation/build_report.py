"""Read-only demand audit of C, against the fixed reviewed register snapshot."""
from pathlib import Path
import subprocess,json,hashlib
from PIL import Image
import numpy as np
BASE='5d3af8798888c6105977cd59806e09704e03d79a';O=Path('docs/chapter-07/artwork/review/c-reconciliation')
raw=subprocess.check_output(['git','show',BASE+':docs/chapter-07/artwork/CH7_ARTWORK_REGISTER.json']);reg=json.loads(raw)
def effective(s,p):
 if not p:return s
 if not s or 'repositoryPNG' in s or 'repositoryPNG' in p:return p
 return {k:effective(s.get(k),p.get(k)) for k in set(s)|set(p)}
def assets(x):
 out=[]
 if isinstance(x,dict):
  if 'repositoryPNG' in x:out.append(x)
  else:
   for v in x.values():out.extend(assets(v))
 elif isinstance(x,list):
  for v in x:out.extend(assets(v))
 return out
demands=[];verified={}
for group in ['scenes','portraits','focus']:
 for s in reg[group]:
  if s.get('batch')!='C':continue
  parts=[(s.get('productionId',s['id']),s)]+[(s.get('productionId',s['id'])+'/'+v['id'],v) for v in s.get('variants',[])]
  for name,v in parts:
   files=assets(effective(v.get('selected'),v.get('proposedCalibrated')));resolved=v['status']=='approved-no-unique-camera-required';assert files or resolved,name
   demands.append(dict(id=name,status=v['status'],coverage='approved-reuse-no-new-camera' if resolved else 'source-files-present',files=sorted(set(a['repositoryPNG'] for a in files)),approved=v['status'].startswith('approved')))
   for a in files:
    p=Path(a['repositoryPNG']);assert p.exists(),p
    data=p.read_bytes();sha=hashlib.sha256(data).hexdigest();blob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
    assert not a.get('nativeSHA256') or sha==a['nativeSHA256'],p
    assert not a.get('repositoryGitBlob') or blob==a['repositoryGitBlob'],p
    im=Image.open(p);size=list(im.size);assert size==a.get('nativeSize',size),p
    if im.mode=='RGBA':assert set(np.unique(np.array(im)[:,:,3]))<=set([0,255]),p
    preview=a.get('preview')
    if preview:
     q=Path(preview);assert q.exists(),q;pr=Image.open(q);scale=a.get('displayScale',4);assert np.array_equal(np.array(pr),np.array(im).repeat(scale,0).repeat(scale,1)),q
    verified[str(p)]=dict(dimensions=size,sha256=sha,gitBlob=blob,previewVerified=bool(preview))
report=dict(schema='ch7-C-demand-reconciliation-v1',date='2026-12-17',registerSnapshotCommit=BASE,registerSHA256=hashlib.sha256(raw).hexdigest(),scope='Read-only C artwork demand coverage, native/hash/preview audit. No approval or canonical binding.',demandCount=len(demands),allDemandsHaveCandidateOrApprovedReuse=True,uniqueNativeAssetCount=len(verified),demands=demands,verifiedAssets=verified,remainingGates=['Explicit owner visual acceptance for pending C03 states, C03e/C04, C05 suspension, Focus and portraits.','Later binding: temporal overlays/window states, curtain concealment, actual reachable suspension/seat/fixture combinations. No new flags or narrative changes.','C04 two fatal aftermaths remain separate batch J demands, not missing incident frames.'],nextProduction='D01 taxi stand pilot may proceed independently; no C activation or approval inferred.')
(O/'CH7_C_DEMAND_RECONCILIATION.json').write_text(json.dumps(report,indent=2)+'\n')
lines=['# Chapter 7 — C demand reconciliation','','All '+str(len(demands))+' registered C demand entries have candidate files or approved reuse. '+str(len(verified))+' distinct native assets verified against dimensions, available SHA-256/Git-blob receipts, exact previews and binary alpha where applicable. **This is coverage, not visual approval or gameplay activation.**','','| Group | Coverage |','|---|---|']
for label in ['C01','C02','C03','C04','C05','ch7_car_salesman:default','ch7_automatic_chauffeur:default','transportation/car_toilet/convenience']:
 found=[d for d in demands if d['id']==label or d['id'].startswith(label+'/')];lines.append('| '+label+' | '+str(len(found))+' demands covered |')
lines+=['','[Exact audit and asset receipts](CH7_C_DEMAND_RECONCILIATION.json) · [Rebuild audit](build_report.py)','','Pending owner acceptance remains unchanged. Main/variant states, Focus and both portraits have review sources. Approved no-new-camera under-table treatment is accounted for. C04 fatal aftermaths stay in J. The source snapshot is pinned to '+BASE+'.','','Later binding must reconcile actual reachable seat/fixture/curtain combinations and temporary event timing, while preserving exact background masks. No narrative, canonical artwork, selected record, runtime, merge or deployment is changed by this audit. D01 taxi stand production can proceed as an independent review pilot.']
(O/'README.md').write_text('\n'.join(lines)+'\n');print(json.dumps({k:report[k] for k in ['demandCount','uniqueNativeAssetCount','allDemandsHaveCandidateOrApprovedReuse']},indent=2))
