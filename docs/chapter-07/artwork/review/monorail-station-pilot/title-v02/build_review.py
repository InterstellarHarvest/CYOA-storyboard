"""Larger code-native E01 title; every pixel outside its plate remains exact."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/monorail-station-pilot/title-v02');P=O.parent;O.mkdir(exist_ok=True)
f={'T':['1111','0110','0110','0110','0110','0110','0110'],'H':['1001','1001','1001','1111','1001','1001','1001'],'E':['1111','1000','1000','1110','1000','1000','1111'],'M':['1001','1111','1111','1001','1001','1001','1001'],'O':['0110','1001','1001','1001','1001','1001','0110'],'N':['1001','1101','1101','1011','1011','1001','1001'],'R':['1110','1001','1001','1110','1010','1001','1001'],'A':['0110','1001','1001','1111','1001','1001','1001'],'I':['1111','0110','0110','0110','0110','0110','1111'],'L':['1000','1000','1000','1000','1000','1000','1111'],'F':['1111','1000','1000','1110','1000','1000','1000'],'W':['1001','1001','1001','1001','1001','1111','0110'],' ':['0000']*7}
(O/'font4x7.json').write_text(json.dumps(f,indent=2)+'\n')
before=Image.open(P/'E01_monorail_station_v01_314x206.png').convert('RGB');im=before.copy();d=ImageDraw.Draw(im)
colors=np.unique(np.array(im).reshape(-1,3),axis=0).astype(int)
def color(c):return tuple(int(v) for v in colors[((colors-np.array(c))**2).sum(1).argmin()])
plate=(106,79,226,87);d.rectangle(plate,fill=color((244,226,190)))
title='THE MONORAIL OF TOMORROW';x=166-(len(title)*5-1)//2
for c in title:
 for yy,row in enumerate(f[c]):
  for xx,v in enumerate(row):
   if v=='1':d.point((x+xx,80+yy),fill=color((21,78,74)))
 x+=5
assert x-2<=plate[2]
allowed=Image.new('L',im.size);ImageDraw.Draw(allowed).rectangle(plate,fill=255)
delta=np.any(np.array(before)!=np.array(im),axis=2);assert not np.any(delta&~(np.array(allowed)>0))
assert set(map(tuple,np.array(im).reshape(-1,3)))<=set(map(tuple,colors))
allowed.save(O/'title_allowed_mask_314x206.png');Image.fromarray(delta.astype('uint8')*255).save(O/'title_delta_mask_314x206.png')
n=O/'E01_monorail_station_v02_larger_title_314x206.png';v=O/'E01_monorail_station_v02_larger_title_4x.png';im.save(n);im.resize((1256,824),Image.Resampling.NEAREST).save(v)
assert np.array_equal(np.array(Image.open(v)),np.array(im).repeat(4,0).repeat(4,1))
comparison=Image.new('RGB',(644,230),'#222222');pen=ImageDraw.Draw(comparison)
for x,label,img in [(4,'v01 - previous title',before),(326,'v02 - larger title',im)]:pen.text((x,4),label,fill='white');comparison.paste(img,(x,22))
comparison.save(O/'E01_title_comparison_1x.png');comparison.resize((1288,460),Image.Resampling.NEAREST).save(O/'E01_title_comparison_2x.png')
review=Image.new('RGB',(644,230),'#222222');pen=ImageDraw.Draw(review)
for x,label,img in [(4,'E01 - larger title',im),(326,'E02 - unchanged booth',Image.open(P/'E02_monorail_booth_v01_314x206.png'))]:pen.text((x,4),label,fill='white');review.paste(img,(x,22))
review.save(O/'E01_E02_current_review_1x.png');review.resize((1288,460),Image.Resampling.NEAREST).save(O/'E01_E02_current_review_2x.png')
def rec(p):return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
r=dict(schema='ch7-E01-larger-title-v2',date='2026-12-18',sourceCommit='17043412b315e04fc4ea714549be3c277ec8b599',status='candidate-pending-owner-review',notForGameplay=True,ownerRequest='can we make the monorail of tomorrow sign text larger?',native=rec(n),preview=rec(v),nativeDimensions=[314,206],previewDimensions=[1256,824],lettering='THE MONORAIL OF TOMORROW',oldGlyph=[3,5],newGlyph=[4,7],glyphHeightIncreasePercent=40,plate=list(plate),allowedMask=rec(O/'title_allowed_mask_314x206.png'),deltaMask=rec(O/'title_delta_mask_314x206.png'),deltaPixels=int(delta.sum()),method='Revised editable native bitmap typography, not regenerated scenery. Wider4x7 condensed native glyphs replace3x5; native palette unchanged, exactNN4x.',checks=dict(exactOutsideTitlePlate=True,exactNN4x=True,noNewColors=True,boothImageUnchanged=True,fullTitleWordingPreserved=True),notes=['Full native title height grows5 to7 pixels,20 to28 at4x, with wider glyphs.','Entire original title and both slogans retained; staircase, rails, carriage and booth untouched outside local plate.','Original E01 v01 remains preserved; E02 v01 remains current unchanged; no canonical/runtime/narrative/activation/merge/deploy.'])
(O/'CH7_E01_TITLE_REVISION_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(dict(deltaPixels=int(delta.sum()),glyphHeight='5 -> 7 native pixels',exact4x=True,unchangedOutsidePlate=True)))
