from pathlib import Path
import json,copy,hashlib,subprocess
from PIL import Image
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json';R=O.parent
pp=R/'municipal-bus-driver-portrait/CH7_BUS_DRIVER_PORTRAIT_RECEIPT.json'
p=json.loads(pp.read_text());r=json.loads((O/'CH7_J01_J03_RECEIPT.json').read_text());j=json.loads(REG.read_text());old=copy.deepcopy(j)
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
x=next(x for x in j['portraits'] if x['id']=='ch7_bus_driver:default');assert x['status']=='planned-unstarted' and x['selected'] is None
layerScope='One exact opaque background and transparent foreground pair for the ticket and deferred fare dialogue; composite is review proof only.'
layers={}
for k,a in p['artwork'].items():
 layers[k]=asset(a,4,(564,278),layerScope);layers[k]['preview2x']=a['preview2x']['path']
x.update(status='candidate-pending-owner-review',proposedCalibrated=layers,sameBeforeAfterLayers=p['sameLayerReuse'],portraitReviewReceipt=str(pp.relative_to(ROOT)))
scopes={'F01':'Empty shoes at the Executive arrival platform; no visible body/face or gore.','F02':'Underside return loop of the moving sidewalk, single empty cloth fragment only.','F03':'Intact solid concrete tire display with fallen placard, no body/face/gore.'}
ids={'F01':'transportation/ch7_executive_speed','F02':'transportation/ch7_return_service','F03':'transportation/ch7_display_model_only'}
receipt=str((O/'CH7_J01_J03_RECEIPT.json').relative_to(ROOT))
for k,id in ids.items():
 x=next(x for x in j['deaths'] if x['id']==id);assert x['status']=='planned-unstarted' and x['selected'] is None
 a=r['artwork'][k];v=asset(a,2,(314,206),scopes[k],receipt);q=a['materialProof']
 v.update(colors=a['colors'],materialChangedPixels=q['changedPixels'],materialAllowedMask=q['allowedMask']['path'],materialDeltaMask=q['deltaMask']['path'],exactOutsideMaterialMask=True,letteringDeltaPixels=a['letteringChangedPixels'],letteringAllowedMask=a['letteringAllowedMask']['path'],letteringDeltaMask=a['letteringDeltaMask']['path'],exactOutsideLetteringMask=True)
 x.update(status='candidate-pending-owner-review',proposedCalibrated=v,reviewReceipt=receipt,reviewSheet=r['reviewSheet']['path'])
for k in j:
 if k not in ('portraits','deaths'):assert j[k]==old[k]
for k,allowed in [('portraits',{'ch7_bus_driver:default'}),('deaths',set(ids.values()))]:
 for a,b in zip(old[k],j[k]):
  assert a['id']==b['id'] and a['selected']==b['selected']
  if a['id'] not in allowed:assert a==b
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('One layered portrait and three unique aftermath candidates added; all selections untouched.')
