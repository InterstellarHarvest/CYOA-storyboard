"""E06 source-matte and native media pipeline. No runtime bindings."""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
import hashlib,json,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-controls')
P=O.parent/'monorail-carriage';Q=O/'qa';M=O/'media'
SIZE=(314,206)
def rec(p):
    return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):im.save(p);return rec(p)
def maskfile(mask,p):return save(Image.fromarray(mask.astype('uint8')*255),p)
def exact4(im,p):return save(im.resize((1256,824),Image.Resampling.NEAREST),p)
source=O/'sources/E06_trim_matte_imagegen.png'
atlaspath=P/'sources/destination_media_atlas_imagegen.png'
src=Image.open(source).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST)
a=np.array(src).astype('int16')
r,g,b=a.transpose(2,0,1)
mask=(r>g+45)&(b>g+38)&(r>105)&(b>75)
ys,xs=np.where(mask);bb=(int(xs.min()),int(ys.min()),int(xs.max()+1),int(ys.max()+1));l,t,r,b=bb
print('mask bounds',bb,'pixels',mask.sum())
assert 16000<mask.sum()<28000 and t<26 and b<125
a[mask]=(34,48,52)
shell=Image.fromarray(a.astype('uint8')).quantize(colors=56,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
d=ImageDraw.Draw(shell)
f3=json.loads((O.parent/'monorail-pressure/font3x5.json').read_text())
f4=json.loads((O.parent/'monorail-station-pilot/title-v02/font4x7.json').read_text())
f5=json.loads((O.parent/'monorail-pressure/font5x7.json').read_text())
f5.update({'0':['01110','10001','10011','10101','11001','10001','01110'],'4':['00010','00110','01010','10010','11111','00010','00010']})
f4['—']=['0000','0000','0000','1111','0000','0000','0000']
f4.update({'C':['0111','1000','1000','1000','1000','1000','0111'],'Y':['1001','1001','1001','0110','0010','0010','0010'],'D':['1110','1001','1001','1001','1001','1001','1110'],'J':['0011','0001','0001','0001','1001','1001','0110'],'U':['1001','1001','1001','1001','1001','1001','0110'],'S':['0111','1000','1000','0110','0001','0001','1110']})
f3['—']=['000','000','111','000','000']
ink=(50,55,53);osd=(233,235,212);osdshadow=(23,50,57)
def glyph_points(font,s,x,y):
    pts=[]
    for c in s:
        if c!=' ':
            for iy,row in enumerate(font[c]):
                for ix,v in enumerate(row):
                    if v=='1':pts.append((x+ix,y+iy))
        x+=len(next(iter(font.values()))[0])+1
    return pts
def lettering(font,s,cx,y):
    step=len(next(iter(font.values()))[0])+1
    pts=glyph_points(font,s,cx-(len(s)*step-1)//2,y)
    assert all(not mask[yy,xx] for xx,yy in pts)
    for x,y in pts:d.point((x,y),fill=ink)
lettering(f5,'PANORAMIC VISUAL SYSTEM',171,115)
# Three labels immediately above knobs; warning on independent lower plaque.
lettering(f3,'BRIGHTNESS',120,123)
lettering(f3,'CONTRAST',175,123)
lettering(f3,'VERTICAL HOLD',226,123)
lettering(f4,'FACTORY ADJUSTED — DO NOT ALTER',171,154)
fixed=np.array(shell)
shellpath=Q/'E06_fixed_trim_shell_source_only_314x206.png'
shellrec=save(shell,shellpath);maskrec=maskfile(mask,Q/'E06_screen_allowed_mask_314x206.png')
local=mask[t:b,l:r];w,h=r-l,b-t
# Same four exact E05 atlas halves, centred on the closer screen's upper/middle portion.
# Use the E05 media palette, reconstructed from the saved native inserts; no fresh scenery.
allcolors=sorted({c for p in (P/'media').glob('*_native_insert.png') for c in Image.open(p).convert('RGB').getdata()})
assert len(allcolors)==34,len(allcolors)
pal=Image.new('P',(1,1));pal.putpalette([v for c in allcolors for v in c]+list(allcolors[-1])*(256-len(allcolors)))
atlas=Image.open(atlaspath).convert('RGB')
dests=[('city',(0,0)),('residential',(768,0)),('exchange',(0,512)),('riverside',(768,512))]
def washed(arr):
    lum=(arr.astype('int32')@np.array([30,59,11]))//100
    levels=np.array([(111,117,115),(119,125,123),(127,133,131),(135,141,139),(143,149,147),(151,157,155)],dtype='uint8')
    return levels[np.minimum(5,lum*6//256)]
def roll(arr):
    # Match E05 inverted/rolling seam concept, native viewport-specific phase.
    arr=np.roll(arr[::-1,::-1].copy(),-int(h*.26),axis=0)
    band=h-int(h*.26);arr[band-5:band+5]=(14,22,29)
    # Four soft but discernible static scanlines using existing media colors.
    colors=np.array(allcolors).astype('int32')
    for yy in [int(h*f) for f in (.17,.36,.55,.86)]:
        target=arr[yy].astype('int32')*.76
        arr[yy]=colors[((target[:,None,:]-colors[None,:,:])**2).sum(axis=2).argmin(axis=1)]
    return arr
def dark():
    # Powered dark CRT: only faint broad reflections; no face or protagonist.
    im=Image.new('RGB',(w,h),(34,48,52));dd=ImageDraw.Draw(im)
    dd.polygon([(15,5),(28,5),(75,35),(67,35)],fill=(43,58,61))
    dd.polygon([(24,42),(34,39),(87,69),(77,69)],fill=(39,54,57))
    return np.array(im)
def disabled():return np.full((h,w,3),(16,27,32),dtype='uint8')
def collapse():
    arr=disabled();yy=h//2
    arr[yy,w//9:w-w//9]=(199,222,212)
    arr[yy-1,w//4:3*w//4]=(91,136,129)
    return arr
def stable(arr):
    arr=arr.copy()
    pts=glyph_points(f5,'PLAY',83,15)+glyph_points(f5,'PROGRAM 04',83,26)
    for xx,yy in pts:
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                assert local[yy+dy,xx+dx]
                arr[yy+dy,xx+dx]=osdshadow
    for xx,yy in pts:arr[yy,xx]=osd
    return arr
def frame(arr):
    out=fixed.copy();out[mask]=arr[local]
    assert np.array_equal(out[~mask],fixed[~mask])
    assert not ((out[:,:,0]>170)&(out[:,:,2]>150)&(out[:,:,1]<70)).any()
    return Image.fromarray(out)
frames=[];proofs=[];renders={}
def write(arr,dest,state,proof=False):
    im=frame(arr)
    prefix='E06'+{'rolling':'a','washed':'b','dark':'c','stable':'d','stable_washed':'e','collapse':'f','disabled':'g'}[state]
    stem=f'{prefix}_{dest}_{state}_v01'+('_PROOF' if proof else '')
    root=Q if proof else O
    p=root/f'{stem}_314x206.png';p4=root/f'{stem}_4x.png'
    native=save(im,p);preview=exact4(im,p4)
    assert Image.open(p4).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    delta=np.any(np.array(im)!=fixed,axis=2);assert not(delta&~mask).any()
    overlay=np.zeros((206,314,4),dtype='uint8');overlay[mask,:3]=np.array(im)[mask];overlay[mask,3]=255
    ov=save(Image.fromarray(overlay),M/f'{stem}_screen_overlay_314x206.png')
    assert np.array_equal(np.array(Image.alpha_composite(shell.convert('RGBA'),Image.fromarray(overlay)).convert('RGB')),np.array(im))
    record=dict(destination=dest,state=state,native=native,preview=preview,overlay=ov,colors=len(im.getcolors(100000)),deltaPixels=int(delta.sum()))
    (proofs if proof else frames).append(record);renders[(dest,state)]=im
for dest,(x,y) in dests:
    # Keep E05 left-hand scenery and landmark content; a close camera sees a shorter
    # vertical slice of the same TV image when the trim is pulled down.
    crop=atlas.crop((x+2,y+129,x+384,y+302))
    arr=np.array(crop.resize((w,h),Image.Resampling.NEAREST).quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB'))
    write(roll(arr),dest,'rolling');write(washed(arr),dest,'washed')
    write(stable(arr),dest,'stable',True);write(stable(washed(arr)),dest,'stable_washed',True)
write(dark(),'all','dark')
write(collapse(),'all','collapse',True);write(disabled(),'all','disabled',True)
# Actual node gates from the compact narrative, not invented runtime selectors.
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
c=nodes['ch7_mono_controls'];choices={x['id']:x for x in c['choices']}
assert 'PANORAMIC VISUAL SYSTEM' in c['text'][0]
for key,state in [('brightness','dark'),('brightness_gray','dark'),('contrast','washed')]:
    assert choices[key]['to']=='ch7_mono_controls'
    assert any(x.get('set',{}).get('ch7_mono_display')==state for x in choices[key]['effects'])
for key in ['hold','hold_gray']:
    assert choices[key]['pass']['to']==choices[key]['fail']['to']=='ch7_mono_hazard'
    assert 'PLAY / PROGRAM 04' in choices[key]['pass']['result'][0]
    assert 'bright horizontal line' in choices[key]['fail']['result'][0]
sheet=Image.new('RGB',(970,679),(26,38,42));sd=ImageDraw.Draw(sheet)
for i,(key,im) in enumerate((k,renders[k]) for k in [(d,s) for d,_ in dests for s in ['rolling','washed']]+[('all','dark')]):
    xx=6+(i%3)*322;yy=6+(i//3)*224;sheet.paste(im,(xx,yy));sd.text((xx,yy+208),' / '.join(key).upper(),fill=(238,233,216))
sheetrec=save(sheet,O/'E06_controls_review_1x.png')
receipt=dict(productionId='E06',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,source=rec(source),sourceAtlas=rec(atlaspath),shellSourceOnly=shellrec,screenMask=maskrec,screenBounds=list(bb),screenPixels=int(mask.sum()),unchangedOutsideScreen=True,frames=frames,foldedResultProofs=proofs,sheet=sheetrec,timing='Rolling entry, washed and dark revisits only. Four destinations for visible/washed. Dark shared with no destination media. Folded hold pass/fail leaves E06 for hazard; OSD/collapse/disabled close-up are proof-only; no validated result cue or runtime binding.')
(O/'CH7_E06_TRIM_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('candidates',len(frames),'result proofs',len(proofs),'colors',[(f['destination'],f['state'],f['colors']) for f in frames])
