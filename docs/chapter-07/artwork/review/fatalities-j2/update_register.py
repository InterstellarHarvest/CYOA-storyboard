from pathlib import Path
import json,copy,hashlib,subprocess
from PIL import Image
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json';R=O.parent
def verify(z):
 f=ROOT/z['path'];assert hashlib.sha256(f.read_bytes()).hexdigest()==z['sha256']
 assert subprocess.check_output(['git','hash-object',str(f)],cwd=ROOT,text=True).strip()==z['gitBlob']
 return f
def asset(a,scale,size,scope,receipt=None):
 n=a['native'];v=a[f'preview{scale}x'];im=Image.open(verify(n));pr=Image.open(verify(v))
 assert im.size==size and pr.size==(size[0]*scale,size[1]*scale) and im.resize(pr.size,Image.Resampling.NEAREST).tobytes()==pr.tobytes()
 if im.mode=='RGBA':assert set(im.getchannel('A').getdata())=={0,255}
 out=dict(revision=Path(n['path']).stem,status='candidate-pending-owner-review',nativeSize=list(size),format='RGBA PNG hard0/255 alpha' if im.mode=='RGBA' else 'RGB PNG',repositoryPNG=n['path'],repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=v['path'],previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=scale,scope=scope)
 if receipt:out['materialCalibrationReceipt']=receipt
 return out
r=json.loads((O/'CH7_J04_J08_RECEIPT.json').read_text());j=json.loads(REG.read_text());old=copy.deepcopy(j)
scopes={'F04': 'Empty cabin after sanitation; foam and empty shoe.', 'F05': 'Empty cabin following purge, fractured porcelain and cloth.', 'F06': 'Tilted empty simulator cabin with displaced CRT imagery.', 'F07': 'Dented closed passenger capsule at receiving station.', 'F08': 'Opaque irregular wrapped parcel exiting wrapping drums.'}
ids={'F04': 'transportation/ch7_personal_convenience', 'F05': 'transportation/ch7_flushed_with_success', 'F06': 'transportation/ch7_simulated_accident', 'F07': 'transportation/damaged_in_transit', 'F08': 'transportation/sealed_for_your_protection'}
receipt=str((O/'CH7_J04_J08_RECEIPT.json').relative_to(ROOT))
for k,id in ids.items():
 x=next(x for x in j['deaths'] if x['id']==id);assert x['status']=='planned-unstarted' and x['selected'] is None
 a=r['artwork'][k];v=asset(a,2,(314,206),scopes[k],receipt);q=a['materialProof']
 v.update(colors=a['colors'],materialChangedPixels=q['changedPixels'],materialAllowedMask=q['allowedMask']['path'],materialDeltaMask=q['deltaMask']['path'],exactOutsideMaterialMask=True,letteringDeltaPixels=a['letteringChangedPixels'],letteringAllowedMask=a['letteringAllowedMask']['path'],letteringDeltaMask=a['letteringDeltaMask']['path'],exactOutsideLetteringMask=True)
 x.update(status='candidate-pending-owner-review',proposedCalibrated=v,reviewReceipt=receipt,reviewSheet=r['reviewSheet']['path'])
for k in j:
 if k != 'deaths':assert j[k]==old[k]
for k,allowed in [('deaths',set(ids.values()))]:
 for a,b in zip(old[k],j[k]):
  assert a['id']==b['id'] and a['selected']==b['selected']
  if a['id'] not in allowed:assert a==b
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('Five unique aftermath candidates added; all selections untouched.')
