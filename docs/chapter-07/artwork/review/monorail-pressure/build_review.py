"""E04 review: one source, native lettering and mechanically local pressure pointers."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import math,json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-pressure');Q=O/'qa';SIZE=(314,206)
Q.mkdir(exist_ok=True)
fonts=[json.loads((O/f'font{x}.json').read_text()) for x in ('5x7','3x5')]
def text(im,s,cx,y,ink,small=False):
    font=fonts[int(small)];pitch=4 if small else 6;x=cx-(len(s)*pitch-1)//2
    d=ImageDraw.Draw(im)
    for c in s:
        for yy,row in enumerate(font[c]):
            for xx,v in enumerate(row):
                if v=='1': d.point((x+xx,y+yy),fill=ink)
        x+=pitch
def rec(p):
    return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save_mask(name,arr):
    p=Q/f'{name}_314x206.png';Image.fromarray(arr.astype('uint8')*255).save(p);return rec(p)
source_path=O/'sources/underplatform_pressure_imagegen.png'
source=Image.open(source_path).convert('RGB').resize(SIZE,Image.Resampling.NEAREST).quantize(colors=80,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
base=source.copy();d=ImageDraw.Draw(base)
# Choose colors already present in source, preserving the original material palette.
palette=[c for n,c in source.getcolors(100000)]
def nearest(rgb):return min(palette,key=lambda c:sum((i-j)**2 for i,j in zip(c,rgb)))
ink=nearest((26,54,59));ivory=nearest((249,231,200));cream=source.getpixel((248,56))
dark=nearest((34,51,58));light=nearest((219,225,214))
d.rectangle((216,52,280,75),fill=cream)
for s,y in [('PASSENGER',53),('COMFORT',61),('SYSTEM',69)]:text(base,s,248,y,ink)
d.rectangle((218,160,278,168),fill=source.getpixel((220,161)))
text(base,'DO NOT ADJUST.',248,162,ink,True)
def ellipse_mask(box):
    im=Image.new('L',SIZE);ImageDraw.Draw(im).ellipse(box,fill=255);return np.asarray(im)>0
def rect_mask(boxes):
    im=Image.new('L',SIZE)
    for box in boxes:ImageDraw.Draw(im).rectangle(box,fill=255)
    return np.asarray(im)>0
letter=rect_mask([(216,52,280,75),(218,160,278,168)])
assert not np.any(np.any(np.array(base)!=np.array(source),axis=2)&~letter)
masks=[save_mask('lettering_allowed_mask',letter),save_mask('lettering_delta_mask',np.any(np.array(base)!=np.array(source),axis=2))]
# Nine fixed, unnumbered gauge graduations; no invented units.
def pt(cx,cy,r,a):return (round(cx+r*math.cos(math.radians(a))),round(cy+r*math.sin(math.radians(a))))
d=ImageDraw.Draw(base)
for a in range(-150,-29,15):
    d.line([pt(248,104,15,a),pt(248,104,19,a)],fill=ink,width=1)
gauge=ellipse_mask((227,83,269,125));gauge_pointer=ellipse_mask((231,87,265,121));dial=ellipse_mask((242,137,254,149))
assert not np.any(gauge_pointer&dial)
masks.extend([save_mask('gauge_pointer_allowed_mask',gauge_pointer),save_mask('dial_pointer_allowed_mask',dial),save_mask('pressure_state_allowed_mask',gauge_pointer|dial)])
needle=(145,61,37)
states=[('normal','E04a_underplatform_normal_v01',-90),('increased','E04b_pressure_increased_v01',-35),('decreased','E04c_pressure_decreased_v01',-145)]
frames=[];records=[]
for state,stem,a in states:
    im=base.copy();d=ImageDraw.Draw(im)
    d.line([(248,104),pt(248,104,15,a)],fill=needle,width=2)
    d.ellipse((246,102,250,106),fill=ink);d.point((247,103),fill=light)
    d.line([(248,143),pt(248,143,5,a)],fill=light,width=2)
    frames.append(im)
    p=O/f'{stem}_314x206.png';preview=O/f'{stem}_4x.png';im.save(p);im.resize((1256,824),Image.Resampling.NEAREST).save(preview)
    assert Image.open(preview).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    diff=np.any(np.array(im)!=np.array(frames[0]),axis=2)
    assert not np.any(diff&~(gauge_pointer|dial))
    mask=save_mask(f'{stem}_delta_mask',diff)
    records.append(dict(state=state,native=rec(p),preview=rec(preview),deltaMask=mask,deltaPixels=int(diff.sum()),colors=len(im.getcolors(100000)),pointerAngle=a))
assert all(set(im.getdata())==set(frames[0].getdata()) for im in frames)
sheet=Image.new('RGB',(966,230),(27,39,44));ds=ImageDraw.Draw(sheet)
for i,(im,(state,stem,a)) in enumerate(zip(frames,states)):
    x=6+i*322;sheet.paste(im,(x,6));ds.text((x+4,215),state.upper(),fill=(240,232,207))
p=O/'E04_pressure_states_review_1x.png';sheet.save(p)
p2=O/'E04_pressure_states_review_2x.png';sheet.resize((1932,460),Image.Resampling.NEAREST).save(p2)
detail=Image.new('RGB',(144,78),(27,39,44))
for i,im in enumerate(frames):detail.paste(im.crop((225,77,271,155)),(i*48,0))
p3=O/'E04_pointer_detail_4x.png';detail.resize((576,312),Image.Resampling.NEAREST).save(p3)
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
n=nodes['ch7_mono_pressure_dial'];assert n['scene']==nodes['ch7_mono_structure']['scene']=='transportation/monorail_underplatform'
assert 'PASSENGER COMFORT SYSTEM\nAUTOMATIC PRESSURE REGULATION\nDO NOT ADJUST.' in n['text']
for k,flag in [('increase','increased'),('decrease','decreased')]:
    c=next(c for c in n['choices'] if c['id']==k)
    assert c['to']=='ch7_monorail' and c['effects']['set']['ch7_mono_pressure']==flag and c['result']
receipt=dict(productionId='E04',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,unchangedBackground=True,identicalPalettes=True,source=rec(source_path),frames=records,masks=masks,sheets=[rec(p),rec(p2),rec(p3)],timing='Physical flag; only when E04 is actually displayed. Folded adjustment results lead to E01. No result-scoped override or runtime activation.',recovery='Original ImageGen PNG recovered from saved Library source after workspace reset; native build reconstructed from prior checkpoint parameters, validated anew.')
(O/'CH7_E04_PRESSURE_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps({k:receipt[k] for k in ('exact4x','unchangedBackground','identicalPalettes')}));print([(r['state'],r['deltaPixels'],r['colors']) for r in records])
