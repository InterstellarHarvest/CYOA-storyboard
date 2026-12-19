"""E05c native pixel panel states; one physical plate and independent binary alpha overlays."""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
import math,json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-floor-panel');P=O.parent/'monorail-carriage';D=O.parent/'monorail-display';Q=O/'qa';A=O/'overlays'
SIZE=(314,206)
def rec(p):return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def mask(poly):
    m=Image.new('L',SIZE);ImageDraw.Draw(m).polygon(poly,fill=255);return m
def imgmask(p):return np.asarray(Image.open(p).convert('L'))>0
def save_mask(name,a):
    p=Q/f'{name}_314x206.png';Image.fromarray(a.astype('uint8')*255).save(p);return rec(p)
clean=json.loads((P/'CH7_E05_CLEAN_MEDIA_RECEIPT.json').read_text())
display=json.loads((D/'CH7_E05_DISPLAY_RECEIPT.json').read_text())
# Both receipt formats retained unchanged; clean uses local paths, display uses review-relative paths.
parents=[(P/f['native']['path'],f['state'],'clean',f['native']['sha256']) for f in clean['frames']]+[(O.parent/f['native']['path'],f['destination'],f['state'],f['native']['sha256']) for f in display['frames']]
par=parents[0][0];base=Image.open(par).convert('RGB');orig=np.array(base);palette=set(map(tuple,orig.astype(int).reshape(-1,3)))
def nearest(rgb):return min(palette,key=lambda c:sum((i-j)**2 for i,j in zip(c,rgb)))
# Exact placement of the source cream plate on the chrome base of LEFT bench.
panel_poly=[(83,166),(95,157),(96,158),(96,166),(95,169),(85,177),(83,178)]
panel_mask=mask(panel_poly);panel=np.zeros((206,314,4),dtype='uint8');pm=np.array(panel_mask)>0
panel[pm,:3]=orig[pm];panel[pm,3]=255
plate=Image.fromarray(panel)
# Fixed recess. Small dark chamfer and shallow shadow only; linkage revelation belongs to E08.
RIM=nearest((91,88,91));SHADOW=nearest((38,54,57));DEPTH=nearest((63,73,81))
CREAM=nearest((235,199,164));HIGHLIGHT=nearest((249,219,182));EDGE=nearest((185,168,162))
FLOOR_SHADOW=nearest((148,139,134))
recess=base.copy();d=ImageDraw.Draw(recess)
d.polygon(panel_poly,fill=RIM)
d.polygon([(84,167),(95,159),(95,166),(85,176),(84,176)],fill=SHADOW)
d.line([(85,167),(85,175),(95,166)],fill=DEPTH)
def moved_plate(dx,dy,angle=0,pivot=(95,158)):
    # Inverse affine map: source plate pivots about existing upper fastener.
    rad=math.radians(angle);c,s=math.cos(rad),math.sin(rad);px,py=pivot
    # Forward x'=px+dx+c(x-px)-s(y-py), y'=py+dy+s(x-px)+c(y-py).
    # Inverse source coords using pixel-grid nearest sample.
    tx=px-c*(px+dx)-s*(py+dy);ty=py+s*(px+dx)-c*(py+dy)
    return plate.transform(SIZE,Image.Transform.AFFINE,(c,s,tx,-s,c,ty),Image.Resampling.NEAREST)
def draw_floor_panel(im):
    d=ImageDraw.Draw(im)
    # Same cream hardware, laid face-up on aisle, thin edge and restrained contact shadow.
    d.polygon([(101,183),(120,174),(130,181),(129,183),(110,192),(101,187)],fill=FLOOR_SHADOW)
    d.polygon([(101,182),(120,174),(128,180),(128,182),(109,190),(101,184)],fill=RIM)
    d.polygon([(102,182),(120,175),(127,180),(109,188)],fill=CREAM)
    d.line([(102,182),(120,175),(127,180)],fill=HIGHLIGHT)
    d.line([(103,184),(109,188),(127,180)],fill=EDGE)
    # Two attachment points reused from plate; not invented labels/screws outside it.
    d.point((105,182),fill=RIM);d.point((122,179),fill=RIM)
    return im
states=[('loose','E05m_panel_loose_v01'),('hanging','E05n_panel_hanging_v01'),('detached','E05o_panel_detached_v01')]
renders={}
for state,_ in states:
    im=recess.copy()
    if state=='loose':
        # Plate shifts outward a couple of pixels with slight edge gap, still covers opening.
        p=moved_plate(2,1,-3);im.paste(p,(0,0),p.getchannel('A'))
    elif state=='hanging':
        # Other fasteners release, far upper corner remains fixed; near edge swings down toward aisle.
        p=moved_plate(0,0,-37);im.paste(p,(0,0),p.getchannel('A'))
    else:im=draw_floor_panel(im)
    renders[state]=im
# Fixed, conservative allowed ROI: aperture and adjacent aisle only. No seat/window/door/armrest changes.
allowed=np.asarray(mask([(82,155),(98,155),(104,166),(108,173),(132,172),(132,193),(100,193),(82,180)]))>0
win=imgmask(P/'qa/window_allowed_mask_314x206.png')
assert not(allowed&win).any()
allowed_rec=save_mask('floor_panel_allowed_mask',allowed);src_rec=save_mask('original_plate_source_mask',pm)
records=[];overlays={};deltas={}
for state,stem in states:
    im=renders[state];arr=np.array(im);delta=np.any(arr!=orig,axis=2)
    if (delta&~allowed).any():
        yy,xx=np.where(delta&~allowed);raise AssertionError((state,list(zip(xx,yy))))
    assert np.array_equal(arr[~allowed],orig[~allowed]) and set(map(tuple,arr.reshape(-1,3)))<=palette
    overlay=np.zeros((206,314,4),dtype='uint8');overlay[delta,:3]=arr[delta];overlay[delta,3]=255
    assert set(np.unique(overlay[:,:,3]))=={0,255} and np.all(overlay[~delta]==0)
    ov=Image.fromarray(overlay);overlays[state]=ov;deltas[state]=delta
    op=A/f'{stem}_overlay_314x206.png';ov.save(op)
    p=O/f'{stem}_314x206.png';p4=O/f'{stem}_4x.png';im.save(p);im.resize((1256,824),Image.Resampling.NEAREST).save(p4)
    rebuilt=base.copy();rebuilt.paste(ov,(0,0),ov.getchannel('A'));assert rebuilt.tobytes()==im.tobytes()
    assert Image.open(p4).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    records.append(dict(state=state,native=rec(p),preview=rec(p4),deltaMask=save_mask(stem+'_delta_mask',delta),overlay=rec(op),deltaParent=rec(par),deltaPixels=int(delta.sum()),colors=len(im.getcolors(100000))))
# All 32 media bases 4 clean + 28 display; no combinatorial runtime assets or bindings.
probes=0
for p,dest,state,digest in parents:
    assert rec(p)['sha256']==digest
    im=Image.open(p).convert('RGB');a=np.array(im)
    assert np.array_equal(a[allowed],orig[allowed])
    for key,ov in overlays.items():
        merged=im.copy();merged.paste(ov,(0,0),ov.getchannel('A'));c=np.array(merged)
        delta=np.any(c!=a,axis=2)
        assert np.array_equal(delta,deltas[key]) and np.array_equal(c[win],a[win]) and np.array_equal(c[allowed],np.array(renders[key])[allowed])
        probes+=1
# Explicit combination proof: disabled city window + hanging plate, not a binding candidate.
dp=D/'E05k_city_disabled_v01_314x206.png';proof=Image.open(dp).convert('RGB');ov=overlays['hanging'];proof.paste(ov,(0,0),ov.getchannel('A'))
pp=Q/'E05_hanging_disabled_PROOF_314x206.png';pp4=Q/'E05_hanging_disabled_PROOF_4x.png';proof.save(pp);proof.resize((1256,824),Image.Resampling.NEAREST).save(pp4)
# Four-way comparison, exact nearest-neighbor enlarged crops of native floor area only.
crop=(72,150,135,196);sheet=Image.new('RGB',(4*67,61),(23,35,38));sd=ImageDraw.Draw(sheet)
for i,(label,im) in enumerate([('CLOSED',base)]+[(s.upper(),renders[s]) for s,_ in states]):
    x=2+i*67;sheet.paste(im.crop(crop),(x,2));sd.text((x,48),label,fill=(239,232,211))
rp=O/'E05_panel_states_detail_4x.png';sheet.resize((sheet.width*4,sheet.height*4),Image.Resampling.NEAREST).save(rp)
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
panelnode=nodes['ch7_mono_panel'];assert len(panelnode['text'])==4
assert panelnode['text'][1]['if']=={'notFlag':'ch7_mono_pressure_survived'}
assert panelnode['text'][2]['if']=={'flagIs':['ch7_mono_pressure','increased']}
assert panelnode['text'][3]['if']=={'flagIs':['ch7_mono_pressure','decreased']}
for k,id in [('ch7_mono_increased','rack'),('ch7_mono_decreased','wedge')]:
    ch=next(c for c in nodes[k]['choices'] if c['id']==id);assert ch['pass']['to']=='ch7_mono_panel'
receipt=dict(productionId='E05',subBatch='physical floor panel',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,sourcePanelMask=src_rec,allowedMask=allowed_rec,allowedPixels=int(allowed.sum()),allColorsFromMaster=True,exactOutsideDelta=True,overlayAlpha=[0,255],hiddenRGBZero=True,validatedBaseFrames=len(parents),compositionProbes=probes,frames=records,detail=rec(rp),combinedProof=[rec(pp),rec(pp4)],timing='Only ch7_mono_panel: normal without surviving pressure incident rattled loose; increased survival hanging, decreased survival on floor. No early external view or linkage. Independent overlay source; renderer composition not integrated.')
(O/'CH7_E05_PANEL_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('frames',[(r['state'],r['deltaPixels'],r['colors']) for r in records],'probes',probes,'allowed',int(allowed.sum()))
