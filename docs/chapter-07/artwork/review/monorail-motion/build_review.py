"""E08 native source, fixed labels and localized rotary switch state; review only."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-motion');Q=O/'qa';S=O/'sources/E08_assembly_imagegen.png'
SIZE=(314,206)
def rec(p):return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):im.save(p);return rec(p)
src=Image.open(S).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST)
master=src.quantize(colors=64,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
d=ImageDraw.Draw(master);f3=json.loads((O.parent/'monorail-pressure/font3x5.json').read_text());f5=json.loads((O.parent/'monorail-pressure/font5x7.json').read_text())
ink=(43,47,46)
f3['K']=['101','101','110','101','101']
def label(font,s,cx,y,space=None):
    def width(ch):return (space if space is not None else len(next(iter(font.values()))[0])+1) if ch==' ' else len(font[ch][0])+1
    x=cx-(sum(width(ch) for ch in s)-1)//2
    for ch in s:
        if ch!=' ':
            for iy,row in enumerate(font[ch]):
                for ix,v in enumerate(row):
                    if v=='1':d.point((x+ix,y+iy),fill=ink)
        x+=width(ch)
# All text in the compact nodes, split over physically plausible existing plates.
label(f5,'PASSENGER',84,49)
label(f5,'MOTION ASSEMBLY',84,56)
label(f3,'SIMULATED ACCELERATION',84,64)
label(f3,'SIMULATED BRAKING',84,70)
label(f3,'SIMULATED CORNERING',84,76)
label(f3,'KEEP CLEAR DURING',84,82)
label(f3,'TRANSPORTATION.',84,88)
label(f3,'MOTION SYSTEM',240,55)
label(f3,'MAIN SUPPLY',240,62)
label(f3,'RUN',222,79)
label(f3,'STOP',260,79)
label(f3,'DO NOT INTERRUPT',240,94,space=1)
label(f3,'PASSENGER',240,100)
label(f3,'MOVEMENT.',240,106)
label(f3,'TV',289,70)
# Source has a black rotary lever and white vertical pointer. Rotate only inner
# disc pixels around its centre by 90 degrees; ring and label remain exact.
base=np.array(master);yy,xx=np.indices((206,314));cx,cy=240,81
# Mask slightly inset into the existing switch face; never the rim or screws.
mask=(xx-cx)**2+(yy-cy)**2<=6.6**2
def state(which):
    out=base.copy();ys,xs=np.where(mask);dx=xs-cx;dy=ys-cy
    # inverse nearest integer 90° rotations; no new colors or interpolation.
    if which=='run':sx=cx-dy;sy=cy+dx
    else:sx=cx+dy;sy=cy-dx
    out[ys,xs]=base[sy,sx]
    return Image.fromarray(out)
rows=[];imgs={}
for n,st in [('a','run'),('b','stop')]:
    im=state(st);imgs[st]=im
    p=O/f'E08{n}_motion_{st}_v01_314x206.png';v=O/f'E08{n}_motion_{st}_v01_4x.png'
    nrec=save(im,p);vrec=save(im.resize((1256,824),Image.Resampling.NEAREST),v)
    assert Image.open(v).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    rows.append(dict(state=st,native=nrec,preview=vrec,colors=len(im.getcolors(100000))))
a=np.array(imgs['run']);b=np.array(imgs['stop']);delta=np.any(a!=b,axis=2)
assert not (delta&~mask).any() and delta.any() and np.array_equal(a[~mask],b[~mask])
mrec=save(Image.fromarray(mask.astype('uint8')*255),Q/'E08_switch_allowed_mask_314x206.png')
drec=save(Image.fromarray(delta.astype('uint8')*255),Q/'E08_switch_delta_mask_314x206.png')
overlay=np.zeros((206,314,4),dtype='uint8');overlay[mask,:3]=b[mask];overlay[mask,3]=255
ov=save(Image.fromarray(overlay),O/'E08_stop_switch_overlay_314x206.png')
assert np.array_equal(np.array(Image.alpha_composite(imgs['run'].convert('RGBA'),Image.fromarray(overlay)).convert('RGB')),b)
sheet=Image.new('RGB',(648,232),(26,38,42));dd=ImageDraw.Draw(sheet)
for i,st in enumerate(['run','stop']):sheet.paste(imgs[st],(6+i*322,6));dd.text((6+i*322,214),st.upper(),fill=(238,233,216))
sheetrec=save(sheet,O/'E08_switch_review_1x.png')
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
assert nodes['ch7_mono_assembly']['scene']==nodes['ch7_mono_connections']['scene']=='transportation/monorail_motion_assembly'
choice=next(c for c in nodes['ch7_mono_connections']['choices'] if c['id']=='stop')
assert choice['effects']['set']['ch7_mono_motion_stopped'] and choice['to']=='ch7_mono_assembly'
assert 'television power is separate' in nodes['ch7_mono_connections']['text'][0]
receipt=dict(productionId='E08',status='candidate-pending-owner-review',nativeSize=list(SIZE),exact4x=True,source=rec(S),frames=rows,switchAllowedMask=mrec,switchDeltaMask=drec,deltaPixels=int(delta.sum()),allowedPixels=int(mask.sum()),untouchedOutsideSwitch=int(314*206-mask.sum()),stopOverlay=ov,sheet=sheetrec,timing='One E08 view for assembly and connections. Explicit stopped flag only switches RUN to STOP. Degraded pressure survival not stopped. No CRT reset, no expanded periscope view, no cue binding or runtime change.')
(O/'CH7_E08_MOTION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print([(r['state'],r['colors']) for r in rows],receipt['deltaPixels'],receipt['allowedPixels'])
