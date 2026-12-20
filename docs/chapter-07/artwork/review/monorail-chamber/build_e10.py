"""E10 review assets from two recovered ImageGen sources, no runtime binding."""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np, hashlib, json, subprocess
O=Path(__file__).parent
Q=O/'qa'
SIZE=(314,206)
def rec(p):
    return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def raster(p):
    return Image.open(p).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST)
def save(im,p):
    im.save(p)
    return rec(p)
level_src=O/'sources/E10_level_imagegen.png'
lean_src=O/'sources/E10_leaning_imagegen.png'
a=raster(level_src); b=raster(lean_src)
# Union of carriage silhouette, mounting beam and articulated piston positions.
# Preserve the cabinets, floor, pedestal face, ceiling, arrow and stair structure.
mask=Image.new('L',SIZE)
d=ImageDraw.Draw(mask)
d.polygon([(19,68),(39,49),(61,38),(94,38),(133,39),(180,39),(220,40),(259,42),(282,45),(283,57),(293,65),(294,84),(293,106),(281,112),(259,114),(245,116),(244,119),(56,118),(50,110),(29,105),(18,95),(17,81)],fill=255)
d.polygon([(65,102),(243,104),(246,115),(243,129),(245,144),(236,148),(69,148),(63,140),(63,127),(57,114)],fill=255)
# Landing is tied to the physical chamber. Keep the front railing and stairs in
# fixed positions; allow only the edge of the opening at the carriage threshold.
d.polygon([(261,92),(267,91),(275,101),(281,111),(292,120),(313,130),(313,205),(242,205),(242,152),(254,133),(261,118)],fill=0)
M=np.array(mask)>0
draft=a.copy(); draft.paste(b,(0,0),mask)
atlas=Image.new('RGB',(628,206)); atlas.paste(a,(0,0));atlas.paste(draft,(314,0))
pal=atlas.quantize(colors=90,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
level=a.quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB')
lean=draft.quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB')
A=np.array(level); B=np.array(lean)
delta=(A!=B).any(axis=2)
assert not (delta&~M).any()
rgba=np.zeros((206,314,4),dtype='uint8')
rgba[:,:,:3][delta]=B[delta];rgba[:,:,3][delta]=255
overlay=Image.fromarray(rgba)
assert np.array_equal(np.array(Image.alpha_composite(level.convert('RGBA'),overlay).convert('RGB')),B)
frames=[]
for state,im,name in [('level',level,'E10a_chamber_level_v01'),('leaning',lean,'E10b_chamber_leaning_v01')]:
    n=O/(name+'_314x206.png');p=O/(name+'_4x.png')
    native=save(im,n); preview=save(im.resize((1256,824),Image.Resampling.NEAREST),p)
    assert Image.open(n).size==SIZE and Image.open(n).mode=='RGB'
    assert np.array_equal(np.array(Image.open(p)),np.repeat(np.repeat(np.array(im),4,axis=0),4,axis=1))
    frames.append(dict(state=state,native=native,preview=preview,colors=len(im.getcolors(100000))))
comparison=Image.new('RGB',(628,206));comparison.paste(level,(0,0));comparison.paste(lean,(314,0))
receipt=dict(productionId='E10',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,sources=[rec(level_src),rec(lean_src)],frames=frames,allowedMask=save(mask,Q/'E10_motion_allowed_mask_314x206.png'),deltaMask=save(Image.fromarray(delta.astype('uint8')*255),Q/'E10_delta_mask_314x206.png'),overlay=save(overlay,O/'E10_leaning_overlay_314x206.png'),sheet=save(comparison,O/'E10_chamber_review_1x.png'),allowedPixels=int(M.sum()),deltaPixels=int(delta.sum()),unchangedOutsideMask=int((~M).sum()),timing='Level iff ch7_mono_motion_stopped; otherwise leaning. Same camera, fixed room. No distinct platform inspection or pressure result scene.')
(O/'CH7_E10_CHAMBER_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ['allowedPixels','deltaPixels','unchangedOutsideMask']},indent=2))
print([f['colors'] for f in frames])
