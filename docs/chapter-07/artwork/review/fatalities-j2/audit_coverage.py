from pathlib import Path
import collections,hashlib,json,subprocess
from PIL import Image,ImageChops
O=Path(__file__).resolve().parent;ROOT=O.parents[4]
reg=ROOT/'docs/chapter-07/artwork/CH7_ARTWORK_REGISTER.json'
story=ROOT/'story/chapters/chapter-07.draft.json'
j=json.loads(reg.read_text());n=json.loads(story.read_text())['nodes']
references={
 'scenes':{x['scene'] for x in n.values() if 'scene' in x},
 'portraits':{x['speaker']+':default' for x in n.values() if x['mode']=='dialogue'},
 'focus':{x['focus'] for x in n.values() if 'focus' in x},
 'deaths':{x['endingArt'] for x in n.values() if 'endingArt' in x}
}
coverage={}
for k,refs in references.items():
 ids={x['id'] for x in j[k]};assert refs==ids,(k,refs-ids,ids-refs)
 coverage[k]={'required':len(refs),'registered':len(ids),'statuses':dict(collections.Counter(x['status'] for x in j[k]))}
 assert all(x['status']!='planned-unstarted' for x in j[k])
views=[v for x in j['items'] for v in (x['views'].values() if isinstance(x['views'],dict) else x['views'])]
assert len(views)==10
files=[]
def walk(o):
 if isinstance(o,dict):
  if 'repositoryPNG' in o:files.append(o)
  for v in o.values():walk(v)
 elif isinstance(o,list):
  for v in o:walk(v)
walk(j)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def blob(p):return subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip()
seen=set();checked=set();preview=set();additional=set()
for a in files:
 p=ROOT/a['repositoryPNG'];seen.add(a['repositoryPNG']);sz=a.get('nativeSize');meta=(p,tuple(sz or []),a.get('nativeSHA256'),a.get('repositoryGitBlob'),a.get('preview'),a.get('displayScale'),a.get('previewSHA256'),a.get('previewGitBlob'),a.get('preview2x'))
 if meta in checked:continue
 checked.add(meta)
 with Image.open(p) as im:
  im.load()
  assert not sz or list(im.size)==sz,(p,im.size,sz)
  assert not a.get('nativeSHA256') or sha(p)==a['nativeSHA256'],p
  assert not a.get('repositoryGitBlob') or blob(p)==a['repositoryGitBlob'],p
  if 'hard0/255' in a.get('format',''):assert set(im.getchannel('A').getdata())<={0,255},p
  for key,scale in [('preview',a.get('displayScale')),('preview2x',2)]:
   if not a.get(key):continue
   q=ROOT/a[key]
   with Image.open(q) as pr:
    pr.load()
    if key=='preview':
     assert not a.get('previewSHA256') or sha(q)==a['previewSHA256'],q
     assert not a.get('previewGitBlob') or blob(q)==a['previewGitBlob'],q
    if scale:
     assert pr.size==(im.width*scale,im.height*scale),(p,q,pr.size)
     assert im.convert('RGBA').resize(pr.size,Image.Resampling.NEAREST).tobytes()==pr.convert('RGBA').tobytes(),q
     (preview if key=='preview' else additional).add((str(p.relative_to(ROOT)),str(q.relative_to(ROOT))))
cue=[v for x in j['scenes'] for v in x['variants'] if isinstance(v,dict) and v.get('status')=='planned-unstarted']
print('unstarted variants',[(v.get('id'),v.get('status')) for v in cue])
r=dict(status='technical-coverage-pass-owner-review-outstanding',nodeCount=len(n),dialogueNodeCount=sum(x['mode']=='dialogue' for x in n.values()),coverage=coverage,items={'registered':len(j['items']),'views':len(views)},nativeRecords=len(files),uniqueNativePaths=len(seen),uniqueAssetMetadataChecks=len(checked),primaryExactPreviewPairs=len(preview),additionalExact2xPairs=len(additional),storySHA256=sha(story),registerSHA256=sha(reg),notes=['All eight fatality entries now have review candidates. No selections activated.','Expanded taxi-map art exists as a momentary held-button Focus candidate; no persistent expansion frame required. Cue binding must be tested during integration.','Technical verification is not visual approval. Historical art was not modified.'])
(O/'CH7_COVERAGE_AUDIT.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps(r,indent=2))
