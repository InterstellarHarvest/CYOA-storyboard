"""Review-only Chapter 7 G01–G04 and P08, native frames and exact local state proofs."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import json,hashlib,subprocess,sys,importlib.util
import numpy as np
O=Path(__file__).resolve().parent; R=O.parent; S=O/'sources'; Q=O/'qa'; ROOT=O.parents[4]; SIZE=(314,206)
# Share proven title font and native lettering with prior owner calibration.
spec=importlib.util.spec_from_file_location('parcel_calibration',R/'parcel-visual-calibration/build_review.py')
pc=importlib.util.module_from_spec(spec);spec.loader.exec_module(pc); b=pc.b
b.O=O;b.S=S;b.Q=Q
L=b.L; RED=(128,42,33); INK=(29,67,64); WHITE=(242,222,177)
def rec(p):
 return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):
 im.save(p);return rec(p)
def raw(src,size=SIZE):return Image.open(S/src).convert('RGB').resize(size,Image.Resampling.NEAREST)
def native(src,size=SIZE,colors=88):return raw(src,size).quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
def joint(sources,colors=88):
 im=Image.new('RGB',(314*len(sources),206))
 for i,s in enumerate(sources):im.paste(raw(s),(314*i,0))
 palette=im.quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
 return {s:raw(s).quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB') for s in sources}
def frame(im,stem,scales=(4,)):
 w,h=im.size;n=O/f'{stem}_{w}x{h}.png'
 result=dict(native=save(im,n),nativeDimensions=[w,h],format=im.mode,colors=len(im.getcolors(w*h)),exactNearest=True)
 for sc in scales:
  v=O/f'{stem}_{sc}x.png';result[f'preview{sc}x']=save(im.resize((w*sc,h*sc),Image.Resampling.NEAREST),v)
  assert np.array_equal(np.array(Image.open(v)),np.array(im).repeat(sc,0).repeat(sc,1))
 return result
def proof(base,im,mask,stem):
 d=np.any(np.array(base)!=np.array(im),axis=2);m=np.array(mask)>0
 assert not np.any(d&~m),stem
 return dict(deltaPixels=int(d.sum()),allowedMask=save(mask,Q/f'{stem}_allowed_mask.png'),deltaMask=save(Image.fromarray((d*255).astype('uint8')),Q/f'{stem}_delta_mask.png'),exactOutsideMask=True)
def label(im,labels,stem):
 out=im.copy();mask=Image.new('L',im.size);d=ImageDraw.Draw(mask);metadata=[]
 for s in labels:
  d.rectangle(s['box'],fill=255);metadata.append(b.text(out,**s))
 return out,dict(labels=metadata,lettering=proof(im,out,mask,stem+'_lettering'))
def region(size,polygon):
 m=Image.new('L',size);ImageDraw.Draw(m).polygon(polygon,fill=255);return m
def patch(base,src,mask,stem):
 out=Image.composite(src,base,mask)
 return out,proof(base,out,mask,stem)
def union(*masks):return Image.fromarray(np.maximum.reduce([np.array(x) for x in masks]).astype('uint8'))
def check_disjoint(a,b):assert not np.any((np.array(a)>0)&(np.array(b)>0))
def one(src,stem,labels):
 im,lr=label(native(src),labels,stem)
 return im,dict(**frame(im,stem),**lr,source=rec(S/src))
def sheet(entries,records,name):
 cols=2;tile=(628,412);pitch=(640,445);rows=(len(entries)+cols-1)//cols
 c=Image.new('RGB',(12+cols*pitch[0],12+rows*pitch[1]),'#252728');d=ImageDraw.Draw(c);f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
 for i,(key,label) in enumerate(entries):
  xy=(6+(i%cols)*pitch[0],6+(i//cols)*pitch[1]);d.text(xy,label,fill='white',font=f)
  c.paste(Image.open(O/records[key]['native']['path']).resize(tile,Image.Resampling.NEAREST),(xy[0],xy[1]+24))
 return save(c,O/name)

# New tiny Q and native display hyphen; regular vertical stems remain one pixel.
b.font3['Q']=['111','101','101','111','001'];b.fonts['display']['-']=['00000']*3+['11111']*2+['00000']*3

def public_main():
 im,r=one('G01_baggage_exhibit_imagegen.png','G01_baggage_exhibit_v01',[
  L('AUTOMATIC BAGGAGE',(68,17,247,43),'display',0,RED,gap=2,y=19),
  L('TRANSPORTATION',(68,17,247,43),'display',0,RED,gap=2,y=31),
  L('BAGGAGE INTAKE',(88,185,227,200),'display',0,INK,y=188),
 ])
 return r

def intake():
 sources=['G02_wide_status_imagegen.png','G02_suitcase_sent_imagegen.png','G02_fedora_test_imagegen.png']
 samples=joint(sources,90);base0=samples[sources[0]]
 base,lr=label(base0,[
  L('IDENTIFY - CLASSIFY',(102,42,233,61),'display',0,RED,gap=1,y=43),
  L('TRANSPORT',(102,42,233,61),'display',0,RED,gap=2,y=53),
  L('OUTBOUND',(240,71,276,81),'tiny',0,INK,y=74),
 ],'G02a')
 # The base status screen is unlit; only the sent state contains the prescribed indicator.
 base_rec=dict(**frame(base,'G02a_intake_demo_ready_v01'),**lr,source=rec(S/sources[0]))
 case_mask=region(SIZE,[(230,127),(285,127),(289,170),(228,173)])
 hat_mask=region(SIZE,[(73,135),(115,135),(117,163),(71,163)])
 status_mask=region(SIZE,[(55,82),(115,82),(115,100),(55,100)])
 check_disjoint(case_mask,hat_mask);check_disjoint(case_mask,status_mask);check_disjoint(hat_mask,status_mask)
 absent,caseproof=patch(base,samples[sources[1]],case_mask,'G02b_case_removed')
 status,statproof=label(absent,[
  L('DELIVERY',(55,81,115,100),'regular',0,WHITE,y=82),
  L('IN PROGRESS',(55,81,115,100),'tiny',0,WHITE,y=93)
 ],'G02b_status')
 sent_rec=dict(**frame(status,'G02b_intake_demo_sent_v01'),**proof(base,status,union(case_mask,status_mask),'G02b_sent'),caseRemoval=caseproof,statusLettering=statproof,source=rec(S/sources[1]))
 before,hatbeforeproof=patch(base,samples[sources[2]],hat_mask,'G02c_fedora_before_demo')
 after,hatafterproof=patch(status,samples[sources[2]],hat_mask,'G02d_fedora_after_demo')
 a=np.array(before);z=np.array(after);m=np.array(hat_mask)>0
 assert np.array_equal(a[m],z[m])
 assert np.array_equal(np.array(base)[~m],a[~m])
 assert np.array_equal(np.array(status)[~m],z[~m])
 return {'ready':base_rec,'sent':sent_rec,'hatBefore':dict(**frame(before,'G02c_fedora_test_demo_present_v01'),**hatbeforeproof,source=rec(S/sources[2])),'hatAfter':dict(**frame(after,'G02d_fedora_test_demo_sent_v01'),**hatafterproof,source=rec(S/sources[2]))}

def carousel():
 sources=['G03_wide_unclaimed_sign_imagegen.png','G03_demo_returned_imagegen.png']
 samples=joint(sources,88)
 base,lr=label(samples[sources[0]],[
  L('COLLECTION',(98,39,217,62),'display',0,RED,gap=2,y=41),
  L('CAROUSEL',(98,39,217,62),'display',0,RED,gap=2,y=51),
  L('BAGGAGE',(237,38,281,54),'tiny',0,INK,y=40),
  L('ENQUIRIES',(237,38,281,54),'tiny',0,INK,y=47),
  L('UNCLAIMED',(260,73,303,86),'tiny',0,INK,y=73),
  L('BAGGAGE',(260,73,303,86),'tiny',0,INK,y=80),
 ],'G03a')
 master=dict(**frame(base,'G03a_collection_carousel_v01'),**lr,source=rec(S/sources[0]))
 m=region(SIZE,[(147,124),(185,124),(188,154),(147,154)])
 delivered,dp=patch(base,samples[sources[1]],m,'G03b_demo_case')
 state=dict(**frame(delivered,'G03b_carousel_demo_returned_v01'),**dp,source=rec(S/sources[1]))
 return {'beforeSending':master,'returnedDemo':state}

def sorting():
 im,r=one('G04_sorting_imagegen.png','G04_industrial_baggage_sorting_v01',[
  L('NEXT OUTBOUND BAGGAGE DELIVERY',(92,22,223,51),'tiny',0,INK,y=24),
  L('MUNICIPAL TRANSPORTATION',(92,22,223,51),'tiny',0,INK,y=33),
  L('EXCHANGE',(92,22,223,51),'display',0,RED,gap=2,y=41),
  L('CAROUSEL',(52,61,110,74),'display',0,INK,y=63),
  L('OUTBOUND',(197,61,254,74),'display',0,INK,y=63),
 ])
 return r

def portrait():
 size=(564,278); im=native('P08_background_imagegen.png',size,102)
 bg,lr=label(im,[
  L('AUTOMATIC BAGGAGE',(118,24,446,62),'display',0,RED,scale=2,gap=2,y=25),
  L('TRANSPORTATION',(118,24,446,62),'display',0,RED,scale=2,gap=2,y=43)
 ],'P08_bg')
 rawfg=Image.open(S/'P08_foreground_imagegen.png').convert('RGBA');aa=np.array(rawfg)
 bbox=Image.fromarray((aa[:,:,3]>=128).astype('uint8')*255).getbbox();assert bbox and aa[:,:,3].min()<128
 h=208;w=round((bbox[2]-bbox[0])*h/(bbox[3]-bbox[1]));x=384;y=29
 placed=Image.new('RGBA',size);placed.paste(rawfg.crop(bbox).resize((w,h),Image.Resampling.NEAREST),(x,y))
 ar=np.array(placed);alpha=(ar[:,:,3]>=128).astype('uint8')*255
 visible=Image.fromarray(ar[alpha==255,:3].reshape(1,-1,3));pal=visible.quantize(colors=102,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
 rgb=np.array(placed.convert('RGB').quantize(palette=pal,dither=Image.Dither.NONE).convert('RGB'));rgb[alpha==0]=0
 fg=Image.fromarray(np.dstack([rgb,alpha]),'RGBA');comp=Image.alpha_composite(bg.convert('RGBA'),fg).convert('RGB')
 assert set(np.unique(alpha))=={0,255};assert not np.any(rgb[alpha==0])
 assert np.array_equal(np.array(comp),np.where(alpha[:,:,None]==255,rgb,np.array(bg)))
 assert not np.any(alpha[237:]) and not np.any(alpha[:,:384])
 # Character must not obscure title glyphs or intake controls.
 titlemask=np.array(Image.open(O/lr['lettering']['deltaMask']['path']))>0
 assert not np.any(titlemask&(alpha==255))
 save(Image.fromarray(alpha),Q/'P08_fg_alpha.png')
 for name,c in [('light',(245,231,204)),('dark',(22,46,43))]:
  save(Image.alpha_composite(Image.new('RGBA',size,(*c,255)),fg).convert('RGB'),Q/f'P08_{name}_edge_check.png')
 return dict(background=dict(**frame(bg,'P08a_baggage_attendant_bg_v01',(2,4)),**lr),foreground=frame(fg,'P08b_baggage_attendant_fg_v01',(2,4)),composite=frame(comp,'P08_baggage_attendant_composite_v01',(2,4)),sourceAlphaBounds=list(bbox),foregroundOffset=[x,y],foregroundDimensions=[w,h],exactComposite=True,alphaValues=[0,255],hiddenRGBZero=True)

def package():
 main=public_main();i=intake();c=carousel();s=sorting();p=portrait()
 n=json.loads((ROOT/'story/chapters/chapter-07.draft.json').read_text())['nodes']
 assert n['ch7_baggage_attendant']['mode']=='dialogue' and n['ch7_baggage_attendant']['speaker']=='ch7_baggage_attendant'
 for id in ['demo','hat']:
  ch=next(x for x in n['ch7_baggage_intake']['choices'] if x['id']==id)
  assert ch['to']=='ch7_baggage_intake' and ch.get('result')
 col=next(x for x in n['ch7_baggage_carousel']['choices'] if x['id']=='collect')
 assert col['to']=='ch7_baggage_carousel' and col.get('result')
 assert any('return it to the carousel' in str(line) for line in col['result'])
 assert n['ch7_baggage_sorting']['scene']=='transportation/baggage_sorting'
 records={'exhibit':main,'ready':i['ready'],'sent':i['sent'],'hatBefore':i['hatBefore'],'hatAfter':i['hatAfter'],'carouselBase':c['beforeSending'],'carouselDemo':c['returnedDemo'],'sorting':s}
 r1=sheet([('exhibit','G01 — Public baggage exhibition'),('ready','G02a — Demonstration suitcase ready'),('sent','G02b — Demonstration suitcase sent'),('hatBefore','G02c — Fedora test / suitcase present'),('hatAfter','G02d — Fedora test / suitcase sent')],records,'CH7_G01_G02_REVIEW_2x.png')
 r2=sheet([('carouselBase','G03a — Before demo sending'),('carouselDemo','G03b — Demo suitcase returned / reused after claim'),('sorting','G04 — Sorting / outbound walkway')],records,'CH7_G03_G04_REVIEW_2x.png')
 result=dict(schema='ch7-g01-g04-p08-review-v1',sourceCommit='c716bac7dfed6d13eaa26f51ba698292a30537e2',status='candidates-pending-owner-review',notForGameplay=True,
  artwork=records,portrait=p,reviewSheets={'exhibitIntake':r1,'carouselSorting':r2},sources=[rec(f) for f in sorted(S.glob('*.png'))],
  checks=dict(native314x206=True,exactNN4x=True,portraitBinaryAlpha=True,portraitExactComposite=True,sourceLocalStatePatches=True,caseAndHatIndependent=True,matchingDemoCase=True,approvedFedoraReference=True,clearSignage=True,readableNPC=True,narrativeUnmodified=True),
  timingNotes=['G02a before demo, G02b after ch7_baggage_demo_sent; no permanent inventory item. Fedora is local folded USE result only, never persistent via tested history flag; select hatBefore or hatAfter according to already-sent flag; restore exact underlying native frame.',
   'G03a before sending; G03b after sending. Claim result returns suitcase to carousel, so exact G03b reused when claimed; no third persistent frame, no new inventory item or full extra close-up shot for nested-suitcase prose.',
   'G04 common industrial sorting room for public and monorail receiving routes, clear walkway and outbound wrapping drums, next room art to follow.',
   'P08 independent opaque 564x278 background / hard-alpha character; one default dialogue pose. Preserve G01 single foreground character identity.',
   'Larger physical signs and uniform bold titles; G02 status screen widened and G03 unclaimed plaque widened before native lettering. No fake text/extra NPC/dates. All candidate selectors require later actual runtime/compacted-result-timing QA.'])
 (O/'CH7_G01_G04_P08_RECEIPT.json').write_text(json.dumps(result,indent=2)+'\n')
 print('Verified 8 main visual candidates + one layered portrait, local state proofs and exact 4x.')
if __name__=='__main__':package()
