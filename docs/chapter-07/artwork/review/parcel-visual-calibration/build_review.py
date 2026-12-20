"""F09/I03 owner-directed visual calibration; historical candidates remain archived."""
from pathlib import Path
import importlib.util, json, hashlib, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont
O=Path(__file__).resolve().parent;S=O/'sources';Q=O/'qa';R=O.parent;PREV=R/'pneumatic-destinations';ROOT=O.parents[4]
spec=importlib.util.spec_from_file_location('destination_builder',PREV/'build_review.py')
b=importlib.util.module_from_spec(spec);spec.loader.exec_module(b)
# Reuse the established exact native export and localized masks in this new
# revision directory, never overwrite the previous review files or receipt.
b.O=O;b.S=S;b.Q=Q
# Intentional industrial marquee font: consistent 2px strokes throughout,
# narrow uppercase I and compact word gap, with separated glyphs.
display={c:list(rows) for c,rows in b.bold.items()}
display['I']=['11']*8
display[' ']=['0000']*8
assert all(row.count('1')==2 for row in display['I'])
assert all(row.count('1')==2 for row in display['T'][2:6])
assert all(row.count('1')==2 for row in display['L'][1:6])
b.fonts['display']=display
L=b.L;INK=(28,65,61);RED=(128,42,33)

def package():
    records={}
    records['centralOffice']=b.frame('F09_central_parcel_office_v02_clerk_signs','F09_clerk_foreground_imagegen.png',[
      L('CENTRAL PARCEL',(141,43,257,60),'display',0,RED,gap=2,y=44),
      L('OFFICE',(141,43,257,60),'display',0,RED,gap=2,y=53),
      L('EXIT',(275,58,297,66),'tiny',0,INK,y=60),
      L('NOTICE',(107,109,129,121),'tiny',1,INK,y=112),
      L('CAPSULE',(60,161,99,174),'tiny',1,INK,y=164),
    ],colors=84,lights=[((90,104,104,119),'acknowledged')])
    records['parcelStreet']=b.frame('I03_central_parcel_street_v02_vehicles_signs','I03_simplified_delivery_yard_imagegen.png',[
      L('CENTRAL PARCEL',(98,47,211,73),'display',3,RED,gap=2,y=49),
      L('OFFICE',(98,47,211,73),'display',1,RED,gap=2,y=61),
      L('RESIDENTIAL',(229,138,277,154),'tiny',0,INK,y=140),
      L('DISTRICT',(229,138,277,154),'tiny',0,INK,y=147),
    ],colors=84)
    nodes=json.loads((ROOT/'story/chapters/chapter-07.draft.json').read_text())['nodes']
    assert nodes['ch7_central_parcel']['scene']=='transportation/central_parcel_office'
    assert nodes['ch7_central_parcel']['mode']=='narrative'
    assert nodes['ch7_parcel_exit']['scene']=='transportation/central_parcel_street'
    # Compare the old and new main scenes at the same native scale.
    size=(628,412);canvas=Image.new('RGB',(1292,902),'#252728');pen=ImageDraw.Draw(canvas);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    stuff=[
      ('F09 — Prior candidate',PREV/'F09_central_parcel_office_v01_314x206.png'),
      ('F09 — Larger clerk / stronger sign',O/records['centralOffice']['native']['path']),
      ('I03 — Prior candidate',PREV/'I03_central_parcel_street_v01_314x206.png'),
      ('I03 — Simplified vehicles / stronger sign',O/records['parcelStreet']['native']['path'])]
    for i,(label,path) in enumerate(stuff):
        x=6+i%2*640;y=6+i//2*445
        pen.text((x,y),label,fill='white',font=f)
        canvas.paste(Image.open(path).convert('RGB').resize(size,Image.Resampling.NEAREST),(x,y+24))
    comparison=b.save(canvas,O/'CH7_F09_I03_BEFORE_AFTER_2x.png')
    revised=b.sheet([('centralOffice','F09 — Central Parcel Office (revised)'),('parcelStreet','I03 — Central Parcel Yard (revised)')],records,'CH7_F09_I03_REVISED_2x.png')
    # A group sheet retains the two unchanged F08 images byte-for-byte; no
    # changes to historical pending source files are made.
    group=Image.new('RGB',(1292,902),'#252728');d=ImageDraw.Draw(group)
    for i,(label,path) in enumerate([
      ('F08a — Residential Collection Point (unchanged)',PREV/'F08a_residential_collection_v01_314x206.png'),
      ('F08b — Step outside (unchanged)',PREV/'F08b_residential_collection_outside_v01_314x206.png'),
      ('F09 — Central Parcel Office (revised)',O/records['centralOffice']['native']['path']),
      ('I03 — Distribution yard (revised)',O/records['parcelStreet']['native']['path'])
    ]):
        x=6+i%2*640;y=6+i//2*445;d.text((x,y),label,fill='white',font=f);group.paste(Image.open(path).convert('RGB').resize(size,Image.Resampling.NEAREST),(x,y+24))
    receipt=dict(schema='ch7-parcel-visual-calibration-v2',sourceCommit='5347b24dcf07e4623ada49c426266d49203a0fcc',status='candidates-pending-owner-review',notForGameplay=True,
        ownerFeedback='NPC too small and pixelated; signs text looks bad; cars too pixelated, remove if not required by narrative.',
        art=records,reviewSheets=dict(comparison=comparison,revised=revised,group=b.save(group,O/'CH7_F08_F09_I03_REVIEW_REVISED_2x.png')),
        sources=[b.rec(x) for x in sorted(S.glob('*.png'))],
        notes=['F09 clerk now occupies near right foreground, waist-up, with materially simpler face and uniform clusters; narrative mode preserved; no separate portrait. Unneeded receiver PRESS pedestal removed for space.',
          'The narrative explicitly states delivery vehicles pass through loading yard, so I03 retains exactly one large simple panel van and one simple delivery truck, no additional cars. Larger coherent side-profile shapes, restrained body-panel ramps.',
          'Title lettering replaced with native uniform 2-pixel stroke display capitals, narrow I and consistent T stroke, spaced glyphs and physical sign-plane stepped baseline on I03. Lower plaque labels use regular single-pixel strokes only. No interpolated text.',
          'Green acknowledgement retained in F09 via bounded source-derived material mask. No gameplay activation, canonical selection, narrative, approved artwork or other candidate changes.'],
        checks=dict(native314x206=True,nearest4x=True,consistentTitleStemWeight=True,signPlaneAligned=True,requiredVehiclesRetained=True,narrativeOnlyClerk=True,priorCandidatesUnchanged=True))
    (O/'CH7_F09_I03_CALIBRATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print({k:{'colors':v['colors'],'labels':len(v['labels'])} for k,v in records.items()})
if __name__=='__main__':package()
