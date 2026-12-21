"""Re-export the G belt/showroom luggage with reserved source-derived material palettes.

This is a localized palette sampling correction, not a repaint of the scenes.
All geometry and the background pixels outside named prop masks remain exact.
"""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
import json,hashlib,subprocess
O=Path(__file__).resolve().parent;R=O.parent;PREV=R/'baggage-public-sorting';Q=O/'qa';SIZE=(314,206);PSIZE=(564,278);ROOT=O.parents[4]
def rec(p):
    p=Path(p)
    return dict(path=str(p.relative_to(O)) if p.is_relative_to(O) else str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):
    im.save(p);return rec(p)
def raw(name,size=SIZE):return np.array(Image.open(PREV/'sources'/name).convert('RGB').resize(size,Image.Resampling.NEAREST))
def old(stem,size=SIZE):return Image.open(PREV/f'{stem}_{size[0]}x{size[1]}.png').convert('RGB')
def poly(size,coords):
    m=Image.new('L',size);ImageDraw.Draw(m).polygon(coords,fill=255);return np.array(m)>0
def bounding(x0,y0,x1,y1):return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
def prop(id,group,polygon):return dict(id=id,group=group,polygon=polygon)
# Tight prop regions measured against each actual native source, with material
# hue selection below: neutral belt, architecture, exterior and foreground
# human remain untouched. Warm cream straps/latches on colored cases re-use
# the existing neutral ramp unless they are part of that case's warm ramp.
specs={
 'exhibit':[
  prop('brown_inlet','chestnut',[(34,111),(35,106),(40,104),(43,99),(51,99),(55,104),(59,106),(61,111),(60,118),(35,119)]),
  prop('gold_turntable','gold',[(130,102),(137,100),(140,96),(152,96),(155,99),(162,100),(163,113),(160,115),(132,115)]),
  prop('brown_outlet','chestnut',[(198,101),(204,97),(207,96),(217,96),(220,99),(226,100),(226,112),(222,114),(199,114)]),
  prop('red_foreground','red',[(43,125),(47,122),(53,121),(55,119),(63,119),(65,121),(79,122),(82,126),(83,138),(79,142),(44,141)]),
  prop('teal_foreground','teal',[(96,130),(99,127),(108,126),(110,124),(120,124),(123,126),(135,127),(139,131),(139,142),(136,146),(97,145)]),
  prop('cream_foreground','cream',[(153,132),(158,128),(163,127),(165,125),(177,125),(181,128),(189,129),(191,145),(188,146),(153,145)]),
 ],
 'ready':[prop('demo_case','chestnut',[(232,142),(235,138),(245,137),(248,133),(255,131),(263,132),(267,136),(267,138),(279,138),(282,142),(284,148),(284,163),(280,168),(236,168),(232,165)])],
 'hat':[prop('approved_fedora','fedora',[(78,153),(83,150),(86,142),(91,140),(100,140),(104,144),(106,150),(110,153),(110,158),(103,160),(86,160),(79,157)])],
 'carouselBase':[
  prop('red','red',[(27,126),(30,123),(37,121),(42,121),(46,123),(56,123),(59,126),(59,139),(56,142),(28,141)]),
  prop('teal','teal',[(55,113),(59,110),(66,108),(74,108),(76,110),(82,111),(85,114),(84,124),(56,125)]),
  prop('cream','cream',[(74,132),(79,129),(85,126),(95,126),(98,130),(108,131),(113,133),(112,148),(109,151),(76,150)]),
  prop('gold','gold',[(221,125),(224,122),(231,120),(234,118),(241,120),(244,122),(251,123),(253,127),(252,139),(249,142),(222,141)]),
  prop('unclaimed_teal','teal',[(270,96),(276,92),(285,91),(292,92),(299,96),(299,103),(271,104)]),
  prop('unclaimed_cream','cream',[(269,102),(301,102),(301,110),(298,110),(270,110)]),
  prop('unclaimed_brown','chestnut',[(265,112),(303,112),(304,120),(300,122),(266,122)]),
 ],
 'carouselDemo':[prop('returned_demo','chestnut',[(151,136),(154,132),(160,130),(163,127),(171,127),(174,131),(180,132),(184,136),(185,149),(181,152),(153,151)])],
 'sorting':[
  prop('industrial_brown_foreground','industrialBrown',[(11,174),(15,169),(27,167),(30,162),(40,161),(44,166),(54,166),(60,169),(63,177),(62,191),(57,200),(12,200)]),
  prop('industry_blue','industrialTeal',[(83,154),(90,151),(95,147),(103,147),(108,150),(117,151),(119,157),(116,173),(84,173)]),
  prop('industrial_brown_outbound','industrialBrown',[(179,126),(183,123),(191,122),(194,120),(201,121),(204,124),(209,125),(211,136),(208,140),(180,140)]),
 ],
 'portrait':[
  prop('brown_inlet','chestnut',[(65,158),(68,154),(77,153),(79,149),(90,149),(93,153),(107,154),(112,157),(112,170),(108,174),(66,172)]),
  prop('gold_turntable','gold',[(245,153),(250,150),(260,149),(263,145),(273,145),(277,149),(290,150),(297,153),(298,166),(294,170),(245,169)]),
  prop('brown_outlet','chestnut',[(375,153),(381,150),(391,149),(394,144),(405,144),(408,149),(420,150),(426,153),(426,168),(422,172),(377,171)]),
  prop('red_foreground','red',[(93,187),(97,183),(111,182),(115,178),(128,177),(135,181),(153,182),(161,185),(163,191),(162,207),(157,213),(95,210)]),
  prop('teal_foreground','teal',[(205,191),(208,187),(224,186),(229,182),(242,182),(247,186),(268,187),(275,190),(275,212),(270,217),(206,215)]),
  prop('cream_foreground','cream',[(325,194),(328,189),(344,188),(349,184),(362,183),(367,187),(381,188),(387,192),(387,211),(383,216),(326,216)]),
 ],
}
source_names={
 'exhibit':'G01_baggage_exhibit_imagegen.png',
 'ready':'G02_wide_status_imagegen.png',
 'hat':'G02_fedora_test_imagegen.png',
 'carouselBase':'G03_wide_unclaimed_sign_imagegen.png',
 'carouselDemo':'G03_demo_returned_imagegen.png',
 'sorting':'G04_sorting_imagegen.png',
 'portrait':'P08_background_imagegen.png',
}
# Reserve independent perceptual material ramps. All objects sharing a material
# share fixed source-sampled palette, especially demo case across both scenes.
limits={'chestnut':14,'red':9,'gold':10,'teal':9,'cream':9,'fedora':11,'industrialBrown':11,'industrialTeal':9}
def hue_mask(src,group):
    a=src.astype(np.int16);r,g,b=a[:,:,0],a[:,:,1],a[:,:,2]
    if group in ('teal','industrialTeal'):
        return (g>=r+8)&(b>=r+5)&(g>=30)
    if group=='cream':
        return (r>=g+2)&(r>=b+10)&(r>=86)
    if group=='gold':
        return (r>=g+5)&(g>=b+12)&(r>=b+24)&(r>=55)
    if group=='red':
        return (r>=g+12)&(r>=b+18)&(r>=40)
    if group in ('chestnut','industrialBrown','fedora'):
        return (r>=g+5)&(g>=b+3)&(r>=b+12)&(r>=28)
    raise ValueError(group)
sources={k:raw(s,PSIZE if k=='portrait' else SIZE) for k,s in source_names.items()}
masks={}
samples={k:[] for k in limits}
for key,props in specs.items():
    sz=PSIZE if key=='portrait' else SIZE
    masks[key]=[]
    for propdef in props:
        g=propdef['group'];m=poly(sz,propdef['polygon'])&hue_mask(sources[key],g)
        assert m.sum()>15,(key,propdef)
        vals=sources[key][m]
        # Avoid a larger portrait case overwhelming the shared material palette.
        if len(vals)>1000:vals=vals[np.linspace(0,len(vals)-1,1000).round().astype(int)]
        samples[g].append(vals);masks[key].append((propdef,m))
ramps={}
for group,limit in limits.items():
    v=np.concatenate(samples[group],axis=0)
    q=Image.fromarray(v.reshape(1,-1,3)).quantize(colors=limit,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
    palette=np.unique(np.array(q).reshape(-1,3),axis=0)
    assert len(palette)<=limit and len(palette)>3
    ramps[group]=palette.astype(np.int32)
def proof(base,after,allowed,name):
    d=np.any(np.array(base)!=np.array(after),axis=2);assert not np.any(d&~allowed),name
    return dict(changedPixels=int(d.sum()),allowedMask=save(Image.fromarray((allowed*255).astype('uint8')),Q/f'{name}_allowed.png'),deltaMask=save(Image.fromarray((d*255).astype('uint8')),Q/f'{name}_delta.png'),exactOutsideMask=True)
def correct(key,base,name):
    source=sources[key];before=np.array(base);out=before.copy()
    allowed=np.zeros(source.shape[:2],dtype=bool);seen=allowed.copy();props=[]
    for propdef,m in masks[key]:
        assert not np.any(seen&m),(key,propdef['id']);seen|=m
        pal=ramps[propdef['group']]
        vals=source[m].astype(np.int32);near=((vals[:,None,:]-pal[None,:,:])**2).sum(2).argmin(1)
        candidate=pal[near]
        err0=np.abs(before[m].astype(int)-vals).mean();possible=np.abs(candidate-vals).mean()
        # Preserve material regions already represented well by the earlier
        # image, rather than altering them merely to enforce a new palette.
        applied=possible<err0-0.4
        if applied:
            allowed|=m;out[m]=candidate
        err1=np.abs(out[m].astype(int)-vals).mean()
        props.append(dict(id=propdef['id'],group=propdef['group'],treatedPixels=int(m.sum()),applied=bool(applied),beforeUniqueColors=len(np.unique(before[m],axis=0)),afterUniqueColors=len(np.unique(out[m],axis=0)),sourceMAEbefore=round(float(err0),2),sourceMAEafter=round(float(err1),2),proposedMAE=round(float(possible),2)))
    result=Image.fromarray(out)
    pr=proof(base,result,allowed,name);pr['props']=props
    return result,pr,allowed
def frame(im,stem,scales=(4,)):
    w,h=im.size;n=O/f'{stem}_{w}x{h}.png';r=dict(native=save(im,n),nativeDimensions=[w,h],format=im.mode,colors=len(im.getcolors(w*h)),exactNearest=True)
    for sc in scales:
        v=O/f'{stem}_{sc}x.png';r[f'preview{sc}x']=save(im.resize((w*sc,h*sc),Image.Resampling.NEAREST),v)
        assert np.array_equal(np.array(Image.open(v)),np.array(im).repeat(sc,0).repeat(sc,1))
    return r

def old_mask(name):
    return np.array(Image.open(PREV/'qa'/name).convert('L'))>0
def composite_mask(a,b,m):
    return Image.composite(b,a,Image.fromarray((m*255).astype('uint8')))
def sheet(entries,records,path):
    cols=2;tile=(628,412);pitch=(640,445);rows=(len(entries)+cols-1)//cols
    c=Image.new('RGB',(12+cols*pitch[0],12+rows*pitch[1]),'#252728');d=ImageDraw.Draw(c);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
    for i,(key,title) in enumerate(entries):
        xy=(6+(i%cols)*pitch[0],6+(i//cols)*pitch[1]);d.text(xy,title,fill='white',font=f)
        c.paste(Image.open(O/records[key]['native']['path']).resize(tile,Image.Resampling.NEAREST),(xy[0],xy[1]+24))
    return save(c,O/path)
def package():
    art={};mat={};restored={};before={}
    for key,prev,new in [
      ('exhibit','G01_baggage_exhibit_v01','G01_baggage_exhibit_v02_material_ramps'),
      ('ready','G02a_intake_demo_ready_v01','G02a_intake_demo_ready_v02_material_ramps'),
      ('carouselBase','G03a_collection_carousel_v01','G03a_collection_carousel_v02_material_ramps'),
      ('sorting','G04_industrial_baggage_sorting_v01','G04_industrial_baggage_sorting_v02_material_ramps')
    ]:
        prior=old(prev);out,mr,am=correct(key,prior,key+'_material')
        before[key]=prior;restored[key]=out;mat[key]=mr
        art[key]=dict(**frame(out,new),materialProof=mr)
    # Original demo-sent image is pixel-identical; refresh family proof against
    # newly calibrated ready master. Fedora cue patch is identical on both.
    sent=old('G02b_intake_demo_sent_v01')
    sentm=old_mask('G02b_sent_allowed_mask.png')
    assert np.array_equal(np.array(sent),np.array(old('G02b_intake_demo_sent_v01')))
    art['sent']=dict(**frame(sent,'G02b_intake_demo_sent_v02_reuse'),**proof(restored['ready'],sent,sentm,'G02b_sent'),unchangedNativeReuse=True)
    priorhat=old('G02c_fedora_test_demo_present_v01')
    hat,hatmaterial,hatmaterialmask=correct('hat',priorhat,'fedora_material')
    mat['hat']=hatmaterial
    hatm=old_mask('G02c_fedora_before_demo_allowed_mask.png')
    assert not np.any(hatmaterialmask&~hatm)
    for key,base,stem in [('hatBefore',restored['ready'],'G02c_fedora_test_demo_present_v02_material_ramps'),('hatAfter',sent,'G02d_fedora_test_demo_sent_v02_material_ramps')]:
        out=composite_mask(base,hat,hatm)
        art[key]=dict(**frame(out,stem),**proof(base,out,hatm,key+'_state'),materialProof=hatmaterial)
        restored[key]=out
    assert np.array_equal(np.array(restored['hatBefore'])[hatm],np.array(restored['hatAfter'])[hatm])
    before['hatBefore']=priorhat;before['hatAfter']=old('G02d_fedora_test_demo_sent_v01')
    # Same carousel base, independent demo case. Reapply exact former insertion,
    # then correct only the source material of the inserted chestnut case.
    demom=old_mask('G03b_demo_case_allowed_mask.png')
    priorDemo=old('G03b_carousel_demo_returned_v01')
    preDemo=composite_mask(restored['carouselBase'],priorDemo,demom)
    demo,dmat,dematmask=correct('carouselDemo',preDemo,'demo_returned_material')
    mat['carouselDemo']=dmat;assert not np.any(dematmask&~demom)
    art['carouselDemo']=dict(**frame(demo,'G03b_carousel_demo_returned_v02_material_ramps'),**proof(restored['carouselBase'],demo,demom,'G03b_demo_state'),materialProof=dmat)
    restored['carouselDemo']=demo;before['carouselDemo']=priorDemo
    # Verify changes to every ordinary main candidate are restricted to prop
    # material masks in this pass, separate from the pre-existing state masks.
    for key in ('hatBefore','hatAfter','carouselDemo'):
        oldim=before[key];new=restored[key]
        if key=='hatBefore':
            allowed=np.array(Image.open(O/mat['ready']['allowedMask']['path']))>0
            allowed|=hatmaterialmask
        elif key=='hatAfter':allowed=hatmaterialmask
        else:
            allowed=np.array(Image.open(O/mat['carouselBase']['allowedMask']['path']))>0
            allowed|=dematmask
        art[key]['revisionDeltaProof']=proof(oldim,new,allowed,key+'_revision')
    # Portrait background carry-over; foreground PNG remains byte-identical.
    pbg=old('P08a_baggage_attendant_bg_v01',PSIZE)
    pb,pmat,pmask=correct('portrait',pbg,'portrait_bg_material')
    mat['portrait']=pmat
    fgpath=PREV/'P08b_baggage_attendant_fg_v01_564x278.png';fg=Image.open(fgpath).convert('RGBA')
    assert set(np.unique(np.array(fg)[:,:,3]))=={0,255}
    comp=Image.alpha_composite(pb.convert('RGBA'),fg).convert('RGB')
    oldcomp=old('P08_baggage_attendant_composite_v01',PSIZE)
    compmask=pmask&(np.array(fg)[:,:,3]==0)
    pr=dict(background=dict(**frame(pb,'P08a_baggage_attendant_bg_v02_material_ramps',(2,4)),materialProof=pmat),foregroundReference=dict(native=rec(fgpath),preview4x=rec(PREV/'P08b_baggage_attendant_fg_v01_4x.png'),nativeDimensions=list(PSIZE),format='RGBA',alphaValues=[0,255]),composite=dict(**frame(comp,'P08_baggage_attendant_composite_v02_material_ramps',(2,4)),materialProof=proof(oldcomp,comp,compmask,'portrait_composite_material')),exactComposite=True,foregroundUnchanged=True)
    # Review sheets: keep original scales, plus close source-material comparisons.
    r1=sheet([('exhibit','G01 — richer luggage material colors'),('ready','G02a — demo case ready'),('sent','G02b — sent (unchanged pixels)'),('hatBefore','G02c — fedora / demo present'),('hatAfter','G02d — fedora / demo sent')],art,'CH7_G01_G02_MATERIAL_REVIEW_2x.png')
    r2=sheet([('carouselBase','G03a — carousel before sending'),('carouselDemo','G03b — matching brown demo returned'),('sorting','G04 — sorting / outbound')],art,'CH7_G03_G04_MATERIAL_REVIEW_2x.png')
    crops=[('Exhibit colored cases',before['exhibit'],restored['exhibit'],(25,96,231,148)),('Demo suitcase',before['ready'],restored['ready'],(224,128,291,171)),('Fedora',before['hatBefore'],restored['hatBefore'],(72,136,116,164)),('Carousel luggage',before['carouselBase'],restored['carouselBase'],(13,103,268,155)),('Returned demo suitcase',before['carouselDemo'],restored['carouselDemo'],(145,124,191,156)),('Sorting cases',before['sorting'],restored['sorting'],(6,146,121,203)),('Portrait foreground luggage',pbg,pb,(87,144,427,218))]
    width=1400;rows=sum((box[3]-box[1])*2+27 for _,_,_,box in crops)+16
    c=Image.new('RGB',(width,rows),'#252728');d=ImageDraw.Draw(c);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17);y=6
    for label,prev,rev,box in crops:
        for x,im,head in [(8,prev,'Prior'),(710,rev,'Rebalanced')]:
            d.text((x,y),f'{head}: {label}',fill='white',font=f)
            crop=im.crop(box);c.paste(crop.resize((crop.width*2,crop.height*2),Image.Resampling.NEAREST),(x,y+24))
        y+=(box[3]-box[1])*2+27
    compare=save(c,O/'CH7_BAGGAGE_MATERIAL_COMPARISON_2x.png')
    for group,data in ramps.items():assert len(data)<=limits[group]
    props=[x for record in mat.values() for x in record['props']]
    weighted_before=sum(x['sourceMAEbefore']*x['treatedPixels'] for x in props)/sum(x['treatedPixels'] for x in props)
    weighted_after=sum(x['sourceMAEafter']*x['treatedPixels'] for x in props)/sum(x['treatedPixels'] for x in props)
    assert weighted_after<weighted_before
    receipt=dict(schema='ch7-baggage-material-calibration-v2',sourceCommit='f3d75a8ef1735107d04abdaf53b66f33abc41d45',ownerFeedback='colors of some items is flat because palette is limited',status='candidate-pending-owner-review',notForGameplay=True,artwork=art,portrait=pr,materialRamps={k:v.tolist() for k,v in ramps.items()},materialLimits=limits,materialStats=mat,weightedSourceColorMAE=dict(before=round(weighted_before,2),after=round(weighted_after,2)),reviewSheets=dict(exhibitIntake=r1,carouselSorting=r2,comparison=compare),
        checks=dict(exactOutsidePropMasks=True,originalStateMasksRetained=True,identicalFedoraStatePatch=True,sentStatePixelIdentical=True,foregroundUnchanged=True,exactNN4x=True,storyUnchanged=True),
        notes=['Use source-derived reserved color ramps for luggage material (9–14 colors per group) rather than one global median-cut budget; all original neutral trim and architecture preserved outside tightly bounded source-color masks.',
            'No regeneration or changed line art, pose, sign, objects, or approval. Palette may be larger overall due to deliberate prop material allocation, not added texture/dithering. Props already adequately represented stay byte-identical. Underlying state families and hard-alpha FG preserved.'])
    (O/'CH7_BAGGAGE_MATERIAL_CALIBRATION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(dict(weightedMAEBefore=round(weighted_before,2),weightedMAEAfter=round(weighted_after,2),artColors={k:v['colors'] for k,v in art.items()},materialStats={k:[(x['id'],x['beforeUniqueColors'],x['afterUniqueColors'],x['sourceMAEbefore'],x['sourceMAEafter']) for x in v['props']] for k,v in mat.items()})))
if __name__=='__main__':package()
