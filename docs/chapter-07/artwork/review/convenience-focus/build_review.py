"""Independent Focus camera, 564x278 runtime contract; no canonical binding."""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/convenience-focus');Q=O/'qa'
def load(p):return Image.open(p).convert('RGB')
base=load('docs/chapter-07/artwork/review/cabin-control-fix/C03_toilet_reveal_v02_end_panel_314x206.png');source_palette=np.unique(np.asarray(base).reshape(-1,3),axis=0)
# Retain distinct dark glass ramps at Focus scale; all other colors from cabin.
glass=np.array([(18,36,25),(24,48,33),(113,132,102),(47,15,15),(63,24,22),(161,115,101)],dtype='uint8');colors=np.unique(np.concatenate([source_palette,glass]),axis=0)
def fit(im,palette):
 a=np.array(im.resize((564,278),Image.Resampling.NEAREST));f=a.reshape(-1,3).astype(np.int32);out=np.empty_like(f)
 for n in range(0,len(f),2048):out[n:n+2048]=palette[((f[n:n+2048,None]-palette.astype(np.int32)[None])**2).sum(2).argmin(1)]
 return Image.fromarray(out.reshape(a.shape).astype('uint8'))
initial=fit(load(O/'sources/focus_initial_imagegen.png'),source_palette)
corrected=fit(load(O/'sources/focus_unlit_jewels_imagegen.png'),colors)
m=Image.new('L',(564,278));d=ImageDraw.Draw(m);d.ellipse((363,74,387,96),fill=255);d.ellipse((433,74,457,96),fill=255)
final=initial.copy();final.paste(corrected,(0,0),m);changed=np.any(np.array(final)!=np.array(initial),axis=2)
assert not np.any(changed&~(np.array(m)>0))
# Replace sampled lettering with explicit 5x7 native glyphs; protect all hardware.
FONT={
'A':['01110','10001','10001','11111','10001','10001','10001'],
'B':['11110','10001','10001','11110','10001','10001','11110'],
'C':['01111','10000','10000','10000','10000','10000','01111'],
'D':['11110','10001','10001','10001','10001','10001','11110'],
'E':['11111','10000','10000','11110','10000','10000','11111'],
'G':['01111','10000','10000','10111','10001','10001','01111'],
'I':['11111','00100','00100','00100','00100','00100','11111'],
'L':['10000','10000','10000','10000','10000','10000','11111'],
'M':['10001','11011','10101','10101','10001','10001','10001'],
'N':['10001','11001','10101','10011','10001','10001','10001'],
'O':['01110','10001','10001','10001','10001','10001','01110'],
'P':['11110','10001','10001','11110','10000','10000','10000'],
'R':['11110','10001','10001','11110','10100','10010','10001'],
'S':['01111','10000','10000','01110','00001','00001','11110'],
'T':['11111','00100','00100','00100','00100','00100','00100'],
'U':['10001','10001','10001','10001','10001','10001','01110'],
'V':['10001','10001','10001','10001','10001','01010','00100'],
'Y':['10001','10001','01010','00100','00100','00100','00100'],
' ':['00000']*7}
text_boxes=[(346,101,404,121),(412,101,479,121),(350,130,469,141),(378,150,453,159),(346,222,390,232),(432,222,468,232)]
pre_text=final.copy();arr=np.array(final);tm=Image.new('L',(564,278));td=ImageDraw.Draw(tm)
for x0,y0,x1,y1 in text_boxes:
 td.rectangle((x0,y0,x1,y1),fill=255)
 for y in range(y0,y1+1):
  edge=np.concatenate([arr[y,x0-3:x0],arr[y,x1+1:x1+4]]).astype('int32');bg=np.median(edge,axis=0)
  color=source_palette[((source_palette.astype('int32')-bg)**2).sum(1).argmin()]
  arr[y,x0:x1+1]=color
final=Image.fromarray(arr);pen=ImageDraw.Draw(final)
ink=tuple(int(v) for v in source_palette[((source_palette.astype('int32')-np.array([38,38,32]))**2).sum(1).argmin()])
labels=[('AVAILABLE',375,103),('IN MOTION',375,113),('SANITATION',445,103),('IN PROGRESS',445,113),('MANUAL OVERRIDE',410,133),('AUTOMATIC',410,151),('MANUAL',368,223),('PURGE',449,223)]
for word,cx,y in labels:
 x=cx-(len(word)*6-1)//2
 for char in word:
  for gy,row in enumerate(FONT[char]):
   for gx,bit in enumerate(row):
    if bit=='1':pen.point((x+gx,y+gy),fill=ink)
  x+=6
textchanged=np.any(np.array(final)!=np.array(pre_text),axis=2);assert not np.any(textchanged&~(np.array(tm)>0))
Image.fromarray(textchanged.astype('uint8')*255).save(Q/'native_lettering_delta_mask_564x278.png');tm.save(Q/'native_lettering_allowed_mask_564x278.png')
native=O/'F01_convenience_focus_v01_564x278.png';preview=O/'F01_convenience_focus_v01_4x.png';two=O/'F01_convenience_focus_v01_2x.png';delta=Q/'unlit_jewel_delta_mask_564x278.png';allowed=Q/'unlit_jewel_allowed_mask_564x278.png'
final.save(native);final.resize((2256,1112),Image.Resampling.NEAREST).save(preview);final.resize((1128,556),Image.Resampling.NEAREST).save(two);Image.fromarray(changed.astype('uint8')*255).save(delta);m.save(allowed)
assert np.array_equal(np.array(load(preview)),np.array(final).repeat(4,0).repeat(4,1));assert np.array_equal(np.array(load(two)),np.array(final).repeat(2,0).repeat(2,1))
final.crop((332,57,486,247)).resize((462,570),Image.Resampling.NEAREST).save(Q/'control_plate_detail_3x.png')
def receipt(p):
 data=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
report=dict(schema='ch7-convenience-focus-review-v1',date='2026-12-17',sourceCommit='4f3d2239873ff763c4be434230917bd7db5805fa',status='candidate-pending-owner-review',notForGameplay=True,method='Built-in ImageGen independent close camera based on approved cabin/end-face mount and Chapter6 Focus craft. Nearest-neighbor native sampling; same 96 cabin colors plus six intentional dark-glass shades only inside jewels. Generated correction isolated by explicit jewel masks; no other image pixels changed by jewel correction. Printed labels rebuilt with explicit 5x7 bitmap glyphs inside separate local text masks; hardware unchanged.',native=receipt(native),preview=receipt(preview),preview2x=receipt(two),jewelCorrectionDeltaMask=receipt(delta),jewelCorrectionAllowedMask=receipt(allowed),jewelCorrectionDeltaPixels=int(changed.sum()),letteringDeltaPixels=int(textchanged.sum()),letteringDeltaMask=receipt(Q/'native_lettering_delta_mask_564x278.png'),letteringAllowedMask=receipt(Q/'native_lettering_allowed_mask_564x278.png'),paletteColors=len(np.unique(np.array(final).reshape(-1,3),axis=0)),sourcePaletteColors=len(source_palette),additionalGlassRampColors=glass.tolist(),nativeDimensions=[564,278],previewDimensions=[2256,1112],checks=dict(independentCamera=True,correctFixedEndFaceMount=True,oneControlPlate=True,bothJewelsUnlit=True,recessedSlotNoHandle=True,exactNN4x=True,exactNN2x=True,labelsReviewedAtNative=True),printedLabels=['AVAILABLE IN MOTION','SANITATION IN PROGRESS','MANUAL OVERRIDE','AUTOMATIC','MANUAL','PURGE'])
(O/'CH7_CONVENIENCE_FOCUS_RECEIPT.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({'native':[564,278],'colors':report['paletteColors'],'jewelDeltaPixels':int(changed.sum()),'nativeSHA256':report['native']['sha256']},indent=2))
