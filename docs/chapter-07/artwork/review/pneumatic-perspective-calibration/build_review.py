"""Align original native lettering to measured plaque baselines; no interpolation."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,json,hashlib,subprocess,math
O=Path(__file__).parent;R=O.parent;Q=O/'qa';Q.mkdir(exist_ok=True)
E=R/'pneumatic-exterior';B=R/'pneumatic-dispatch-capsule'
SIZE=(314,206)
def rec(p):
    return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'gitBlob':subprocess.check_output(['git','hash-object',str(p)],text=True).strip()}
def save(im,p):im.save(p);return rec(p)
cases=[
('F01_pneumatic_exterior_v01',E/'F01_pneumatic_exterior_v01_314x206.png',E/'qa/F01_blank_native_314x206.png',[
 dict(name='exterior marquee',lines=[(85,92),(96,100),(102,106)],box=(93,83,234,106),safe=[(93,80),(234,84),(234,107),(93,106)],center=163.5,slope=.029,dy=-1,edge='top/bottom edges drop 4 pixels over 141')]),
('F02a_dispatch_v01',B/'F02a_dispatch_v01_314x206.png',B/'qa/F02a_dispatch_v01_blank.png',[
 dict(name='counter classification plaque',lines=[(127,131),(133,137)],box=(46,126,100,139),safe=[(45,125),(100,124),(100,137),(45,138)],center=73,slope=-.025,dy=-1,edge='nearly frontal counter plaque rises ~1 pixel across 55'),
 dict(name='capsule casing plaque',lines=[(136,140)],box=(211,133,242,142),safe=[(210,131),(242,134),(242,142),(210,139)],center=226.5,slope=.105,edge='upper and lower edges descend 3–4 pixels over 34')]),
('F03a_capsule_inspection_v01',B/'F03a_capsule_inspection_v01_314x206.png',B/'qa/F03a_capsule_inspection_v01_blank.png',[
 dict(name='capsule casing plaque',lines=[(139,143),(145,149)],box=(110,139,173,150),safe=[(110,136),(173,141),(173,154),(110,149)],center=141.5,slope=.09,edge='upper/lower edges descend ~6 pixels over 66'),
 dict(name='lid NOTICE plaque',lines=[(65,69)],box=(193,63,224,71),safe=[(193,59),(224,62),(224,73),(193,71)],center=208.5,slope=.085,edge='top and bottom edges descend ~3 pixels over 33')]),
('F03b_capsule_loaded_POV_v01',B/'F03b_capsule_loaded_POV_v01_314x206.png',B/'qa/F03b_capsule_loaded_POV_v01_blank.png',[
 dict(name='tilted POV NOTICE plaque',lines=[(37,41)],box=(94,36,116,43),safe=[(95,28),(118,36),(113,50),(91,44)],center=105,slope=.28,edge='top edge slopes down right ~8/25; side leans left ~5/19')]),
('F02b_returned_POV_v01',B/'F02b_returned_POV_v01_314x206.png',B/'qa/F03b_capsule_loaded_POV_v01_blank.png',[
 dict(name='tilted POV NOTICE plaque',lines=[(37,41)],box=(94,36,116,43),safe=[(95,28),(118,36),(113,50),(91,44)],center=105,slope=.28,edge='same exact plaque as loaded POV')]),
]
results=[];crops=[];nativepaths={}
for name,oldp,blankp,groups in cases:
    old=Image.open(oldp).convert('RGB');blank=Image.open(blankp).convert('RGB')
    A=np.array(old);Z=np.array(blank);out=old.copy();allowed=Image.new('L',SIZE);gr=[]
    for g in groups:
        x0,y0,x1,y1=g['box'];cx=g['center'];sy=g['slope']
        mask=(A!=Z).any(axis=2);rect=np.zeros(mask.shape,bool);rect[y0:y1+1,x0:x1+1]=True
        old_pts=[(int(x),int(y)) for y,x in zip(*np.where(mask&rect))];assert old_pts
        # Move each intact glyph along the local plane's baseline. At these 5–8
        # pixel sizes, continuous per-column warping tears glyphs; the native
        # staircase gives the correct physical baseline with zero stroke changes.
        mapping={}
        for lo,hi in g['lines']:
            pts=[(x,y) for x,y in old_pts if lo<=y<=hi];cols=sorted(set(x for x,y in pts));runs=[]
            for x in cols:
                if not runs or x>runs[-1][-1]+1:runs.append([x])
                else:runs[-1].append(x)
            for run in runs:
                mid=(run[0]+run[-1])/2;offset=round(sy*(mid-cx))+g.get('dy',0)
                for x,y in pts:
                    if run[0]<=x<=run[-1]:mapping[(x,y)]=(x,y+offset)
        assert len(mapping)==len(old_pts)
        new_pts=[mapping[p] for p in old_pts];assert len(set(new_pts))==len(old_pts)
        safe=Image.new('L',SIZE);ImageDraw.Draw(safe).polygon(g['safe'],fill=255)
        assert all(safe.getpixel(p)>0 for p in new_pts),(name,g['name'],[p for p in new_pts if safe.getpixel(p)==0])
        # Restoring only original ink pixels from the verified blank preserves
        # every other pixel, including bevels, screw heads, lighting and texture.
        for x,y in old_pts:out.putpixel((x,y),blank.getpixel((x,y)));allowed.putpixel((x,y),255)
        for ((x,y),(u,v)) in zip(old_pts,new_pts):
            out.putpixel((u,v),old.getpixel((x,y)));allowed.putpixel((u,v),255)
        gr.append({**g,'originalInkPixels':len(old_pts),'transformedInkPixels':len(set(new_pts)),'movedInkPixels':sum(a!=b for a,b in zip(old_pts,new_pts))})
        crop=(max(0,min(x for x,y in g['safe'])-5),max(0,min(y for x,y in g['safe'])-5),min(314,max(x for x,y in g['safe'])+6),min(206,max(y for x,y in g['safe'])+6))
        crops.append((name.split('_')[0]+' — '+g['name'],old.crop(crop),out.crop(crop)))
    C=np.array(out);d=(A!=C).any(axis=2);m=np.array(allowed)>0;assert not (d&~m).any()
    newname=name.replace('_v01','_v02_plaque_alignment')
    p=O/(newname+'_314x206.png');pv=O/(newname+'_4x.png')
    nr=save(out,p);pr=save(out.resize((1256,824),Image.Resampling.NEAREST),pv)
    assert np.array_equal(np.array(Image.open(pv)),np.repeat(np.repeat(C,4,0),4,1))
    results.append(dict(id=name.split('_')[0],previous=rec(oldp),blank=rec(blankp),native=nr,preview=pr,groups=gr,changedPixels=int(d.sum()),exactOutsideLetterPixels=True,allowed=save(allowed,Q/(newname+'_allowed_mask.png')),delta=save(Image.fromarray(d.astype('uint8')*255),Q/(newname+'_delta_mask.png')),colors=len(out.getcolors(100000)),exact4x=True))
    nativepaths[name.split('_')[0]]=p
    print(newname,'changes',int(d.sum()),[(g['name'],g['movedInkPixels']) for g in gr])
# Return/loaded state delta must be exactly identical to previous difference.
loaded=np.array(Image.open(nativepaths['F03b']).convert('RGB'));returned=np.array(Image.open(nativepaths['F02b']).convert('RGB'))
oldloaded=np.array(Image.open(cases[3][1]).convert('RGB'));oldreturned=np.array(Image.open(cases[4][1]).convert('RGB'))
assert np.array_equal((loaded!=returned).any(2),(oldloaded!=oldreturned).any(2))
assert int((loaded!=returned).any(2).sum())==6315
# Side-by-side before/after crops at exact 4x.
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
W=max(a.width*8+36 for _,a,b in crops);H=sum(a.height*4+42 for _,a,b in crops)+24
sheet=Image.new('RGB',(W,H),(37,42,44));draw=ImageDraw.Draw(sheet);y=8
for title,a,b in crops:
    draw.text((8,y),title,font=font,fill=(242,237,222));y+=22
    draw.text((8,y),'BEFORE',font=font,fill=(216,221,218));draw.text((a.width*4+22,y),'ALIGNED',font=font,fill=(216,221,218));y+=20
    sheet.paste(a.resize((a.width*4,a.height*4),Image.Resampling.NEAREST),(8,y));sheet.paste(b.resize((b.width*4,b.height*4),Image.Resampling.NEAREST),(a.width*4+22,y));y+=a.height*4
sp=O/'CH7_PNEUMATIC_PLAQUE_ALIGNMENT_COMPARISON_4x.png';sr=save(sheet,sp)
# Updated all-eight sheet, remaining three untouched F04 candidates.
entries=[
('F01 — Pneumatic Express exterior',nativepaths['F01']),
('F02a — Dispatch counter',nativepaths['F02a']),
('F03a — Capsule inspection',nativepaths['F03a']),
('F03b — Loaded capsule / first-person',nativepaths['F03b']),
('F02b — Returned to sender / first-person',nativepaths['F02b']),
('F04a — Awaiting delivery / closed',B/'F04a_demo_awaiting_delivery_v01_314x206.png'),
('F04b — Delivered / closed',B/'F04b_demo_delivered_closed_v01_314x206.png'),
('F04c — Demonstration capsule opened',B/'F04c_demo_capsule_open_v01_314x206.png')]
w,h=628,412;g=12;label=28
sheet=Image.new('RGB',(2*w+3*g,4*(h+label)+5*g),(39,44,44));draw=ImageDraw.Draw(sheet)
for i,(title,p) in enumerate(entries):
    x=g+(i%2)*(w+g);y=g+(i//2)*(h+label+g);draw.text((x+2,y+2),title,font=font,fill=(245,239,222))
    sheet.paste(Image.open(p).convert('RGB').resize((w,h),Image.Resampling.NEAREST),(x,y+label))
sheetrec=save(sheet,O/'CH7_F01_F04_REVIEW_ALIGNED_2x.png')
receipt={'baseCommit':'5868d90910b93919195bf9a0f70e35476dd1a0d2','status':'candidate-pending-owner-review','method':'Angle-following native baselines with intact glyphs; deliberate staircase where integer pixels require it, no interpolated warp.','revisions':results,'unchangedF04':[rec(p) for _,p in entries[5:]],'comparison':sr,'reviewSheet':sheetrec,'returnDeltaPixels':6315,'returnDeltaExact':True}
(O/'CH7_PLAQUE_ALIGNMENT_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
