from pathlib import Path
import json,copy
from PIL import Image
import numpy as np
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json'
j=json.loads(REG.read_text());old=copy.deepcopy(j);r=json.loads((O/'RECEIPT.json').read_text())
receipt=str((O/'RECEIPT.json').relative_to(ROOT)); replacements=r['replacements'];counts={k:0 for k in replacements}
def revise(o,history):
 if isinstance(o,dict):
  p=o.get('repositoryPNG')
  if p in replacements:
   assert o.get('status') not in ('approved','approved-to-proceed','resolved-approved-reuse')
   if p not in history:history[p]=copy.deepcopy(o)
   new=copy.deepcopy(replacements[p]);new['finalConsistencyReceipt']=receipt
   if 'label' in o:new['label']=o['label']
   o.clear();o.update(new);counts[p]+=1;return
  for k,v in list(o.items()):
   if k in ('proposedCalibrated','proposedReuse','preBellStatusProof','proposedTravelState','variants'):revise(v,history)
   elif 'repositoryPNG' not in o and not any(k in o for k in ['selected','status','id','batch']):revise(v,history)
 elif isinstance(o,list):
  for v in o:revise(v,history)
for category in ['scenes','deaths']:
 for x in j[category]:
  history={}
  revise(x,history)
  if history:x['priorFinalConsistencyCandidates']=list(history.values());x['finalConsistencyReceipt']=receipt
for x in j['portraits']:
 if x['id'] not in r['portraits']:continue
 p=r['portraits'][x['id']];oldp=x['proposedCalibrated']
 x['priorFinalConsistencyCandidates']={'foreground':oldp['foreground'],'composite':oldp['composite']}
 x['proposedCalibrated']={k:p[k] for k in ['background','foreground','composite']}
 for v in x.get('sameBeforeAfterLayers',{}).values():v['foreground']=p['foreground']['nativeSHA256'];assert v['background']==p['background']['nativeSHA256']
 x['finalConsistencyReceipt']=receipt
assert all(n>0 for n in counts.values()),counts
# Previous selected art and unrelated records are preserved verbatim.
for k in j:
 if k not in ['scenes','deaths','portraits']:assert j[k]==old[k]
for k in ('scenes','deaths','portraits'):
 for a,b in zip(old[k],j[k]):
  assert a['id']==b['id'] and a['selected']==b['selected']
  if 'finalConsistencyReceipt' not in b:assert a==b
  for va,vb in zip(a.get('variants',[]),b.get('variants',[])):assert va.get('selected')==vb.get('selected')
# Ensure exactly identical state lettering in two motion and four baggage intake images.
masks=[(p,v) for p,v in replacements.items()]
for family,box,number in [('E08',(38,47,130,93),2),('G02',(102,42,234,62),4)]:
 matching=[v for p,v in masks if Path(p).name.startswith(family)];assert len(matching)==number
 crops=[Image.open(ROOT/v['repositoryPNG']).crop(box).tobytes() for v in matching];assert all(c==crops[0] for c in crops),family
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('Current replacement references',counts,'; selected paths unchanged; state plaque pixels identical')
