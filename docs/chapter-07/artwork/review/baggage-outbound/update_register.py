from pathlib import Path
import json,copy,hashlib,subprocess
from PIL import Image
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json';PREFIX=str(O.relative_to(ROOT))
r=json.loads((O/'CH7_G05_G07_OUTBOUND_RECEIPT.json').read_text());j=json.loads(REG.read_text());old=copy.deepcopy(j)
def p(s):return PREFIX+'/'+s
receipt=p('CH7_G05_G07_OUTBOUND_RECEIPT.json');sheet=p(r['reviewSheet']['path'])
def asset(k,label,scope):
 a=r['artwork'][k];n=a['native'];v=a['preview4x'];q=a['materialProof']
 for x in (n,v):
  pp=O/x['path'];assert hashlib.sha256(pp.read_bytes()).hexdigest()==x['sha256'];assert subprocess.check_output(['git','hash-object',str(pp)],cwd=ROOT,text=True).strip()==x['gitBlob']
 im=Image.open(O/n['path']);pr=Image.open(O/v['path']);assert im.mode=='RGB' and im.size==(314,206) and pr.size==(1256,824) and pr.tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
 out=dict(revision=Path(n['path']).stem,label=label,status='candidate-pending-owner-review',nativeSize=[314,206],format='RGB PNG',repositoryPNG=p(n['path']),repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=p(v['path']),previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=4,colors=a['colors'],scope=scope,materialCalibrationReceipt=receipt,materialChangedPixels=q['changedPixels'],materialAllowedMask=p(q['allowedMask']['path']),materialDeltaMask=p(q['deltaMask']['path']),exactOutsideMaterialMask=True)
 if a['letterProof']:
  l=a['letterProof'];out.update(letteringDeltaPixels=l['changedPixels'],letteringAllowedMask=p(l['allowedMask']['path']),letteringDeltaMask=p(l['deltaMask']['path']),exactOutsideLetteringMask=True)
 return out
scenes={x['productionId']:x for x in j['scenes']}
assert all(scenes[k]['status']=='planned-unstarted' and scenes[k]['selected'] is None for k in ('G05','G06','G07'))
for k,key,label,scope in [
 ('G05','wrapping','Wrapping drums / maintenance platform','Active approach on outbound conveyor, huge mechanically identifiable drums, right-side maintenance platform. No player face, no gore. F08 aftermath remains a separate planned death artwork.'),
 ('G06','loading','Outbound loading platform','Small period motorized flatbed, loading arms, one reasonably sized manifest attendant and native PEDESTRIAN EXIT sign. Vehicle and baggage materials match G07.'),
 ('G07','vehicle','Baggage vehicle / first-person gate departure','Low open cargo-deck POV between matching cases, service gate and genuine public road visible. I01 is the independent Exchange arrival camera; no duplicate arrival image or invented truck.')]:
 x=scenes[k];x.update(status='candidate-pending-owner-review',proposedCalibrated=asset(key,label,scope),reviewReceipt=receipt,reviewSheet=sheet)
g5=scenes['G05'];g5['previewTimingRuling']='The visible rotating drums and escape platform serve the only wrapping node throughout the preparatory and active beats. Use the exact same native frame, not an artificial new action image. F08 death aftermath is separate. Confirm any future in-node transition support before binding.'
v=g5['variants'][0];assert v['id']=='drums_active'
v.update(status='candidate-pending-owner-review',proposedCalibrated=copy.deepcopy(g5['proposedCalibrated']),previewTimingRuling='Exact same active-machine camera/native bytes; no independent state image required for this folded line-level cue. No new runtime predicates.')
scenes['G07']['previewTimingRuling']='One departure/public-road transition POV at ch7_baggage_vehicle. Next node ch7_exchange_arrival uses I01 independent Exchange arrival image. No duplicate transit-state camera.'
def selections(x):
 if isinstance(x,dict):return ([x['selected']] if 'selected' in x else [])+sum((selections(v) for k,v in x.items() if k!='selected'),[])
 if isinstance(x,list):return sum((selections(v) for v in x),[])
 return []
assert selections(old)==selections(j)
for a,z in zip(old['scenes'],j['scenes']):
 assert a['id']==z['id']
 if a['productionId'] not in ('G05','G06','G07'):assert a==z
for k in j:
 if k!='scenes':assert j[k]==old[k]
REG.write_text(json.dumps(j,indent=2,ensure_ascii=False)+'\n')
print('Three independent candidates registered, one byte-identical variant alias; all selections untouched')
