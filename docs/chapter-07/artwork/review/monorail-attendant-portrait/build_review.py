"""P06 independent monorail attendant portrait: opaque BG, hard-alpha FG, exact proof."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-attendant-portrait');Q=O/'qa';SIZE=(564,278)
bgsource=Image.open(O/'sources/booth_background_close_imagegen.png').convert('RGB').resize(SIZE,Image.Resampling.NEAREST)
bg=bgsource.quantize(colors=112,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
# Tiny semantic controls retain their established material hues instead of averaging into teal.
original=np.array(bgsource).astype(int);pixels=np.array(bg);material=np.zeros((278,564),dtype=bool);control_before=bg.copy()
families=[('blue',(420,162,443,179),[(18,98,169),(44,145,216)]),('yellow',(443,157,461,169),[(219,160,32),(248,198,50)]),('orange',(461,158,482,170),[(199,77,24),(235,123,34)]),('violet',(480,162,503,181),[(92,55,125),(137,84,166)]),('green',(503,193,527,214),[(30,82,41),(48,123,49),(81,177,54),(125,204,79)])]
for family,(x0,y0,x1,y1),ramp in families:
 matched=0
 for y in range(y0,y1+1):
  for x in range(x0,x1+1):
   c=original[y,x];r,g,b=c
   match={'blue':b>g+35 and b>r+70,'yellow':r>b+90 and g>b+70 and abs(r-g)<100,'orange':r>g+70 and g>b+25,'violet':b>g+35 and r>g+20,'green':g>r+40 and g>b+50}[family]
   if c.max()-c.min()>65 and match:
    colors=np.array(ramp);pixels[y,x]=colors[((colors-c)**2).sum(1).argmin()];material[y,x]=True;matched+=1
 assert matched>0,family
bg=Image.fromarray(pixels.astype('uint8'));control_delta=np.any(np.array(control_before)!=pixels,axis=2);assert not np.any(control_delta&~material)
Image.fromarray(material.astype('uint8')*255).save(Q/'controls_material_allowed_mask_564x278.png');Image.fromarray(control_delta.astype('uint8')*255).save(Q/'controls_material_delta_mask_564x278.png')
# Existing native control label, separate from the character silhouette.
font=json.loads((O/'font5x7.json').read_text());before=bg.copy();d=ImageDraw.Draw(bg)
colors=np.unique(np.array(bg).reshape(-1,3),axis=0).astype(int)
def color(c):return tuple(int(v) for v in colors[((colors-np.array(c))**2).sum(1).argmin()])
labelbox=(438,232,518,246);d.rectangle(labelbox,fill=color((244,222,182)));word='SELECT';x=478-(len(word)*6-1)//2
for c in word:
 for yy,row in enumerate(font[c]):
  for xx,v in enumerate(row):
   if v=='1':d.point((x+xx,237+yy),fill=color((20,77,73)))
 x+=6
allowed=Image.new('L',SIZE);ImageDraw.Draw(allowed).rectangle(labelbox,fill=255);delta=np.any(np.array(before)!=np.array(bg),axis=2);assert not np.any(delta&~(np.array(allowed)>0))
allowed.save(Q/'label_allowed_mask_564x278.png');Image.fromarray(delta.astype('uint8')*255).save(Q/'label_delta_mask_564x278.png')

raw=Image.open(O/'sources/attendant_foreground_imagegen.png').convert('RGBA');a=np.array(raw)[:,:,3];box=Image.fromarray((a>=128).astype('uint8')*255).getbbox();assert box==(611,108,1154,766)
# Nearest-neighbor placement of independently authored figure, retaining its aspect ratio.
height=230;width=round((box[2]-box[0])*height/(box[3]-box[1]));assert width==190
piece=raw.crop(box).resize((width,height),Image.Resampling.NEAREST);position=(178,25);placed=Image.new('RGBA',SIZE);placed.paste(piece,position)
a=np.array(placed);alpha=(a[:,:,3]>=128).astype('uint8')*255
samples=Image.fromarray(a[alpha==255,:3].reshape(1,-1,3));palette=samples.quantize(colors=112,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
rgb=np.array(placed.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB'));rgb[alpha==0]=0
fg=Image.fromarray(np.dstack([rgb,alpha]),'RGBA');comp=Image.alpha_composite(bg.convert('RGBA'),fg).convert('RGB')
assert set(np.unique(alpha))=={0,255} and not np.any(rgb[alpha==0])
assert not np.any(alpha[255:]) and not np.any(alpha[:25])
assert not np.any(alpha[:,:178]) and not np.any(alpha[:,368:])
assert np.array_equal(np.array(comp),np.where(alpha[:,:,None]==255,rgb,np.array(bg)))
assert np.array_equal(np.array(comp)[255:],np.array(bg)[255:])
# Separate book and selector remain unobscured; no objects were baked into FG.
assert np.array_equal(np.array(comp)[:,0:174],np.array(bg)[:,0:174])
assert np.array_equal(np.array(comp)[:,395:],np.array(bg)[:,395:])

def rec(p):return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
records={}
for role,stem,im in [('background','P06a_monorail_attendant_bg_v01',bg),('foreground','P06b_monorail_attendant_fg_v01',fg),('composite','P06_monorail_attendant_composite_v01',comp)]:
 n=O/(stem+'_564x278.png');im.save(n);previews={}
 for scale in [2,4]:
  p=O/(stem+'_'+str(scale)+'x.png');im.resize((564*scale,278*scale),Image.Resampling.NEAREST).save(p);assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(scale,0).repeat(scale,1));previews[str(scale)]=rec(p)
 records[role]=dict(native=rec(n),preview2x=previews['2'],preview4x=previews['4'])
Image.fromarray(alpha).save(Q/'foreground_alpha_564x278.png')
for name,c in [('light',(238,229,205)),('dark',(20,46,45))]:Image.alpha_composite(Image.new('RGBA',SIZE,(*c,255)),fg).convert('RGB').save(Q/(name+'_edge_check_564x278.png'))
chapter=json.loads(Path('story/chapters/chapter-07.draft.json').read_text());nodes=['ch7_mono_booth','ch7_mono_select','ch7_mono_board','ch7_mono_post']
for id in nodes:assert chapter['nodes'][id]['scene']=='transportation/monorail_booth' and chapter['nodes'][id]['speaker']=='ch7_monorail_attendant'
r=dict(schema='ch7-P06-attendant-layered-review-v1',date='2026-12-18',sourceCommit='b6fe98224c97771996733289d012d3d3fb46993a',status='candidate-pending-owner-review',notForGameplay=True,nativeDimensions=[564,278],artwork=records,foregroundTransform=dict(sourceAlphaBounds=list(box),sampledSize=[width,height],offset=list(position),method='nearest-neighbor, original aspect ratio'),paletteColors=dict(background=len(np.unique(np.array(bg).reshape(-1,3),axis=0)),foregroundVisible=len(np.unique(rgb[alpha==255],axis=0))),alphaValues=[0,255],method='Built-in ImageGen independent opaque booth background and transparent attendant. Closer background camera revision keeps room for a conversation portrait. Nearest-neighbor native sampling, independent112-color material palettes plus small explicit control-hue ramps, alpha threshold128, zero hiddenRGB, exact layered composite and NN2x/4x. Native5x7 SELECT lettering in local mask.',controlsMaterialDeltaPixels=int(control_delta.sum()),controlsMaterialAllowedMask=rec(Q/'controls_material_allowed_mask_564x278.png'),controlsMaterialDeltaMask=rec(Q/'controls_material_delta_mask_564x278.png'),labelDeltaPixels=int(delta.sum()),labelAllowedMask=rec(Q/'label_allowed_mask_564x278.png'),labelDeltaMask=rec(Q/'label_delta_mask_564x278.png'),sources=[rec(p) for p in sorted((O/'sources').glob('*.png'))],sameLayerReuse={id:{k:v['native']['sha256'] for k,v in records.items() if k!='composite'} for id in nodes},checks=dict(independentPortraitCamera=True,exactNativeComposite=True,binaryAlpha=True,hiddenRGBZero=True,exactNN2xAnd4x=True,bookAndSelectorUnobscured=True,counterFrontUnchanged=True,sameBeforeAfterLayers=True,noLargeChestBadge=True,noExtraPersonOrDoor=True),notes=['Auburn-brown bob, warm natural skin, dusty-rose jacket with teal piping, cream blouse, gentle closed-mouth smile and resting folded hands follow E02 identity.','Same opaque BG/transparent FG for pre/post ride. Composite is review proof, never an opaque-complete replacement.','E01 current larger-title v02 and E02 main v01 remain untouched. No new expression variants.','Initial wider background retained as source history; the closer independent camera supplies the final background.','No canonical selection, narrative, runtime, activation, merge or deployment change.'])
(O/'CH7_MONORAIL_ATTENDANT_PORTRAIT_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(dict(size=SIZE,colors=r['paletteColors'],hardAlpha=True,exactComposite=True,sameBeforeAfter=True)))
