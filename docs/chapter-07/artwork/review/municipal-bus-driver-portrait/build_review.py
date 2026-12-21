"""Independent cab conversation background and binary-alpha human bus driver."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import json,hashlib,subprocess
O=Path(__file__).resolve().parent;R=O.parent;S=O/'sources';Q=O/'qa';ROOT=O.parents[4];SIZE=(564,278)
Q.mkdir(exist_ok=True)
def rec(p):
 return dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip())
def save(im,p):
 if isinstance(im,np.ndarray):im=Image.fromarray(im)
 im.save(p,optimize=True);return rec(p)
def palette(v,n):
 return np.unique(np.array(Image.fromarray(v.reshape(1,-1,3)).quantize(colors=n,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')).reshape(-1,3),axis=0).astype(np.int32)
def remap(v,pal):
 return pal[((v.astype(np.int32)[:,None,:]-pal[None,:,:])**2).sum(2).argmin(1)].astype('uint8')
src=Image.open(S/'bus_driver_bg.png').convert('RGB').resize(SIZE,Image.Resampling.NEAREST)
rawbg=np.array(src);bg=np.array(src.quantize(colors=100,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB'))
# Local farebox accent retained as a red material, independent of skin/cream/leather.
r,g,z=rawbg.astype(np.int16).transpose(2,0,1)
m=np.zeros(SIZE[::-1],bool);m[193:238,504:540]=True;m&=(r>=g+30)&(r>=z+25)
assert m.sum()>0
before=bg.copy();bg[m]=remap(rawbg[m],palette(rawbg[m],10));diff=np.any(bg!=before,axis=2);assert not np.any(diff&~m)
bg=Image.fromarray(bg)
a=Image.open(S/'bus_driver_fg.png').convert('RGBA')
alpha=np.array(a)[:,:,3];box=Image.fromarray((alpha>=128).astype('uint8')*255).getbbox();assert box
height=263;width=round((box[2]-box[0])*height/(box[3]-box[1]));offset=(140,15)
assert width+offset[0]<355
piece=a.crop(box).resize((width,height),Image.Resampling.NEAREST)
placed=Image.new('RGBA',SIZE);placed.paste(piece,offset);a=np.array(placed);alpha=(a[:,:,3]>=128).astype('uint8')*255
visible=alpha==255;r,g,z=a[:,:,:3].astype(np.int16).transpose(2,0,1)
skin=visible&(r>=g+15)&(g>=z+8)&(r>=100)
skinpal=palette(a[skin,:3],42);clothpal=palette(a[visible&~skin,:3],65)
rgb=np.zeros((278,564,3),np.uint8)
rgb[skin]=remap(a[skin,:3],skinpal)
rgb[visible&~skin]=remap(a[visible&~skin,:3],clothpal)
fg=Image.fromarray(np.dstack([rgb,alpha]),'RGBA');comp=Image.alpha_composite(bg.convert('RGBA'),fg).convert('RGB')
assert set(np.unique(alpha))=={0,255} and not np.any(rgb[~visible])
assert np.array_equal(np.array(comp),np.where(visible[:,:,None],rgb,np.array(bg)))
assert not np.any(visible[:15]) and not np.any(visible[:,355:])
assert np.array_equal(np.array(comp)[:,355:],np.array(bg)[:,355:])
records={}
for role,stem,im in [('background','P08a_bus_driver_bg_v01',bg),('foreground','P08b_bus_driver_fg_v01',fg),('composite','P08_bus_driver_composite_v01',comp)]:
 n=save(im,O/(stem+'_564x278.png'));prev={}
 for sc in [2,4]:
  v=im.resize((564*sc,278*sc),Image.Resampling.NEAREST);prev[sc]=save(v,O/(stem+'_'+str(sc)+'x.png'));assert np.array_equal(np.array(Image.open(ROOT/prev[sc]['path'])),np.array(im).repeat(sc,0).repeat(sc,1))
 records[role]=dict(native=n,preview2x=prev[2],preview4x=prev[4])
for name,c in [('light',(238,229,205)),('dark',(20,46,45))]:
 save(Image.alpha_composite(Image.new('RGBA',SIZE,(*c,255)),fg).convert('RGB'),Q/(name+'_edge_check_564x278.png'))
save(alpha,Q/'foreground_alpha_564x278.png')
rct=dict(schema='ch7-bus-driver-layered-review-v1',status='candidate-pending-owner-review',sourceCommit='6fb43a4405b7a6d08ea09f0459399b00ee9b316f',notForGameplay=True,artwork=records,foregroundTransform=dict(sourceAlphaBounds=list(box),sampledSize=[width,height],offset=list(offset),method='nearest-neighbor, original aspect ratio'),alphaValues=[0,255],foregroundVisibleColors=len(np.unique(rgb[visible],axis=0)),backgroundColors=len(np.unique(np.array(bg).reshape(-1,3),axis=0)),skinRamp=skinpal.tolist(),clothRamp=clothpal.tolist(),fareBoxMaterialAllowed=save(m.astype('uint8')*255,Q/'farebox_allowed.png'),fareBoxMaterialDelta=save(diff.astype('uint8')*255,Q/'farebox_delta.png'),exactOutsideFareboxMask=True,sources=[rec(p) for p in sorted(S.glob('*.png'))],checks=dict(independentPortraitCamera=True,exactNativeComposite=True,binaryAlpha=True,hiddenRGBZero=True,exactNN2xAnd4x=True,fareboxUnobscured=True,sameLayerReuse=True),sameLayerReuse={id:{k:records[k]['native']['sha256'] for k in ('background','foreground')} for id in ('ch7_bus_ticket','ch7_bus_deferred')})
(O/'CH7_BUS_DRIVER_PORTRAIT_RECEIPT.json').write_text(json.dumps(rct,indent=2)+'\n')
print('Foreground',width,height,offset,'Colors',rct['foregroundVisibleColors'],rct['backgroundColors'])
