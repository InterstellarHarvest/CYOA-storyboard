from pathlib import Path
import json,copy,hashlib,subprocess
from PIL import Image
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json';PREFIX=str(O.relative_to(ROOT))
r=json.loads((O/'CH7_H08_INDUSTRIAL_RECEIPT.json').read_text());j=json.loads(REG.read_text());old=copy.deepcopy(j)
receipt=PREFIX+'/CH7_H08_INDUSTRIAL_RECEIPT.json';sheet=r['reviewSheet']['path']
s=next(x for x in j['scenes'] if x['productionId']=='H08')
assert s['selected'] is None and s['status']=='candidate-pending-owner-review'
assert s['proposedCalibrated']['revision']=='H08a_municipal_bus_boarding_v01_314x206'
def revised(k,prior,scope):
 a=r['artwork'][k];n=a['native'];v=a['preview4x'];q=a['materialProof']
 for z in (n,v):
  pp=ROOT/z['path'];assert hashlib.sha256(pp.read_bytes()).hexdigest()==z['sha256'];assert subprocess.check_output(['git','hash-object',str(pp)],cwd=ROOT,text=True).strip()==z['gitBlob']
 im=Image.open(ROOT/n['path']);pr=Image.open(ROOT/v['path']);assert im.mode=='RGB' and im.size==(314,206) and pr.size==(1256,824) and pr.tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
 out=copy.deepcopy(prior);out.update(revision=Path(n['path']).stem,repositoryPNG=n['path'],repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=v['path'],previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],colors=a['colors'],scope=scope,materialCalibrationReceipt=receipt,materialChangedPixels=q['changedPixels'],materialAllowedMask=q['allowedMask']['path'],materialDeltaMask=q['deltaMask']['path'],exactOutsideMaterialMask=True,letteringDeltaPixels=a['letteringChangedPixels'],letteringAllowedMask=a['letteringAllowedMask']['path'],letteringDeltaMask=a['letteringDeltaMask']['path'],exactOutsideLetteringMask=True)
 return out
boarding=next(x for x in s['variants'] if x['id']=='boarding');ride=next(x for x in s['variants'] if x['id']=='ride_interior')
s['priorMunicipalBusCandidates']={'base':copy.deepcopy(s['proposedCalibrated']),'boarding':copy.deepcopy(boarding['proposedCalibrated']),'ride_interior':copy.deepcopy(ride['proposedCalibrated'])}
a=revised('H08a',s['proposedCalibrated'],'Dystopian utilitarian municipally operated bus, heavy institutional body, open curb entry. Human driver deliberately retained per existing narrative, same face in plain utility uniform, ordinary controls and fare box. No automation or extra NPC.')
z=revised('H08b',ride['proposedCalibrated'],'Independent ordinary passenger camera in industrial institutional bus, distinct material palette, real buildings outside, no extra NPC or simulation. Stylistic contrast with exhibition, functional rather than luxurious.')
s.update(proposedCalibrated=a,reviewReceipt=receipt,reviewSheet=sheet,ownerRevisionFeedback='Too nostalgic 1950s; requested more dystopian bureaucratic visual language. Revision retains human driver from existing narrative; industrial vehicle and cabin matching revised visual tone.')
boarding.update(proposedCalibrated=copy.deepcopy(a),reviewReceipt=receipt,reviewSheet=sheet)
ride.update(proposedCalibrated=z,reviewReceipt=receipt,reviewSheet=sheet)
assert s['proposedCalibrated']==boarding['proposedCalibrated']
for x,y in zip(old['scenes'],j['scenes']):
 assert x['selected']==y['selected']
 if x['productionId']!='H08':assert x==y
for k in j:
 if k!='scenes':assert j[k]==old[k]
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('Only H08 candidates revised. Prior versions and selections preserved.')
