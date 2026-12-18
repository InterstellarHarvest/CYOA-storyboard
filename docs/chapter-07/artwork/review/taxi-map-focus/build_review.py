"""Independent Focus cabinet illustration with exact native service-area diagram."""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image,ImageDraw
import numpy as np

O=Path('docs/chapter-07/artwork/review/taxi-map-focus');Q=O/'qa';SIZE=(564,278)
font=json.loads((O/'font5x7.json').read_text())
font['—']=['00000','00000','00000','11111','00000','00000','00000']
font['!']=['00100','00100','00100','00100','00100','00000','00100']
(O/'font5x7.json').write_text(json.dumps(font,indent=2)+'\n')
def text(im,s,cx,y,color,scale=1):
 d=ImageDraw.Draw(im);x=cx-(len(s)*6-1)*scale//2
 for c in s:
  for yy,row in enumerate(font[c]):
   for xx,v in enumerate(row):
    if v=='1':d.rectangle((x+xx*scale,y+yy*scale,x+(xx+1)*scale-1,y+(yy+1)*scale-1),fill=color)
  x+=6*scale
def rectmask(box):
 m=Image.new('L',SIZE);ImageDraw.Draw(m).rectangle(box,fill=255);return m
def sha(p):
 return dict(path=str(p.relative_to(O)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip(),bytes=p.stat().st_size)

source=Image.open(O/'sources/map_cabinet_imagegen.png').convert('RGB').resize(SIZE,Image.Resampling.NEAREST)
frame=source.quantize(colors=112,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
# A small independently retained amber-glass ramp prevents global quantization washing out the button.
button_box=(457,196,475,216);button=source.crop(button_box).quantize(colors=8,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB');frame.paste(button,button_box[:2])
frame.save(Q/'native_cabinet_before_diagram_564x278.png')
INK=(40,80,73);PAPER=(237,229,198);ROAD=(245,237,207);EDGE=(161,172,140)
GREEN=(130,166,121);GREEN_EDGE=(74,119,89);YELLOW=(230,197,91);YELLOW_EDGE=(164,135,57)
RED=(158,73,47);IVORY=(250,239,204);TEAL=(23,80,76)
MAP=(65,74,495,187);STATUS=(73,202,429,226)
greenpoly=[(76,80),(317,80),(317,110),(331,110),(331,146),(317,146),(317,180),(76,180)]
yellowpoly=[(76,80),(479,80),(479,173),(447,180),(76,180)]
green=Image.new('L',SIZE);ImageDraw.Draw(green).polygon(greenpoly,fill=255)
yellow=Image.new('L',SIZE);ImageDraw.Draw(yellow).polygon(yellowpoly,fill=255)
green.save(Q/'authorized_green_region_564x278.png');yellow.save(Q/'expanded_yellow_region_564x278.png')
assert not np.any((np.array(green)>0)&(np.array(yellow)==0))
home=(349,125);exchange=(238,137)
assert green.getpixel(home)==0 and yellow.getpixel(home)==255 and green.getpixel(exchange)==255
chapter=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())
mapnode=chapter['nodes']['ch7_taxi_map'];buttonchoice=next(c for c in mapnode['choices'] if c['id']=='button')
assert mapnode['focus']=='transportation/taxi_map' and buttonchoice['to']=='ch7_taxi_map'
assert buttonchoice['result'][1]=='EXPANDED SERVICE AREA — COMING SOON!'
assert 'release the button' in buttonchoice['result'][2]

# Fictional city topology is fixed for all states; no extra place names or destination claims.
roads=[]
for i,x in enumerate([95,124,160,197,231,267,302,341,379,413,447,476]):
 offset=[0,4,-4,3][i%4]
 roads.append([(x,77),(x+offset,108),(x+offset,148),(x-3,184)])
roads += [[(69,93),(171,93),(200,98),(310,98),(349,91),(491,91)],[(69,111),(152,111),(179,117),(277,117),(312,109),(410,109),(441,116),(491,116)],[(69,153),(149,153),(181,148),(289,148),(322,154),(407,154),(438,148),(491,148)],[(69,175),(214,175),(248,170),(391,170),(430,177),(491,177)]]
arterial=[(69,136),(146,136),(172,130),(285,130),(321,136),(393,136),(424,130),(491,130)]
streetlayer=Image.new('RGBA',SIZE);sd=ImageDraw.Draw(streetlayer)
for road in roads:sd.line(road,fill=EDGE+(255,),width=4);sd.line(road,fill=ROAD+(255,),width=2)
sd.line(arterial,fill=INK+(255,),width=6);sd.line(arterial,fill=ROAD+(255,),width=4)
# Map symbols are code-native to keep the house/boundary/Exchange relationships exact.
symbols=Image.new('RGBA',SIZE);d=ImageDraw.Draw(symbols)
# Modest house, just outside green; no flag or claim that it can actually be reached.
d.rectangle((342,122,356,132),fill=RED+(255,),outline=INK+(255,));d.polygon([(340,122),(349,114),(358,122)],fill=IVORY+(255,));d.line([(340,122),(349,114),(358,122)],fill=INK+(255,),width=1)
d.rectangle((348,127,351,132),fill=TEAL+(255,));d.rectangle((344,124,346,126),fill=IVORY+(255,));d.rectangle((353,124,355,126),fill=IVORY+(255,))
d.rectangle((331,141,367,151),fill=PAPER+(255,));text(symbols,'HOME',349,143,INK+(255,))
# Exchange entrance illustration, with a small two-person public-restroom pictogram beside it.
d.rectangle((224,128,247,145),fill=IVORY+(255,),outline=INK+(255,));d.rectangle((222,125,249,128),fill=TEAL+(255,));d.rectangle((228,131,243,134),fill=(113,167,162,255));d.rectangle((233,137,239,145),fill=TEAL+(255,));d.line((236,137,236,145),fill=IVORY+(255,))
d.rectangle((249,135,261,146),fill=TEAL+(255,))
for cx in [252,258]:
 d.rectangle((cx,137,cx+1,138),fill=IVORY+(255,));d.rectangle((cx-1,140,cx+2,142),fill=IVORY+(255,));d.line((cx,142,cx,144),fill=IVORY+(255,));d.line((cx+1,142,cx+1,144),fill=IVORY+(255,))
d.rectangle((211,151,265,161),fill=PAPER+(255,));text(symbols,'EXCHANGE',238,153,INK+(255,))

header=frame.copy();text(header,'TAXI SERVICE AREA',281,44,IVORY,2)
# Existing cabinet plaque is small: clean native3x5 SERVICE label, no pseudo-text.
small={'S':['011','100','010','001','110'],'E':['111','100','110','100','111'],'R':['110','101','110','101','101'],'V':['101','101','101','101','010'],'I':['111','010','010','010','111'],'C':['011','100','100','100','011']}
hd=ImageDraw.Draw(header);hd.rectangle((449,222,486,229),fill=(222,198,161));x=454
for c in 'SERVICE':
 for yy,row in enumerate(small[c]):
  for xx,v in enumerate(row):
   if v=='1':hd.point((x+xx,224+yy),fill=INK)
 x+=4

def render(expanded=False):
 im=header.copy();d=ImageDraw.Draw(im);d.rectangle(MAP,fill=PAPER)
 d.polygon(yellowpoly if expanded else greenpoly,fill=YELLOW if expanded else GREEN,outline=YELLOW_EDGE if expanded else GREEN_EDGE)
 im.paste(streetlayer,(0,0),streetlayer);im.paste(symbols,(0,0),symbols)
 # All roads are confined to the map pane, and both diagram overlays are identical.
 d=ImageDraw.Draw(im);d.rectangle(STATUS,fill=TEAL)
 phrase='EXPANDED SERVICE AREA — COMING SOON!' if expanded else 'AUTHORIZED SERVICE AREA'
 text(im,phrase,251,210,(248,216,120) if expanded else IVORY)
 return im

base=render(False);expanded=render(True);release=base.copy()
allowed=Image.new('L',SIZE);d=ImageDraw.Draw(allowed);d.rectangle(MAP,fill=255);d.rectangle(STATUS,fill=255)
delta=np.any(np.array(base)!=np.array(expanded),axis=2);assert not np.any(delta&(np.array(allowed)==0))
# Physical cabinet/button/header, complete street lines and both symbols are exact shared bytes.
for mask in [np.array(streetlayer)[:,:,3]>0,np.array(symbols)[:,:,3]>0]:assert np.array_equal(np.array(base)[mask],np.array(expanded)[mask])
assert np.array_equal(np.array(base),np.array(release))
allowed.save(Q/'momentary_expansion_allowed_mask_564x278.png');Image.fromarray(delta.astype('uint8')*255).save(Q/'momentary_expansion_delta_mask_564x278.png')
records=[]
for stem,label,im in [('F03a_taxi_map_authorized_v01','Authorized service area',base),('F03b_taxi_map_expanded_held_v01','Momentary button-held expansion',expanded)]:
 paths=[]
 for scale,suffix in [(1,'564x278'),(2,'2x'),(4,'4x')]:
  p=O/(stem+'_'+suffix+'.png');im.resize((SIZE[0]*scale,SIZE[1]*scale),Image.Resampling.NEAREST).save(p);paths.append(sha(p));assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(scale,0).repeat(scale,1))
 records.append(dict(label=label,status='candidate-pending-owner-review',native=paths[0],preview2x=paths[1],preview4x=paths[2],paletteColors=len(im.getcolors(564*278)),exactNN=True))
release.save(Q/'released_returns_to_authorized_564x278.png');assert (Q/'released_returns_to_authorized_564x278.png').read_bytes()==(O/'F03a_taxi_map_authorized_v01_564x278.png').read_bytes()
sheet=Image.new('RGB',(564,596),'#222222');d=ImageDraw.Draw(sheet)
for i,(label,im) in enumerate([('Authorized / released',base),('Button held only / cue review',expanded)]):d.text((4,4+i*298),label,fill='white');sheet.paste(im,(0,18+i*298))
sheet.save(O/'F03_taxi_map_states_review_1x.png')
r=dict(schema='ch7-taxi-map-focus-review-v1',date='2026-12-18',sourceCommit='695a4437efb26ddbf8492d871fe5ecb371b92905',status='candidates-pending-owner-review',notForGameplay=True,nativeDimensions=list(SIZE),preview4xDimensions=[2256,1112],method='Built-in ImageGen independent physical cabinet; native nearest-neighbor sampling,112 frame colors plus independent8-color amber button ramp. Exact code-native fictional street diagram, service polygons, house/Exchange/restroom symbols and bitmap lettering. Same cabinet/streets/symbols in both states. No blur/dither.',artwork=records,deltaPixels=int(delta.sum()),deltaMask=sha(Q/'momentary_expansion_delta_mask_564x278.png'),allowedMask=sha(Q/'momentary_expansion_allowed_mask_564x278.png'),semanticCoordinates=dict(home=list(home),exchange=list(exchange),authorizedPolygon=greenpoly,expandedPolygon=yellowpoly),checks=dict(houseOutsideGreen=True,houseInsideMomentaryYellow=True,exchangeInsideGreen=True,authorizedSubsetOfExpanded=True,allStreetsAndSymbolsFixed=True,physicalCabinetAndButtonUnchanged=True,exactReleasedPNGMatchesBase=True,exactNN2xAnd4x=True),bindingNotes=['Focus native564x278; existing565x451 placeholder correction deferred to later binding.','Expanded state is held-button only; full phrase EXPANDED SERVICE AREA — COMING SOON!; release immediately returns to authorized bytes.','ch7_taxi_map_button_seen is knowledge only, never a persistent expansion selector.','Folded momentary outcome needs line-cue support review before use. Do not bind yellow as entire node or based on knowledge flag.','D01 wide-scene expanded variant remains cue-review planned; no new demand without evidence the scene is visible.','No narrative, canonical selection, runtime, activation, merge or deploy changes.'])
(O/'CH7_TAXI_MAP_FOCUS_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(dict(frames=2,native=SIZE,deltaPixels=int(delta.sum()),palettes=[a['paletteColors'] for a in records],checks=r['checks']),indent=2))
