from pathlib import Path
import json,copy
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json'
p=str(O.relative_to(ROOT));receipt=p+'/CH7_H05_MATERIAL_NPC_RECEIPT.json'
r=json.loads((O/'CH7_H05_MATERIAL_NPC_RECEIPT.json').read_text())
j=json.loads(REG.read_text());old=copy.deepcopy(j)
s=next(x for x in j['scenes'] if x['productionId']=='H05')
assert s['selected'] is None and s['status']=='candidate-pending-owner-review'
assert s['proposedCalibrated']['revision']=='H05_street_furniture_v01_314x206'
a=copy.deepcopy(s['proposedCalibrated']);s['priorStreetFurnitureCandidate']=copy.deepcopy(a)
n=r['native'];v=r['preview4x'];q=r['materialProof']
a.update(revision='H05_street_furniture_v02_material_npc_314x206',repositoryPNG=n['path'],repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=v['path'],previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],colors=r['colors'],scope='Near foreground single clearly readable street-furniture attendant, natural material-colored edges and separate skin, uniform and accent colors; ordinary shelter beneath the same grand canopy, vivid distinguished bin and bench materials, closed convenience booth. Passing bus stays folded narrative.',materialCalibrationReceipt=receipt,materialChangedPixels=q['changedPixels'],materialAllowedMask=q['allowedMask']['path'],materialDeltaMask=q['deltaMask']['path'],letteringDeltaPixels=r['letteringChangedPixels'],letteringAllowedMask=r['letteringAllowedMask']['path'],letteringDeltaMask=r['letteringDeltaMask']['path'])
s.update(proposedCalibrated=a,reviewReceipt=receipt,reviewSheet=r['reviewSheet']['path'],ownerRevisionFeedback='NPC too pixelated and palette for scene is weak. Revised to closer foreground figure with independently calibrated skin, uniform and specific object/material ramps; pending owner review.')
for x,y in zip(old['scenes'],j['scenes']):
 assert x['selected']==y['selected']
 if x['productionId']!='H05':assert x==y
for k in j:
 if k!='scenes':assert j[k]==old[k]
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('Only H05 candidate revised; prior candidate and all selections preserved.')
