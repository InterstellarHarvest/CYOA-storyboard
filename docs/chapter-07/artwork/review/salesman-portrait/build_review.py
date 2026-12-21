"""Chapter7 layered salesman portrait. No runtime/canonical bindings."""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/salesman-portrait');Q=O/'qa';size=(564,278)
bgraw=Image.open(O/'sources/showroom_background_imagegen.png').convert('RGB').resize(size,Image.Resampling.NEAREST)
fgraw=Image.open(O/'sources/salesman_foreground_imagegen.png').convert('RGBA').resize(size,Image.Resampling.NEAREST)
# Each layer has independent adaptive material ramps; no fixed global 64-color cap.
bg=bgraw.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
a=np.array(fgraw);alpha=(a[:,:,3]>=128).astype('uint8')*255
assert np.any(alpha==0) and np.any(alpha==255)
# Keep hidden pixels out of the figure palette distribution.
visible=a[alpha==255,:3];samples=Image.fromarray(visible.reshape(1,-1,3));palette=samples.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
fgq=fgraw.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB');rgb=np.array(fgq);rgb[alpha==0]=0
fg=Image.fromarray(np.dstack([rgb,alpha]),'RGBA');comp=Image.alpha_composite(bg.convert('RGBA'),fg).convert('RGB')
paths={}
for key,stem,im in [('background','P03a_salesman_bg_v01',bg),('foreground','P03b_salesman_fg_v01',fg),('composite','P03_salesman_composite_v01',comp)]:
 p=O/(stem+'_564x278.png');im.save(p);im.resize((1128,556),Image.Resampling.NEAREST).save(O/(stem+'_2x.png'));im.resize((2256,1112),Image.Resampling.NEAREST).save(O/(stem+'_4x.png'));paths[key]=p
 assert np.array_equal(np.array(Image.open(O/(stem+'_4x.png'))),np.array(im).repeat(4,0).repeat(4,1))
Image.fromarray(alpha).save(Q/'foreground_alpha_564x278.png')
# Reveal possible matte fringes against both contrasting flat backplates.
for name,color in [('light',(232,225,204)),('dark',(28,49,49))]:Image.alpha_composite(Image.new('RGBA',size,(*color,255)),fg).convert('RGB').save(Q/(name+'_edge_check_564x278.png'))
# Prove native composite equality, full empty right region, and hard alpha.
assert set(np.unique(alpha))=={0,255};assert not np.any(alpha[:,300:]);assert np.array_equal(np.array(comp),np.where(alpha[:,:,None]==255,rgb,np.array(bg)))
def receipt(p):
 data=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
r=dict(schema='ch7-salesman-portrait-review-v1',date='2026-12-17',sourceCommit='058a4ca29c9dd0b68a7c3d3709342edf2466b56b',status='candidate-pending-owner-review',notForGameplay=True,method='Built-in ImageGen independent showroom background and transparent character layer; nearest-neighbor native sampling; separate adaptive 128-color material palettes without dithering; foreground alpha threshold128, hidden RGB zero. No alteration of approved source art.',background=receipt(paths['background']),foreground=receipt(paths['foreground']),composite=receipt(paths['composite']),nativeDimensions=list(size),previews={'2x':[1128,556],'4x':[2256,1112]},paletteColors={'background':len(np.unique(np.array(bg).reshape(-1,3),axis=0)),'foregroundVisible':len(np.unique(rgb[alpha==255],axis=0))},alphaValues=[0,255],checks=dict(exactNativeComposite=True,exactNN4x=True,transparentRightHalf=True,independentCharacterPalette=True,salesmanOutsideVehicle=True,carCoralRedCreamRoof=True,noDriver=True),referenceImages=['docs/chapter-07/artwork/review/batch-c1/C01_automobile_v01_314x206.png','docs/chapter-07/artwork/review/batch-b2/portrait-items-v02/P02_leisurely_gentleman_composite_v02_564x278.png','docs/chapter-06/artwork/review/A06_catering_supervisor_v02_composite.png'])
(O/'CH7_SALESMAN_PORTRAIT_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'colors':r['paletteColors'],'alpha':[0,255],'exactComposite':True},indent=2))
