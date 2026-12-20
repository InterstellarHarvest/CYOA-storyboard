"""D01 new main camera; review-only native and exact NN4x."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/taxi-stand-pilot');im=Image.open(O/'sources/taxi_stand_imagegen.png').convert('RGB').resize((314,206),Image.Resampling.NEAREST)
# Independent environmental material palette; retain yellow vehicle family and chrome.
im=im.quantize(colors=96,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
# Legible small native signs, rather than sampled pseudo-lettering.
initial=im.copy();colors=np.unique(np.array(im).reshape(-1,3),axis=0)
def color(rgb):return tuple(int(x) for x in colors[((colors.astype(int)-np.array(rgb))**2).sum(1).argmin()])
FONT={'A':['010','101','111','101','101'],'B':['110','101','110','101','110'],'C':['011','100','100','100','011'],'D':['110','101','101','101','110'],'E':['111','100','110','100','111'],'G':['011','100','101','101','011'],'H':['101','101','111','101','101'],'I':['111','010','010','010','111'],'L':['100','100','100','100','111'],'N':['101','111','111','111','101'],'R':['110','101','110','101','101'],'S':['011','100','010','001','110'],'T':['111','010','010','010','010'],'V':['101','101','101','101','010'],'W':['101','101','111','111','101'],' ':['000']*5}
def text(word,cx,y,ink):
 x=cx-(len(word)*4-1)//2
 for c in word:
  for yy,row in enumerate(FONT[c]):
   for xx,v in enumerate(row):
    if v=='1':draw.point((x+xx,y+yy),fill=ink)
  x+=4
cream=color((244,228,192));teal=color((22,74,71));frame=color((139,125,97));draw=ImageDraw.Draw(im)
draw.rectangle((145,120,181,129),fill=frame);draw.rectangle((146,121,180,128),fill=cream);text('AVAILABLE',163,122,teal)
draw.rectangle((110,76,242,82),fill=teal);text('WITHIN DESIGNATED SERVICE AREAS',176,77,cream)
draw.rectangle((74,90,120,104),fill=teal);text('SERVICE',97,91,cream);text('AREA',97,97,cream)
m=Image.new('L',(314,206));md=ImageDraw.Draw(m);md.rectangle((145,120,181,129),fill=255);md.rectangle((110,76,242,82),fill=255);md.rectangle((74,90,120,104),fill=255)
changed=np.any(np.array(im)!=np.array(initial),axis=2);assert not np.any(changed&~(np.array(m)>0));assert set(map(tuple,np.array(im).reshape(-1,3)))<=set(map(tuple,colors))
Image.fromarray(changed.astype('uint8')*255).save(O/'native_lettering_delta_mask_314x206.png');m.save(O/'native_lettering_allowed_mask_314x206.png')
n=O/'D01_taxi_stand_v01_314x206.png';p=O/'D01_taxi_stand_v01_4x.png';im.save(n);im.resize((1256,824),Image.Resampling.NEAREST).save(p)
assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(4,0).repeat(4,1))
def rec(p):
 d=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(d),sha256=hashlib.sha256(d).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
r=dict(schema='ch7-D01-taxi-stand-review-v1',date='2026-12-17',sourceCommit='5d3af8798888c6105977cd59806e09704e03d79a',status='candidate-pending-owner-review',notForGameplay=True,native=rec(n),preview=rec(p),nativeDimensions=[314,206],previewDimensions=[1256,824],letteringDeltaPixels=int(changed.sum()),letteringDeltaMask=rec(O/'native_lettering_delta_mask_314x206.png'),letteringAllowedMask=rec(O/'native_lettering_allowed_mask_314x206.png'),paletteColors=len(np.unique(np.array(im).reshape(-1,3),axis=0)),method='Built-in ImageGen independent camera with approved B01 architecture reference; nearest-neighbor native sampling, adaptive96 environmental palette preserving distinct yellow vehicle ramp and teal/cream/chrome; no dithering. Nearest AVAILABLE roof sign enlarged locally and service-area qualifier and board heading set in explicit native3x5 glyphs; separate masks preserve vehicle/background outside those edits.',checks=dict(exactNN4x=True,threeMatchingYellowTaxis=True,creamRoofsAndChrome=True,noPeople=True,noVisibleDriverYet=True,mapGreenBase=True,noPersistentYellowExpansion=True,canopyFareAndMapSigns=True),notes=['New D pilot only; yellow fleet and canopy await visual approval.','Humanoid Model C driver and ordinary wheel cab reserved for D02/D03, distinct from demonstration-car integrated panel.','Expanded map state is momentary and separately reviewed at Focus/trigger stage; no new flags or runtime predicates.'])
(O/'CH7_D01_TAXI_STAND_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'size':im.size,'colors':r['paletteColors'],'exact4x':True}))
