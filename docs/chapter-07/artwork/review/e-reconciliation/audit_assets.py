"""Review-source audit for E01–E12 + P06. Does not bind or modify artwork."""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image
import numpy as np
ROOT=Path('docs/chapter-07/artwork');REG=ROOT/'CH7_ARTWORK_REGISTER.json';O=ROOT/'review/e-reconciliation'
raw=REG.read_bytes();reg=json.loads(raw)
def blob(p):return subprocess.check_output(['git','hash-object',str(p)],text=True).strip()
def sha(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def arr(p):return np.array(Image.open(p))
def records(x,trail=''):
    if isinstance(x,dict):
        if 'repositoryPNG' in x:yield trail,x
        else:
            for k,v in x.items():yield from records(v,trail+'/'+k)
    elif isinstance(x,list):
        for i,v in enumerate(x):yield from records(v,trail+'/'+str(i))
verified={};demands=[]
def add(d,id):
    cur=[]
    for tier in ['selected','proposedCalibrated']:
        for role,a in records(d.get(tier,{})):
            p=Path(a['repositoryPNG'])
            approved=tier=='selected' and a.get('status')=='approved'
            cur.append(dict(path=str(p),tier=tier,role=role,approved=approved))
            if str(p) in verified:
                assert verified[str(p)]['sha256']==a['nativeSHA256'] and verified[str(p)]['gitBlob']==a['repositoryGitBlob']
                continue
            im=Image.open(p);z=np.array(im)
            assert im.size==tuple(a['nativeSize']) and p.suffix=='.png',p
            assert a['nativeSHA256']==sha(p) and a['repositoryGitBlob']==blob(p),p
            if 'RGBA' in a['format']:
                assert im.mode=='RGBA' and set(np.unique(z[:,:,3]))=={0,255},p
                assert not np.any(z[:,:,:3][z[:,:,3]==0]),p
            else:assert im.mode=='RGB',p
            q=Path(a['preview'])
            assert np.array_equal(arr(q),z.repeat(4,0).repeat(4,1)),q
            assert a['previewSHA256']==sha(q) and a['previewGitBlob']==blob(q),q
            if 'preview2x' in a:assert np.array_equal(arr(a['preview2x']),z.repeat(2,0).repeat(2,1)),a['preview2x']
            delta_ok=None
            if all(k in a for k in ['deltaParent','deltaMask','deltaPixels']):
                diff=(z!=arr(a['deltaParent'])).any(2)
                assert diff.sum()==a['deltaPixels'] and np.array_equal(diff,arr(a['deltaMask'])>0),p
                delta_ok=True
            verified[str(p)]=dict(path=str(p),dimensions=list(im.size),mode=im.mode,sha256=sha(p),gitBlob=blob(p),preview=str(q),exactNN4x=True,previewSHA256=sha(q),previewGitBlob=blob(q),deltaMaskVerified=delta_ok,role='composite-proof-only' if role.endswith('/composite') else 'selected-approved' if approved else 'production-candidate')
    assert cur,(id,d.get('status'))
    demands.append(dict(id=id,status=d['status'],coverage='registered-source-present',approved=all(x['approved'] for x in cur),files=cur))
scenes=[x for x in reg['scenes'] if x.get('batch')=='E'];portraits=[x for x in reg['portraits'] if x.get('batch')=='E']
assert len(scenes)==12 and len(portraits)==1
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
covered_nodes={}
for d in scenes:
    add(d,d['productionId'])
    anchors=sorted(k for k,n in nodes.items() if n.get('scene')==d['id'])
    assert set(anchors)<=set(d['nodes']),(d['productionId'],set(anchors)-set(d['nodes']))
    covered_nodes[d['productionId']]=anchors
    for v in d['variants']: add(v,d['productionId']+'/'+v['id'])
for d in portraits:add(d,'P06/'+d['id'])
p=portraits[0]['proposedCalibrated']
bg=Image.open(p['background']['repositoryPNG']).convert('RGBA')
fg=Image.open(p['foreground']['repositoryPNG'])
assert np.array_equal(np.array(Image.alpha_composite(bg,fg).convert('RGB')),arr(p['composite']['repositoryPNG']))
assert set(p['background']['nativeSize'])=={564,278}
for p in ['story/chapters/chapter-07.draft.json','story/artwork.draft.json','docs/chapter-07/CH7_CONSOLIDATION_MAP.json']:
    assert blob(p)==reg['sources'][p]['gitBlob'],p
role_counts={k:sum(a['role']==k for a in verified.values()) for k in ('selected-approved','production-candidate','composite-proof-only')}
r=dict(schema='ch7-E-demand-reconciliation-v1',date='2026-12-18',registerSHA256=hashlib.sha256(raw).hexdigest(),scope='Source coverage only, selected/proposed native and preview asset hashes plus compact scene anchors; no new approvals or runtime binding.',sceneCount=len(scenes),portraitCount=len(portraits),demandCount=len(demands),demandsWithRegisteredSources=len(demands),approvedDemandCount=sum(x['approved'] for x in demands),pendingDemandCount=sum(not x['approved'] for x in demands),uniqueRegisteredNatives=len(verified),roleCounts=role_counts,sceneNodeCount=sum(map(len,covered_nodes.values())),sceneNodesByProduction=covered_nodes,demands=demands,verifiedAssets=list(verified.values()),checks=dict(allRegisteredEDemandsSourceCovered=True,nativeSizeFormatHashes=True,exact4xPreviews=True,registeredDeltaMasksVerified=True,portraitBinaryAlphaAndExactComposite=True,compactSceneAnchorsCovered=True,approvedNarrativeAndCanonicalCatalogUntouched=True),remainingGates=[
    dict(id='E-G01',kind='owner-review',finding='E04 normal/increased/decreased alone approved; all other E candidates still pending owner visual review. No approval inferred from continue.'),
    dict(id='E-G02',kind='runtime-composition',finding='E05 windows, panel and passenger door independently composed offline; E06 physical CRT controls and E07 hazard media follow persistent state. Verify actual implementation, text/result-scoped cues, skip, restore and reset semantics; never reset CRT because camera changes.'),
    dict(id='E-G03',kind='timing',finding='E05 stable PLAY overlay and collapse happen in folded choice results, not guaranteed supported by pinned validator; preserve accurate timing and persistent display and panel states. Arrival common playback before recognition, actual station through opening on cue. E11 dedicated node only; assess optional label timing.'),
    dict(id='E-G04',kind='hazard-and-fatality',finding='E07 increased/decreased represent both normal hazard and failure lead-in; historical extra lead-in proofs preserved but not required. F06 death presentation is a separate later death artwork demand.'),
    dict(id='E-G05',kind='continuity',finding='E12 scene leads to G04 sorting; preserve teal rails, yellow line, cream/teal conveyor, concrete room. Separate G04 source and return path validation in G.'),
    dict(id='E-G06',kind='binding-validation',finding='No actual browser typewriter, save/restore, replay or combination implementation test performed in this audit. No canonical catalog or gameplay activation.'),
],nextProduction='F01 pneumatic exhibition; read compact nodes and register.')
(O/'CH7_E_DEMAND_RECONCILIATION.json').write_text(json.dumps(r,indent=2)+'\n')
print(json.dumps({k:r[k] for k in ['sceneCount','portraitCount','demandCount','approvedDemandCount','pendingDemandCount','uniqueRegisteredNatives','roleCounts','sceneNodeCount']},indent=2))
