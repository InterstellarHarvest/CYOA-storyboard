"""Verify all register-selected approved native PNGs and recorded NN previews.

The visual observations are a separate reviewed record; this script verifies
scope/integrity, not whether an image's palette is aesthetically correct.
"""
from pathlib import Path
from PIL import Image
import numpy as np
import hashlib, subprocess, json
O=Path(__file__).resolve().parent; ROOT=O.parents[4]; ART=O.parents[1]
REG=ART/'CH7_ARTWORK_REGISTER.json'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def blob(p):return subprocess.check_output(['git','hash-object',str(p)],text=True,cwd=ROOT).strip()
def selected():
 reg=json.loads(REG.read_text());out={}
 def walk(x,context,under=False):
  if isinstance(x,dict):
   if under and 'repositoryPNG' in x:
    path=x['repositoryPNG']; entry=out.setdefault(path,dict(path=path,refs=[],records=[]));entry['refs'].append(context);entry['records'].append(x)
   for k,v in x.items():
    if k in ('proposedCalibrated','candidate','candidates','superseded','history'):continue
    walk(v,context+'/'+k,under or k=='selected')
  elif isinstance(x,list):
   for i,v in enumerate(x):walk(v,context+'/'+str(i),under)
 for cat in ('scenes','portraits','items','focus','deaths'):
  for item in reg[cat]:walk(item,cat+'/'+item['id'])
 return out
def verify():
 rows=[]; skipped=[]
 for path,entry in selected().items():
  approvals=[r for r in entry['records'] if r.get('status') in ('approved','approved-to-proceed')]
  if not approvals:
   skipped.append(dict(path=path,statuses=sorted({r.get('status','unknown') for r in entry['records']})));continue
  p=ROOT/path;im=Image.open(p);a=np.asarray(im.convert('RGBA'));size=list(im.size)
  assert all(r.get('nativeSize',size)==size for r in approvals),(path,size)
  digest=sha(p);b=blob(p)
  assert all(r.get('nativeSHA256',digest)==digest and r.get('repositoryGitBlob',b)==b for r in approvals),path
  colors=len(np.unique(a[a[:,:,3]>0,:3],axis=0));prev=[];alphas=np.unique(a[:,:,3]).tolist()
  for r in approvals:
   pp=r.get('preview')
   if not pp or pp==path:continue
   pv=ROOT/pp; q=Image.open(pv)
   scale=r.get('displayScale')
   if scale==4 or q.size==(im.width*4,im.height*4):
    assert q.size==(im.width*4,im.height*4)
    assert q.convert('RGBA').tobytes()==im.convert('RGBA').resize(q.size,Image.Resampling.NEAREST).tobytes(),pp
    assert r.get('previewGitBlob',blob(pv))==blob(pv)
    if pp not in prev:prev.append(pp)
  rows.append(dict(path=path,registerRefs=entry['refs'],approvals=sorted({r['status'] for r in approvals}),nativeSize=size,mode=im.mode,alphaValues=alphas,opaqueColors=colors,sha256=digest,gitBlob=b,exact4xPreviews=prev))
 return rows,skipped
if __name__=='__main__':
 rows,skipped=verify()
 print('approved native files:',len(rows),'exact recorded 4x:',sum(len(r['exact4xPreviews']) for r in rows),'selected-but-pending:',len(skipped))
 print('approved-to-proceed only:',sum(r['approvals']==['approved-to-proceed'] for r in rows))
