"""Populate only seven review records, preserving every canonical selection and unrelated record."""
from pathlib import Path
import json,copy
O=Path(__file__).resolve().parent;root=O.parents[4];reg=O.parents[1]/'CH7_ARTWORK_REGISTER.json';prefix=str(O.relative_to(root))
receipt=json.loads((O/'CH7_F07_F09_I01_I04_RECEIPT.json').read_text())
j=json.loads(reg.read_text());old=copy.deepcopy(j);r=receipt['art']
def p(s):return f'{prefix}/{s}'
rn=p('CH7_F07_F09_I01_I04_RECEIPT.json')
def asset(key,label,scope):
    x=r[key];n=x['native'];v=x['preview4x']
    out=dict(revision=Path(n['path']).stem,label=label,status='candidate-pending-owner-review',nativeSize=x['nativeDimensions'],format='RGB PNG',repositoryPNG=p(n['path']),repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=p(v['path']),previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=4,scope=scope,colors=x['colors'])
    if 'letteringDeltaPixels' in x:out.update(letteringDeltaPixels=x['letteringDeltaPixels'],letteringAllowedMask=p(x['letteringAllowedMask']['path']),letteringDeltaMask=p(x['letteringDeltaMask']['path']),exactOutsideLetteringMask=True)
    if 'greenMaterialDeltaPixels' in x:out.update(greenMaterialDeltaPixels=x['greenMaterialDeltaPixels'],greenMaterialAllowedMask=p(x['greenMaterialAllowedMask']['path']),greenMaterialDeltaMask=p(x['greenMaterialDeltaMask']['path']),exactOutsideMaterialMask=True)
    return out
def find(id):return next(x for x in j['scenes'] if x['productionId']==id)
group1=p('CH7_F08_F09_I03_REVIEW_2x.png');group2=p('CH7_I01_I02_I04_REVIEW_2x.png')
inside=asset('residentialInside','Residential Collection Point','Small real municipal receiving room with lockers, neighborhood map/red marker, open empty correctly acknowledged capsule and actual residential view.')
outside=asset('residentialOutside','Residential collection exterior','Step-out camera; small cream/teal building and same houses and blue car.')
exchange=asset('exchangeReceiving','Exchange pneumatic receiving','Real receiving room, correctly equipped empty open capsule, green acknowledgement and ceiling tubes; EXIT sign toward entrance.')
f07=find('F07');f07.update(status='destination-reuse-candidates-pending-owner-review',reviewReceipt=rn,proposedReuse={'residential':{'sourceRecord':'F08','candidate':inside},'exchange':{'sourceRecord':'I01','candidate':exchange}},previewTimingRuling='Use actual ch7_pneumatic_residential flag on ch7_pneumatic_destination_dispatch; exact byte reuse of respective F08a/I01b candidates. Do not invent another receiving room.')
f07['variants'][0].update(status='reuse-candidates-pending-owner-review',proposedCalibrated={'residential':inside,'exchange':exchange})
f08=find('F08');f08.update(status='inside-and-outside-candidates-pending-owner-review',proposedCalibrated=inside,reviewReceipt=rn,reviewSheet=group1,previewTimingRuling='Use F08a at collection including compacted map result, F08b at actual step-out node; no additional map camera.')
f08['variants'][0].update(status='candidate-pending-owner-review',proposedCalibrated={'outside':outside})
f09=find('F09');f09.update(status='candidate-pending-owner-review',proposedCalibrated=asset('centralOffice','Central Parcel Office','Actual industrial working sorting floor, open capsule with green acknowledgement, one small clipboard clerk; compacted narrative-mode dialogue reuses main scene.'),reviewReceipt=rn,reviewSheet=group1)
i01=find('I01');i01.update(status='exterior-and-receiving-candidates-pending-owner-review',proposedCalibrated=asset('exchangeExterior','Municipal Transportation Exchange','Real civic facade and restroom pictogram; common exterior for taxi, bus, walk and baggage, plus arrival after pneumatic receiving.'),reviewReceipt=rn,reviewSheet=group2,previewTimingRuling='Node-specific I01b when inside pneumatic receiver; exterior I01a for shared arrival and proposed deferred fare narration fallback. Validate actual result rendering before any canonical binding.')
i01['variants'][0].update(status='candidate-pending-owner-review',proposedCalibrated={'receiving':exchange})
i01['variants'][1].update(status='narration-only-proposal-pending-owner-review',proposedReuse={'exterior':i01['proposedCalibrated']},reviewNotes='Conditional brief fare-clerk narration; no unique desk, portrait, fee item or unrelated extra NPC proposed. Retain exterior unless integration or owner identifies a need.')
for id,key,label,scope,g in [
 ('I02','restroom','Temporarily closed conveniences','Ordinary closed public convenience doors and legible full temporary closure notice, no working toilet.',group2),
 ('I03','parcelStreet','Central Parcel Office yard','Distribution building, loading yard vehicles and readable directional residential street sign.',group1),
 ('I04','residentialStreet','Final residential street','Quiet familiar ordinary neighborhood; no specified home, entry, toilet or Chapter 8 scene.',group2)]:
 find(id).update(status='candidate-pending-owner-review',proposedCalibrated=asset(key,label,scope),reviewReceipt=rn,reviewSheet=g)
def selections(x):
 if isinstance(x,dict):return ([x['selected']] if 'selected' in x else []) + sum((selections(v) for k,v in x.items() if k!='selected'),[])
 if isinstance(x,list):return sum((selections(v) for v in x),[])
 return []
assert selections(j)==selections(old)
allowed={'F07','F08','F09','I01','I02','I03','I04'}
assert len(j['scenes'])==len(old['scenes'])
for a,b in zip(j['scenes'],old['scenes']):
 assert a['id']==b['id']
 if a['productionId'] not in allowed:assert a==b
for k in j:
 if k!='scenes':assert j[k]==old[k]
reg.write_text(json.dumps(j,indent=2)+'\n')
