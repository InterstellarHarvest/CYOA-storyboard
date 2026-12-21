"""H05 revision: close readable attendant and spatially separated material ramps."""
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
digits={'2':['01110','10001','00001','00010','00100','01000','11111'],'7':['11111','00001','00010','00100','01000','01000','01000']}
for c,rows in digits.items():
 a=np.zeros((8,6),dtype=np.uint8)
 for j,row in enumerate(rows):
  for i,v in enumerate(row):
   if v=='1':a[j:j+2,i:i+2]=1
 b.fonts['display'][c]=[''.join(str(int(v)) for v in row) for row in a]
def rec(p):
 return dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip())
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
def poly(points):
 mask=Image.new('L',SIZE);ImageDraw.Draw(mask).polygon(points,fill=255);return np.array(mask)>0
src=S/'H05_material_npc_imagegen.png'
old=R/'street-route/H05_street_furniture_v01_314x206.png'
a=np.array(Image.open(src).convert('RGB').resize(SIZE,Image.Resampling.NEAREST))
base=quant(a,104);out=base.copy();r,g,z=a.astype(np.int16).transpose(2,0,1)
regions=json.loads((O/'material_regions.json').read_text())
# Intentional spatial masks keep a warm face distinct from a bench or canopy.
families={
 'all':np.ones(SIZE[::-1],bool),
 'skin':(r>=g+8)&(g>=z+4)&(r>=75),
 'navy':(z>=r+5)&(g>=r+2),
 'red':(r>=g+19)&(r>=z+20),
 'green':(g>=r+4)&(g>=z+9),
 'gold':(r>=g+4)&(g>=z+16),
 'teal':(g>=r+8)&(z>=r+5)&(abs(g-z)<55),
 'cream':(r>=g-3)&(g>=z+7)&(r>=110),
 'blue':(z>=r+25)&(z>=g+7)&(g>=r+8),
}
used=np.zeros(SIZE[::-1],bool);allowed=used.copy();stats={}
for label,points,family,n in regions['materials']:
 m=poly(points)&families[family]&~used;used|=m
 info=ramp(a,out,m,n)
 if info:
  stats[label]=info
  if info['adopted']:allowed|=m
diff=np.any(base!=out,axis=2);assert not np.any(diff&~allowed)
proof=dict(changedPixels=int(diff.sum()),groups=stats,exactOutsideMask=True,allowedMask=save(allowed.astype('uint8')*255,Q/'material_allowed.png'),deltaMask=save(diff.astype('uint8')*255,Q/'material_delta.png'))
pre=out.copy();im=Image.fromarray(out);word,box,kind,drop,y=regions['sign']
label=b.text(im,word,box,kind=kind,drop=drop,ink=(29,67,64),gap=1,y=y)
letter=Image.new('L',SIZE);ImageDraw.Draw(letter).rectangle(box,fill=255)
out=np.array(im);ld=np.any(pre!=out,axis=2);assert not np.any(ld&~(np.array(letter)>0))
n=save(im,O/'H05_street_furniture_v02_material_npc_314x206.png');v=save(im.resize((1256,824),Image.Resampling.NEAREST),O/'H05_street_furniture_v02_material_npc_4x.png')
assert im.mode=='RGB' and im.size==SIZE and np.array_equal(np.array(Image.open(ROOT/v['path'])),out.repeat(4,0).repeat(4,1))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
sheet=Image.new('RGB',(1292,451),'#252728');dr=ImageDraw.Draw(sheet)
for i,(l,img) in enumerate([('Before — H05 v01',Image.open(old)),('Revised — H05 v02',im)]):
 x=6+i*640;dr.text((x,4),l,font=f,fill='white');sheet.paste(img.resize((628,412),Image.Resampling.NEAREST),(x,30))
comparison=save(sheet,O/'H05_BEFORE_AFTER_2x.png')
sh=Image.new('RGB',(966,230),'#252728');dr=ImageDraw.Draw(sh)
for i,(l,img) in enumerate([('Source sampled',a),('Global baseline',base),('Final native',out)]):
 x=6+i*320;dr.text((x,3),l,fill='white');sh.paste(Image.fromarray(img),(x,17))
sourceComparison=save(sh,O/'H05_SOURCE_MATERIAL_COMPARISON_1x.png')
sheet=Image.new('RGB',(1292,1344),'#252728');dr=ImageDraw.Draw(sheet)
prior=R/'street-route'
for i,(k,lab) in enumerate([('H01','City Center road'),('H02','Traffic control'),('H03','Pedestrian footpath'),('H04','Original bus stop'),('H05','Street furniture (revised)')]):
 img=im if k=='H05' else Image.open(next(prior.glob(k+'*_314x206.png')))
 x=6+i%2*640;y=6+i//2*445;dr.text((x,y),k+' — '+lab,font=f,fill='white');sheet.paste(img.resize((628,412),Image.Resampling.NEAREST),(x,y+24))
group=save(sheet,O/'CH7_H01_H05_REVISED_REVIEW_2x.png')
rct=dict(schema='ch7-h05-material-npc-review-v2',status='candidate-pending-owner-review',parent='6309ffb13e67a294ce4888f35618f052552a1694',ownerFeedback='NPC too pixelated and palette for scene is weak.',source=rec(src),prior=rec(old),native=n,preview4x=v,nativeSize=list(SIZE),colors=len(im.getcolors(314*206)),exactNearest4x=True,materialProof=proof,labels=[label],letteringChangedPixels=int(ld.sum()),letteringAllowedMask=save(letter,Q/'letter_allowed.png'),letteringDeltaMask=save(ld.astype('uint8')*255,Q/'letter_delta.png'),exactOutsideLetteringMask=True,comparison=comparison,sourceComparison=sourceComparison,reviewSheet=group)
(O/'CH7_H05_MATERIAL_NPC_RECEIPT.json').write_text(json.dumps(rct,indent=2)+'\n')
print(rct['colors'],proof['changedPixels'],{k:(v['beforeMAE'],v['afterMAE']) for k,v in stats.items()})
