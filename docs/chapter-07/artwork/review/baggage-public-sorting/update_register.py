"""Populate only G01–G04 and P08 pending candidate records."""
from pathlib import Path
import json,copy
O=Path(__file__).resolve().parent;root=O.parents[4];reg=O.parents[1]/'CH7_ARTWORK_REGISTER.json';prefix=str(O.relative_to(root))
receipt=json.loads((O/'CH7_G01_G04_P08_RECEIPT.json').read_text())
j=json.loads(reg.read_text());old=copy.deepcopy(j);r=receipt['artwork'];p08=receipt['portrait']
def p(s):return f'{prefix}/{s}'
rn=p('CH7_G01_G04_P08_RECEIPT.json');sheet1=p('CH7_G01_G02_REVIEW_2x.png');sheet2=p('CH7_G03_G04_REVIEW_2x.png')
def asset(a,label,scope,parent=None):
 n=a['native'];v=a['preview4x'];out=dict(revision=Path(n['path']).stem,label=label,status='candidate-pending-owner-review',nativeSize=a['nativeDimensions'],format='RGBA PNG hard 0/255 alpha' if a['format']=='RGBA' else 'RGB PNG',repositoryPNG=p(n['path']),repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=p(v['path']),previewGitBlob=v['gitBlob'],previewSHA256=v['sha256'],displayScale=4,colors=a['colors'],scope=scope)
 if 'preview2x' in a:out['preview2x']=p(a['preview2x']['path'])
 if 'deltaPixels' in a:out.update(deltaPixels=a['deltaPixels'],allowedMask=p(a['allowedMask']['path']),deltaMask=p(a['deltaMask']['path']),exactOutsideMask=True,deltaParent=p(parent['native']['path']))
 if 'lettering' in a:
  proof=a['lettering'];out.update(letteringDeltaPixels=proof['deltaPixels'],letteringAllowedMask=p(proof['allowedMask']['path']),letteringDeltaMask=p(proof['deltaMask']['path']),exactOutsideLetteringMask=True)
 return out
def find(id):return next(x for x in j['scenes'] if x['productionId']==id)
g1=find('G01');g1.update(status='candidate-pending-owner-review',proposedCalibrated=asset(r['exhibit'],'Automatic baggage transportation','Public showroom with readable mustard-uniform attendant, intake and ambiguous two chestnut bags.'),reviewReceipt=rn,reviewSheet=sheet1)
g2=find('G02')
g2.update(status='intake-and-local-states-candidates-pending-owner-review',proposedCalibrated=asset(r['ready'],'Demonstration suitcase ready','Demo bag on side ledge; base status unlit. Same physical conveyor.'),reviewReceipt=rn,reviewSheet=sheet1,previewTimingRuling='Persistent demo_sent selects ready or sent. Hat before/after only transient folded USE result, not tested history flag; restore exact underlying state. No new inventory item.')
g2['variants'][0].update(status='candidate-pending-owner-review',proposedCalibrated={'sent':asset(r['sent'],'Demo in progress','Case absent and local delivery-in-progress screen; exact outside union mask.',r['ready'])})
g2['variants'][1].update(status='cue-candidates-pending-owner-review',proposedCalibrated={'hatBefore':asset(r['hatBefore'],'Fedora test before sending','Local same approved brown fedora cue, demo case present.',r['ready']),'hatAfter':asset(r['hatAfter'],'Fedora test after sending','Identical hat patch, demo case absent/status progress.',r['sent'])},previewTimingRuling='Momentary result cue only; never use hat_tested as persistent state. Restore correct native base after return.')
g3=find('G03');g3.update(status='carousel-and-demo-return-candidates-pending-owner-review',proposedCalibrated=asset(r['carouselBase'],'Collection carousel','Generic luggage and unclaimed pile; identifiable demo case not yet present.'),reviewReceipt=rn,reviewSheet=sheet2,previewTimingRuling='Preview G03a before demo sent; G03b after demo sent, including after completion of claim result because case is returned to carousel. No separate persistent claimed frame or inventory item.')
g3['variants'][0].update(status='candidate-pending-owner-review',proposedCalibrated={'returnedDemo':asset(r['carouselDemo'],'Matching demo suitcase returned','Local case patch only; exact reuse after claim and returned suitcase.',r['carouselBase'])})
g4=find('G04');g4.update(status='candidate-pending-owner-review',proposedCalibrated=asset(r['sorting'],'Industrial baggage sorting','Common actual sorting floor, carousel feeder and outbound wrapper, destination indicator, protected pedestrian walkway.'),reviewReceipt=rn,reviewSheet=sheet2)
prt=next(x for x in j['portraits'] if x['id']=='ch7_baggage_attendant:default')
prt.update(status='candidate-pending-owner-review',proposedCalibrated={role:asset(p08[role],role,'Independent portrait layers; composite review proof only, same G01 identity.') for role in ('background','foreground','composite')},sameBeforeAfterLayers={'ch7_baggage_attendant':{role:p08[role]['native']['sha256'] for role in ('background','foreground')}},portraitReviewReceipt=rn)
def selected(x):
 if isinstance(x,dict):return ([x['selected']] if 'selected' in x else [])+sum((selected(v) for k,v in x.items() if k!='selected'),[])
 if isinstance(x,list):return sum((selected(v) for v in x),[])
 return []
assert selected(j)==selected(old)
for category,allowed in [('scenes',{'transportation/baggage_exhibit','transportation/baggage_intake','transportation/baggage_carousel','transportation/baggage_sorting'}),('portraits',{'ch7_baggage_attendant:default'})]:
 for a,b in zip(j[category],old[category]):
  assert a['id']==b['id']
  if a['id'] not in allowed:assert a==b
for k in j:
 if k not in ('scenes','portraits'):assert j[k]==old[k]
reg.write_text(json.dumps(j,indent=2)+'\n')
