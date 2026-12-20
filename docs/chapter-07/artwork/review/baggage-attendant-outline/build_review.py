"""Local ImageGen outline reduction, native material remap; exact outside figure mask."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import hashlib,json,subprocess
O=Path(__file__).resolve().parent;R=O.parent;Q=O/'qa';ROOT=O.parents[4]
P=R/'baggage-outbound/G06_loading_platform_v01_314x206.png';S=O/'sources/G06_outline_reduction_imagegen.png'
SIZE=(314,206)
def rec(p):
 p=Path(p);return dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip())
def save(a,p):
 if isinstance(a,np.ndarray):a=Image.fromarray(a)
 a.save(p,optimize=True);return rec(p)
old=np.array(Image.open(P).convert('RGB'));src=np.array(Image.open(S).convert('RGB').resize(SIZE,Image.Resampling.NEAREST))
# Tight union of the previous and revised person silhouettes, with one pixel of
# local edge clearance to remove the old contour. No sign, arm or vehicle.
coords=[(25,77),(29,72),(42,72),(48,75),(49,83),(49,88),(45,94),(42,96),(48,100),(52,99),(58,102),(58,107),(54,113),(55,118),(50,124),(45,126),(46,132),(47,144),(45,152),(44,170),(45,182),(48,185),(54,186),(55,192),(39,194),(28,196),(18,194),(17,190),(21,182),(20,160),(22,146),(20,146),(20,132),(17,130),(15,124),(14,115),(15,107),(17,101),(24,96),(28,94),(26,90),(26,85),(24,82)]
m=Image.new('L',SIZE);ImageDraw.Draw(m).polygon(coords,fill=255);mask=np.array(m)>0
# Independently sample the new figure material colors; keep the baseline palette
# available so adjacent architectural colors can remain compatible.
vals=src[mask];q=Image.fromarray(vals.reshape(1,-1,3)).quantize(colors=39,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
local=np.unique(np.array(q).reshape(-1,3),axis=0)
pal=np.unique(np.concatenate((np.unique(old.reshape(-1,3),axis=0),local),axis=0),axis=0).astype(np.int32)
dist=np.sum((vals.astype(np.int32)[:,None,:]-pal[None,:,:])**2,axis=2)
after=old.copy();after[mask]=pal[dist.argmin(1)].astype('uint8')
difference=np.any(old!=after,axis=2);assert not np.any(difference&~mask)
n=O/'G06_loading_platform_v02_natural_npc_edges_314x206.png';v=O/'G06_loading_platform_v02_natural_npc_edges_4x.png'
native=save(after,n);preview=save(Image.fromarray(after).resize((1256,824),Image.Resampling.NEAREST),v)
assert Image.open(n).mode=='RGB' and Image.open(n).size==SIZE and np.array_equal(np.array(Image.open(v)),after.repeat(4,0).repeat(4,1))
maskrec=save(mask.astype('uint8')*255,Q/'G06_npc_allowed_mask.png')
deltarec=save(difference.astype('uint8')*255,Q/'G06_npc_delta_mask.png')
# comparison at exact 4x native game pixels
box=(8,69,61,198);w=(box[2]-box[0])*4;h=(box[3]-box[1])*4
im=Image.new('RGB',(2*(w+8)+8,h+26),'#26282a');d=ImageDraw.Draw(im)
for i,(label,a) in enumerate([('Before — outlined',old),('Corrected — material edges',after)]):
 x=i*(w+8)+8;d.text((x,4),label,fill='white');im.paste(Image.fromarray(a).crop(box).resize((w,h),Image.Resampling.NEAREST),(x,20))
detail=save(im,O/'G06_NPC_OUTLINE_BEFORE_AFTER_4x.png')
receipt=dict(schema='ch7-g06-npc-outline-review-v1',parent='4d03e1c9d23ce274cdfb211b41b4aa3366aea196',status='candidate-pending-owner-review',method='ImageGen localized outline reduction using G06 and approved B08 NPC reference; NN native sampling and localized union silhouette mask; no global re-render applied.',prior=rec(P),source=rec(S),native=native,preview4x=preview,allowedMask=maskrec,deltaMask=deltarec,changedPixels=int(difference.sum()),exactOutsideMask=True,exactNearestNeighbor4x=True,sourceLocalRamp=local.tolist(),comparison=detail)
(O/'CH7_G06_NPC_OUTLINE_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Changed pixels',difference.sum(),'of allowed',mask.sum(),'colors',len(np.unique(after.reshape(-1,3),axis=0)))
