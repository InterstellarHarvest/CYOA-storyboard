"""Populate solely three pending review records without changing selections."""
from pathlib import Path
import json,copy
O=Path(__file__).resolve().parent
root=O.parents[4];reg=O.parents[1]/'CH7_ARTWORK_REGISTER.json'
prefix=str(O.relative_to(root));receipt=json.loads((O/'CH7_P07_F05_F06_RECEIPT.json').read_text())
j=json.loads(reg.read_text());old=copy.deepcopy(j)
def p(s):return f'{prefix}/{s}'
def asset(r,label,scope,parent=None):
    n=r['native'];v=r['preview4x'];out=dict(revision=Path(n['path']).stem,label=label,status='candidate-pending-owner-review',nativeSize=r['nativeDimensions'],format=('RGBA PNG hard 0/255 alpha' if r['format']=='RGBA' else 'RGB PNG'),repositoryPNG=p(n['path']),repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=p(v['path']),previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=4,colors=r['colors'],scope=scope)
    if 'preview2x' in r:out['preview2x']=p(r['preview2x']['path'])
    if 'deltaPixels' in r:out.update(deltaPixels=r['deltaPixels'],allowedMask=p(r['allowedMask']['path']),deltaMask=p(r['deltaMask']['path']),exactOutsideMask=True,deltaParent=p(parent['native']['path']))
    return out
def find(k,id):return next(r for r in j[k] if r['id']==id)
receipt_path=p('CH7_P07_F05_F06_RECEIPT.json')
portrait=find('portraits','ch7_pneumatic_attendant:default')
portrait.update(status='candidate-pending-owner-review',proposedCalibrated={role:asset(receipt['portrait'][role],role,'Independent dialog portrait layers; composite for review only.') for role in ('background','foreground','composite')},sameBeforeAfterLayers=receipt['portrait']['sameLayers'],portraitReviewReceipt=receipt_path)
mp=find('scenes','transportation/pneumatic_map');mr=receipt['map']['states']
mp.update(status='candidates-pending-owner-review',proposedCalibrated=asset(mr['base'],'municipal map','Two passenger destinations plus depicted non-selectable Central Parcel Office. Explicit shared sorting junction.'),reviewSheet=p('CH7_F05_MAP_REVIEW_2x.png'),reviewReceipt=receipt_path)
mp['variants'][0].update(status='candidates-pending-owner-review',proposedCalibrated={k:asset(mr[k],k,'Only current preview node, exact return to baseline; Central inquiry folded into baseline.',mr['base']) for k in ('residential','exchange')})
interior=find('scenes','transportation/pneumatic_interior');fr=receipt['capsule']['states']
interior.update(status='candidates-pending-owner-review',proposedCalibrated=asset(fr['awaitAmber'],'await / upright arrival','Closed near-dark capsule, amber, reused for upright arrival.'),reviewSheet=p('CH7_F06_JOURNEY_REVIEW_2x.png'),reviewReceipt=receipt_path,proposedTravelState=asset(fr['travelGreen'],'upright travel','After amber turns green; same physical camera.',fr['awaitAmber']),previewTimingRuling='Await amber -> green at narrated acceleration; obstruction only with loose flag. Orientation has been compacted into obstruction choice results leading to sort, verify upright flag and result-line timing before integration. Amber arrival and separate green opening per orientation. No state activation or item-specific art.')
variants={v['id']:v for v in interior['variants']}
variants['loose_contents'].update(status='candidate-pending-owner-review',proposedCalibrated={'obstruction':asset(fr['ventObstructionAmber'],'vent obstruction','Generic folded cloth blocks the six vents; amber warning',fr['awaitAmber'])})
variants['upright_vs_inverted'].update(status='candidates-pending-owner-review',proposedCalibrated={'invertedArrival':asset(fr['invertedArrivalAmber'],'inverted amber','Physically altered suspension view, not rotated UI.'),'invertedTravel':asset(fr['invertedTravelGreen'],'inverted green','Same suspended geometry, green lamp.',fr['invertedArrivalAmber'])})
variants['acknowledged_open'].update(status='candidates-pending-owner-review',proposedCalibrated={'upright':asset(fr['acknowledgedOpen'],'upright opening','Local opening, no destination identity.',fr['awaitAmber']),'inverted':asset(fr['invertedAcknowledgedOpen'],'inverted opening','Local opening preserving suspended legs and restraint.',fr['invertedArrivalAmber'])})
# All historical selected values, and unrelated records, byte-semantically unchanged.
def selections(x):
 if isinstance(x,dict):return [x['selected']]*(int('selected' in x)) + sum((selections(v) for k,v in x.items() if k!='selected'),[]) if 'selected' in x else sum((selections(v) for v in x.values()),[])
 if isinstance(x,list):return sum((selections(v) for v in x),[])
 return []
assert selections(j)==selections(old)
allowed={portrait['id'],mp['id'],interior['id']}
for k in ['scenes','portraits']:
 for a,b in zip(j[k],old[k]):
  assert a['id']==b['id']
  if a['id'] not in allowed:assert a==b
for k in j:
 if k not in ('scenes','portraits'):assert j[k]==old[k]
reg.write_text(json.dumps(j,indent=2)+'\n')
