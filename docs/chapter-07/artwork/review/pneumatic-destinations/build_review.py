"""Native 314x206 receiving and destination review assets with exact 4x previews."""
from pathlib import Path
import hashlib, json, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
O=Path(__file__).resolve().parent; R=O.parent; S=O/'sources'; Q=O/'qa'; SIZE=(314,206); ROOT=O.parents[4]
sys.path.insert(0,str(R/'pneumatic-dispatch-capsule'))
from native_tools import font3,font5,width

def rec(p):
    return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):
    im.save(p);return rec(p)
def native(src,n=96):
    # Native nearest sampling of generated pixel clusters, fixed palette/no dither.
    return Image.open(src).convert('RGB').resize(SIZE,Image.Resampling.NEAREST).quantize(colors=n,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
def expanded_font(f):
    out={}
    for c,rows in f.items():
        a=np.zeros((len(rows)+1,len(rows[0])+1),dtype=np.uint8)
        for j,row in enumerate(rows):
            for k,v in enumerate(row):
                if v=='1':a[j:j+2,k:k+2]=1
        out[c]=[''.join(str(int(v)) for v in row) for row in a]
    for c in 'IT':
        assert all(row.count('1')==2 for row in out[c][2:6])
    return out
bold=expanded_font(font5)
fonts={'tiny':font3,'regular':font5,'bold':bold}
def text(im,word,box,kind='regular',drop=0,ink=(28,72,67),scale=1,gap=1,y=None):
    """Hand-hinted intact glyphs on physical slope; no antialiased rotation."""
    f=fonts[kind];x0,y0,x1,y1=box;w=width(word,f,gap)*scale;h=len(f[word[0]])*scale
    x=x0+(x1-x0+1-w)//2;y=y0+(y1-y0+1-h-abs(drop))//2 if y is None else y
    assert x>=x0 and x+w-1<=x1 and y>=y0 and y+h-1+abs(drop)<=y1,(word,box,w,h,drop,y)
    d=ImageDraw.Draw(im);ox=x
    for c in word:
        # Negative slopes start low on left and rise to right.
        off=max(0,-drop)+round(drop*(x-ox)/max(1,w-1))
        for yy,row in enumerate(f[c]):
            for xx,v in enumerate(row):
                if v=='1':d.rectangle((x+xx*scale,y+yy*scale+off,x+(xx+1)*scale-1,y+(yy+1)*scale-1+off),fill=ink)
        x+=(len(f[c][0])+gap)*scale
    return dict(text=word,allowedBox=list(box),font=kind,drop=drop,scale=scale,glyphOrigin=[ox,y],width=w,height=h)
def frame(stem,source,labels=(),colors=96,lights=()):
    im=native(S/source,colors);material_before=im.copy()
    # The capsule has already been collected in every destination room: the same
    # indicator is GREEN as established in F06 release. Preserve local source
    # material clusters, including tiny receiver pedestal green.
    raw=np.array(Image.open(S/source).convert('RGB').resize(SIZE,Image.Resampling.NEAREST)).astype(int)
    pixels=np.array(im);material=np.zeros((206,314),dtype=bool)
    green=np.array([(51,82,34),(70,117,43),(104,151,54),(147,190,68),(207,228,109)])
    for box,kind in lights:
        x0,y0,x1,y1=box;z=raw[y0:y1,x0:x1];r,g,b=z[:,:,0],z[:,:,1],z[:,:,2]
        if kind=='acknowledged':
            mask=(r>100)&(r>g+20)&(g>b+22)
            level=np.digitize((r+g)//2,[105,141,174,209])
        elif kind=='pedestal':
            mask=(g>r+10)&(g>b+15)&(g>80)
            level=np.digitize(g,[90,126,165,210])
        else:raise ValueError(kind)
        assert mask.sum()>0
        pixels[y0:y1,x0:x1][mask]=green[level[mask]]
        material[y0:y1,x0:x1]|=mask
    im=Image.fromarray(pixels);material_delta=np.any(np.array(material_before)!=pixels,axis=2)
    assert not np.any(material_delta&~material)
    blank=im.copy();meta=[]
    m=Image.new('L',SIZE);md=ImageDraw.Draw(m)
    for label in labels:
        md.rectangle(label['box'],fill=255)
        meta.append(text(im,**label))
    delta=np.any(np.array(blank)!=np.array(im),axis=2)
    assert not np.any(delta&~(np.array(m)>0))
    n=O/(stem+'_314x206.png');v=O/(stem+'_4x.png')
    r=dict(native=save(im,n),preview4x=save(im.resize((1256,824),Image.Resampling.NEAREST),v),nativeDimensions=list(SIZE),format='RGB',colors=len(im.getcolors(314*206)),source=rec(S/source),labels=meta,exactNearest=True)
    assert np.array_equal(np.array(Image.open(v)),np.array(im).repeat(4,0).repeat(4,1))
    if lights:r.update(greenMaterialAllowedMask=save(Image.fromarray(material.astype('uint8')*255),Q/(stem+'_material_allowed.png')),greenMaterialDeltaMask=save(Image.fromarray(material_delta.astype('uint8')*255),Q/(stem+'_material_delta.png')),greenMaterialDeltaPixels=int(material_delta.sum()),exactOutsideMaterialMask=True)
    if labels:r.update(letteringAllowedMask=save(m,Q/(stem+'_lettering_allowed.png')),letteringDeltaMask=save(Image.fromarray(delta.astype('uint8')*255),Q/(stem+'_lettering_delta.png')),letteringDeltaPixels=int(delta.sum()),exactOutsideLetteringMask=True)
    return r
def L(word,box,kind='regular',drop=0,ink=(28,72,67),scale=1,gap=1,y=None):
    return dict(word=word,box=box,kind=kind,drop=drop,ink=ink,scale=scale,gap=gap,y=y)
def sheet(entries,records,name):
    cols=2;tile=(628,412);pitch=(640,445);rows=(len(entries)+cols-1)//cols
    im=Image.new('RGB',(12+cols*pitch[0],12+rows*pitch[1]),'#252728')
    d=ImageDraw.Draw(im);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
    for i,(key,label) in enumerate(entries):
        xy=(6+(i%cols)*pitch[0],6+(i//cols)*pitch[1]);d.text(xy,label,fill='white',font=f)
        im.paste(Image.open(O/records[key]['native']['path']).resize(tile,Image.Resampling.NEAREST),(xy[0],xy[1]+24))
    return save(im,O/name)

# Extend regular native 3x5 alphabet only where newly required. One-pixel stems.
font3['K']=['101','110','100','110','101']
red=(133,48,35);ink=(29,66,64)
def package():
    records={}
    records['residentialInside']=frame('F08a_residential_collection_v01','F08_residential_interior_imagegen.png',[
      L('RESIDENTIAL',(74,38,171,53),'regular',ink=red,y=38),
      L('COLLECTION POINT',(74,38,171,53),'regular',ink=red,y=46),
      L('NOTICE',(252,89,274,101),'tiny',1,ink,y=91),
      L('CAPSULE',(202,145,238,156),'tiny',1,ink,y=147),
    ],lights=[((234,83,248,101),'acknowledged')])
    records['residentialOutside']=frame('F08b_residential_collection_outside_v01','F08_residential_exterior_imagegen.png',[
      L('RESIDENTIAL',(64,74,141,92),'tiny',2,red,y=75),
      L('COLLECTION POINT',(64,74,141,92),'tiny',3,red,y=82),
    ])
    records['centralOffice']=frame('F09_central_parcel_office_v01','F09_central_parcel_office_industrial_imagegen.png',[
      L('CENTRAL PARCEL',(150,43,253,59),'regular',ink=red,y=43),
      L('OFFICE',(150,43,253,59),'regular',ink=red,y=51),
      L('EXIT',(275,58,296,66),'tiny',ink=ink,y=60),
      L('NOTICE',(107,109,129,120),'tiny',1,ink,y=112),
      L('CAPSULE',(60,161,99,174),'tiny',1,ink,y=164),
      L('PRESS',(218,162,238,171),'tiny',ink=ink,y=164),
    ],lights=[((90,104,104,119),'acknowledged'),((219,145,238,162),'pedestal')])
    records['exchangeReceiving']=frame('I01b_exchange_pneumatic_receiving_v01','I01_exchange_receiving_equipment_imagegen.png',[
      L('EXIT',(244,40,297,56),'bold',ink=red,y=44),
      L('NOTICE',(156,86,182,101),'tiny',1,ink,y=89),
      L('CAPSULE',(96,153,141,166),'tiny',1,ink,y=157),
    ],lights=[((139,84,154,101),'acknowledged')])
    records['exchangeExterior']=frame('I01a_transportation_exchange_v01','I01_exchange_exterior_imagegen.png',[
      L('MUNICIPAL',(85,77,228,102),'bold',ink=red,y=79),
      L('TRANSPORTATION EXCHANGE',(85,77,228,102),'regular',ink=red,y=90),
    ])
    records['restroom']=frame('I02_exchange_restroom_closed_v01','I02_exchange_restroom_imagegen.png',[
      L('PUBLIC CONVENIENCES',(112,31,203,45),'tiny',ink=ink,y=35),
      L('TEMPORARILY',(97,80,217,130),'tiny',ink=red,scale=2,y=81),
      L('CLOSED',(97,80,217,130),'tiny',ink=red,scale=2,y=94),
      L('WE ARE MAKING YOUR',(97,80,217,130),'tiny',ink=ink,y=112),
      L('CONVENIENCE MORE CONVENIENT',(97,80,217,130),'tiny',ink=ink,y=119),
    ])
    records['parcelStreet']=frame('I03_central_parcel_street_v01','I03_central_parcel_street_sign_imagegen.png',[
      L('CENTRAL PARCEL',(102,47,210,71),'regular',2,red,y=49),
      L('OFFICE',(102,47,210,71),'regular',1,red,y=60),
      L('RESIDENTIAL',(230,132,278,146),'tiny',ink=ink,y=133),
      L('DISTRICT',(230,132,278,146),'tiny',ink=ink,y=140),
    ])
    records['residentialStreet']=frame('I04_residential_street_v01','I04_residential_street_imagegen.png',[])
    # Actual compacted narrative graph, NOT speculative separate nodes.
    nodes=json.loads((ROOT/'story/chapters/chapter-07.draft.json').read_text())['nodes']
    check={'ch7_pneumatic_destination_dispatch':'transportation/pneumatic_receiving','ch7_residential_collection':'transportation/residential_collection_point','ch7_residential_exit':'transportation/residential_collection_point','ch7_central_parcel':'transportation/central_parcel_office','ch7_pneumatic_exchange':'transportation/transportation_exchange','ch7_exchange_arrival':'transportation/transportation_exchange','ch7_exchange_depart':'transportation/transportation_exchange','ch7_exchange_restroom':'transportation/exchange_restroom','ch7_parcel_exit':'transportation/central_parcel_street','ch7_final_exit':'transportation/residential_street'}
    for k,v in check.items():assert nodes[k]['scene']==v,(k,v,nodes[k]['scene'])
    choices=nodes['ch7_pneumatic_destination_dispatch']['choices']
    assert [(c['id'],c.get('to')) for c in choices]==[('residential','ch7_residential_collection'),('exchange','ch7_pneumatic_exchange')]
    map_choice=next(c for c in nodes['ch7_residential_collection']['choices'] if c['id']=='map')
    assert map_choice['to']=='ch7_residential_collection' and map_choice.get('result')
    assert nodes['ch7_central_parcel']['mode']=='narrative'
    assert all(c.get('result') for c in nodes['ch7_central_parcel']['choices'])
    assert nodes['ch7_final_exit'].get('end')
    group1=[('residentialInside','F08a — Residential Collection Point'),('residentialOutside','F08b — Step outside'),('centralOffice','F09 — Central Parcel Office'),('parcelStreet','I03 — Distribution yard / street')]
    group2=[('exchangeReceiving','I01b — Exchange receiving room'),('exchangeExterior','I01a — Transportation Exchange'),('restroom','I02 — Temporarily closed restroom'),('residentialStreet','I04 — Final residential street')]
    receipts={'residentialParcel':sheet(group1,records,'CH7_F08_F09_I03_REVIEW_2x.png'),'exchangeFinal':sheet(group2,records,'CH7_I01_I02_I04_REVIEW_2x.png')}
    result=dict(schema='ch7-pneumatic-destinations-review-v1',sourceCommit='f882584a9d31a2ba743d928f1f266522a175c7a1',status='candidates-pending-owner-review',notForGameplay=True,
       art=records,reviewSheets=receipts,sources=[rec(p) for p in sorted(S.glob('*.png'))],
       graphChecks=check,reuse={'F07':{'residential':records['residentialInside']['native']['sha256'],'exchange':records['exchangeReceiving']['native']['sha256']},'residentialMapFolded':True,'parcelClerkNarrativeMode':True,'deferredFare':'No unique art proposed; conditional narration may retain exterior, review actual renderer timing at integration.'},
       checks={'native314x206':True,'exact4xNearest':True,'regularITStemWeight':True,'signPlaneAlignment':True,'noProtagonistFace':True,'noInventedReceivingLocation':True,'noSeparateClerkPortrait':True,'narrativeUnchanged':True},
       productionNotes=['ImageGen provided location/camera source artwork. Native independent constrained palettes, exact bitmap sign typography and hand-hinted tilted baselines; no pseudo text.',
          'F09 industrial revision removes fair globe and glass exhibit roof; clerk remains one small in-scene NPC. Exchange receiver revision restores established cream seat and teal restraint. The yard sign was enlarged for legible directional text.',
          'F08 real houses and blue sedan are echoed between doors and street; I04 is a later ordinary residential street, not the protagonist house.',
          'Neighborhood map is already depicted in master F08a with red marker; its examination is a folded result and does not need another scene. No new portrait because parcel clerk is narrative mode only.',
          'I01b interior is node-specific even though actual narrative scene aliases exchange_receiving to transportation_exchange. F07 reuses F08a or I01b based on actual residential flag. No canonical binding yet.',
          'Deferred fare is conditional narration only for now. No unique fee item or unneeded NPC. All three destination capsule indicators are corrected to acknowledged green, with source-local pixel masks. No activation/runtime changes or approvals inferred.'])
    (O/'CH7_F07_F09_I01_I04_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({k:{'colors':v['colors'],'labels':len(v['labels'])} for k,v in records.items()}))
if __name__=='__main__':package()
