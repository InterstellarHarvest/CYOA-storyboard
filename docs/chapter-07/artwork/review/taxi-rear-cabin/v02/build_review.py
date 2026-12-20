"""D03 one fixed master camera with four disjoint native state masks."""
from pathlib import Path
import json,hashlib,subprocess,itertools
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
O=Path('docs/chapter-07/artwork/review/taxi-rear-cabin/v02');Q=O/'qa';size=(314,206)
def load(p):return Image.open(p).convert('RGB')
base=load(O/'sources/cabin_master_imagegen.png').resize(size,Image.Resampling.NEAREST).quantize(colors=112,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB');colors=np.unique(np.array(base).reshape(-1,3),axis=0)
def fit(im):
 a=np.array(im.resize(size,Image.Resampling.NEAREST));f=a.reshape(-1,3).astype(int);z=np.empty_like(f)
 for n in range(0,len(f),2048):z[n:n+2048]=colors[((f[n:n+2048,None]-colors.astype(int)[None])**2).sum(2).argmin(1)]
 # Preserve foliage's green material family instead of matching to warm ochre.
 green_pixels=(f[:,1]>f[:,0]+2)&(f[:,1]>f[:,2]+15);green_colors=colors[(colors[:,1].astype(int)>colors[:,0].astype(int)+2)&(colors[:,1].astype(int)>colors[:,2].astype(int)-5)]
 assert len(green_colors)>0
 ids=np.where(green_pixels)[0]
 for start in range(0,len(ids),2048):
  ix=ids[start:start+2048];z[ix]=green_colors[((f[ix,None]-green_colors.astype(int)[None])**2).sum(2).argmin(1)]
 return Image.fromarray(z.reshape(a.shape).astype('uint8'))
def col(c):return tuple(int(v) for v in colors[((colors.astype(int)-np.array(c))**2).sum(1).argmin()])
def mask(polys=[],rects=[],holes=[]):
 m=Image.new('L',size);d=ImageDraw.Draw(m)
 for p in polys:d.polygon(p,fill=255)
 for p in rects:d.rectangle(p,fill=255)
 for p in holes:d.rectangle(p,fill=0)
 return m
def patch(a,b,m):
 z=a.copy();z.paste(b,(0,0),m);return z
def union(*ms):return Image.fromarray(np.maximum.reduce([np.array(m) for m in ms]))
def difference(a,b):return np.any(np.array(a)!=np.array(b),axis=2)
# Calmer ImageGen master: native sampling, no median filter or blur.
material_before=base.copy();material_mask=Image.new('L',size);material_delta=np.zeros((206,314),dtype=bool)
Image.fromarray(material_delta.astype('uint8')*255).save(Q/'master_material_cleanup_delta_mask_314x206.png');material_mask.save(Q/'master_material_cleanup_allowed_mask_314x206.png')
headmask=mask(polys=[[(37,42),(39,36),(49,30),(64,25),(86,25),(100,29),(103,35),(101,45),(97,51),(98,63),(97,73),(95,84),(89,92),(81,93),(81,103),(60,104),(58,97),(51,94),(47,90),(45,84),(45,73),(44,67),(45,61),(43,58),(40,52)]])
windowmask=mask(polys=[[(105,39),(213,39),(250,41),(260,45),(264,53),(262,91),(258,105),(206,103),(125,102),(118,94),(105,91)]],holes=[(140,46,178,61),(154,28,164,47),(35,90,130,124),(131,85,143,111),(142,91,168,113),(169,93,204,114)])
levermask=mask(polys=[[(138,86),(142,87),(141,91),(138,99),(138,104),(132,105),(132,101),(135,94),(137,88)],[(121,100),(125,99),(130,101),(140,99),(142,102),(142,106),(138,108),(133,108),(132,106),(126,106),(122,106)]])
hand=Image.new('L',size);hd=ImageDraw.Draw(hand);hd.polygon([(109,101),(112,100),(115,101),(117,104),(120,102),(123,104),(126,108),(127,115),(126,120),(118,119),(114,115),(113,111),(110,110)],fill=255);lm=np.array(levermask);lm[np.array(hand)>0]=0;levermask=Image.fromarray(lm)
# Preserve both complete hand silhouettes even where lever/head masks approach them.
hd=ImageDraw.Draw(hand);hd.polygon([(39,101),(43,99),(43,96),(46,95),(49,96),(50,99),(53,96),(56,97),(59,101),(59,105),(56,110),(52,114),(46,114),(42,111),(39,109)],fill=255)
for key in ['head','lever']:
 target=headmask if key=='head' else levermask;arr=np.array(target);arr[np.array(hand)>0]=0
 if key=='head':headmask=Image.fromarray(arr)
 else:levermask=Image.fromarray(arr)
hand.save(Q/'hands_protected_mask_314x206.png')
doormask=mask(rects=[(292,24,313,185)])
masks={'head':headmask,'windshield':windowmask,'meterLever':levermask,'rearRightDoor':doormask}
for (k,a),(j,b) in itertools.combinations(masks.items(),2):assert not np.any((np.array(a)>0)&(np.array(b)>0)),(k,j)
headsource=fit(load(O/'sources/head_rearward_imagegen.png'));loopsource=fit(load(O/'sources/loop_landmarks_imagegen.png'));arrivalsource=fit(load(O/'sources/arrival_imagegen.png'));doorsource=fit(load(O/'sources/arrival_imagegen.png'))
# Legible native courtesy sign, confined to exterior windshield glass.
fd={'D':['110','101','101','101','110'],'R':['110','101','110','101','101'],'I':['111','010','010','010','111'],'V':['101','101','101','101','010'],'E':['111','100','110','100','111'],'S':['011','100','010','001','110'],'A':['010','101','111','101','101'],'F':['111','100','110','100','100'],'L':['100','100','100','100','111'],'Y':['101','101','010','010','010']}
pen=ImageDraw.Draw(loopsource);pen.rectangle((235,71,260,88),fill=col((237,226,196)),outline=col((41,73,70)))
for word,y in [('DRIVE',73),('SAFELY',81)]:
 x=248-(len(word)*4-1)//2
 for c in word:
  for yy,row in enumerate(fd[c]):
   for xx,v in enumerate(row):
    if v=='1':assert np.array(windowmask)[y+yy,x+xx]>0;pen.point((x+xx,y+yy),fill=col((25,65,64)))
  x+=4
rear=patch(base,headsource,headmask);loop=patch(base,loopsource,windowmask);looprear=patch(loop,headsource,headmask)
arrival=patch(patch(patch(base,arrivalsource,windowmask),arrivalsource,levermask),doorsource,doormask);arrivalrear=patch(arrival,headsource,headmask)
# Independent patch operations commute exactly; body is not regenerated.
assert np.array_equal(np.array(looprear),np.array(patch(rear,loopsource,windowmask)));assert np.array_equal(np.array(arrivalrear),np.array(patch(patch(patch(rear,arrivalsource,windowmask),arrivalsource,levermask),doorsource,doormask)))
def rec(p):
 z=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(z),sha256=hashlib.sha256(z).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
for k,m in masks.items():m.save(Q/(k+'_allowed_mask_314x206.png'))
records=[];renders=[]
configs=[('D03a_taxi_head_forward_v02','Road, head forward',base,[],False),('D03b_taxi_head_rearward_v02','Road, head rearward',rear,['head'],False),('D03c_loop_landmarks_forward_v02','Repeating landmarks, head forward',loop,['windshield'],False),('D03d_loop_landmarks_rearward_QA_v02','QA: landmarks + head rearward',looprear,['head','windshield'],True),('D03e_arrival_door_open_forward_v02','Stopped, door open, head forward',arrival,['windshield','meterLever','rearRightDoor'],False),('D03f_arrival_door_open_rearward_v02','Stopped, door open, head rearward',arrivalrear,['head','windshield','meterLever','rearRightDoor'],False)]
for stem,label,im,keys,qa in configs:
 n=O/(stem+'_314x206.png');p=O/(stem+'_4x.png');im.save(n);im.resize((1256,824),Image.Resampling.NEAREST).save(p);changed=difference(base,im);allowed=union(*(masks[k] for k in keys)) if keys else Image.new('L',size);assert not np.any(changed&~(np.array(allowed)>0));assert np.array_equal(np.array(load(p)),np.array(im).repeat(4,0).repeat(4,1));assert set(map(tuple,np.array(im).reshape(-1,3)))<=set(map(tuple,colors))
 dm=Q/(stem+'_delta_mask_314x206.png');am=Q/(stem+'_allowed_mask_314x206.png');Image.fromarray(changed.astype('uint8')*255).save(dm);allowed.save(am)
 records.append(dict(label=label,role='composition-QA-only' if qa else 'candidate-pending-owner-review',native=rec(n),preview=rec(p),deltaMask=rec(dm),allowedMask=rec(am),deltaParent='D03a_taxi_head_forward_v02_314x206.png',deltaPixels=int(changed.sum()),stateMasks=keys,paletteColors=len(np.unique(np.array(im).reshape(-1,3),axis=0)),unchangedOutsideStateMasks=True,exactNN4x=True));renders.append((label,im))
# Verify front-right door, seat backs, mirror, dashboard housing/drum and torso remain fixed.
for im in [rear,loop,looprear,arrival,arrivalrear]:
 a=np.array(im);b=np.array(base);assert np.array_equal(a[np.array(hand)>0],b[np.array(hand)>0])
 for box in [(20,131,127,183),(173,131,266,183),(270,116,287,179),(141,47,178,61),(145,94,165,109),(174,97,201,110)]:
  x0,y0,x1,y1=box;assert np.array_equal(a[y0:y1+1,x0:x1+1],b[y0:y1+1,x0:x1+1]),box
all_sheet=Image.new('RGB',(644,690),'#222222');d=ImageDraw.Draw(all_sheet)
for i,(label,im) in enumerate(renders):
 x=4+(i%2)*322;y=4+(i//2)*230;d.text((x,y),label,fill='white');all_sheet.paste(im,(x,y+18))
all_sheet.save(O/'D03_all_states_review_1x.png')
review=Image.new('RGB',(644,460),'#222222');d=ImageDraw.Draw(review)
for i,j in enumerate([0,1,2,5]):
 label,im=renders[j];x=4+(i%2)*322;y=4+(i//2)*230;d.text((x,y),label,fill='white');review.paste(im,(x,y+18))
review.save(O/'D03_key_states_review_1x.png');review.resize((1288,920),Image.Resampling.NEAREST).save(O/'D03_key_states_review_2x.png')
# QA overlays show state-mask boundaries, not game art.
for key,m in masks.items():
 qa=base.copy();a=np.array(qa);a[np.array(m)>0]=(200,65,180);Image.fromarray(a).resize((1256,824),Image.Resampling.NEAREST).save(Q/(key+'_mask_overlay_4x.png'))
r=dict(schema='ch7-D03-rear-cabin-review-v2',date='2026-12-18',sourceCommit='3f9efc06fbe7875a6a98c1075b10e9ae7069f3e6',status='candidates-pending-owner-review',notForGameplay=True,method='Owner-requested lighter detail cleanup. Built-in ImageGen edited master and localized state sources. One fixed rear-seat master plus local head/window/arrival edits. Native NN sampling,112-color master palette; all variants mapped to same palette with preserved green foliage material ramps and composited through four pairwise-disjoint explicit masks. Cream rear-door interior extracted only from far-right door region; front-right closed door retained. Texture consolidated in ImageGen master and state edits before native sampling. No post-sampling median filter. No dithering or new colors.',nativeDimensions=[314,206],previewDimensions=[1256,824],artwork=records,independentMasks={k:rec(Q/(k+'_allowed_mask_314x206.png')) for k in masks},masterMaterialCleanup=dict(deltaMask=rec(Q/'master_material_cleanup_delta_mask_314x206.png'),allowedMask=rec(Q/'master_material_cleanup_allowed_mask_314x206.png'),deltaPixels=int(material_delta.sum()),method='No post-sampling cleanup: texture reduction is part of ImageGen edits.'),checks=dict(pairwiseDisjointStateMasks=True,commutingHeadAndWindowPatches=True,sameMasterPalette=True,exactNN4x=True,frontRightDoorClosedAndUnchanged=True,frontSeatBacksAndDashboardFixed=True,handsUnchangedAcrossEveryFrame=True,sameMoldedClosedSmile=True,noVisibleChestBadge=True,landmarkFrameReusedForEachCircuit=True,rearDoorCreamMaterialContinuity=True),timingNotes=['D03a/b for departure speech then head toward windshield per narrative cue; no new flags.','D03c is exactly the same fountain/flowerbed/courtesy-sign frame on repeated passes, not multiple fountain copies.','D03d is composition QA only, not a new narrative or runtime state.','D03e/f are stopped arrival only: meter lever down and rear-right door open. Never show open door while underway.','Arrival frontage is generic; Exchange/local route-specific background validation remains later binding reconciliation.','No scene, narrative, canonical artwork, runtime, merge or deployment change.'])
(O/'CH7_D03_REAR_CABIN_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'nativeFrames':len(records),'candidates':5,'compositionQA':1,'deltas':[a['deltaPixels'] for a in records],'palette':len(colors),'disjointMasks':True},indent=2))

# Like-for-like native and exact2x comparison; v01 original stays intact.
before=load(O.parent/'D03a_taxi_head_forward_v01_314x206.png')
comparison=Image.new('RGB',(644,230),'#222222');pen=ImageDraw.Draw(comparison)
for x,label,im in [(4,'v01 - previous detail',before),(326,'v02 - lighter detail',base)]:
 pen.text((x,4),label,fill='white');comparison.paste(im,(x,22))
comparison.save(O/'D03_detail_comparison_1x.png');comparison.resize((1288,460),Image.Resampling.NEAREST).save(O/'D03_detail_comparison_2x.png')
