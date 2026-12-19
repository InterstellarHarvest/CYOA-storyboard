"""E09 closed/ajar door; source-edit pixels only within the door and release."""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np,json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-door');Q=O/'qa'
SIZE=(314,206)
def rec(p):return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):im.save(p);return rec(p)
def ras(p):return Image.open(p).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST)
closed_src=O/'sources/E09_closed_imagegen.png';ajar_src=O/'sources/E09_ajar_imagegen.png'
a=ras(closed_src);b=ras(ajar_src)
# Keep outer chrome jamb, fixed ceiling, seat, floor and plaques from the closed
# source. The edited source is aligned but not assumed pixel-identical.
door=Image.new('L',SIZE);d=ImageDraw.Draw(door)
d.polygon([(79,36),(82,31),(88,28),(108,27),(134,25),(163,24),(176,24),(181,27),(185,32),(186,191),(186,193),(78,193),(78,42)],fill=255)
release=Image.new('L',SIZE);d=ImageDraw.Draw(release)
d.polygon([(212,59),(218,57),(247,57),(264,54),(270,55),(271,75),(274,77),(274,93),(271,95),(270,115),(266,117),(248,113),(213,115),(211,110),(211,62)],fill=255)
dm=np.asarray(door)>0;rm=np.asarray(release)>0;mask=dm|rm
assert not(dm&rm).any()
# Shared palette allocated from the closed source plus masked regions of the
# edited source. Do not import edited surrounding pixels into the final frame.
draft=a.copy();draft.paste(b,(0,0),Image.fromarray(mask.astype('uint8')*255))
atlas=Image.new('RGB',(628,206));atlas.paste(a,(0,0));atlas.paste(draft,(314,0));pal=atlas.quantize(colors=72,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
master=a.quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB')
edited=draft.quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB')
# Reserve the red lever's own small ramp rather than let the large cream
# wall dominate its quantization. The door gap gets a separate neutral/teal
# crop palette so the concrete is not mapped into brown upholstery colors.
rawc=np.array(a).astype('int16');rawo=np.array(draft).astype('int16')
def redmask(arr):
    rr,gg,bb=arr.transpose(2,0,1)
    return rm&(rr>gg+28)&(rr>bb+20)&(gg<135)
reds=np.concatenate([rawc[redmask(rawc)],rawo[redmask(rawo)]]).astype('uint8')
redpal=Image.fromarray(reds.reshape(1,-1,3)).quantize(colors=9,dither=Image.Dither.NONE)
for im,source,raw in [(master,a,rawc),(edited,draft,rawo)]:
    im.paste(source.quantize(palette=redpal,dither=Image.Dither.NONE).convert('RGB'),(0,0),Image.fromarray(redmask(raw).astype('uint8')*255))
gapmask=dm&(np.indices((206,314))[1]>=164)
gap=Image.fromarray(rawo[gapmask].astype('uint8').reshape(1,-1,3)).quantize(colors=14,dither=Image.Dither.NONE)
edited.paste(draft.quantize(palette=gap,dither=Image.Dither.NONE).convert('RGB'),(0,0),Image.fromarray(gapmask.astype('uint8')*255))
f3=json.loads((O.parent/'monorail-pressure/font3x5.json').read_text())
f4=json.loads((O.parent/'monorail-station-pilot/title-v02/font4x7.json').read_text())
f4.update({'G':['0111','1000','1000','1011','1001','1001','0111'],'C':['0111','1000','1000','1000','1000','1000','0111'],'Y':['1001','1001','1001','0110','0010','0010','0010'],'.':['0000','0000','0000','0000','0000','0110','0110']})
ink=(43,47,46)
f4['D']=['1110','1001','1001','1001','1001','1001','1110']
def label(im,font,s,cx,y):
    d=ImageDraw.Draw(im);step=len(next(iter(font.values()))[0])+1;x=cx-(len(s)*step-1)//2
    for c in s:
        if c!=' ':
            for iy,row in enumerate(font[c]):
                for ix,v in enumerate(row):
                    if v=='1':
                        assert not mask[y+iy,x+ix];d.point((x+ix,y+iy),fill=ink)
        x+=step
def labels(im):
    label(im,f4,'EMERGENCY',231,33);label(im,f3,'EXIT RELEASE',231,43)
    label(im,f4,'DO NOT',232,121);label(im,f3,'OPERATE WHILE',232,129);label(im,f4,'IN MOTION.',232,136)
labels(master);labels(edited)
out=master.copy();out.paste(edited,(0,0),Image.fromarray(mask.astype('uint8')*255))
ma=np.array(master);oa=np.array(out);delta=np.any(ma!=oa,axis=2)
assert np.array_equal(ma[~mask],oa[~mask]) and (delta&dm).any() and (delta&rm).any()
records=[]
for suffix,state,im in [('a','closed',master),('b','ajar',out)]:
    p=O/f'E09{suffix}_door_{state}_v01_314x206.png';v=O/f'E09{suffix}_door_{state}_v01_4x.png'
    nr=save(im,p);vr=save(im.resize((1256,824),Image.Resampling.NEAREST),v)
    assert Image.open(v).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    records.append(dict(state=state,native=nr,preview=vr,colors=len(im.getcolors(100000))))
masks=[save(Image.fromarray(m.astype('uint8')*255),Q/f'E09_{n}_mask_314x206.png') for n,m in [('door_allowed',dm),('release_allowed',rm),('delta',delta)]]
ov=np.zeros((206,314,4),dtype='uint8');ov[mask,:3]=oa[mask];ov[mask,3]=255
overlay=save(Image.fromarray(ov),O/'E09_ajar_overlay_314x206.png')
assert np.array_equal(np.array(Image.alpha_composite(master.convert('RGBA'),Image.fromarray(ov)).convert('RGB')),oa)
sheet=Image.new('RGB',(648,232),(26,38,42));d=ImageDraw.Draw(sheet)
for i,(name,im) in enumerate([('CLOSED / COVERED',master),('AJAR / RELEASED',out)]):sheet.paste(im,(6+i*322,6));d.text((6+i*322,214),name,fill=(238,233,216))
srec=save(sheet,O/'E09_door_review_1x.png')
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
assert nodes['ch7_mono_emergency']['scene']==nodes['ch7_mono_door']['scene']=='transportation/monorail_door'
c=next(x for x in nodes['ch7_mono_emergency']['choices'] if x['id']=='pull')
assert c['to']=='ch7_mono_door' and c['effects']['set']['ch7_mono_release_used']
assert 'several inches' in nodes['ch7_mono_door']['text'][0]
receipt=dict(productionId='E09',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,sources=[rec(closed_src),rec(ajar_src)],frames=records,masks=masks,overlay=overlay,sheet=srec,allowedPixels=int(mask.sum()),deltaPixels=int(delta.sum()),unchangedOutsideMasks=int((~mask).sum()),timing='Closed/covered at emergency; ajar/released at door node. No extra boathook, escape pass/fail or walkway-known artwork. Return to E05 arrival on close/fail. No CRT reset; no runtime binding.')
(O/'CH7_E09_DOOR_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print([(r['state'],r['colors']) for r in records],receipt['allowedPixels'],receipt['deltaPixels'],receipt['unchangedOutsideMasks'])
