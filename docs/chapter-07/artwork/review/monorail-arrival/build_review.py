"""E05d: native exact aperture composition for departure and common arrival.
Source media are ImageGen; shell, door frame, emergency handle and panel masks remain from E05.
"""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
import hashlib,json,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-arrival');P=O.parent/'monorail-carriage';D=O.parent/'monorail-display';F=O.parent/'monorail-floor-panel';Q=O/'qa';M=O/'media';A=O/'overlays';SIZE=(314,206)
def rec(p):return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def rgb(p):return np.array(Image.open(p).convert('RGB'))
def imgmask(p):return np.array(Image.open(p).convert('L'))>0
def save_mask(name,a):
    p=Q/f'{name}_314x206.png';Image.fromarray(a.astype('uint8')*255).save(p);return rec(p)
def bounds(m):
    y,x=np.where(m);return int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)
# Preserve exact glass borders from E05a.
left=imgmask(P/'qa/left_window_allowed_mask_314x206.png');right=imgmask(P/'qa/right_window_allowed_mask_314x206.png');window=left|right
# Manually trace the interior of existing cream sliding door leaves. Track and frame stay fixed;
# right bottom cutout preserves the frontmost right bench silhouette and no release hardware changes.
door_im=Image.new('L',SIZE);dd=ImageDraw.Draw(door_im)
dd.polygon([(172,67),(174,65),(195,62),(198,62),(200,65),(200,126),(198,128),(198,136),(196,139),(172,135)],fill=255)
door=np.array(door_im)>0
floor=imgmask(F/'qa/floor_panel_allowed_mask_314x206.png')
assert not(left&right).any() and not(door&window).any() and not((window|door)&floor).any()
masks=dict(left=rec(P/'qa/left_window_allowed_mask_314x206.png'),right=rec(P/'qa/right_window_allowed_mask_314x206.png'),door=save_mask('passenger_door_allowed_mask',door),panel=rec(F/'qa/floor_panel_allowed_mask_314x206.png'))
clean=json.loads((P/'CH7_E05_CLEAN_MEDIA_RECEIPT.json').read_text());display=json.loads((D/'CH7_E05_DISPLAY_RECEIPT.json').read_text());panel=json.loads((F/'CH7_E05_PANEL_RECEIPT.json').read_text())
basepath=P/clean['frames'][0]['native']['path'];base=rgb(basepath)
assert rec(basepath)['sha256']==clean['frames'][0]['native']['sha256']
# Media palette shared across the four native glass crops and actual doorway insert.
atlaspath=O/'sources/platform_media_atlas_imagegen.png';truthpath=O/'sources/original_station_door_view_imagegen.png'
atlas=Image.open(atlaspath).convert('RGB');truth=Image.open(truthpath).convert('RGB');w,h=atlas.size
quad=[(0,0,w//2,h//2),(w//2,0,w,h//2),(0,h//2,w//2,h),(w//2,h//2,w,h)]
bb=[bounds(left),bounds(right)]*2+[bounds(door)]
src=[atlas.crop((x+2,y+2,X-2,Y-2)) for x,y,X,Y in quad]
# Slight right-biased crop on doorway to retain the booth and stair together.
tw,th=truth.size;src.append(truth.crop((round(tw*.10),0,tw,th)))
views=[im.resize((bb[i][2]-bb[i][0],bb[i][3]-bb[i][1]),Image.Resampling.NEAREST) for i,im in enumerate(src)]
pack=Image.new('RGB',(sum(im.width for im in views),max(im.height for im in views)))
x=0
for im in views:pack.paste(im,(x,0));x+=im.width
palette=pack.quantize(colors=34,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
names=['departure_left','departure_right','arrival_left','arrival_right','actual_open_door']
media={};mrecs={}
for n,im in zip(names,views):
    a=im.quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB')
    p=M/f'{n}_native_insert.png';a.save(p);media[n]=np.array(a);mrecs[n]=rec(p)
def patch(a,shape):
    X,Y,x,y=bounds(shape);p=np.zeros((206,314,4),dtype='uint8');crop=shape[Y:y,X:x]
    p[Y:y,X:x,:3][crop]=a[crop];p[shape,3]=255;return p
def apply(a,*patches):
    a=a.copy()
    for p in patches:
        m=p[:,:,3]>0;a[m]=p[:,:,:3][m]
    return a
def ovsave(name,p):
    assert p.shape==(206,314,4) and set(np.unique(p[:,:,3]))=={0,255} and np.all(p[p[:,:,3]==0]==0)
    path=A/f'{name}_overlay_314x206.png';Image.fromarray(p).save(path);return rec(path)
def gray(a):
    lum=(a.astype('int32')@np.array([30,59,11]))//100
    levels=np.array([(111,117,115),(119,125,123),(127,133,131),(135,141,139),(143,149,147),(151,157,155)],dtype='uint8')
    return levels[np.minimum(5,lum*6//256)]
def fault_from_prior(state):
    f=next(f for f in display['frames'] if f['destination']=='city' and f['state']==state)
    p=O.parent/f['native']['path'];assert rec(p)['sha256']==f['native']['sha256']
    X,Y,x,y=bounds(left);return rgb(p)[Y:y,X:x]
departure_left=patch(media['departure_left'],left);departure_right=patch(media['departure_right'],right)
arrival_right=patch(media['arrival_right'],right)
arrival_lefts={'visible':patch(media['arrival_left'],left),'washed':patch(gray(media['arrival_left']),left),'dark':patch(fault_from_prior('dark'),left),'disabled':patch(fault_from_prior('disabled'),left)}
opening=patch(media['actual_open_door'],door)
# Draw one thin inner jamb/bottom sill using original master colors, inside allowed mask only.
# Aperture scene reads as an open recess, not another screen; original frame/sill stays outside.
for y,x in zip(*np.where(door)):
    if x<=172:opening[y,x,:3]=base[90,170]
    elif y>=138:opening[y,x,:3]=base[138,197]
patches=dict(departure_left=departure_left,departure_right=departure_right,arrival_right=arrival_right,actual_open_door=opening,**{f'arrival_left_{k}':v for k,v in arrival_lefts.items()})
orecs={k:ovsave(k,p) for k,p in patches.items()}
panelpatch={}
for f in panel['frames']:
    p=O.parent/f['overlay']['path'];assert rec(p)['sha256']==f['overlay']['sha256'];a=np.array(Image.open(p).convert('RGBA'));assert not((a[:,:,3]>0)&(window|door)).any();panelpatch[f['state']]=a
# Common arrival has no destination-dependent media and retains actual damaged/modified screen state.
boarding=apply(base,departure_left,departure_right)
arrival={k:apply(base,patch,arrival_right,panelpatch['loose']) for k,patch in arrival_lefts.items()}
open_arrival={k:apply(a,opening) for k,a in arrival.items()}
# Source proofs: closed predeparture, open boarding (same station); arrival playback before door opens,
# final common visible/washed/dark/disabled arrival with normal loose panel.
frames=[
 ('predeparture_closed','E05p_platform_predeparture_closed_v01',boarding,'intact','visible',False),
 ('boarding_open','E05q_platform_boarding_open_v01',apply(boarding,opening),'intact','visible',True),
 ('arrival_playback_closed','E05r_arrival_playback_closed_v01',arrival['visible'],'loose','visible',False),
 ('arrival_open_visible','E05s_arrival_open_visible_v01',open_arrival['visible'],'loose','visible',True),
 ('arrival_open_washed','E05t_arrival_open_washed_v01',open_arrival['washed'],'loose','washed',True),
 ('arrival_open_dark','E05u_arrival_open_dark_v01',open_arrival['dark'],'loose','dark',True),
 ('arrival_open_disabled','E05v_arrival_open_disabled_v01',open_arrival['disabled'],'loose','disabled',True)]
records=[]
for state,stem,a,panelstate,disp,isopen in frames:
    delta=np.any(a!=base,axis=2);allowed=window|(door if isopen else False)|(floor if panelstate!='intact' else False)
    assert not(delta&~allowed).any()
    assert np.array_equal(a[~allowed],base[~allowed]);assert np.array_equal(a[door],(opening[:,:,:3] if isopen else base)[door])
    im=Image.fromarray(a);p=O/f'{stem}_314x206.png';p4=O/f'{stem}_4x.png'
    im.save(p);im.resize((1256,824),Image.Resampling.NEAREST).save(p4);assert Image.open(p4).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    records.append(dict(state=state,panel=panelstate,display=disp,doorOpen=isopen,native=rec(p),preview=rec(p4),deltaMask=save_mask(stem+'_delta_mask',delta),deltaParent=rec(basepath),deltaPixels=int(delta.sum()),colors=len(im.getcolors(100000))))
# Test all 4 display ×3 physical panel ×2 door poses. Repeat on all four clean destination
# shells and confirm common arrival bytes are independent of destination.
probes=0;canonical={}
for f in clean['frames']:
    p=P/f['native']['path'];assert rec(p)['sha256']==f['native']['sha256'];parent=rgb(p)
    for state,leftpatch in arrival_lefts.items():
        for ps,pp in panelpatch.items():
            for opened in [False,True]:
                a=apply(parent,leftpatch,arrival_right,pp,*([opening] if opened else []))
                delta=np.any(a!=parent,axis=2);allowed=window|floor|(door if opened else False)
                assert not(delta&~allowed).any() and np.array_equal(a[~allowed],parent[~allowed])
                key=(state,ps,opened)
                hash_=hashlib.sha256(a.tobytes()).hexdigest()
                if key in canonical:assert hash_==canonical[key]
                else:canonical[key]=hash_
                assert np.array_equal(a[right],arrival_right[:,:,:3][right])
                if state in ['dark','disabled']:assert np.array_equal(a[left],leftpatch[:,:,:3][left])
                probes+=1
# QA-only combined pressure aftermath proof.
proof=apply(base,arrival_lefts['disabled'],arrival_right,panelpatch['detached'],opening)
pp=Q/'E05_arrival_disabled_detached_PROOF_314x206.png';pp4=Q/'E05_arrival_disabled_detached_PROOF_4x.png';im=Image.fromarray(proof);im.save(pp);im.resize((1256,824),Image.Resampling.NEAREST).save(pp4)
sheet=Image.new('RGB',(966,678),(25,36,38));sd=ImageDraw.Draw(sheet)
for i,(st,stem,a,ps,disp,opened) in enumerate(frames):
    x=6+i%3*322;y=6+i//3*224;sheet.paste(Image.fromarray(a),(x,y));sd.text((x+3,y+208),st.upper().replace('_',' '),fill=(239,232,211))
p=O/'E05_platform_arrival_review_1x.png';sheet.save(p)
crop=(166,57,204,142);detail=Image.new('RGB',(2*42,100),(25,36,38));sd=ImageDraw.Draw(detail)
for i,(lab,a) in enumerate([('CLOSED',arrival['visible']),('OPEN',open_arrival['visible'])]):
    x=2+i*42;detail.paste(Image.fromarray(a).crop(crop),(x,2));sd.text((x,87),lab,fill=(239,232,211))
p4=O/'E05_door_open_detail_4x.png';detail.resize((336,400),Image.Resampling.NEAREST).save(p4)
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
assert 'The platform seems to slip away.' in nodes['ch7_mono_depart']['text'][4]
assert 'The door opens. You recognize the original platform, the staircase and the ticket booth.' in nodes['ch7_mono_arrival']['text'][4]
assert any('ARRIVAL — ALL DESTINATIONS' in s for s in nodes['ch7_mono_video']['text'] if isinstance(s,str))
receipt=dict(productionId='E05',subBatch='platform departure and common arrival',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,source=[rec(atlaspath),rec(truthpath)],masks=masks,media=mrecs,overlays=orecs,doorPixels=int(door.sum()),windowPixels=int(window.sum()),disjointPanelDoorWindows=True,frames=records,compositionProof=[rec(pp),rec(pp4)],comparison=[rec(p),rec(p4)],compositionProbes=probes,uniqueArrivalConfigurations=len(canonical),identicalArrivalsAcrossDestinations=True,timing='Predeparture original platform: closed after boarding. Generic common arrival tape shown before actual door opens. Actual door opens at arrival text[4]; no destination-specific playback thereafter. Dark/disabled left stays exactly dark/disabled; washed remains gray; stable uses visible or washed sans OSD. Loose normal panel proof; other pressure overlays retained. No binding or live cue support claimed.')
(O/'CH7_E05_PLATFORM_ARRIVAL_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('frames',[(r['state'],r['colors'],r['deltaPixels']) for r in records],'door',int(door.sum()),'probes',probes,'unique',len(canonical))
