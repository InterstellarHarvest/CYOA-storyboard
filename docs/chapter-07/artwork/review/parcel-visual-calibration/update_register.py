"""Replace only current pending F09/I03 proposals, leaving v01 and all selections intact."""
from pathlib import Path
import copy,json
O=Path(__file__).resolve().parent;root=O.parents[4];reg=O.parents[1]/'CH7_ARTWORK_REGISTER.json';prefix=str(O.relative_to(root))
j=json.loads(reg.read_text());old=copy.deepcopy(j)
receipt=json.loads((O/'CH7_F09_I03_CALIBRATION_RECEIPT.json').read_text())
def p(s):return f'{prefix}/{s}'
for id,key,label,scope in [
 ('F09','centralOffice','Central Parcel Office — foreground clerk','Owner revision: large clean waist-up clerk with clipboard, no redundant pedestal. Industrial hall and established capsule; green acknowledgement. Stronger title and sign-plane labels.'),
 ('I03','parcelStreet','Central Parcel Office yard — simplified vehicles','Owner revision: two narrative-required simple delivery vehicles, larger clean side profile, no incidental cars. Stronger title and residential district arrow.')]:
 r=next(x for x in j['scenes'] if x['productionId']==id);previous=r['proposedCalibrated'];a=receipt['art'][key];n=a['native'];v=a['preview4x']
 asset=dict(revision=Path(n['path']).stem,label=label,status='candidate-pending-owner-review',nativeSize=a['nativeDimensions'],format='RGB PNG',repositoryPNG=p(n['path']),repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=p(v['path']),previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=4,scope=scope,colors=a['colors'],previousVisualCalibrationRevision=previous['revision'],previousVisualCalibrationPNG=previous['repositoryPNG'],letteringDeltaPixels=a['letteringDeltaPixels'],letteringAllowedMask=p(a['letteringAllowedMask']['path']),letteringDeltaMask=p(a['letteringDeltaMask']['path']),exactOutsideLetteringMask=True)
 if 'greenMaterialDeltaPixels' in a:asset.update(greenMaterialDeltaPixels=a['greenMaterialDeltaPixels'],greenMaterialAllowedMask=p(a['greenMaterialAllowedMask']['path']),greenMaterialDeltaMask=p(a['greenMaterialDeltaMask']['path']),exactOutsideMaterialMask=True)
 r.update(proposedCalibrated=asset,reviewReceipt=p('CH7_F09_I03_CALIBRATION_RECEIPT.json'),reviewSheet=p('CH7_F08_F09_I03_REVIEW_REVISED_2x.png'),previousReviewReceipt=r['reviewReceipt'],previousReviewSheet=r['reviewSheet'],visualCalibrationComparison=p('CH7_F09_I03_BEFORE_AFTER_2x.png'))
def selected(x):
 if isinstance(x,dict):return ([x['selected']] if 'selected' in x else [])+sum((selected(v) for k,v in x.items() if k!='selected'),[])
 if isinstance(x,list):return sum((selected(v) for v in x),[])
 return []
assert selected(j)==selected(old)
for a,b in zip(j['scenes'],old['scenes']):
 assert a['id']==b['id']
 if a['productionId'] not in ('F09','I03'):assert a==b
for k in j:
 if k!='scenes':assert j[k]==old[k]
reg.write_text(json.dumps(j,indent=2)+'\n')
