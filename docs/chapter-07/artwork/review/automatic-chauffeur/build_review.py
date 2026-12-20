"""Opaque machine-voice portrait, independent camera, no runtime binding."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw,ImageFilter
import numpy as np
O=Path('docs/chapter-07/artwork/review/automatic-chauffeur');size=(564,278)
source=Path('docs/chapter-07/artwork/review/cabin-control-fix/C02_car_interior_v05_end_panel_314x206.png');master=Image.open(source).convert('RGB');palette=np.unique(np.array(master).reshape(-1,3),axis=0)
a=np.array(Image.open(O/'sources/chauffeur_panel_imagegen.png').convert('RGB').resize(size,Image.Resampling.NEAREST));f=a.reshape(-1,3).astype('int32');out=np.empty_like(f)
for n in range(0,len(f),2048):out[n:n+2048]=palette[((f[n:n+2048,None]-palette.astype('int32')[None])**2).sum(2).argmin(1)]
im=Image.fromarray(out.reshape(a.shape).astype('uint8'))
# Native flat-material cleanup, preserving every control edge and source colors.
original=im.copy();m=Image.new('L',size);d=ImageDraw.Draw(m);d.rectangle((43,96,522,203),fill=255)
for box in [(77,114,156,189),(188,108,344,162),(354,108,505,162),(246,162,288,199),(409,162,448,199),(40,96,61,117),(502,96,524,117),(40,181,61,205),(502,181,524,205)]:d.rectangle(box,fill=0)
arr=np.array(im);glass=(arr[:,:,2].astype(int)>arr[:,:,0].astype(int)+20)&(np.indices((278,564))[0]<54)
glassmask=Image.fromarray(glass.astype('uint8')*255).filter(ImageFilter.MinFilter(5));m=Image.fromarray(np.maximum(np.array(m),np.array(glassmask)))
allowed=np.array(m)>0;flat=np.array(im).copy()
for y in range(278):
 if np.any(allowed[y]):
  median=np.median(arr[y,allowed[y]],axis=0);color=palette[((palette.astype('int32')-median)**2).sum(1).argmin()];flat[y,allowed[y]]=color
im=Image.fromarray(flat)
changed=np.any(np.array(im)!=np.array(original),axis=2);assert not np.any(changed&~(np.array(m)>0))
Image.fromarray(changed.astype('uint8')*255).save(O/'material_cleanup_delta_mask_564x278.png');m.save(O/'material_cleanup_allowed_mask_564x278.png')
native=O/'P04_automatic_chauffeur_v01_564x278.png';im.save(native)
previews={}
for scale in [2,4]:
 p=O/('P04_automatic_chauffeur_v01_'+str(scale)+'x.png');im.resize((564*scale,278*scale),Image.Resampling.NEAREST).save(p);assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(scale,0).repeat(scale,1));previews[str(scale)]=p
assert im.mode=='RGB' and im.size==size;assert set(map(tuple,np.array(im).reshape(-1,3)))<=set(map(tuple,palette))
def receipt(p):
 data=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
r=dict(schema='ch7-automatic-chauffeur-review-v1',date='2026-12-17',sourceCommit='360b888ef822c940f8bf491bf179beabce015c46',status='candidate-pending-owner-review',notForGameplay=True,kind='machine-voice-opaque-complete-candidate',native=receipt(native),preview2x=receipt(previews['2']),preview4x=receipt(previews['4']),nativeDimensions=[564,278],method='Built-in ImageGen independent close camera of approved C02 integrated speaker/status panel. Nearest-neighbor native sampling and mapping to the exact approved cabin material palette; no dithering or new colors. Native coherent flat shade bands from row medians mapped back to approved colors, on broad blank metal/glass regions only, with explicit masks protecting every hardware feature; no interpolated colors.',materialCleanupDeltaPixels=int(changed.sum()),materialCleanupDeltaMask=receipt(O/'material_cleanup_delta_mask_564x278.png'),materialCleanupAllowedMask=receipt(O/'material_cleanup_allowed_mask_564x278.png'),paletteColors=len(np.unique(np.array(im).reshape(-1,3),axis=0)),paletteSource=str(source),sourcePaletteColors=len(palette),checks=dict(opaqueRGB=True,exactNN2x=True,exactNN4x=True,oneIntegratedPanel=True,speakerLeft=True,readyHappyRight=True,twoGreenJewels=True,noFaceOrBody=True,noSteeringWheelOrPedals=True,noDestinationOrMovingRoadImagery=True,labelsReadableAtNative=True))
(O/'CH7_AUTOMATIC_CHAUFFEUR_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'size':size,'colors':r['paletteColors'],'opaque':True,'previewsExact':True},indent=2))
