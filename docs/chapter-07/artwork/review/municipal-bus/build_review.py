"""H06–H08 main-scene native exports, physically aligned signage, material QA."""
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
b.fonts['regular'].update(digits)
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
def material(k,a,regions):
 base=quant(a,104);out=base.copy();r,g,z=a.astype(np.int16).transpose(2,0,1)
 families={'all':np.ones(SIZE[::-1],bool),'skin':(r>=g+8)&(g>=z+4)&(r>=75),'navy':(z>=r+5)&(g>=r+2),'red':(r>=g+19)&(r>=z+20),'green':(g>=r+4)&(g>=z+9),'gold':(r>=g+4)&(g>=z+16),'teal':(g>=r+8)&(z>=r+5)&(abs(g-z)<55),'cream':(r>=g-3)&(g>=z+7)&(r>=110),'blue':(z>=r+25)&(z>=g+7)&(g>=r+8),'steel':(abs(r-g)<20)&(abs(g-z)<30)&(r>=65)}
 used=np.zeros(SIZE[::-1],bool);allowed=used.copy();stats={}
 for label,points,family,n in regions:
  m=poly(points)&families[family]&~used;used|=m
  info=ramp(a,out,m,n)
  if info:
   stats[label]=info
   if info['adopted']:allowed|=m
 diff=np.any(base!=out,axis=2);assert not np.any(diff&~allowed)
 proof=dict(changedPixels=int(diff.sum()),groups=stats,exactOutsideMask=True,allowedMask=save(allowed.astype('uint8')*255,Q/(k+'_material_allowed.png')),deltaMask=save(diff.astype('uint8')*255,Q/(k+'_material_delta.png')))
 return base,out,proof
specs=json.loads((O/'material_regions.json').read_text())
stems={'H06a':'H06a_public_convenience_closed_v01','H06b':'H06b_public_convenience_cutaway_v01','H07':'H07_temporary_bus_stop_v01','H08a':'H08a_municipal_bus_boarding_v01','H08b':'H08b_municipal_bus_ride_v01'}
sources={'H06a':'H06_closed.png','H06b':'H06_cutaway.png','H07':'H07_stop.png','H08a':'H08_boarding.png','H08b':'H08_ride.png'}
names={'H06a':'Public convenience / closed','H06b':'Public convenience / cutaway','H07':'Temporary Route 27 stop','H08a':'Ordinary bus / boarding','H08b':'Ordinary bus / ride interior'}
records={};frames={}
for k,stem in stems.items():
 a=np.array(Image.open(S/sources[k]).convert('RGB').resize(SIZE,Image.Resampling.NEAREST))
 base,out,proof=material(k,a,specs[k]['materials'])
 continuity=None
 if k=='H06b':
  # Same camera and identical outside open aperture, including native plaque.
  m=poly(specs['doorMask']);original=frames['H06a'][2];out=np.where(m[:,:,None],out,original).astype(np.uint8)
  diff=np.any(out!=original,axis=2);assert not np.any(diff&~m)
  continuity=dict(exactOutsideDoorMask=True,changedPixels=int(diff.sum()),allowedMask=save(m.astype('uint8')*255,Q/'H06_door_allowed.png'),deltaMask=save(diff.astype('uint8')*255,Q/'H06_door_delta.png'))
 pre=out.copy();im=Image.fromarray(out);letter=Image.new('L',SIZE);meta=[]
 for word,box,kind,drop,y in specs[k]['labels']:
  meta.append(b.text(im,word,box,kind=kind,drop=drop,ink=(29,67,64),gap=1,y=y));ImageDraw.Draw(letter).rectangle(box,fill=255)
 out=np.array(im);delta=np.any(pre!=out,axis=2);assert not np.any(delta&~(np.array(letter)>0))
 n=save(im,O/(stem+'_314x206.png'));v=save(im.resize((1256,824),Image.Resampling.NEAREST),O/(stem+'_4x.png'))
 assert im.mode=='RGB' and im.size==SIZE and np.array_equal(np.array(Image.open(ROOT/v['path'])),out.repeat(4,0).repeat(4,1))
 records[k]=dict(native=n,preview4x=v,nativeDimensions=list(SIZE),format='RGB',colors=len(im.getcolors(314*206)),source=rec(S/sources[k]),labels=meta,exactNearest=True,materialProof=proof,letteringChangedPixels=int(delta.sum()),letteringAllowedMask=save(letter,Q/(k+'_letter_allowed.png')),letteringDeltaMask=save(delta.astype('uint8')*255,Q/(k+'_letter_delta.png')),exactOutsideLetterMask=True,continuity=continuity)
 frames[k]=(a,base,out)
 print(k,records[k]['colors'],proof['changedPixels'],len(meta))
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
sheet=Image.new('RGB',(1292,1344),'#252728');dr=ImageDraw.Draw(sheet)
for i,(k,(_,_,out)) in enumerate(frames.items()):
 x=6+i%2*640;y=6+i//2*445;dr.text((x,y),k+' — '+names[k],font=f,fill='white');sheet.paste(Image.fromarray(out).resize((628,412),Image.Resampling.NEAREST),(x,y+24))
sh=Image.new('RGB',(966,len(frames)*230+8),'#252728');dr=ImageDraw.Draw(sh)
for i,(k,(a,base,out)) in enumerate(frames.items()):
 for j,(label,img) in enumerate([('Source sample',a),('Global baseline',base),('Final native',out)]):
  x=6+j*320;y=6+i*230;dr.text((x,y),k+' '+label,fill='white');sh.paste(Image.fromarray(img),(x,y+16))
receipt=dict(schema='ch7-h06-h08-municipal-route-review-v1',status='candidate-pending-owner-review',notForGameplay=True,sourceCommit='44ff70e42b0c4e9c515cc95fc17f2d7416831568',artwork=records,reviewSheet=save(sheet,O/'CH7_H06_H08_REVIEW_2x.png'),sourceComparison=save(sh,O/'CH7_H06_H08_MATERIAL_COMPARISON_1x.png'))
(O/'CH7_H06_H08_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
