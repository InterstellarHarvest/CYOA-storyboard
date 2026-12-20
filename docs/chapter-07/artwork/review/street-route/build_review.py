"""H01-H05 review-native exports, localized material ramps and native lettering."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np
import hashlib,json,subprocess,importlib.util
O=Path(__file__).resolve().parent;R=O.parent;S=O/'sources';Q=O/'qa';ROOT=O.parents[4];SIZE=(314,206)
Q.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('parcel_calibration',R/'parcel-visual-calibration/build_review.py')
pc=importlib.util.module_from_spec(spec);spec.loader.exec_module(pc);b=pc.b
assert all(row.count('1')==2 for row in b.fonts['display']['I'])
assert all(row.count('1')==2 for row in b.fonts['display']['T'][2:6])
stems={'H01':'H01_city_center_road_v01','H02':'H02_traffic_control_v01','H03':'H03_pedestrian_footpath_v01','H04':'H04_original_bus_stop_v01','H05':'H05_street_furniture_v01'}
names={'H01':'City Center road','H02':'Automated traffic barrier','H03':'Pedestrian footpath','H04':'Original Route 27 stop','H05':'Street Furniture of Tomorrow'}
def rec(p):
 return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip())
def save(im,p):
 if isinstance(im,np.ndarray):im=Image.fromarray(im)
 im.save(p,optimize=True);return rec(p)
def quant(a,n):
 return np.array(Image.fromarray(a).quantize(colors=n,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB'))
def ramp(a,out,m,n):
 v=a[m].astype(np.int32)
 if len(v)<3:return None
 pal=np.unique(quant(v.astype(np.uint8).reshape(1,-1,3),min(n,len(v))).reshape(-1,3),axis=0).astype(np.int32)
 after=pal[((v[:,None,:]-pal[None,:,:])**2).sum(2).argmin(1)].astype(np.uint8)
 before=float(np.abs(v-out[m].astype(int)).mean());end=float(np.abs(v-after.astype(int)).mean())
 if end<before:out[m]=after
 return dict(pixels=int(m.sum()),beforeMAE=round(before,3),afterMAE=round(min(before,end),3),adopted=end<before,ramp=pal.tolist())
INK=(29,67,64); RED=(128,42,33)
b.fonts['regular']['-']=['000','000','000','111','000','000','000']
digits={'2':['01110','10001','00001','00010','00100','01000','11111'],'7':['11111','00001','00010','00100','01000','01000','01000']}
b.fonts['regular'].update(digits)
for c,rows in digits.items():
 a=np.zeros((8,6),dtype=np.uint8)
 for j,row in enumerate(rows):
  for i,v in enumerate(row):
   if v=='1':a[j:j+2,i:i+2]=1
 b.fonts['display'][c]=[''.join(str(int(v)) for v in row) for row in a]
# (text, physical sign box, font, slope, glyph y)
labels={
 'H01':[('CITY CENTER',(26,105,141,149),'display',0,110),('PUBLIC TRANSPORT',(26,105,141,149),'display',0,125),('ACCESS ONLY',(26,105,141,149),'display',0,138)],
}
# Remaining sign planes measured from native samples, not from generated glyphs.
extra=json.loads((O/'sign_planes.json').read_text())
labels.update(extra)
records={};frames={}
for k,stem in stems.items():
 a=np.array(Image.open(S/(k+'.png')).convert('RGB').resize(SIZE,Image.Resampling.NEAREST))
 base=quant(a,90);out=base.copy();r,g,z=a.astype(np.int16).transpose(2,0,1)
 # Separate color-family ramps restore sampled local material distinctions without
 # placing a blanket color-count ceiling on all street materials.
 masks={'sky_blue':(z>=r+25)&(z>=g+8)&(g>=r+10)&(z>=130),
 'foliage':(g>=r+6)&(g>=z+13)&(r>=25),
 'teal_paint':(g>=r+10)&(z>=r+8)&(abs(g-z)<33),
 'warm_materials':(r>=g+14)&(g>=z+7)&(r>=75),
 'red_paint':(r>=g+20)&(r>=z+15)&(g<z+15)}
 # Material selection is mutually exclusive; retain only MAE-improving ramps.
 used=np.zeros(SIZE[::-1],bool);allowed=used.copy();stats={}
 for name,m in masks.items():
  m=m&~used;used|=m
  info=ramp(a,out,m,12)
  if info:
   stats[name]=info
   if info['adopted']:allowed|=m
 diff=np.any(out!=base,axis=2);assert not np.any(diff&~allowed)
 proof=dict(changedPixels=int(diff.sum()),groups=stats,exactOutsideMask=True,allowedMask=save(allowed.astype('uint8')*255,Q/(k+'_material_allowed.png')),deltaMask=save(diff.astype('uint8')*255,Q/(k+'_material_delta.png')))
 prev=out.copy();im=Image.fromarray(out);meta=[];letter=Image.new('L',SIZE);d=ImageDraw.Draw(letter)
 for word,box,kind,drop,y in labels.get(k,[]):
  meta.append(b.text(im,word,box,kind=kind,drop=drop,ink=INK,gap=1,y=y));d.rectangle(box,fill=255)
 for x,y,direction in {'H03':[(292,73,'up'),(292,122,'right')],'H04':[(112,102,'right')]}.get(k,[]):
  pen=ImageDraw.Draw(im)
  if direction=='right':
   pen.line((x-5,y,x+3,y),fill=INK,width=2);pen.line((x,y-3,x+3,y),fill=INK,width=1);pen.line((x+3,y,x,y+3),fill=INK,width=1)
  else:
   pen.line((x,y+5,x,y-3),fill=INK,width=2);pen.line((x-3,y,x,y-3),fill=INK,width=1);pen.line((x,y-3,x+3,y),fill=INK,width=1)
  d.rectangle((x-5,y-4,x+5,y+6),fill=255)
  meta.append(dict(symbol='direction arrow',direction=direction,x=x,y=y))
 out=np.array(im);delta=np.any(prev!=out,axis=2);assert not np.any(delta&~(np.array(letter)>0))
 n=save(im,O/(stem+'_314x206.png'));v=save(im.resize((1256,824),Image.Resampling.NEAREST),O/(stem+'_4x.png'))
 assert im.mode=='RGB' and im.size==SIZE and np.array_equal(np.array(Image.open(O/v['path'])),out.repeat(4,0).repeat(4,1))
 records[k]=dict(native=n,preview4x=v,nativeDimensions=list(SIZE),format='RGB',colors=len(im.getcolors(314*206)),source=rec(S/(k+'.png')),labels=meta,exactNearest=True,materialProof=proof,letteringChangedPixels=int(delta.sum()),letteringAllowedMask=save(letter,Q/(k+'_letter_allowed.png')),letteringDeltaMask=save(delta.astype('uint8')*255,Q/(k+'_letter_delta.png')),exactOutsideLetterMask=True)
 frames[k]=(a,base,out)
 print(k,records[k]['colors'],proof['changedPixels'],len(meta))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
sheet=Image.new('RGB',(1292,1344),'#252728');dr=ImageDraw.Draw(sheet)
for i,(k,(_,_,out)) in enumerate(frames.items()):
 x=6+i%2*640;y=6+i//2*445;dr.text((x,y),k+' — '+names[k],font=f,fill='white');sheet.paste(Image.fromarray(out).resize((628,412),Image.Resampling.NEAREST),(x,y+24))
sh=Image.new('RGB',(966,len(frames)*230+8),'#252728');dr=ImageDraw.Draw(sh)
for i,(k,(a,base,out)) in enumerate(frames.items()):
 for j,(label,img) in enumerate([('Source sample',a),('Global 90',base),('Final native',out)]):
  x=6+j*320;y=6+i*230;dr.text((x,y),k+' '+label,fill='white');sh.paste(Image.fromarray(img),(x,y+16))
r=dict(schema='ch7-street-route-review-v1',status='candidates-pending-owner-review',notForGameplay=True,sourceCommit='e61985703a85aa32479edc21e8c749b955569b7e',artwork=records,reviewSheet=save(sheet,O/'CH7_H01_H05_REVIEW_2x.png'),sourceComparison=save(sh,O/'CH7_H01_H05_MATERIAL_COMPARISON_1x.png'))
(O/'CH7_H01_H05_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n')
