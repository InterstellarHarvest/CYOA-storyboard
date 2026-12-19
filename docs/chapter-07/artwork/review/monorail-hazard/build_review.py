"""E07. Derive camera poses from the original E05 source, not enlarged native pixels.

Offline review composition only. No runtime selectors, camera effect or canonical binding.
"""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,math,json,hashlib,subprocess
O=Path('docs/chapter-07/artwork/review/monorail-hazard');Q=O/'qa'
P=O.parent/'monorail-carriage';D=O.parent/'monorail-display'
SIZE=(314,206);TW,TH=628,412
def rec(p):
    return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):im.save(p);return rec(p)
def bb(m):
    y,x=np.where(m);return int(x.min()),int(y.min()),int(x.max()+1),int(y.max()+1)
def pal(colors):
    p=Image.new('P',(1,1));p.putpalette([v for c in colors for v in c]+list(colors[-1])*(256-len(colors)));return p
shellfile=P/'sources/carriage_matte_imagegen.png';atlasfile=P/'sources/destination_media_atlas_imagegen.png'
source=np.array(Image.open(shellfile).convert('RGB').resize((TW,TH),Image.Resampling.BOX)).astype('int16')
r,g,b=source.transpose(2,0,1);yy,xx=np.indices((TH,TW))
chroma=(r>g+42)&(b>g+30)&(r>105)&(b>75)&(yy<240)
left=chroma&(xx<200);right=chroma&(xx>440)
assert np.array_equal(chroma,left|right) and not(left&right).any()
source[chroma]=[38,54,57]
shellcolors=sorted({tuple(int(v) for v in c) for c in np.array(Image.open(P/'qa/E05_fixed_shell_source_only_314x206.png').convert('RGB')).reshape(-1,3)})
source_shell=Image.fromarray(source.astype('uint8')).quantize(palette=pal(shellcolors),dither=Image.Dither.NONE).convert('RGB')
mediacolors=sorted({c for p in (P/'media').glob('*_native_insert.png') for c in Image.open(p).convert('RGB').getdata()})
assert len(mediacolors)==34
mediapal=pal(mediacolors);atlas=Image.open(atlasfile).convert('RGB')
dests=[('city',(0,0)),('residential',(768,0)),('exchange',(0,512)),('riverside',(768,512))]
states=('visible_rolling','stable_visible','washed_or_stable_washed','dark','disabled')
def left_state(a,state):
    a=a.copy();h,w=a.shape[:2]
    if state=='visible_rolling':
        # Match E05 phase: upside down, wrapped, 7 native pixel black band, four faint lines.
        shift=round(h*18/69);a=np.roll(a[::-1,::-1].copy(),-shift,axis=0)
        band=h-shift;a[band-8:band+6]=(14,22,29)
        colors=np.array(mediacolors).astype('int32')
        for yy in (round(h*12/69),round(h*25/69),round(h*38/69),round(h*62/69)):
            target=a[yy].astype('int32')*.72
            a[yy]=colors[((target[:,None,:]-colors[None,:,:])**2).sum(axis=2).argmin(axis=1)]
    elif state=='washed_or_stable_washed':
        lum=(a.astype('int32')@np.array([30,59,11]))//100
        lev=np.array([(111,117,115),(119,125,123),(127,133,131),(135,141,139),(143,149,147),(151,157,155)],dtype='uint8')
        a=lev[np.minimum(5,lum*6//256)]
    elif state=='dark':
        # Same low-contrast reflections as E05b in relative aperture coordinates.
        im=Image.new('RGB',(w,h),(34,48,52));d=ImageDraw.Draw(im)
        def scale(pts):return [(round(x*w/88),round(y*h/69)) for x,y in pts]
        d.polygon(scale([(3,6),(10,6),(37,33),(30,33)]),fill=(43,58,61))
        d.polygon(scale([(0,52),(17,52),(27,63),(6,63)]),fill=(39,54,57))
        a=np.array(im)
    elif state=='disabled':a[:]=(16,27,32)
    else:assert state=='stable_visible'
    return a
def media(dest,j):
    x,y=dict(dests)[dest];l,t,r,b=bb((left,right)[j])
    # Exact E05a atlas halves and vertical crop; resampled at 2× grid before output.
    crop=atlas.crop((x+(2 if j==0 else 384),y+47,x+(384 if j==0 else 766),y+465))
    return np.array(crop.resize((r-l,b-t),Image.Resampling.NEAREST).quantize(palette=mediapal,dither=Image.Dither.NONE).convert('RGB'))
def rawframe(dest,state):
    im=source_shell.copy()
    for j,m in enumerate((left,right)):
        l,t,r,b=bb(m);a=media(dest,j)
        if j==0:a=left_state(a,state)
        im.paste(Image.fromarray(a),(l,t),Image.fromarray(m[t:b,l:r].astype('uint8')*255))
    return im
# Roll angles and camera framing are artwork decisions, not numerical physics claims.
poses=[
 ('normal_bank_PROOF',6,.035,0),
 ('increased',34,.055,0),
 ('decreased',-16,.24,10),
 ('increased_rack_leadin',58,.075,0),
 ('decreased_drop_leadin',-28,.23,11),
]
def affine(angle,extra,dy):
    w,h=SIZE;t=math.radians(angle);c,s=math.cos(t),math.sin(t)
    z=max(abs(c)+h/w*abs(s),abs(c)+w/h*abs(s))+extra;c/=z;s/=z
    return (2*c,-2*s,2*(w/2-c*w/2+s*h/2),2*s,2*c,2*(h/2+dy-s*w/2-c*h/2)),z
def project(im,m,fill):return im.transform(SIZE,Image.Transform.AFFINE,m,resample=Image.Resampling.NEAREST,fillcolor=fill)
def mask_native(mask,m):return np.array(project(Image.fromarray(mask.astype('uint8')*255),m,0))>0
def write(im,stem,proof=False):
    p=(Q if proof else O)/f'{stem}_314x206.png';v=(Q if proof else O)/f'{stem}_4x.png'
    n=save(im,p);pr=save(im.resize((1256,824),Image.Resampling.NEAREST),v)
    assert Image.open(v).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
    return dict(native=n,preview=pr,colors=len(im.getcolors(100000)))
frames=[];proofs=[];sheets=[];tests=[]
for name,angle,extra,dy in poses:
    m,z=affine(angle,extra,dy);lm,rm=mask_native(left,m),mask_native(right,m);mm=lm|rm
    assert lm.any() and not(lm&rm).any()
    fixed=project(source_shell,m,(255,0,255));fa=np.array(fixed)
    assert not np.any(np.all(fa==[255,0,255],axis=2))
    ma=save(Image.fromarray(lm.astype('uint8')*255),Q/f'{name}_left_mask_314x206.png')
    mb=save(Image.fromarray(rm.astype('uint8')*255),Q/f'{name}_right_mask_314x206.png')
    # Offline matrix proof: 4 destinations × 5 physical display conditions, every pose.
    sheet=Image.new('RGB',(5*322+4,4*224+4),(26,38,42));d=ImageDraw.Draw(sheet)
    renders={};hashes={}
    for row,(dest,_) in enumerate(dests):
        for col,state in enumerate(states):
            im=project(rawframe(dest,state),m,(255,0,255));a=np.array(im)
            assert not ((a[:,:,0]>170)&(a[:,:,2]>150)&(a[:,:,1]<70)).any()
            assert np.array_equal(a[~mm],fa[~mm])
            if state!='visible_rolling':
                assert np.array_equal(a[~lm],np.array(renders[(dest,'visible_rolling')])[~lm])
            renders[(dest,state)]=im
            hashes[dest+'/'+state]=hashlib.sha256(im.tobytes()).hexdigest()
            x=4+col*322;y=4+row*224;sheet.paste(im,(x,y))
            d.text((x,y+208),f'{dest} / {state}',fill=(238,233,216))
    sheetrec=save(sheet,Q/f'E07_{name}_state_matrix_1x.png');sheets.append(sheetrec)
    tests.append(dict(pose=name,angle=angle,zoom=z,verticalFrameOffset=dy,affine=list(m),leftPixels=int(lm.sum()),rightPixels=int(rm.sum()),masks=[ma,mb],rawRGBSHA256=hashes,compositions=len(hashes),outsideWindowInvariant=True))
    prefixes={'normal_bank_PROOF':'E07n','increased':'E07a','decreased':'E07b','increased_rack_leadin':'E07c','decreased_drop_leadin':'E07d'}
    stem=prefixes[name]+'_'+name+'_city_rolling_v01'
    row=write(renders[('city','visible_rolling')],stem,'PROOF' in name)
    row.update(pose=name,destination='city',state='visible_rolling')
    (proofs if 'PROOF' in name else frames).append(row)
    if name in ('increased','decreased'):
        de,st=('riverside','disabled') if name=='increased' else ('residential','washed_or_stable_washed')
        row=write(renders[(de,st)],f'{prefixes[name]}_{name}_{de}_{st}_PROOF',True);row.update(pose=name,destination=de,state=st);proofs.append(row)
nodes=json.loads(Path('story/chapters/chapter-07.draft.json').read_text())['nodes']
for name,choice,death in [('increased','rack','rack_death'),('decreased','wedge','wedge_death')]:
    nd=nodes['ch7_mono_'+name];ch=next(c for c in nd['choices'] if c['id']==choice)
    assert ch['pass']['to']=='ch7_mono_panel' and ch['fail']['to']=='ch7_mono_'+death
    assert nodes['ch7_mono_'+death]['choices'][0]['to']=='ch7_f06'
receipt=dict(productionId='E07',status='candidates-pending-owner-review',nativeSize=list(SIZE),exact4x=True,source=[rec(shellfile),rec(atlasfile)],sourcePolicy='E05 original 2x area-prefiltered source and 34 existing media colors; no rotation/enlargement of finished native RGB or generated new room.',frames=frames,proofs=proofs,matrixProofs=sheets,poseChecks=tests,offlineCompositions=sum(x['compositions'] for x in tests),timing='E07 increased/decreased and distinct failure lead-ins, after pressure hazard; normal gentle bank proof only. No detached panel, machinery or concrete floor reveal yet. Surviving returns E05 panel state; no state reset. Stable continuing picture no OSD, washed history retained. Shared F06 fatality not produced. No runtime or canonical binding.')
(O/'CH7_E07_HAZARD_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('frames',len(frames),'proofs',len(proofs),'offline matrix',receipt['offlineCompositions'],'colors',[(r['pose'],r['colors']) for r in frames])
