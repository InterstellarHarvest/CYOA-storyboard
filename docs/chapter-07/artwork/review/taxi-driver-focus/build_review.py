"""Two independent Model C Focus cameras, exact narrative lettering; review only."""
from pathlib import Path
import json,hashlib,subprocess,re
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/taxi-driver-focus');Q=O/'qa';size=(564,278);font=json.loads((O/'font5x7.json').read_text())
raws=[Image.open(O/'sources'/p).convert('RGB').resize(size,Image.Resampling.NEAREST) for p in ['front_identification_imagegen.png','rear_service_plate_imagegen.png']]
samples=Image.new('RGB',(1128,278));samples.paste(raws[0],(0,0));samples.paste(raws[1],(564,0));pim=samples.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB');colors=np.unique(np.array(pim).reshape(-1,3),axis=0)
def closest(c):return colors[((colors.astype(int)-np.array(c))**2).sum(1).argmin()]
def fit(im):
 a=np.array(im);f=a.reshape(-1,3).astype(int);z=np.empty_like(f)
 for n in range(0,len(f),2048):z[n:n+2048]=colors[((f[n:n+2048,None]-colors.astype(int)[None])**2).sum(2).argmin(1)]
 return Image.fromarray(z.reshape(a.shape).astype('uint8'))
front_lines=['MUNICIPAL AUTOMATIC','TRANSPORTATION','COURTESY DRIVER / MODEL C','PERSONALITY FACTORY','INSTALLED']
rear_lines=['SERVICE INSTRUCTIONS','DO NOT ADJUST PERSONALITY','DO NOT LUBRICATE SMILE','IN THE EVENT OF','NAVIGATIONAL ERROR,','REQUEST A RETURN TO THE','LAST RECOGNIZED LOCATION.']
narrative=Path('tools/storyboard/ch7-assembly/taxi.mjs').read_text()
canon_front=re.search(r"add\(inspect,[^\n]*,\['([^']+)'",narrative).group(1).replace('\\n','\n')
canon_rear=re.search(r"add\('ch7_taxi_neck_plate',[^\n]*,\['([^']+)'",narrative).group(1).replace('\\n','\n')
def norm(s):return ' '.join(s.split())
assert norm(' '.join(front_lines))==norm(canon_front)
assert norm(' '.join(rear_lines))==norm(canon_rear)
def rec(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
records=[];renders=[]
configs=[('F02a_ModelC_identification_v01','Front identification',front_lines,384,[189,199,209,219,229],(305,188,463,236),[(296,185,307,197),(457,185,469,197),(294,226,306,237),(457,225,469,237)]),('F02b_ModelC_service_instructions_v01','Rear service instructions',rear_lines,348,[62,86,102,120,135,150,165],(267,57,425,176),[(262,51,274,63),(419,55,431,67),(260,173,272,186),(420,173,433,185)])]
for source,(stem,label,lines,cx,ys,box,holes) in zip(raws,configs):
 before=fit(source);a=np.array(before);mask=Image.new('L',size);md=ImageDraw.Draw(mask);md.rectangle(box,fill=255)
 for h in holes:md.ellipse(h,fill=0)
 allowed=np.array(mask)>0
 # Clear sampled lettering inside printed field, keep every hardware pixel outside.
 for y in range(box[1],box[3]+1):
  row=np.array(before)[y,allowed[y]].astype(int);bright=row[row.mean(1)>120]
  if len(bright):a[y,allowed[y]]=closest(np.median(bright,axis=0))
 im=Image.fromarray(a);pen=ImageDraw.Draw(im);ink=tuple(int(v) for v in closest((24,47,44)))
 for word,y in zip(lines,ys):
  x=cx-(len(word)*6-1)//2
  for char in word:
   assert char in font,char
   for yy,row in enumerate(font[char]):
    for xx,bit in enumerate(row):
     if bit=='1':assert allowed[y+yy,x+xx],(stem,char,x+xx,y+yy);pen.point((x+xx,y+yy),fill=ink)
   x+=6
 if label=='Rear service instructions':pen.line((277,77,420,77),fill=ink,width=1)
 changed=np.any(np.array(im)!=np.array(before),axis=2);assert not np.any(changed&~allowed);assert set(map(tuple,np.array(im).reshape(-1,3)))<=set(map(tuple,colors))
 native=O/(stem+'_564x278.png');preview=O/(stem+'_4x.png');two=O/(stem+'_2x.png');delta=Q/(stem+'_lettering_delta_mask_564x278.png');am=Q/(stem+'_lettering_allowed_mask_564x278.png')
 im.save(native);im.resize((2256,1112),Image.Resampling.NEAREST).save(preview);im.resize((1128,556),Image.Resampling.NEAREST).save(two);Image.fromarray(changed.astype('uint8')*255).save(delta);mask.save(am)
 for p,z in [(preview,4),(two,2)]:assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(z,0).repeat(z,1))
 records.append(dict(label=label,native=rec(native),preview=rec(preview),preview2x=rec(two),letteringDeltaMask=rec(delta),letteringAllowedMask=rec(am),letteringDeltaPixels=int(changed.sum()),printedLines=lines,paletteColors=len(np.unique(np.array(im).reshape(-1,3),axis=0)),exactNarrativeWords=True,hardwareUnchangedOutsideTextMask=True));renders.append((label,im))
# Owner revision: chest label must remain a small MODEL C name badge.
held_front=records[0].copy();held_front['status']='superseded-by-owner-feedback';held_front['ownerFeedback']='label too large on npc chest.'
parent=renders[0][1];corrected=fit(Image.open(O/'sources/front_small_badge_imagegen.png').convert('RGB').resize(size,Image.Resampling.NEAREST));small=parent.copy()
badge_mask=Image.new('L',size);bd=ImageDraw.Draw(badge_mask);bd.polygon([(294,181),(470,181),(475,188),(475,236),(469,241),(285,241),(285,220),(291,220),(291,189)],fill=255);small.paste(corrected,(0,0),badge_mask)
# Keep only the identifier readable; full identification remains narrative text.
text_mask=Image.new('L',size);td=ImageDraw.Draw(text_mask);td.rectangle((296,225,340,234),fill=255);arr=np.array(small)
for y in range(225,235):
 row=arr[y,296:341].astype(int);bright=row[row.mean(1)>120]
 if len(bright):arr[y,296:341]=closest(np.median(bright,axis=0))
small=Image.fromarray(arr);sd=ImageDraw.Draw(small);ink=tuple(int(v) for v in closest((24,47,44)));x=318-(len('MODEL C')*6-1)//2
for char in 'MODEL C':
 for yy,row in enumerate(font[char]):
  for xx,bit in enumerate(row):
   if bit=='1':assert np.array(text_mask)[226+yy,x+xx]>0;sd.point((x+xx,226+yy),fill=ink)
 x+=6
assert norm('MODEL C') in norm(canon_front)
badge_delta=np.any(np.array(small)!=np.array(parent),axis=2);assert not np.any(badge_delta&~(np.array(badge_mask)>0));assert np.array_equal(np.array(small)[:180],np.array(parent)[:180]);assert np.array_equal(np.array(small)[:,:280],np.array(parent)[:,:280]);assert np.array_equal(np.array(small)[:,476:],np.array(parent)[:,476:])
n=O/'F02a_ModelC_identification_v02_small_badge_564x278.png';pr=O/'F02a_ModelC_identification_v02_small_badge_4x.png';two=O/'F02a_ModelC_identification_v02_small_badge_2x.png';dm=Q/'front_small_badge_delta_mask_564x278.png';am=Q/'front_small_badge_allowed_mask_564x278.png'
small.save(n);small.resize((2256,1112),Image.Resampling.NEAREST).save(pr);small.resize((1128,556),Image.Resampling.NEAREST).save(two);Image.fromarray(badge_delta.astype('uint8')*255).save(dm);badge_mask.save(am)
for p,z in [(pr,4),(two,2)]:assert np.array_equal(np.array(Image.open(p)),np.array(small).repeat(z,0).repeat(z,1))
revised=dict(label='Front identification: corrected small MODEL C badge',native=rec(n),preview=rec(pr),preview2x=rec(two),correctionDeltaMask=rec(dm),correctionAllowedMask=rec(am),correctionDeltaPixels=int(badge_delta.sum()),deltaParent=held_front['native']['path'],printedLines=['MODEL C'],paletteColors=len(np.unique(np.array(small).reshape(-1,3),axis=0)),printedWordsAreCanonical=True,fullIdentificationInUnchangedNarrative=True,unchangedOutsideBadgeMask=True,ownerFeedback='label too large on npc chest.')
records[0]=revised;renders[0]=('Front: small badge revision',small)
sheet=Image.new('RGB',(564,600),'#222222');d=ImageDraw.Draw(sheet)
for i,(label,im) in enumerate(renders):d.text((4,i*300+3),label,fill='white');sheet.paste(im,(0,i*300+19))
sheet.save(O/'F02_ModelC_inspection_review_1x.png')
r=dict(schema='ch7-ModelC-driver-focus-review-v1',date='2026-12-18',sourceCommit='f5fb235e51057087c926609d8d8e88192c638c37',status='candidate-pending-owner-review',notForGameplay=True,artwork=records,heldCandidates=[held_front],ownerFeedback=dict(message='label too large on npc chest.',date='2026-12-18',action='Restored small name-badge proportions and MODEL C identifier only; full identification stays in unchanged narrative.'),nativeDimensions=[564,278],previewDimensions=[2256,1112],method='Built-in ImageGen independent front/rear inspection cameras using D02/P05 identity references. NN native sampling and shared adaptive128-color material palette; no dithering. Exact5x7 native lettering, separate protected text masks. Owner chest-badge correction supplied by ImageGen and local source-palette composite; full identification is retained in narrative rather than enlarged on uniform. Original oversized candidate retained as superseded. Separate protected text masks and source-palette field cleanup. Existing source geometry outside printed fields unchanged by lettering.',sharedPaletteColors=len(colors),checks=dict(opaqueRGB=True,exactNN2x=True,exactNN4x=True,allPrintedWordsCanonical=True,rearInstructionsMatchNarrativeExactly=True,frontIdentifierInNarrative=True,fullFrontIdentificationPreservedInNarrative=True,sameModelCIdentity=True,independentCameras=True,noCanonicalBinding=True),narrativeSource='tools/storyboard/ch7-assembly/taxi.mjs',canonicalFront=canon_front,canonicalRear=canon_rear,proposedTiming=dict(front=['ch7_taxi_inspect'],rear=['ch7_taxi_neck_plate'],rearPreconditions=['ch7_taxi_neck_straight','ch7_taxi_neck_periscope'],note='Review proposal only. Do not expose service instructions during head-tracking before cooperation/periscope, or persist from knowledge flag. Actual Focus/main predicates/cues require binding reconciliation.'))
(O/'CH7_MODELC_DRIVER_FOCUS_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'frames':2,'native':size,'sharedColors':len(colors),'rearTextExact':True,'frontIdentifier':'MODEL C','colors':[a['paletteColors'] for a in records]},indent=2))
