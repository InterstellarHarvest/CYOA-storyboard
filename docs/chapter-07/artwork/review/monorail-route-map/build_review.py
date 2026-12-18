"""E03 one physical board and exact native route diagram, five local review states."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import json,hashlib,subprocess,itertools
O=Path('docs/chapter-07/artwork/review/monorail-route-map');Q=O/'qa';SIZE=(314,206)
font=json.loads((O/'font5x7.json').read_text());tiny=json.loads((O/'font3x5.json').read_text())
tiny['!']=['010','010','010','000','010']
def text(im,s,cx,y,ink,small=False,scale=1):
 f=tiny if small else font;pitch=4 if small else 6;x=cx-(len(s)*pitch-1)*scale//2;d=ImageDraw.Draw(im)
 for c in s:
  for yy,row in enumerate(f[c]):
   for xx,v in enumerate(row):
    if v=='1':d.rectangle((x+xx*scale,y+yy*scale,x+(xx+1)*scale-1,y+(yy+1)*scale-1),fill=ink)
  x+=pitch*scale
def rec(p):return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def mask(boxes):
 m=Image.new('L',SIZE);d=ImageDraw.Draw(m)
 for box in boxes:d.rectangle(box,fill=255)
 return m
source=Image.open(O/'sources/route_cabinet_imagegen.png').convert('RGB').resize(SIZE,Image.Resampling.NEAREST)
frame=source.quantize(colors=72,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
PAPER=(240,230,197);INK=(25,76,73);TEAL=(10,93,87);IVORY=(252,241,207);BORDER=(152,155,126)
SKY=(104,178,191);WATER=(48,129,165);GRASS=(96,137,90);ROOF=(166,82,53);SILVER=(157,170,164)
routes=[dict(id='city',row=62,box=(167,51,292,73),colorName='blue',dark=(29,75,98),color=(37,115,166),light=(112,196,235),labels=[('CITY CENTER',58,False)]),dict(id='residential',row=88,box=(167,77,292,99),colorName='yellow',dark=(144,109,36),color=(210,161,41),light=(250,220,119),labels=[('RESIDENTIAL',80,False),('DISTRICT',91,True)]),dict(id='exchange',row=114,box=(167,103,292,125),colorName='orange',dark=(140,80,39),color=(219,117,45),light=(249,178,91),labels=[('MUNICIPAL',105,False),('TRANSPORTATION',114,True),('EXCHANGE',120,True)]),dict(id='riverside',row=140,box=(167,129,292,151),colorName='violet',dark=(82,56,103),color=(129,87,155),light=(194,147,217),labels=[('RIVERSIDE',132,False),('RECREATION DISTRICT',143,True)])]

header=frame.copy();d=ImageDraw.Draw(header);d.rectangle((29,23,285,47),fill=TEAL)
text(header,'PERSONALIZED MONORAIL',157,24,IVORY,scale=2)
text(header,'YOUR DESTINATION. YOUR RAILWAY.',157,42,IVORY,small=True)
d.rectangle((22,49,292,152),fill=PAPER);d.rectangle((40,154,274,172),fill=TEAL)
text(header,'NO TRANSFERS. NO INTERMEDIATE STOPS.',157,155,IVORY)
text(header,'ADDITIONAL DESTINATIONS COMING SOON!',157,165,IVORY)

# One platform with four distinct ports. No common rail segment, crossing, intermediate node or junction.
d=ImageDraw.Draw(header);d.rectangle((25,51,81,151),fill=(222,220,187),outline=BORDER)
text(header,'EXHIBITION',53,54,INK,small=True)
d.rectangle((32,61,79,141),fill=(213,206,177),outline=(134,143,121))
d.rectangle((38,65,73,137),fill=IVORY,outline=INK)
d.rounded_rectangle((44,67,67,135),radius=5,fill=SILVER,outline=INK)
for y in range(77,127,11):d.rectangle((48,y,63,y+6),fill=(38,108,107))
d.line((70,65,70,137),fill=(115,126,112))
text(header,'PLATFORM',53,144,INK,small=True)

def illustration(im,route,lit):
 x=172;y=route['row']-8;d=ImageDraw.Draw(im)
 # Identical silhouettes in every state; only fixed material ramps change on the previewed panel.
 sky=SKY if lit else (194,200,175);land=GRASS if lit else (153,168,139);dark=INK if lit else (116,138,123)
 cream=IVORY if lit else (220,216,184);glass=(35,116,127) if lit else (139,160,143)
 d.rectangle((x,y,x+27,y+17),fill=sky);d.rectangle((x,y+14,x+27,y+17),fill=land)
 if route['id']=='city':
  for bx,by,bw in [(1,7,5),(8,2,6),(16,5,5),(23,9,3)]:
   d.rectangle((x+bx,y+by,x+bx+bw,y+15),fill=cream)
   d.line((x+bx+2,y+by+2,x+bx+2,y+13),fill=glass)
 elif route['id']=='residential':
  for bx,by in [(2,5),(16,7)]:
   d.rectangle((x+bx,y+by+4,x+bx+8,y+14),fill=cream)
   d.polygon([(x+bx-1,y+by+4),(x+bx+4,y+by),(x+bx+9,y+by+4)],fill=ROOF if lit else dark)
   d.rectangle((x+bx+3,y+by+7,x+bx+5,y+14),fill=glass)
 elif route['id']=='exchange':
  d.rectangle((x+2,y+5,x+25,y+14),fill=cream)
  d.polygon([(x,y+6),(x+7,y+2),(x+21,y+2),(x+27,y+6)],fill=dark)
  for bx in [5,11,17,23]:d.rectangle((x+bx,y+8,x+bx+2,y+13),fill=glass)
  d.rectangle((x+12,y+11,x+15,y+15),fill=dark)
 else:
  d.polygon([(x+9,y),(x+18,y),(x+13,y+7),(x+20,y+17),(x+8,y+17),(x+5,y+8)],fill=WATER if lit else (140,164,153))
  for bx,by in [(2,6),(23,3)]:
   d.line((x+bx,y+by+3,x+bx,y+14),fill=dark)
   d.ellipse((x+bx-2,y+by,x+bx+2,y+by+5),fill=land)

def render(active=None):
 im=header.copy();d=ImageDraw.Draw(im)
 for route in routes:
  lit=route['id']==active;y=route['row'];box=route['box']
  # Every route is already colored/illuminated in baseline; one preview gains a brighter core.
  d.line((82,y,165,y),fill=route['dark'],width=5)
  d.line((82,y,165,y),fill=route['color'],width=3)
  if lit:d.line((82,y,165,y),fill=route['light'],width=1)
  d.rectangle(box,fill=IVORY if lit else (227,222,190),outline=route['color'] if lit else BORDER)
  illustration(im,route,lit)
  for label,yy,small in route['labels']:text(im,label,242,yy,INK,small)
  d.ellipse((281,y-5,291,y+5),fill=(142,150,131),outline=INK)
  d.ellipse((283,y-3,289,y+3),fill=route['light'] if lit else route['color'])
 return im

master=render();records=[];allowed_masks={};renders=[]
for active in [None]+[r['id'] for r in routes]:
 stem='E03a_monorail_map_v01' if active is None else 'E03'+{'city':'b','residential':'c','exchange':'d','riverside':'e'}[active]+'_'+active+'_preview_v01'
 im=master if active is None else render(active);delta=np.any(np.array(master)!=np.array(im),axis=2)
 if active is None:allowed=Image.new('L',SIZE)
 else:
  r=next(r for r in routes if r['id']==active);allowed=mask([(82,r['row']-2,165,r['row']+2),r['box']]);allowed_masks[active]=allowed
 assert not np.any(delta&~(np.array(allowed)>0))
 n=O/(stem+'_314x206.png');p=O/(stem+'_4x.png');im.save(n);im.resize((1256,824),Image.Resampling.NEAREST).save(p)
 assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(4,0).repeat(4,1))
 dm=Q/(stem+'_delta_mask_314x206.png');am=Q/(stem+'_allowed_mask_314x206.png');Image.fromarray(delta.astype('uint8')*255).save(dm);allowed.save(am)
 records.append(dict(id=active or 'baseline',status='candidate-pending-owner-review',native=rec(n),preview=rec(p),paletteColors=len(im.getcolors(314*206)),deltaPixels=int(delta.sum()),deltaMask=rec(dm),allowedMask=rec(am),exactNN4x=True));renders.append(im)
for a,b in itertools.combinations(allowed_masks.values(),2):assert not np.any((np.array(a)>0)&(np.array(b)>0))
# Selection emphasis never mutates labels, platform, casing, header/footer or another route.
for i,r in enumerate(routes):
 z=np.array(renders[i+1]);b=np.array(master)
 for other in routes:
  if other is not r:
   x0,y0,x1,y1=other['box'];assert np.array_equal(z[y0:y1+1,x0:x1+1],b[y0:y1+1,x0:x1+1])

review=Image.new('RGB',(644,690),'#222222');pen=ImageDraw.Draw(review)
for i,(im,r) in enumerate(zip(renders,records)):
 x=4+(i%2)*322;y=4+(i//2)*230;pen.text((x,y),r['id']+' / route preview',fill='white');review.paste(im,(x,y+18))
review.save(O/'E03_map_states_review_1x.png')
pair=Image.new('RGB',(644,230),'#222222');pen=ImageDraw.Draw(pair)
for x,label,im in [(4,'Base - four direct routes',master),(326,'Residential preview',renders[2])]:pen.text((x,4),label,fill='white');pair.paste(im,(x,22))
pair.save(O/'E03_base_residential_review_1x.png');pair.resize((1288,460),Image.Resampling.NEAREST).save(O/'E03_base_residential_review_2x.png')

chapter=json.loads(Path('story/chapters/chapter-07.draft.json').read_text());nodes=chapter['nodes']
assert nodes['ch7_mono_map']['scene']=='transportation/monorail_map'
for r in routes:
 node=nodes['ch7_mono_map_'+r['id']];assert node['scene']=='transportation/monorail_map'
 assert next(c for c in node['choices'] if c['id']=='back')['to']=='ch7_mono_map'
 assert next(c for c in nodes['ch7_mono_map']['choices'] if c['id']==r['id'])['to']=='ch7_mono_map_'+r['id']
spec=dict(platformCount=1,platformId='exhibition_boarding_platform',ports=[dict(route=r['id'],platform='exhibition_boarding_platform',xy=[82,r['row']]) for r in routes],routes=[dict(id=r['id'],color=r['colorName'],path=[[82,r['row']],[165,r['row']]],terminal=r['id'],intermediateStops=[],transfers=[],junctions=[]) for r in routes])
(O/'route_topology.json').write_text(json.dumps(spec,indent=2)+'\n')
receipt=dict(schema='ch7-E03-route-map-review-v1',date='2026-12-18',sourceCommit='7873ff0aa3d46627a1fd6e756cc89958e519463d',status='candidates-pending-owner-review',notForGameplay=True,nativeDimensions=[314,206],previewDimensions=[1256,824],artwork=records,source=rec(O/'sources/route_cabinet_imagegen.png'),topology=rec(O/'route_topology.json'),method='Built-in ImageGen physical cabinet, native nearest-neighbor sampling72 colors. Exact code-native informational topology, bitmap lettering and small pixel illustrations. Shared master with four disjoint local route/panel emphasis masks. No dither/blur/interpolation or regenerated backgrounds.',checks=dict(onePhysicalPlatform=True,fourIndependentDirectRoutes=True,noIntermediateStopsTransfersOrJunctions=True,allFourBaseRoutesColored=True,samePhysicalCabinet=True,disjointLocalHighlightMasks=True,exactNN4x=True,exactReturnToBaseByReuse=True),bindingNotes=['Destination emphasis is only the current ch7_mono_map_city/residential/exchange/riverside preview node. Back reuses exact E03a; never persist by seen/selected/started flags.','These four preview nodes survive compaction; node-scoped selection does not require the folded-result workaround discovered in D.','All baseline routes are illuminated; preview brightens the corresponding line, button and fixed illustration only.','Route-map graph has one shared platform with four separate ports, no shared line segment or junction drawn. No newly invented intermediate destination.','Additional destinations COMING SOON only; no extra branch or timetable/date invented.','No canonical selection, narrative, runtime, activation, merge or deployment change.'])
(O/'CH7_E03_ROUTE_MAP_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps(dict(frames=len(records),deltaPixels=[r['deltaPixels'] for r in records],palettes=[r['paletteColors'] for r in records],disjointMasks=True,exact4x=True)))
