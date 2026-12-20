"""E05b: deterministic CRT states on the committed E05a cabin.
No generated/mutable background. Primary pane is the left aperture only.
"""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np
import json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-display');P=O.parent/'monorail-carriage';Q=O/'qa'
SIZE=(314,206)
def rec(p):
    return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def getmask(p):return np.asarray(Image.open(p).convert('L'))>0
left=getmask(P/'qa/left_window_allowed_mask_314x206.png');right=getmask(P/'qa/right_window_allowed_mask_314x206.png')
assert int(left.sum())==4652 and int(right.sum())==4499 and not(left&right).any()
y,x=np.where(left);bb=(int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1));l,t,r,b=bb
local=left[t:b,l:r];w,h=r-l,b-t
font=json.loads((O.parent/'monorail-pressure/font5x7.json').read_text())
font.update({'0':['01110','10001','10011','10101','11001','10001','01110'],'4':['00010','00110','01010','10010','11111','00010','00010']})
INK=(23,50,57);BAND=(14,22,29);BLACK=(16,27,32);PALE=(233,235,212)
# Small, hard native raster letters, not a floating UI panel.
def label(a,s,x,y):
    # Raster OSD at readable 5x7 native size. One-pixel dark keyline ensures
    # contrast against both ivory facades and blue sky, like a period TV overlay.
    points=[]
    for c in s:
        for iy,row in enumerate(font[c]):
            for ix,v in enumerate(row):
                if v=='1':points.append((x+ix,y+iy))
        x+=6
    for xx,yy in points:
        for dy in (-1,0,1):
            for dx in (-1,0,1):
                assert local[yy+dy,xx+dx]
                a[yy+dy,xx+dx]=INK
    for xx,yy in points:a[yy,xx]=PALE
def dim(a,rows,factor):
    # Select existing nearest materials. Avoid palette explosion from darkening every color.
    palette=np.unique(a.reshape(-1,3),axis=0).astype('int32')
    for y in rows:
        src=a[y].astype('int32');target=src*factor
        near=((target[:,None,:]-palette[None,:,:])**2).sum(axis=2).argmin(axis=1)
        a[y]=palette[near].astype('uint8')
def birds(a):
    # Seven small, distinct bird silhouettes in the left sky, one with a shortened left wing.
    # Search for one coherent formation entirely in the actual blue sky.
    R,G,B=a.astype(int).transpose(2,0,1)
    sky=(B>G+8)&(G>R+27)&(B>145)&local
    forms=[
      [(0,0),(6,2),(12,4),(18,6),(24,8),(11,9),(18,11)],
      [(0,6),(5,3),(10,0),(15,3),(20,6),(7,8),(13,10)],
      [(0,0),(4,2),(8,4),(12,6),(16,8),(7,7),(12,10)],
      [(0,0),(5,0),(10,0),(15,1),(3,4),(8,4),(13,5)],
      [(0,0),(4,0),(8,0),(12,0),(3,3),(7,3),(11,3)]]
    best=None
    for form in forms:
        glyph=[[(0,0),(1,1),(2,0)] if i!=4 else [(1,1),(2,0)] for i in range(7)]
        pts=[(dx+gx,dy+gy) for i,(dx,dy) in enumerate(form) for gx,gy in glyph[i]]
        for y in range(1,31):
            for x in range(1,w-max(p[0] for p in pts)-1):
                if any(not local[y+dy,x+dx] for dx,dy in pts):continue
                score=sum(bool(sky[y+dy,x+dx]) for dx,dy in pts)
                if best is None or score>best[0]:best=(score,x,y,pts,form)
                if score==len(pts):break
            if best and best[0]==len(pts):break
        if best and best[0]==len(pts):break
    assert best and best[0]>=18,best
    _,x,y,pts,form=best
    for dx,dy in pts:a[y+dy,x+dx]=INK
    return dict(skyPixels=best[0],birdPixels=len(pts),centers=[(l+x+dx+1,t+y+dy+1) for dx,dy in form],repeat='One static representative formation; repeat is narrative, not animation.')
def washed(a):
    lum=(a.astype('int32')@np.array([30,59,11]))//100
    # Deliberately faint TV picture: 6 low-contrast gray-green luminance steps, no global effect.
    levels=np.array([(111,117,115),(119,125,123),(127,133,131),(135,141,139),(143,149,147),(151,157,155)],dtype='uint8')
    return levels[np.minimum(5,lum*6//256)]
def dark(a):
    # Dark powered glass: low-contrast lamp reflections, no landscape and no person/face.
    a[:]=(34,48,52)
    img=Image.fromarray(a);d=ImageDraw.Draw(img)
    d.polygon([(3,6),(10,6),(37,33),(30,33)],fill=(43,58,61))
    d.polygon([(0,52),(17,52),(27,63),(6,63)],fill=(39,54,57))
    return np.array(img)
def dead(a):a[:]=BLACK;return a
def roll(a):
    # A representative phase: source media upside down and vertical roll wrap; seam black band.
    a=np.roll(a[::-1,::-1].copy(),-18,axis=0)
    band=h-18;a[band-4:band+3]=BAND
    dim(a,[12,25,38,62],.72)
    return a
types=['scanlines','rolling','dark','washed','stable','stable_washed','disabled']
prefix=dict(zip(types,['E05e','E05f','E05g','E05h','E05i','E05j','E05k']))
clean_receipt=json.loads((P/'CH7_E05_CLEAN_MEDIA_RECEIPT.json').read_text())
records=[];rendered={};proof=[]
for base_rec in clean_receipt['frames']:
    dest=base_rec['state'];par=P/base_rec['native']['path'];base=np.array(Image.open(par).convert('RGB'))
    assert rec(par)['sha256']==base_rec['native']['sha256']
    src=np.array(Image.open(P/'media'/f'{dest}_left_native_insert.png').convert('RGB'))
    assert src.shape==(h,w,3) and np.array_equal(src[local],base[t:b,l:r][local])
    rendered[dest]={'clean':Image.fromarray(base)}
    for state in types:
        a=src.copy();meta={}
        if state=='scanlines':
            dim(a,[15,22,30,45],.84)
            meta['birds']=birds(a)
        elif state=='rolling':a=roll(a)
        elif state=='dark':a=dark(a)
        elif state=='washed':a=washed(a)
        elif state=='stable':label(a,'PLAY',9,16);label(a,'PROGRAM 04',9,27)
        elif state=='stable_washed':
            a=washed(a);label(a,'PLAY',9,16);label(a,'PROGRAM 04',9,27)
        elif state=='disabled':a=dead(a)
        frame=base.copy();frame[left]=a[local];delta=np.any(frame!=base,axis=2)
        assert delta.any() and not(delta&~left).any()
        assert np.array_equal(frame[~left],base[~left])
        if state in ('dark','disabled'):assert len(np.unique(a[local],axis=0))<=3
        im=Image.fromarray(frame);rendered[dest][state]=im
        stem=f'{prefix[state]}_{dest}_{state}_v01';p=O/f'{stem}_314x206.png';p4=O/f'{stem}_4x.png';m=Q/f'{stem}_delta_mask_314x206.png'
        im.save(p);im.resize((1256,824),Image.Resampling.NEAREST).save(p4);Image.fromarray(delta.astype('uint8')*255).save(m)
        assert Image.open(p4).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
        records.append(dict(destination=dest,state=state,native=rec(p),preview=rec(p4),deltaMask=rec(m),deltaParent=rec(par),deltaPixels=int(delta.sum()),colors=len(im.getcolors(100000)),**meta))
    # One city-only transient proof; the full left patch is destination-independent.
    if dest=='city':
        a=dead(src.copy());a[34,6:81]=(199,222,212);a[33,18:69]=(91,136,129)
        frame=base.copy();frame[left]=a[local]
        im=Image.fromarray(frame);p=Q/'E05l_city_collapse_line_PROOF_314x206.png';p4=Q/'E05l_city_collapse_line_PROOF_4x.png';im.save(p);im.resize((1256,824),Image.Resampling.NEAREST).save(p4)
        assert np.array_equal(frame[~left],base[~left]);assert Image.open(p4).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
        proof=[rec(p),rec(p4)]
# Four comparisons, each contains the base plus the seven candidates. Full gameplay-sized individual files above.
sheets=[]
for dest,ims in rendered.items():
    labels=['clean']+types
    sheet=Image.new('RGB',(1288,454),(26,38,42));d=ImageDraw.Draw(sheet)
    for i,state in enumerate(labels):
        xx=6+(i%4)*322;yy=6+(i//4)*224;sheet.paste(ims[state],(xx,yy));d.text((xx+2,yy+208),state.upper().replace('_',' '),fill=(238,233,216))
    p=O/f'E05_{dest}_display_states_review_1x.png';sheet.save(p);sheets.append(rec(p))
# Primary aperture detail only, exact 4x, one row per destination, first column clean.
detail=Image.new('RGB',(8*93,4*84),(26,38,42));d=ImageDraw.Draw(detail)
for i,(dest,ims) in enumerate(rendered.items()):
    for j,state in enumerate(['clean']+types):
        xx=3+j*93;yy=3+i*84;detail.paste(ims[state].crop(bb),(xx,yy));d.text((xx,yy+69),state.upper().replace('STABLE_WASHED','STABLE GRAY').replace('_',' '),fill=(238,233,216))
p=O/'E05_display_apertures_review_2x.png';detail.resize((detail.width*2,detail.height*2),Image.Resampling.NEAREST).save(p);sheets.append(rec(p))
# Read compact narrative. Guard actual conditions and choices, never claim folded result timing.
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes'];c=nodes['ch7_mono_controls']
for id_,state in [('brightness','dark'),('brightness_gray','dark'),('contrast','washed')]:
    choice=next(x for x in c['choices'] if x['id']==id_)
    assert any(i.get('set',{}).get('ch7_mono_display')==state for i in choice['effects'])
for id_ in ['hold','hold_gray']:
    choice=next(x for x in c['choices'] if x['id']==id_)
    assert all(any(i.get('set',{}).get('ch7_mono_display')==s for i in choice[k]['effects']) and choice[k]['to']=='ch7_mono_hazard' for k,s in [('pass','stable'),('fail','disabled')])
    assert 'PLAY / PROGRAM 04' in choice['pass']['result'][0]
assert any('this side' in str(x).lower() for x in choice['fail']['result'])
receipt=dict(productionId='E05',subBatch='display progression',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,affectedAperture='left only',affectedPixels=int(left.sum()),untouchedPixels=314*206-int(left.sum()),sourceMask=rec(P/'qa/left_window_allowed_mask_314x206.png'),unchangedOppositeWindow=True,frames=records,collapseLineProof=proof,sheets=sheets,timing='Visible scenery/rolling node-specific. Dark/washed/stable/disabled after physical display-state changes; stable_washed only stable plus contrast history because washed hold is a distinct route. OSD and collapse transient result timing remains unvalidated; proof not binding. No arrival/floor/tilt coverage.')
(O/'CH7_E05_DISPLAY_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('frames',len(records),'deltas',min(x['deltaPixels'] for x in records),max(x['deltaPixels'] for x in records),'palettes',min(x['colors'] for x in records),max(x['colors'] for x in records),'birds',[x['birds']['skyPixels'] for x in records if 'birds' in x])
