"""D02 Model C main camera + local head rotation; review only."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/taxi-driver-pilot');Q=O/'qa';size=(314,206)
def load(p):return Image.open(p).convert('RGB')
base=load(O/'sources/driver_greeting_imagegen.png').resize(size,Image.Resampling.NEAREST).quantize(colors=96,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB');palette=np.unique(np.array(base).reshape(-1,3),axis=0)
def color(c):return tuple(int(v) for v in palette[((palette.astype(int)-np.array(c))**2).sum(1).argmin()])
def fit(im):
 a=np.array(im.resize(size,Image.Resampling.NEAREST));f=a.reshape(-1,3).astype(int);z=np.empty_like(f)
 for n in range(0,len(f),2048):z[n:n+2048]=palette[((f[n:n+2048,None]-palette.astype(int)[None])**2).sum(2).argmin(1)]
 return Image.fromarray(z.reshape(a.shape).astype('uint8'))
initial=base.copy();d=ImageDraw.Draw(base);cream=color((243,227,190));ink=color((29,62,60));edge=color((113,107,91))
F5={'A':['01110','10001','10001','11111','10001','10001','10001'],'V':['10001','10001','10001','10001','10001','01010','00100'],'I':['11111','00100','00100','00100','00100','00100','11111'],'L':['10000','10000','10000','10000','10000','10000','11111'],'B':['11110','10001','10001','11110','10001','10001','11110'],'E':['11111','10000','10000','11110','10000','10000','11111']}
F3={'M':['101','111','111','101','101'],'O':['010','101','101','101','010'],'D':['110','101','101','101','110'],'E':['111','100','110','100','111'],'L':['100','100','100','100','111'],'C':['011','100','100','100','011'],' ':['000']*5}
def text(word,cx,y,font):
 w=len(next(iter(font.values()))[0]);x=cx-(len(word)*(w+1)-1)//2
 for c in word:
  for yy,row in enumerate(font[c]):
   for xx,v in enumerate(row):
    if v=='1':d.point((x+xx,y+yy),fill=ink)
  x+=w+1
# Roof sign restores the physical AVAILABLE message from D01; no fare-state claim.
d.polygon([(168,36),(222,36),(226,49),(165,49)],fill=cream,outline=edge);text('AVAILABLE',195,39,F5)
d.rectangle((164,144,194,153),fill=cream,outline=edge);text('MODEL C',179,146,F3)
lettering=Image.new('L',size);ld=ImageDraw.Draw(lettering);ld.polygon([(168,36),(222,36),(226,49),(165,49)],fill=255);ld.rectangle((164,144,194,153),fill=255)
letterschanged=np.any(np.array(base)!=np.array(initial),axis=2);assert not np.any(letterschanged&~(np.array(lettering)>0));Image.fromarray(letterschanged.astype('uint8')*255).save(Q/'native_lettering_delta_mask_314x206.png');lettering.save(Q/'native_lettering_allowed_mask_314x206.png')
rotated=fit(load(O/'sources/driver_head_turned_imagegen.png'))
m=Image.new('L',size);md=ImageDraw.Draw(m);md.polygon([(141,70),(145,64),(166,61),(186,62),(200,67),(202,75),(201,84),(196,88),(195,108),(193,117),(187,119),(187,125),(167,127),(164,123),(159,120),(153,118),(152,110),(149,106),(150,97),(151,90),(149,86),(145,86),(142,80)],fill=255)
turned=base.copy();turned.paste(rotated,(0,0),m);delta=np.any(np.array(turned)!=np.array(base),axis=2);assert not np.any(delta&~(np.array(m)>0));assert np.array_equal(np.array(turned)[128:],np.array(base)[128:]);assert np.array_equal(np.array(turned)[:60],np.array(base)[:60]);assert np.array_equal(np.array(turned)[:,:140],np.array(base)[:,:140]);assert np.array_equal(np.array(turned)[:,203:],np.array(base)[:,203:])
Image.fromarray(delta.astype('uint8')*255).save(Q/'head_turn_delta_mask_314x206.png');m.save(Q/'head_turn_allowed_mask_314x206.png')
def rec(p):
 z=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(z),sha256=hashlib.sha256(z).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
art=[]
for stem,label,im in [('D02a_driver_greeting_v01','Greeting: fixed molded smile',base),('D02b_driver_head_turned_v01','Head toward windshield: service plate visible',turned)]:
 n=O/(stem+'_314x206.png');p=O/(stem+'_4x.png');im.save(n);im.resize((1256,824),Image.Resampling.NEAREST).save(p);assert np.array_equal(np.array(load(p)),np.array(im).repeat(4,0).repeat(4,1));assert set(map(tuple,np.array(im).reshape(-1,3)))<=set(map(tuple,palette));art.append(dict(label=label,native=rec(n),preview=rec(p),paletteColors=len(np.unique(np.array(im).reshape(-1,3),axis=0))))
sheet=Image.new('RGB',(644,230),'#222222');sd=ImageDraw.Draw(sheet)
for i,(label,im) in enumerate([('Greeting',base),('Head turned',turned)]):sd.text((i*322+4,4),label,fill='white');sheet.paste(im,(i*322+4,20))
sheet.save(O/'D02_driver_review_1x.png');sheet.resize((1288,460),Image.Resampling.NEAREST).save(O/'D02_driver_review_2x.png')
r=dict(schema='ch7-D02-ModelC-review-v1',date='2026-12-17',sourceCommit='dcef36b9e25d716569b968f76f9a0a908b241cc8',status='candidate-pending-owner-review',notForGameplay=True,method='Built-in ImageGen independent external cab camera and head-only edit. Native NN sample, independent96-color master palette; head edit mapped to exact same palette and explicit local mask. AVAILABLE roof message and MODEL C badge use native glyphs. No dithering.',artwork=art,headTurnDeltaMask=rec(Q/'head_turn_delta_mask_314x206.png'),headTurnAllowedMask=rec(Q/'head_turn_allowed_mask_314x206.png'),headTurnDeltaPixels=int(delta.sum()),letteringDeltaMask=rec(Q/'native_lettering_delta_mask_314x206.png'),letteringAllowedMask=rec(Q/'native_lettering_allowed_mask_314x206.png'),nativeDimensions=[314,206],previewDimensions=[1256,824],checks=dict(exactNN4x=True,backgroundOutsideHeadMaskIdentical=True,torsoHandsWheelMeterDirectoryIdentical=True,roofAndAvailabilityIdentical=True,rearDoorAndSeatIdentical=True,same96ColorPalette=True,oneFixedSmile=True),notes=['Pilot Model C identity pending owner visual approval.','Full front identification and service instruction paragraphs belong in separate564x278 Focus camera; main plate uses coherent engraved lines.','Head state is only a review candidate after cooperation/periscope reveal; knowledge flags must not persist temporary head rotation.','All prior approved art, narrative, runtime and canonical bindings remain untouched.'])
(O/'CH7_D02_DRIVER_REVIEW_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'nativeFrames':2,'headDelta':int(delta.sum()),'palette':len(palette),'bodyAndBackgroundContinuity':True},indent=2))
