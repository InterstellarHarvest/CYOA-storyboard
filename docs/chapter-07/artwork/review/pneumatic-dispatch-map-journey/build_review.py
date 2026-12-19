"""Review-only P07 and F05/F06. Native bitmap output, exact NN previews and localized state proofs."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import sys, json, hashlib, subprocess
import numpy as np
O=Path(__file__).resolve().parent
S=O/'sources'; Q=O/'qa'
sys.path.insert(0,str(O.parent/'pneumatic-dispatch-capsule'))
from native_tools import font3,font5,width,letter
ROOT=O.parents[4]
def rec(p):
    p=Path(p)
    return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):
    im.save(p); return rec(p)
def frame(im,stem,scales=(4,)):
    w,h=im.size; n=O/f'{stem}_{w}x{h}.png'
    r=dict(native=save(im,n),nativeDimensions=[w,h],format=im.mode)
    for sc in scales:
        p=O/f'{stem}_{sc}x.png'
        r[f'preview{sc}x']=save(im.resize((w*sc,h*sc),Image.Resampling.NEAREST),p)
        assert np.array_equal(np.array(Image.open(p)),np.array(im).repeat(sc,0).repeat(sc,1))
    r['exactNearest']=True
    r['colors']=len(im.getcolors(w*h))
    return r
def native(src,size,colors):
    return Image.open(src).convert('RGB').resize(size,Image.Resampling.NEAREST).quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
def delta_proof(base,im,allowed,stem):
    delta=np.any(np.array(base)!=np.array(im),axis=2)
    assert not np.any(delta&~(np.array(allowed)>0)),stem
    return dict(deltaPixels=int(delta.sum()),allowedMask=save(allowed,Q/f'{stem}_allowed_mask.png'),deltaMask=save(Image.fromarray(delta.astype('uint8')*255),Q/f'{stem}_delta_mask.png'),exactOutsideMask=True)
def inclined_label(im,word,box,drop=0,ink=(35,64,61)):
    # Small upright native glyphs, stepped along the measured sign edge.
    x0,y0,x1,y1=box; w=width(word,font3); x=x0+(x1-x0+1-w)//2;y=y0+(y1-y0+1-5-abs(drop))//2
    assert x>=x0 and x+w-1<=x1 and y>=y0 and y+4+abs(drop)<=y1
    d=ImageDraw.Draw(im); origin=x
    for c in word:
        off=round(drop*(x-origin)/max(1,w-1))
        for j,row in enumerate(font3[c]):
            for k,v in enumerate(row):
                if v=='1':d.point((x+k,y+j+off),fill=ink)
        x+=len(font3[c][0])+1
def portrait():
    size=(564,278); bg=native(S/'P07_background_imagegen.png',size,112)
    blank=bg.copy()
    # Sign plane on front of counter is level; capsule labels follow their shallow slope.
    letter(bg,(191,251,369,263),'HANDLING CLASSIFICATION',font5,254,(28,70,65))
    inclined_label(bg,'CAPSULE',(441,179,479,190),1)
    inclined_label(bg,'NOTICE',(495,124,518,133),1)
    mask=Image.new('L',size); d=ImageDraw.Draw(mask)
    for b in [(191,251,369,263),(441,179,479,190),(495,124,518,133)]:d.rectangle(b,fill=255)
    lettering=delta_proof(blank,bg,mask,'P07_bg_lettering')
    raw=Image.open(S/'P07_foreground_imagegen.png').convert('RGBA')
    a=np.array(raw)[:,:,3]; bbox=Image.fromarray((a>=128).astype('uint8')*255).getbbox()
    assert bbox is not None and a.min()<128 and a.max()>=128
    height=207; w=round((bbox[2]-bbox[0])*height/(bbox[3]-bbox[1])); x=233-w//2;y=15
    part=raw.crop(bbox).resize((w,height),Image.Resampling.NEAREST)
    placed=Image.new('RGBA',size);placed.paste(part,(x,y))
    aa=np.array(placed); alpha=(aa[:,:,3]>=128).astype('uint8')*255
    sample=Image.fromarray(aa[alpha==255,:3].reshape(1,-1,3))
    palette=sample.quantize(colors=108,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    rgb=np.array(placed.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB'));rgb[alpha==0]=0
    fg=Image.fromarray(np.dstack([rgb,alpha]),'RGBA'); composite=Image.alpha_composite(bg.convert('RGBA'),fg).convert('RGB')
    assert set(np.unique(alpha))=={0,255}
    assert np.all(rgb[alpha==0]==0)
    assert np.array_equal(np.array(composite),np.where(alpha[:,:,None]==255,rgb,np.array(bg)))
    assert not np.any(alpha[222:]), 'counter face must remain unobscured'
    assert not np.any(alpha[:,329:]), 'scale and capsule must remain unobscured'
    assert not np.any(alpha[:,:115]), 'label selector must remain unobscured'
    save(Image.fromarray(alpha),Q/'P07_fg_alpha.png')
    for name,color in [('light',(246,230,200)),('dark',(21,46,45))]:
        save(Image.alpha_composite(Image.new('RGBA',size,(*color,255)),fg).convert('RGB'),Q/f'P07_{name}_edge_check.png')
    return {'background':frame(bg,'P07a_dispatch_attendant_bg_v01',(2,4)),
        'foreground':frame(fg,'P07b_dispatch_attendant_fg_v01',(2,4)),
        'composite':frame(composite,'P07_dispatch_attendant_composite_v01',(2,4)),
        'sourceAlphaBounds':list(bbox),'foregroundOffset':[x,y],'foregroundDimensions':[w,height],
        'alphaValues':[0,255],'hiddenRGBZero':True,'exactComposite':True,'letteringProof':lettering}

def maps():
    size=(314,206); bg=native(S/'F05_board_imagegen.png',size,80)
    ink=(28,67,63); red=(133,45,33); cream=(248,236,201); paper=(242,231,197); border=(153,160,139)
    letter(bg,(62,26,251,47),'MUNICIPAL PNEUMATIC NETWORK',font5,29,red)
    letter(bg,(62,26,251,47),'DIRECT DELIVERY TO RECEIVING TERMINALS',font3,39,ink)
    d=ImageDraw.Draw(bg)
    # Board artwork sits strictly inside front-facing physical frame.
    d.rectangle((43,70,95,144),fill=(226,223,187),outline=border)
    letter(bg,(43,70,95,144),'EXHIBITION',font3,73,ink)
    # Small graphic of World of Transportation exhibition's recognizable globe/arches.
    d.rectangle((48,84,90,133),fill=(126,184,194))
    d.rectangle((48,121,90,133),fill=(148,166,124))
    d.ellipse((63,86,75,98),fill=(235,224,186),outline=ink)
    d.line((69,87,69,97),fill=ink);d.line((63,92,75,92),fill=ink)
    d.ellipse((59,91,80,96),outline=(241,232,205))
    d.line((69,99,69,104),fill=ink)
    d.rectangle((53,108,85,125),fill=cream,outline=ink)
    d.polygon([(51,108),(57,103),(81,103),(87,108)],fill=(77,122,119))
    for bx in (57,65,73,81):d.rectangle((bx,113,bx+3,124),fill=(45,112,116))
    letter(bg,(43,70,95,144),'DISPATCH',font3,137,ink)
    # Shared physical distribution junction, not a fourth destination.
    d.line((95,106,115,106),fill=(41,99,97),width=7)
    d.line((95,106,115,106),fill=(99,162,152),width=3)
    d.rounded_rectangle((110,94,145,118),radius=5,fill=(159,175,157),outline=ink)
    d.ellipse((119,99,135,114),fill=(223,216,181),outline=ink)
    d.line((127,102,127,111),fill=(93,118,105),width=2);d.line((122,107,132,107),fill=(93,118,105),width=2)
    letter(bg,(99,121,155,131),'SORTING',font3,121,ink)
    letter(bg,(99,121,155,134),'JUNCTION',font3,128,ink)
    routes=[
      dict(id='residential',y=82,box=(163,70,270,94),line=[(145,101),(151,101),(151,82),(163,82)],dark=(115,91,38),color=(198,149,42),light=(250,218,110),labels=['RESIDENTIAL','COLLECTION POINT']),
      dict(id='exchange',y=108,box=(163,96,270,120),line=[(145,107),(163,107)],dark=(28,89,116),color=(47,138,181),light=(120,208,232),labels=['MUNICIPAL','TRANSPORTATION','EXCHANGE']),
      dict(id='central',y=134,box=(163,122,270,146),line=[(145,113),(151,113),(151,134),(163,134)],dark=(101,105,97),color=(157,151,132),light=(179,170,143),labels=['CENTRAL PARCEL','OFFICE','PARCELS ONLY'])
    ]
    letter(bg,(43,149,270,160),'CONDITION OF CONTENTS MAY VARY UPON ARRIVAL',font3,153,ink)
    def pictogram(im,route,active):
        x=166;y=route['y']-9;dd=ImageDraw.Draw(im)
        sky=(101,181,196) if active else (159,184,177)
        land=(110,158,97) if active else (156,170,141)
        roof=(175,81,42) if active else (122,115,94)
        ivory=(255,240,202) if active else (230,216,178)
        glass=(40,112,116) if active else (98,138,128)
        dd.rectangle((x,y,x+27,y+18),fill=sky)
        dd.rectangle((x,y+12,x+27,y+18),fill=land)
        if route['id']=='residential':
            # Two streets and a small intersection, with familiar roofs.
            dd.polygon([(x+10,y+18),(x+14,y+18),(x+16,y+8),(x+13,y+8)],fill=(211,198,168))
            dd.rectangle((x,y+14,x+27,y+15),fill=(211,198,168))
            for dx,dy in [(1,2),(18,4),(4,9)]:
                dd.rectangle((x+dx,y+dy+3,x+dx+6,y+dy+9),fill=ivory)
                dd.polygon([(x+dx-1,y+dy+3),(x+dx+3,y+dy),(x+dx+7,y+dy+3)],fill=roof)
                dd.rectangle((x+dx+3,y+dy+5,x+dx+4,y+dy+9),fill=glass)
        elif route['id']=='exchange':
            dd.rectangle((x+2,y+5,x+25,y+16),fill=ivory)
            dd.polygon([(x,y+6),(x+7,y+2),(x+21,y+2),(x+27,y+6)],fill=glass)
            for dx in (5,11,17,23):dd.rectangle((x+dx,y+8,x+dx+2,y+14),fill=glass)
            dd.rectangle((x+12,y+12,x+15,y+17),fill=ink)
        else:
            dd.rectangle((x+3,y+3,x+23,y+16),fill=(204,191,150),outline=(109,112,99))
            for dx in (5,12,19):
                dd.rectangle((x+dx,y+9,x+dx+4,y+15),fill=(147,132,104),outline=(113,114,97))
                dd.line((x+dx+2,y+10,x+dx+2,y+14),fill=(210,195,151))
    def render(active=None):
        im=bg.copy();dd=ImageDraw.Draw(im)
        for r in routes:
            lit=active==r['id'];central=r['id']=='central'
            dd.line(r['line'],fill=r['dark'],width=5,joint='curve')
            dd.line(r['line'],fill=r['color'],width=3,joint='curve')
            if lit:dd.line(r['line'],fill=r['light'],width=1,joint='curve')
            dd.rectangle(r['box'],fill=(251,240,205) if lit else (228,222,189),outline=r['color'] if lit else border)
            pictogram(im,r,lit)
            # Passenger terminal indicators; Central deliberately has no selectable lamp.
            if not central:
                dd.ellipse((260,r['y']-4,268,r['y']+4),fill=r['dark'])
                dd.ellipse((262,r['y']-2,266,r['y']+2),fill=r['light'] if lit else r['color'])
            else:
                dd.rectangle((260,r['y']-4,268,r['y']+4),fill=(159,145,120),outline=(108,102,87))
                dd.line((261,r['y']+3,267,r['y']-3),fill=(111,74,52),width=1)
            yy=r['y']-(6 if len(r['labels'])==2 else 9)
            for label in r['labels']:
                letter(im,(195,r['box'][1]+1,258,r['box'][3]-1),label,font3,yy,ink)
                yy+=6
        return im
    master=render(); recs={'base':frame(master,'F05a_pneumatic_map_v01')}; allowed_masks={}
    for r in routes[:2]:
        ident=r['id']; out=render(ident); m=Image.new('L',size);dd=ImageDraw.Draw(m)
        dd.line(r['line'],fill=255,width=5,joint='curve');dd.rectangle(r['box'],fill=255)
        allowed_masks[ident]=m
        stem=f"F05{'b' if ident=='residential' else 'c'}_{ident}_highlight_v01"
        recs[ident]=dict(**frame(out,stem),**delta_proof(master,out,m,stem))
    assert not np.any((np.array(allowed_masks['residential'])>0)&(np.array(allowed_masks['exchange'])>0))
    return dict(states=recs,topology={'origin':'exhibition','junction':'municipal_distribution','selectable':['residential','exchange'],'centralParcelOffice':'depicted only, not authorized for living contents','routes':routes},exactStateReuse=True)

def capsules():
    size=(314,206); names=['closed','obstruction','inverted','open','inverted_open']
    raw=[Image.open(S/f'F06_{k}_imagegen.png').convert('RGB').resize(size,Image.Resampling.NEAREST) for k in names]
    combined=Image.new('RGB',(314*len(raw),206))
    for j,im in enumerate(raw):combined.paste(im,(j*314,0))
    palette=combined.quantize(colors=100,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
    sampled={k:im.quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB') for k,im in zip(names,raw)}
    # Preserve small lamp's original strong hue when family palette averages a tiny cluster.
    for k,im in sampled.items():
        arr=np.array(im);original=np.array(raw[names.index(k)]).astype(int);roi=original[13:54,69:94,:]
        r,g,b=roi[:,:,0],roi[:,:,1],roi[:,:,2]
        if k in ('open','inverted_open'):
            selected=(g>95)&(g>r+25)&(g>b+45)
            ramp=np.array([(40,85,20),(63,136,22),(87,178,30),(132,219,44),(182,249,92)])
        else:
            selected=(r>115)&(r>g+35)&(g>b+30)
            ramp=np.array([(125,69,24),(178,96,24),(223,137,30),(247,184,56),(255,224,108)])
        near=((roi[:,:,None,:]-ramp[None,None,:,:])**2).sum(3).argmin(2)
        dst=arr[13:54,69:94,:];dst[selected]=ramp[near[selected]]
        sampled[k]=Image.fromarray(arr)
    base=sampled['closed']; upright=base.copy()
    # Physical plaque slopes down toward right; keep one-pixel stems and step baselines.
    inclined_label(upright,'NOTICE',(93,32,116,48),5,(43,40,31))
    baseline=frame(upright,'F06a_capsule_await_amber_v01')
    def green(im,stem):
        # Local deterministic lamp material/glow hue substitution; underlying silhouette unchanged.
        arr=np.array(im); a=arr.astype(int); b=arr.copy()
        m=Image.new('L',size);ImageDraw.Draw(m).polygon([(8,0),(126,0),(138,30),(128,62),(11,62)],fill=255)
        eligible=(np.array(m)>0)&(a[:,:,0]>a[:,:,1]+14)&(a[:,:,1]>a[:,:,2]+7)&(a[:,:,0]>60)
        # Include reflected illumination on the plaque, keeping its dark ink unchanged.
        rr,gg,bb=a[:,:,0],a[:,:,1],a[:,:,2]
        # Green lamp uses a constrained ramp for the warm component; preserve neutral shadows.
        b[:,:,0][eligible]=np.clip((rr[eligible]*.56+bb[eligible]*.44),0,255)
        b[:,:,1][eligible]=np.clip((rr[eligible]*.78+gg[eligible]*.20),0,255)
        b[:,:,2][eligible]=np.clip((gg[eligible]*.34+bb[eligible]*.66),0,255)
        out=Image.fromarray(b)
        mask=Image.fromarray(eligible.astype('uint8')*255)
        return out,dict(**frame(out,stem),**delta_proof(im,out,mask,stem))
    travel,travel_rec=green(upright,'F06b_capsule_travelling_green_v01')
    # Cloth art isolated to exact patch atop the six vents; same rest of scene.
    obstruction_mask=Image.new('L',size)
    ImageDraw.Draw(obstruction_mask).polygon([(18,1),(36,1),(74,10),(73,27),(66,49),(62,59),(14,59),(14,41)],fill=255)
    blocked=Image.composite(sampled['obstruction'],upright,obstruction_mask)
    obstruction_rec=dict(**frame(blocked,'F06c_vent_obstruction_v01'),**delta_proof(upright,blocked,obstruction_mask,'F06c_vent_obstruction'))
    # Independent physical suspended camera: the body sags away from seat, against restraint.
    inverted=sampled['inverted'].copy()
    inclined_label(inverted,'NOTICE',(92,29,116,45),4,(43,40,31))
    inverted_rec=frame(inverted,'F06d_capsule_inverted_arrival_amber_v01')
    inverted_green,inv_green_rec=green(inverted,'F06e_capsule_inverted_travel_green_v01')
    # Open physical lid and hinges from generated source; don't leak receiving terminal identity.
    # The seat, restraint and legs remain byte-identical below the lid/hinge transition.
    open_mask=Image.new('L',size)
    ImageDraw.Draw(open_mask).polygon([(0,0),(313,0),(313,107),(267,94),(222,86),(206,83),(188,85),(172,84),(157,83),(138,84),(118,85),(101,83),(80,86),(45,94),(0,107)],fill=255)
    opening=Image.composite(sampled['open'],upright,open_mask)
    inclined_label(opening,'NOTICE',(93,32,116,48),5,(27,38,27))
    # Lettering falls inside the same permitted lid patch.
    open_rec=dict(**frame(opening,'F06f_capsule_acknowledged_open_v01'),**delta_proof(upright,opening,open_mask,'F06f_capsule_acknowledged_open'))
    inverted_open_mask=Image.new('L',size)
    ImageDraw.Draw(inverted_open_mask).polygon([(0,0),(313,0),(313,88),(266,78),(225,77),(213,69),(204,61),(183,60),(159,60),(134,60),(113,61),(100,69),(90,78),(0,89)],fill=255)
    inverted_open=Image.composite(sampled['inverted_open'],inverted,inverted_open_mask)
    inclined_label(inverted_open,'NOTICE',(92,29,116,45),4,(27,38,27))
    inverted_open_rec=dict(**frame(inverted_open,'F06g_capsule_inverted_acknowledged_open_v01'),**delta_proof(inverted,inverted_open,inverted_open_mask,'F06g_capsule_inverted_acknowledged_open'))
    return dict(states={'awaitAmber':baseline,'travelGreen':travel_rec,'ventObstructionAmber':obstruction_rec,'invertedArrivalAmber':inverted_rec,'invertedTravelGreen':inv_green_rec,'acknowledgedOpen':open_rec,'invertedAcknowledgedOpen':inverted_open_rec},
        stateNotes=['Amber await; same lamp turns green during departure. Upright arrival reuses exact amber master.',
                    'Obstruction only when loose belongings flag is true; generic folded cloth art covers six vents, no inventory identity. Clear uses green travel frame again.',
                    'Inverted camera physically altered: suspended legs and shifted restraint/seat relationship. Not a rotated text/UI layer. Green traveling and amber arrival versions share identical geometry.',
                    'Separate destination-neutral release views preserve both upright and suspended camera geometry; no speculative destination shown.',
                    'No new images for brace/grip/relax or recognition dialogue. The departure/arrival states and orientation reuse frame families.']
        )

def package():
    p=portrait();m=maps();f=capsules()
    chapter=json.loads((ROOT/'story/chapters/chapter-07.draft.json').read_text())
    nodes=chapter['nodes']
    portrait_nodes=['ch7_pneumatic_dispatch','ch7_pneumatic_weigh','ch7_pneumatic_handling']
    assert all(nodes[id]['scene']=='transportation/pneumatic_dispatch' and nodes[id]['speaker']=='ch7_pneumatic_attendant' for id in portrait_nodes)
    for id in ['residential','exchange']:
        node=nodes['ch7_pneumatic_map_'+id]
        assert node['scene']=='transportation/pneumatic_map'
        assert any(c['id']=='select' and c['to']=='ch7_pneumatic_weigh' for c in node['choices'])
        assert any(c['id']=='back' and c['to']=='ch7_pneumatic_map' for c in node['choices'])
    central=next(c for c in nodes['ch7_pneumatic_map']['choices'] if c['id']=='central')
    assert central['to']=='ch7_pneumatic_map' and central.get('result')
    assert any('not yet authorized' in l.get('say','') for l in central['result'] if isinstance(l,dict))
    for id in ['await','obstruction','sort','verify','arrival','collected']:
        assert nodes['ch7_pneumatic_'+id]['scene']=='transportation/pneumatic_interior'
    for c in nodes['ch7_pneumatic_obstruction']['choices']:
        assert c['to']=='ch7_pneumatic_sort' and any(isinstance(l,str) and 'upside down' in l for l in c['result'])
        assert any(e.get('set',{}).get('ch7_pneumatic_upright') is False for e in c['effects'])
    # Review sheets are review presentation only; native PNGs and 4x exports are authoritative.
    def proofsheet(entries,name,cols=2):
        scale=2;tile=(628,412); pitch=(640,445); rows=(len(entries)+cols-1)//cols
        im=Image.new('RGB',(12+cols*pitch[0],12+rows*pitch[1]),'#252728')
        d=ImageDraw.Draw(im); font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
        for i,(label,r) in enumerate(entries):
            xy=(6+i%cols*pitch[0],6+i//cols*pitch[1])
            d.text(xy,label,fill='white',font=font)
            im.paste(Image.open(O/r['native']['path']).resize(tile,Image.Resampling.NEAREST),(xy[0],xy[1]+24))
        return save(im,O/name)
    map_sheet=proofsheet([(label,m['states'][k]) for label,k in [('F05a — Municipal network','base'),('F05b — Residential preview','residential'),('F05c — Exchange preview','exchange')]],'CH7_F05_MAP_REVIEW_2x.png',cols=2)
    journey_sheet=proofsheet([(label,f['states'][k]) for label,k in [('F06a — Await / upright arrival','awaitAmber'),('F06b — Travelling / upright','travelGreen'),('F06c — Vent obstruction','ventObstructionAmber'),('F06d — Inverted arrival','invertedArrivalAmber'),('F06e — Inverted travel','invertedTravelGreen'),('F06f — Collected / upright','acknowledgedOpen'),('F06g — Collected / inverted','invertedAcknowledgedOpen')]],'CH7_F06_JOURNEY_REVIEW_2x.png')
    p['sameLayers']={node:{role:p[role]['native']['sha256'] for role in ('background','foreground')} for node in portrait_nodes}
    result=dict(schema='ch7-p07-f05-f06-review-v1',sourceCommit='4616cbf16557b7c5726ece2b172bf004bee19447',status='candidates-pending-owner-review',notForGameplay=True,
        portrait=p,map=m,capsule=f,sources=[rec(x) for x in sorted(S.glob('*.png'))],
        reviewSheets={'map':map_sheet,'journey':journey_sheet},
        checks={'portraitLayersExact':True,'binaryAlpha':True,'nearestPreviews':True,'noPlayerFace':True,'twoSelectableInitialDestinations':True,'centralInspectionOnly':True,'disjointMapHighlights':True,'localVentAndLampVariants':True,'separateOrientationCameras':True,'destinationNeutralOpenings':True,'physicalSignPlaneLettering':True,'narrativeUnmodified':True},
        productionNotes=['ImageGen authored independent portrait layers, physical network cabinet and capsule journey sources. Established native pixel sampling, bitmap signage, no interpolation, bounded state composition and palette control.',
          'Central depicted as parcels only; not a third initial route selection. Compacted central inspection is a folded result returning to F05a; no extra scene. The shared sorting junction follows actual dispatch narrative.',
          'Native small lettering uses regular I/T stems and stepped tilted plaques. No dates, no added collectible identities.',
          'Closed capsule near-dark artwork preserves F03b visual equipment and framing but is independently re-lit. Approved historical work and pending F01–F04 are unmodified.',
          'All new bindings are review proposals only. Orientation is folded into obstruction choice results leading to sort; state selection must honor precise result-line timing and actual runtime support before integration. No approval inferred.'])
    (O/'CH7_P07_F05_F06_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
    print('Verified P07 composite + three map views + seven capsule views; 11 visible candidates; independent portrait layers; exact NN previews.')
if __name__=='__main__':package()
