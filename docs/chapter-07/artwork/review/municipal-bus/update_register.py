from pathlib import Path
import json,copy,hashlib,subprocess
from PIL import Image
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json';PREFIX=str(O.relative_to(ROOT))
r=json.loads((O/'CH7_H06_H08_RECEIPT.json').read_text());j=json.loads(REG.read_text());old=copy.deepcopy(j)
receipt=PREFIX+'/CH7_H06_H08_RECEIPT.json';sheet=r['reviewSheet']['path']
scopes={
'H06a':('Public convenience / closed','Cream and teal booth matching H05 v02; PUBLIC CONVENIENCE / COMING SOON plaque, closed door. Full title and promotional sentence remain in narrative.'),
'H06b':('Public convenience / cutaway','Same background and sign, exact outside doorway mask. Illuminated brass plumbing, steel tank, valves and teal pump, no toilet. Door closes later in prose and closed base returns.'),
'H07':('Temporary Route 27 stop','Simple pole and exact TEMPORARY ROUTE 27 STOP sign, no shelter, no bench, no experimental equipment or vehicles.'),
'H08a':('Ordinary municipal bus / boarding','Bus close-up from curb at the open entry, one readable human driver in muted blue-gray uniform, ordinary steering wheel and fare box, no extra passengers.'),
'H08b':('Ordinary municipal bus / ride interior','Independent view from passenger position, conventional windows and real city buildings, ordinary brown seats, no onboard automation or fake scenery.')}
def asset(k):
 a=r['artwork'][k];n=a['native'];v=a['preview4x'];q=a['materialProof'];label,scope=scopes[k]
 for z in (n,v):
  pp=ROOT/z['path'];assert hashlib.sha256(pp.read_bytes()).hexdigest()==z['sha256'];assert subprocess.check_output(['git','hash-object',str(pp)],cwd=ROOT,text=True).strip()==z['gitBlob']
 im=Image.open(ROOT/n['path']);pr=Image.open(ROOT/v['path']);assert im.mode=='RGB' and im.size==(314,206) and pr.size==(1256,824) and pr.tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
 out=dict(revision=Path(n['path']).stem,label=label,status='candidate-pending-owner-review',nativeSize=[314,206],format='RGB PNG',repositoryPNG=n['path'],repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=v['path'],previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=4,colors=a['colors'],scope=scope,materialCalibrationReceipt=receipt,materialChangedPixels=q['changedPixels'],materialAllowedMask=q['allowedMask']['path'],materialDeltaMask=q['deltaMask']['path'],exactOutsideMaterialMask=True,letteringDeltaPixels=a['letteringChangedPixels'],letteringAllowedMask=a['letteringAllowedMask']['path'],letteringDeltaMask=a['letteringDeltaMask']['path'],exactOutsideLetteringMask=True)
 if a['continuity']:
  l=a['continuity'];out.update(exactOutsideDoorMask=True,doorChangedPixels=l['changedPixels'],doorAllowedMask=l['allowedMask']['path'],doorDeltaMask=l['deltaMask']['path'])
 return out
scenes={x['productionId']:x for x in j['scenes']}
for k,art in [('H06','H06a'),('H07','H07'),('H08','H08a')]:
 x=scenes[k];assert x['status']=='planned-unstarted' and x['selected'] is None
 x.update(status='candidate-pending-owner-review',proposedCalibrated=asset(art),reviewReceipt=receipt,reviewSheet=sheet)
for k,var,art in [('H06','cutaway','H06b'),('H08','boarding','H08a'),('H08','ride_interior','H08b')]:
 z=next(x for x in scenes[k]['variants'] if x['id']==var);assert z['status']=='planned-unstarted' and z['selected'] is None
 z.update(status='candidate-pending-owner-review',proposedCalibrated=asset(art),reviewReceipt=receipt,reviewSheet=sheet)
scenes['H06']['previewTimingRuling']='Use closed master for booth inspection and exact-aperture cutaway for ch7_street_toilet_cutaway. Door closes in prose; next node restores closed master. No new cue/predicate or duplicate closing frame.'
scenes['H08']['previewTimingRuling']='Boarding variant aliases base native bytes. Ticket acceptance/deferred fare use same boarding master for underlying scene; dialogue requires the separately planned layered driver portrait. Ride interior candidate only for ch7_bus_journey; next scene is existing I01 Exchange arrival. No separate ticket, deferred or alighting main camera.'
def sels(x):
 if isinstance(x,dict):return ([x['selected']] if 'selected' in x else [])+sum((sels(v) for k,v in x.items() if k!='selected'),[])
 if isinstance(x,list):return sum((sels(v) for v in x),[])
 return []
assert sels(j)==sels(old)
for x,y in zip(old['scenes'],j['scenes']):
 if x['productionId'] not in ['H06','H07','H08']:assert x==y
for k in j:
 if k!='scenes':assert j[k]==old[k]
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('Five unique main candidates registered. Boarding alias same bytes. All selections and unrelated records untouched.')
