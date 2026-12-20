from pathlib import Path
import json,copy,hashlib,subprocess
from PIL import Image
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json';PREFIX=str(O.relative_to(ROOT))
r=json.loads((O/'CH7_H01_H05_RECEIPT.json').read_text());j=json.loads(REG.read_text());old=copy.deepcopy(j)
def p(s):return PREFIX+'/'+s
receipt=p('CH7_H01_H05_RECEIPT.json');sheet=p(r['reviewSheet']['path'])
scopes={
'H01':('City Center road','No road traffic; city skyline and pedestrian approach. Main sign gives exact destination and access restriction. Longer narrative sentence remains in game text.'),
'H02':('Traffic control','Closed road boom and separate practical pedestrian gate; gate opening is a folded action preceding the independent H03 footpath.'),
'H03':('Pedestrian footpath','Beyond barrier, walking route, municipal exchange and Route 27 direction signboards.'),
'H04':('Original Route 27 stop','Only roadside pole and relocation notice; no shelter. Pavilion across road. Full notice copy remains in narrative.'),
'H05':('Street Furniture of Tomorrow','Ordinary bus shelter beneath grand exhibit canopy, one attendant, closed convenience booth. Passing bus occurs in folded action, no additional static scene.')}
scenes={x['productionId']:x for x in j['scenes']}
for k,(label,scope) in scopes.items():
 x=scenes[k];assert x['status']=='planned-unstarted' and x['selected'] is None
 a=r['artwork'][k];n=a['native'];v=a['preview4x'];q=a['materialProof']
 for z in (n,v):
  pp=O/z['path'];assert hashlib.sha256(pp.read_bytes()).hexdigest()==z['sha256'];assert subprocess.check_output(['git','hash-object',str(pp)],cwd=ROOT,text=True).strip()==z['gitBlob']
 im=Image.open(O/n['path']);pr=Image.open(O/v['path']);assert im.mode=='RGB' and im.size==(314,206) and pr.size==(1256,824) and pr.tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
 asset=dict(revision=Path(n['path']).stem,label=label,status='candidate-pending-owner-review',nativeSize=[314,206],format='RGB PNG',repositoryPNG=p(n['path']),repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=p(v['path']),previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=4,colors=a['colors'],scope=scope,materialCalibrationReceipt=receipt,materialChangedPixels=q['changedPixels'],materialAllowedMask=p(q['allowedMask']['path']),materialDeltaMask=p(q['deltaMask']['path']),exactOutsideMaterialMask=True,letteringDeltaPixels=a['letteringChangedPixels'],letteringAllowedMask=p(a['letteringAllowedMask']['path']),letteringDeltaMask=p(a['letteringDeltaMask']['path']),exactOutsideLetteringMask=True)
 x.update(status='candidate-pending-owner-review',proposedCalibrated=asset,reviewReceipt=receipt,reviewSheet=sheet)
scenes['H02']['previewTimingRuling']='Pedestrian gate opening is a folded action, and H03 serves the beyond-barrier node; no duplicate camera or new predicate.'
scenes['H05']['previewTimingRuling']='Use same exhibit frame throughout folded sit/pass-by-bus beats. H06 is independent convenience inspection camera; no separate bus-passing state.'
def selections(x):
 if isinstance(x,dict):return ([x['selected']] if 'selected' in x else [])+sum((selections(v) for k,v in x.items() if k!='selected'),[])
 if isinstance(x,list):return sum((selections(v) for v in x),[])
 return []
assert selections(old)==selections(j)
for a,z in zip(old['scenes'],j['scenes']):
 assert a['id']==z['id']
 if a['productionId'] not in scopes:assert a==z
for k in j:
 if k!='scenes':assert j[k]==old[k]
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('Five independent candidates registered; all selections untouched.')
