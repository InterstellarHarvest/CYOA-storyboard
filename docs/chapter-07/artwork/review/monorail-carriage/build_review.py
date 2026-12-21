"""E05a: one fixed cabin plate and four normal, distinct media inserts.
Native compositing is deterministic: a chroma matte is source-only, never a runtime image.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
import json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-carriage');Q=O/'qa';M=O/'media'
SIZE=(314,206)
def rec(p):return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save_mask(name,a):
    p=Q/f'{name}_314x206.png';Image.fromarray(a.astype('uint8')*255).save(p);return rec(p)
def bbox(mask):
    y,x=np.where(mask);return int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)
p1=O/'sources/carriage_matte_imagegen.png';p2=O/'sources/destination_media_atlas_imagegen.png'
# Area prefilter at double native grid then nearest sample at final grid; preserves pixel edges
# while reducing the source's subpixel rail/metal and floor speckle at native resolution.
src=Image.open(p1).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST)
a=np.array(src).astype('int16');r,g,b=a[:,:,0],a[:,:,1],a[:,:,2];yy,xx=np.indices((206,314))
chroma=(r>g+42)&(b>g+30)&(r>105)&(b>75)&(yy<120)
left=chroma&(xx<100);right=chroma&(xx>220)
allowed=left|right
assert left.sum()>4200 and right.sum()>4200 and not (left&right).any()
# Replace temporary matte before foreground quantization. Red emergency handle is NOT in either mask.
a[allowed]=[38,54,57]
fixed=Image.fromarray(a.astype('uint8')).quantize(colors=56,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
# Retain a small intentional red ramp for the covered release by quantizing only its fixed region separately.
# Source shows actual red/cream hardware; no state change or label invented.
emergency=(203,83,217,100)
red=src.crop(emergency).quantize(colors=7,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
fixed.paste(red,emergency[:2])
masks={k:save_mask(k+'_window_allowed_mask',x) for k,x in [('left',left),('right',right)]}
masks['combined']=save_mask('window_allowed_mask',allowed)
fixed_path=Q/'E05_fixed_shell_source_only_314x206.png';fixed.save(fixed_path)
atlas=Image.open(p2).convert('RGB');w,h=atlas.size
assert (w,h)==(1536,1024)
dests=[('city',(0,0,768,512),'E05a_city_clean_v01'),('residential',(768,0,1536,512),'E05b_residential_clean_v01'),('exchange',(0,512,768,1024),'E05c_exchange_clean_v01'),('riverside',(768,512,1536,1024),'E05d_riverside_clean_v01')]
# All eight window inserts share one controlled destination-media palette, no dither.
# Generate an atlas of the actual native-sized crops in order to allocate colors by final pixels.
samples=[]
boxes=[bbox(left),bbox(right)]
for state,box,stem in dests:
    quad=atlas.crop((box[0]+2,box[1]+2,box[2]-2,box[3]-2))
    # Distinct non-overlapping sections of each location; not a repeated identical view.
    for j,(x0,y0,x1,y1) in enumerate(boxes):
        cw,ch=quad.size
        # Source views at matching cross-window horizon, without perspective warping the horizon.
        crop=quad.crop((0 if j==0 else cw//2,45,cw//2 if j==0 else cw,ch-45))
        view=crop.resize((x1-x0,y1-y0),Image.Resampling.NEAREST)
        samples.append(view)
# Pack for one shared palette used by every destination screen.
width=sum(im.width for im in samples);height=max(im.height for im in samples)
packed=Image.new('RGB',(width,height));offset=0
for im in samples:packed.paste(im,(offset,0));offset+=im.width
pal=packed.quantize(colors=34,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
frames=[];records=[]
for i,(state,box,stem) in enumerate(dests):
    f=fixed.copy()
    media=[]
    for j,(mask,bb) in enumerate(zip([left,right],boxes)):
        im=samples[i*2+j].quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB')
        # Preserve fully opaque interior and bezel; exact, binary aperture stencil.
        crop_mask=Image.fromarray(mask[bb[1]:bb[3],bb[0]:bb[2]].astype('uint8')*255)
        f.paste(im,bb[:2],crop_mask)
        p=M/f'{state}_{"left" if j==0 else "right"}_native_insert.png';im.save(p);media.append(rec(p))
    arr=np.array(f);assert np.array_equal(arr[~allowed],np.array(fixed)[~allowed])
    assert not ((arr[:,:,0]>170)&(arr[:,:,2]>150)&(arr[:,:,1]<70)).any()
    frames.append(f)
    p=O/f'{stem}_314x206.png';v=O/f'{stem}_4x.png'
    f.save(p);f.resize((1256,824),Image.Resampling.NEAREST).save(v)
    assert Image.open(v).tobytes()==f.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    delta=np.any(arr!=np.array(frames[0]),axis=2);assert not (delta&~allowed).any()
    records.append(dict(state=state,native=rec(p),preview=rec(v),media=media,deltaMask=save_mask(stem+'_delta_mask',delta),deltaPixels=int(delta.sum()),colors=len(f.getcolors(100000))))
sheet=Image.new('RGB',(648,454),(26,38,42));d=ImageDraw.Draw(sheet)
for i,(f,(s,_,_)) in enumerate(zip(frames,dests)):
    x=6+(i%2)*322;y=6+(i//2)*224;sheet.paste(f,(x,y));d.text((x+4,y+208),s.upper(),fill=(240,233,210))
p=O/'E05_clean_destinations_review_1x.png';p2x=O/'E05_clean_destinations_review_2x.png';sheet.save(p);sheet.resize((1296,908),Image.Resampling.NEAREST).save(p2x)
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
depart=nodes['ch7_mono_depart'];states={x['if']['flagIs'][1] for x in depart['text'] if isinstance(x,dict) and x.get('if',{}).get('flagIs',[None])[0]=='ch7_mono_destination'}
assert states=={x[0] for x in dests}
receipt=dict(productionId='E05',subBatch='clean destination media',status='candidates-pending-owner-review',nativeSize=list(SIZE),source=[rec(p1),rec(p2)],shellSourceOnly=rec(fixed_path),apertureBounds=boxes,aperturePixels=[int(left.sum()),int(right.sum())],sharedMediaPaletteColors=34,exact4x=True,unchangedOutsideWindowMasks=True,frames=records,masks=masks,sheets=[rec(p),rec(p2x)],routing='Review clean journey state, destination city/residential/exchange/riverside. Boarding-to-departure staging, glitch progression, display faults, floor panel and arrival not yet covered; no canonical or runtime binding.')
(O/'CH7_E05_CLEAN_MEDIA_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('Masks',receipt['aperturePixels'],'colors and delta',[(r['state'],r['colors'],r['deltaPixels']) for r in records])
