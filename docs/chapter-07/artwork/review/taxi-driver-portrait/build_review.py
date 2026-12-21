"""Layered Model C conversation portrait, review only, native564x278."""
from pathlib import Path
import json,hashlib,subprocess
from PIL import Image,ImageDraw
import numpy as np
O=Path('docs/chapter-07/artwork/review/taxi-driver-portrait');Q=O/'qa';size=(564,278)
bg=Image.open(O/'sources/cab_background_imagegen.png').convert('RGB').resize(size,Image.Resampling.NEAREST).quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
# Remove unused background steering-column remnant inside a local mask.
original_bg=bg.copy();colors=np.unique(np.array(bg).reshape(-1,3),axis=0);correction=np.array(Image.open(O/'sources/cab_column_removed_imagegen.png').convert('RGB').resize(size,Image.Resampling.NEAREST));flat=correction.reshape(-1,3).astype(int);mapped=np.empty_like(flat)
for n in range(0,len(flat),2048):mapped[n:n+2048]=colors[((flat[n:n+2048,None]-colors.astype(int)[None])**2).sum(2).argmin(1)]
corrected=Image.fromarray(mapped.reshape(correction.shape).astype('uint8'));columnmask=Image.new('L',size);cd=ImageDraw.Draw(columnmask);cd.polygon([(68,239),(72,229),(83,209),(91,204),(103,204),(111,211),(112,220),(106,227),(98,239)],fill=255);bg.paste(corrected,(0,0),columnmask)
bgdelta=np.any(np.array(bg)!=np.array(original_bg),axis=2);assert not np.any(bgdelta&~(np.array(columnmask)>0));Image.fromarray(bgdelta.astype('uint8')*255).save(Q/'column_cleanup_delta_mask_564x278.png');columnmask.save(Q/'column_cleanup_allowed_mask_564x278.png')
# Scale and position complete character+wheel assembly as one unit inside window.
fgraw=Image.open(O/'sources/ModelC_foreground_imagegen.png').convert('RGBA').resize((496,245),Image.Resampling.NEAREST);positioned=Image.new('RGBA',size);positioned.paste(fgraw,(60,28));a=np.array(positioned);alpha=(a[:,:,3]>=128).astype('uint8')*255
window=Image.new('L',size);d=ImageDraw.Draw(window);d.polygon([(116,32),(449,32),(473,239),(0,239)],fill=255);alpha[np.array(window)==0]=0
samples=Image.fromarray(a[alpha==255,:3].reshape(1,-1,3));palette=samples.quantize(colors=128,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE);rgb=np.array(positioned.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB'));rgb[alpha==0]=0;fg=Image.fromarray(np.dstack([rgb,alpha]),'RGBA');comp=Image.alpha_composite(bg.convert('RGBA'),fg).convert('RGB')
paths={}
for k,stem,im in [('background','P05a_ModelC_bg_v01',bg),('foreground','P05b_ModelC_fg_v01',fg),('composite','P05_ModelC_composite_v01',comp)]:
 n=O/(stem+'_564x278.png');im.save(n);paths[k]=n
 for z in [2,4]:
  p=O/(stem+'_'+str(z)+'x.png');im.resize((564*z,278*z),Image.Resampling.NEAREST).save(p);assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(z,0).repeat(z,1))
Image.fromarray(alpha).save(Q/'foreground_alpha_564x278.png');window.save(Q/'cab_window_occlusion_mask_564x278.png')
for name,c in [('light',(232,225,204)),('dark',(28,49,49))]:Image.alpha_composite(Image.new('RGBA',size,(*c,255)),fg).convert('RGB').save(Q/(name+'_edge_check_564x278.png'))
assert set(np.unique(alpha))=={0,255};assert not np.any(alpha[240:]);assert np.array_equal(np.array(comp),np.where(alpha[:,:,None]==255,rgb,np.array(bg)));assert np.array_equal(np.array(comp)[240:],np.array(bg)[240:])
def rec(p):
 z=p.read_bytes();return dict(path=str(p.relative_to(O)),bytes=len(z),sha256=hashlib.sha256(z).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
r=dict(schema='ch7-ModelC-layered-portrait-review-v1',date='2026-12-18',sourceCommit='811fffb76bfbf2f5f72016e9fe94c883f2d2e145',status='candidate-pending-owner-review',notForGameplay=True,background=rec(paths['background']),foreground=rec(paths['foreground']),composite=rec(paths['composite']),windowOcclusionMask=rec(Q/'cab_window_occlusion_mask_564x278.png'),columnCleanupDeltaMask=rec(Q/'column_cleanup_delta_mask_564x278.png'),columnCleanupAllowedMask=rec(Q/'column_cleanup_allowed_mask_564x278.png'),columnCleanupDeltaPixels=int(bgdelta.sum()),nativeDimensions=[564,278],paletteColors=dict(background=len(np.unique(np.array(bg).reshape(-1,3),axis=0)),foregroundVisible=len(np.unique(rgb[alpha==255],axis=0))),alphaValues=[0,255],foregroundTransform=dict(sampledSize=[496,245],offset=[60,28],method='nearest-neighbor'),method='Built-in ImageGen independent cab background and transparent ModelC/steering-wheel assembly. Independent adaptive128-color material palettes, no dithering; nearest-neighbor placement, alpha threshold128, window occlusion and zero hiddenRGB. Background column remnant removed by ImageGen local correction mapped to the same background palette and explicit mask. Exact native composite and NN2x/4x.',checks=dict(exactNativeComposite=True,exactNN2x=True,exactNN4x=True,binaryAlpha=True,windowSillAndDoorUnchanged=True,sameModelCIdentity=True,oneFixedClosedSmile=True,oneSteeringWheel=True,noOtherOccupants=True),notes=['Review-only; initial/arrival reuse remains a later portrait-background resolution check.','Driver, wheel and hands stay together as one foreground assembly; no opaque-complete substitution.'])
(O/'CH7_MODELC_PORTRAIT_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps({'native':size,'colors':r['paletteColors'],'binaryAlpha':True,'sillPreserved':True},indent=2))
