"""Repoint only prior pending G01–G04/P08 material revisions; all selected values unchanged."""
from pathlib import Path
import json,copy
O=Path(__file__).resolve().parent;root=O.parents[4];reg=O.parents[1]/'CH7_ARTWORK_REGISTER.json';prefix=str(O.relative_to(root))
receipt=json.loads((O/'CH7_BAGGAGE_MATERIAL_CALIBRATION_RECEIPT.json').read_text())
j=json.loads(reg.read_text());old=copy.deepcopy(j);r=receipt['artwork'];prt=receipt['portrait']
def p(s):return f'{prefix}/{s}'
rn=p('CH7_BAGGAGE_MATERIAL_CALIBRATION_RECEIPT.json');compare=p('CH7_BAGGAGE_MATERIAL_COMPARISON_2x.png');sheet1=p('CH7_G01_G02_MATERIAL_REVIEW_2x.png');sheet2=p('CH7_G03_G04_MATERIAL_REVIEW_2x.png')
def find(id):return next(x for x in j['scenes'] if x['productionId']==id)
def revise(previous,a,parent=None):
    n=a['native'];v=a['preview4x'];out=copy.deepcopy(previous)
    out.update(revision=Path(n['path']).stem,repositoryPNG=p(n['path']),repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=p(v['path']),previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],colors=a['colors'],previousMaterialRevision=previous['revision'],previousMaterialPNG=previous['repositoryPNG'],materialCalibrationReceipt=rn)
    if 'preview2x' in a:out['preview2x']=p(a['preview2x']['path'])
    if 'materialProof' in a:
        proof=a['materialProof'];out.update(materialChangedPixels=proof['changedPixels'],materialAllowedMask=p(proof['allowedMask']['path']),materialDeltaMask=p(proof['deltaMask']['path']),exactOutsideMaterialMask=True)
    if 'revisionDeltaProof' in a:
        proof=a['revisionDeltaProof'];out.update(materialRevisionDeltaPixels=proof['changedPixels'],materialRevisionAllowedMask=p(proof['allowedMask']['path']),materialRevisionDeltaMask=p(proof['deltaMask']['path']),exactOutsideMaterialRevisionMask=True)
    if 'deltaPixels' in a or 'changedPixels' in a:
        out.update(deltaPixels=a.get('deltaPixels',a.get('changedPixels')),allowedMask=p(a['allowedMask']['path']),deltaMask=p(a['deltaMask']['path']),exactOutsideMask=True,deltaParent=p(parent['native']['path']))
    if a.get('unchangedNativeReuse'):assert previous['nativeSHA256']==n['sha256'];out['unchangedNativeReuse']=True
    return out
def scene(id,key,sheet):
    x=find(id);x.update(proposedCalibrated=revise(x['proposedCalibrated'],r[key]),previousReviewReceipt=x['reviewReceipt'],previousReviewSheet=x['reviewSheet'],reviewReceipt=rn,reviewSheet=sheet,materialComparison=compare)
    return x
g1=scene('G01','exhibit',sheet1)
g2=scene('G02','ready',sheet1)
v=g2['variants'][0]['proposedCalibrated'];v['sent']=revise(v['sent'],r['sent'],r['ready'])
v=g2['variants'][1]['proposedCalibrated'];v['hatBefore']=revise(v['hatBefore'],r['hatBefore'],r['ready']);v['hatAfter']=revise(v['hatAfter'],r['hatAfter'],r['sent'])
g3=scene('G03','carouselBase',sheet2)
v=g3['variants'][0]['proposedCalibrated'];v['returnedDemo']=revise(v['returnedDemo'],r['carouselDemo'],r['carouselBase'])
g4=scene('G04','sorting',sheet2)
portrait=next(x for x in j['portraits'] if x['id']=='ch7_baggage_attendant:default')
for role in ['background','composite']:portrait['proposedCalibrated'][role]=revise(portrait['proposedCalibrated'][role],prt[role])
fg=portrait['proposedCalibrated']['foreground']
assert fg['nativeSHA256']==prt['foregroundReference']['native']['sha256']
portrait['sameBeforeAfterLayers']['ch7_baggage_attendant']['background']=portrait['proposedCalibrated']['background']['nativeSHA256']
portrait.update(previousPortraitReviewReceipt=portrait['portraitReviewReceipt'],portraitReviewReceipt=rn,materialComparison=compare)
def selected(x):
 if isinstance(x,dict):return ([x['selected']] if 'selected' in x else [])+sum((selected(v) for k,v in x.items() if k!='selected'),[])
 if isinstance(x,list):return sum((selected(v) for v in x),[])
 return []
assert selected(j)==selected(old)
for category,allowed in [('scenes',{'transportation/baggage_exhibit','transportation/baggage_intake','transportation/baggage_carousel','transportation/baggage_sorting'}),('portraits',{'ch7_baggage_attendant:default'})]:
 for a,b in zip(j[category],old[category]):
  assert a['id']==b['id']
  if a['id'] not in allowed:assert a==b
for k in j:
 if k not in ('scenes','portraits'):assert j[k]==old[k]
reg.write_text(json.dumps(j,indent=2)+'\n')
