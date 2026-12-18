"""E01/E02 independent native cameras; one exact E02 image reused before/after ride."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/monorail-station-pilot');Q=O/'qa';SIZE=(314,206)
font=json.loads((O/'font5x7.json').read_text())
small={'A':['010','101','111','101','101'],'B':['110','101','110','101','110'],'C':['011','100','100','100','011'],'D':['110','101','101','101','110'],'E':['111','100','110','100','111'],'F':['111','100','110','100','100'],'G':['011','100','101','101','011'],'H':['101','101','111','101','101'],'I':['111','010','010','010','111'],'L':['100','100','100','100','111'],'M':['101','111','111','101','101'],'N':['101','111','111','111','101'],'O':['010','101','101','101','010'],'P':['110','101','110','100','100'],'R':['110','101','110','101','101'],'S':['011','100','010','001','110'],'T':['111','010','010','010','010'],'U':['101','101','101','101','111'],'V':['101','101','101','101','010'],'W':['101','101','111','111','101'],'X':['101','101','010','101','101'],'Y':['101','101','010','010','010'],'.':['000','000','000','000','010'],' ':['000']*5}
(O/'font3x5.json').write_text(json.dumps(small,indent=2)+'\n')
def drawtext(im,word,cx,y,color,tiny=False):
 d=ImageDraw.Draw(im);f=small if tiny else font;pitch=4 if tiny else 6;x=cx-(len(word)*pitch-1)//2
 for c in word:
  for yy,row in enumerate(f[c]):
   for xx,v in enumerate(row):
    if v=='1':d.point((x+xx,y+yy),fill=color)
  x+=pitch
def quant(im,n):return im.quantize(colors=n,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
def load(name):return Image.open(O/'sources'/name).convert('RGB').resize(SIZE,Image.Resampling.NEAREST)
def rec(p):return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def mask(boxes):
 m=Image.new('L',SIZE);d=ImageDraw.Draw(m)
 for b in boxes:d.rectangle(b,fill=255)
 return m
def nativecolor(im,rgb):
 colors=np.unique(np.array(im).reshape(-1,3),axis=0).astype(int);return tuple(int(x) for x in colors[((colors-np.array(rgb))**2).sum(1).argmin()])

exterior=quant(load('station_exterior_imagegen.png'),80)
src=load('attendant_booth_imagegen.png');booth=quant(src,72)
# Independent small NPC ramp: no global material palette flattening of skin/hair/uniform.
for box,n in [((93,94,133,145),24),((134,119,175,146),16)]:booth.paste(quant(src.crop(box),n),box[:2])
# Keep the tiny semantic colored index marks and GREEN button instead of averaging them into teal.
# Match explicit small material ramps only where corresponding saturated source pixels occur.
before_controls=booth.copy();pixels=np.array(booth);original=np.array(src).astype(int);material_mask=np.zeros((206,314),dtype=bool)
families=[('city-blue',(140,120,147,126),[(18,98,169),(44,145,216)]),('residential-yellow',(146,119,152,125),[(219,160,32),(248,198,50)]),('exchange-orange',(152,120,158,126),[(199,77,24),(235,123,34)]),('riverside-violet',(157,121,165,127),[(92,55,125),(137,84,166)]),('departure-green',(161,128,171,137),[(30,82,41),(48,123,49),(81,177,54),(125,204,79)])]
for family,(x0,y0,x1,y1),ramp in families:
 for y in range(y0,y1+1):
  for x in range(x0,x1+1):
   c=original[y,x];r,g,b=c
   saturated=c.max()-c.min()>65
   match={'city-blue':b>g+35 and b>r+70,'residential-yellow':r>b+90 and g>b+70 and abs(r-g)<100,'exchange-orange':r>g+70 and g>b+25,'riverside-violet':b>g+35 and r>g+20,'departure-green':g>r+40 and g>b+50}[family]
   if saturated and match:
    colors=np.array(ramp);pixels[y,x]=colors[((colors-c)**2).sum(1).argmin()];material_mask[y,x]=True
booth=Image.fromarray(pixels.astype('uint8'));diff=np.any(np.array(booth)!=np.array(before_controls),axis=2);assert not np.any(diff&~material_mask)
Image.fromarray(material_mask.astype('uint8')*255).save(Q/'controls_material_allowed_mask_314x206.png');Image.fromarray(diff.astype('uint8')*255).save(Q/'controls_material_delta_mask_314x206.png')
assert np.any((pixels[129:137,162:171,1].astype(int)>pixels[129:137,162:171,0].astype(int)+40)&(pixels[129:137,162:171,1].astype(int)>pixels[129:137,162:171,2].astype(int)+50))

records=[]
for stem,label,im in [('E01_monorail_station_v01','Monorail platform / approach',exterior),('E02_monorail_booth_v01','Attendant booth / before and after',booth)]:
 before=im.copy();pen=ImageDraw.Draw(im);cream=nativecolor(im,(244,226,190));teal=nativecolor(im,(21,78,74))
 if stem.startswith('E01'):
  # Platform-front identity sign, with the original slogan on the booth rooftop panel.
  pen.rectangle((108,79,224,87),fill=cream)
  drawtext(im,'THE MONORAIL OF TOMORROW',166,81,teal,True)
  pen.rectangle((44,96,125,112),fill=cream)
  for word,y in [('HALF THE RAILS.',96),('TWICE THE',102),('POSSIBILITIES.',108)]:drawtext(im,word,85,y,teal,True)
  boxes=[(108,79,224,87),(44,96,125,112)]
 else:
  pen.rectangle((37,21,179,41),fill=cream)
  for word,y in [('HALF THE RAILS.',23),('TWICE THE POSSIBILITIES.',33)]:drawtext(im,word,108,y,teal)
  pen.rectangle((144,140,168,144),fill=cream);drawtext(im,'SELECT',156,140,teal,True)
  boxes=[(37,21,179,41),(144,140,168,144)]
 allowed=mask(boxes);delta=np.any(np.array(before)!=np.array(im),axis=2);assert not np.any(delta&~(np.array(allowed)>0))
 ap=Q/(stem+'_lettering_allowed_mask_314x206.png');dp=Q/(stem+'_lettering_delta_mask_314x206.png');allowed.save(ap);Image.fromarray(delta.astype('uint8')*255).save(dp)
 n=O/(stem+'_314x206.png');p=O/(stem+'_4x.png');im.save(n);im.resize((1256,824),Image.Resampling.NEAREST).save(p)
 assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(4,0).repeat(4,1))
 records.append(dict(label=label,status='candidate-pending-owner-review',native=rec(n),preview=rec(p),paletteColors=len(im.getcolors(314*206)),letteringAllowedMask=rec(ap),letteringDeltaMask=rec(dp),letteringDeltaPixels=int(delta.sum()),exactNN4x=True))

sheet=Image.new('RGB',(644,230),'#222222');pen=ImageDraw.Draw(sheet)
for x,a in zip([4,326],records):pen.text((x,4),a['label'],fill='white');sheet.paste(Image.open(O/a['native']['path']),(x,22))
sheet.save(O/'E01_E02_station_review_1x.png');sheet.resize((1288,460),Image.Resampling.NEAREST).save(O/'E01_E02_station_review_2x.png')
chapter=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())
reuse={id:records[1]['native'] for id in ['ch7_mono_booth','ch7_mono_select','ch7_mono_board','ch7_mono_post']}
for id in reuse:assert chapter['nodes'][id]['scene']=='transportation/monorail_booth'
assert len({v['sha256'] for v in reuse.values()})==1
assert chapter['nodes']['ch7_monorail']['scene']=='transportation/monorail_exterior'
r=dict(schema='ch7-E01-E02-station-pilot-review-v1',date='2026-12-18',sourceCommit='38493cd436cd1da3117787b2e75c56ea6f9f1b80',status='candidates-pending-owner-review',notForGameplay=True,nativeDimensions=[314,206],previewDimensions=[1256,824],artwork=records,exactBoothReuse=reuse,sources=[rec(O/'sources/station_exterior_imagegen.png'),rec(O/'sources/attendant_booth_imagegen.png')],method='Built-in ImageGen two independent main cameras from one station geography; native nearest-neighbor sampling,80-color exterior and72-color booth environmental palettes with independent24-color NPC and16-color control ramps, supplemented only by explicit small semantic index/button color families. Native5x7/3x5 exact lettering inside isolated masks. No interpolation, blur or dithering.',continuity=dict(booth='Rounded cream booth, teal plinth/curved roof, curved blue-green glass; ground level left of staircase.',stairs='Cream straight stair with teal rail ascends up-right to platform beside passenger door.',carriage='One streamlined aluminum body, rounded nose left, cream window surrounds, dark-teal stripe, panoramic blue-green windows; single closed sliding passenger door near right.',platform='Raised cream parapet and opaque underside/skirt; slender single concrete beam on tapered supports. Simulation machinery concealed.',attendant='One middle-aged human woman, auburn-brown bob, dusty-rose uniform/cream blouse/teal piping, natural proportions and restrained smile, no chest plaque.',controls='Directory book left, rotary selector/ticket machine right, four passive colored index marks, one unpressed green button. SELECT label; no named destination selected.',futureMapColors={'city':'blue','residential':'yellow','exchange':'orange','riverside':'violet'}),checks=dict(exactNN4x=True,exactSameBoothFileBeforeAfter=True,singleFemaleNPCOnlyInBoothView=True,noOtherPassengersOrDriver=True,noExteriorServiceDoor=True,noEarlySimulatorOrTVReveal=True,allLetteringDeltasConfined=True,semanticGreenButtonRetained=True),limits=['E01 and E02 are independent cameras, not literal background crops; pixel identity applies to reused E02 pre/post states.','E01 distant booth is dark; attendant not legibly visible in exterior. E02 is the sole human figure in this pilot.','Future E05 normal-arrival platform insert must show the same station/booth/stair landmarks; do not generate a different station.','Default selector not bound to a route; four colors are passive index marks, not active destination selection.','Full PROVEN EXPERIMENTAL TRANSPORTATION wording stays in unchanged narrative; not crammed into the small native platform sign.','P06 layered attendant portrait remains planned, independently composed564x278.','No canonical selection, narrative, runtime, activation, main merge or deployment changes.'])
(O/'CH7_MONORAIL_STATION_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(dict(nativeFrames=2,palettes=[a['paletteColors'] for a in records],exact4x=True,sameBoothBeforeAfter=True),indent=2))
