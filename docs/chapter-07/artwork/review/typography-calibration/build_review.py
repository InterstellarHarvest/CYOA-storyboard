"""Remove the extra native I/T stem column in affected pending E artwork only.
Preserve old pixels, old source images, overlays, proofs and approved selections.
"""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,hashlib,subprocess
O=Path(__file__).parent; R=O.parent
oldfont=json.loads((R/'monorail-station-pilot/title-v02/font4x7.json').read_text())
font=dict(oldfont)
font['I']=['1110','0100','0100','0100','0100','0100','1110']
font['T']=['1110','0100','0100','0100','0100','0100','0100']
(O/'font4x7_regular.json').write_text(json.dumps(font,indent=2)+'\n')
assert all(sum(c=='1' for c in row)==1 for ch in 'IT' for row in font[ch][1:6])
def rec(p):
 return dict(path=str(p.resolve().relative_to(Path.cwd().resolve())),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def points(text,x,y,stretch=None):
 m=np.zeros((206,314),dtype=bool);whole=m.copy()
 for i,c in enumerate(text):
  if c not in 'IT':continue
  a=oldfont[c];b=font[c]
  if stretch:a=[a[j] for j in stretch];b=[b[j] for j in stretch]
  for j,(aa,bb) in enumerate(zip(a,b)):
   for k,(v,w) in enumerate(zip(aa,bb)):
    assert not(v=='0' and w=='1')
    if v=='1':whole[y+j,x+5*i+k]=True
    if v=='1' and w=='0':m[y+j,x+5*i+k]=True
 return m,whole
def centered(text,cx,y):return points(text,cx-(len(text)*5-1)//2,y)
def arr(p):return np.array(Image.open(p).convert('RGB'))
def save(mask,path):Image.fromarray(mask.astype('uint8')*255).save(path)
def correct(old,blank,mask,ink):
 a=arr(old) if isinstance(old,Path) else np.array(old)
 assert np.all(a[mask]==ink),(old,mask.sum())
 b=a.copy();b[mask]=blank[mask]
 d=(a!=b).any(2);assert not (d&~mask).any()
 assert np.array_equal(a[~mask],b[~mask])
 assert set(map(tuple,b.reshape(-1,3)))<=set(map(tuple,a.reshape(-1,3))),(old,'new color')
 return b,d
frames=[]
def install(group,old,newstem,blank,mask,ink,originalOverlay=None):
 b,d=correct(old,blank,mask,ink)
 im=Image.fromarray(b);p=O/group/(newstem+'_314x206.png');q=O/group/(newstem+'_4x.png')
 im.save(p);im.resize((1256,824),Image.Resampling.NEAREST).save(q)
 assert np.array_equal(arr(q),b.repeat(4,0).repeat(4,1))
 md=O/'qa'/(newstem+'_delta_mask.png');save(d,md)
 f=dict(family=group.upper(),previous=rec(old),native=rec(p),preview=rec(q),deltaMask=rec(md),deltaPixels=int(d.sum()),unchangedPixels=int((~d).sum()),exact4x=True)
 if originalOverlay:f['unchangedOverlay']=rec(originalOverlay)
 frames.append(f);return b,d
# E01 flat native-painted cream title plate.
e1=R/'monorail-station-pilot/title-v02';p=e1/'E01_monorail_station_v02_larger_title_314x206.png'
z=arr(p);m,w=centered('THE MONORAIL OF TOMORROW',166,80)
blank=z.copy();blank[m]=z[79,106]
install('e01',p,'E01_monorail_station_v03_regular_stems',blank,m,tuple(z[w][0]))
# Recover the exact pre-lettering trim shell using the existing source quantizer.
e6=R/'monorail-controls'
s=(e6/'build_review.py').read_text().split('d=ImageDraw.Draw(shell)')[0]
scope={};exec(compile(s,str(e6/'build_review.py'),'exec'),scope)
blank=np.array(scope['shell']);screen=scope['mask']
m,w=centered('FACTORY ADJUSTED — DO NOT ALTER',171,154)
assert not(m&screen).any()
receipt=json.loads((e6/'CH7_E06_TRIM_RECEIPT.json').read_text())
old_shell=R/receipt['shellSourceOnly']['path']
shell,d=correct(old_shell,blank,m,(50,55,53))
shellpath=O/'e06/E06_fixed_trim_shell_v02_regular_stems_314x206.png'
Image.fromarray(shell).save(shellpath)
proofs=[]
for f in receipt['frames']+receipt['foldedResultProofs']:
 old=R/f['native']['path'];overlay=R/f['overlay']['path']
 composed=np.array(Image.alpha_composite(Image.fromarray(shell).convert('RGBA'),Image.open(overlay)).convert('RGB'))
 expected,d=correct(old,blank,m,(50,55,53))
 assert np.array_equal(composed,expected)
 if f in receipt['frames']:
  b,d=install('e06',old,old.stem.replace('_v01_314x206','_v02_regular_stems'),blank,m,(50,55,53),overlay)
  assert np.array_equal(b,composed)
 else:
  proofs.append(dict(originalProof=rec(old),overlay=rec(overlay),composesWithRevisedShell=True,changedLetterPixels=int(d.sum())))
# E09 fixed door plaques. Recover pre-lettering background using prior deterministic
# quantization and exact source. Existing door/release overlay excludes labels.
e9=R/'monorail-door'
s=(e9/'build_review.py').read_text().split('f3=json.loads')[0]
scope={};exec(compile(s,str(e9/'build_review.py'),'exec'),scope)
blank=np.array(scope['master']);m=np.zeros((206,314),dtype=bool)
for text,cx,y in [('DO NOT',232,121),('IN MOTION.',232,136)]:
 mm,_=centered(text,cx,y);m|=mm
assert not(m&scope['mask']).any()
r9=json.loads((e9/'CH7_E09_DOOR_RECEIPT.json').read_text());overlay=R/r9['overlay']['path']
pair=[]
for f in r9['frames']:
 p=R/f['native']['path'];b,d=install('e09',p,p.stem.replace('_v01_314x206','_v02_regular_stems'),blank,m,(43,47,46),overlay if f['state']=='ajar' else None);pair.append(b)
assert np.array_equal(np.array(Image.alpha_composite(Image.fromarray(pair[0]).convert('RGBA'),Image.open(overlay)).convert('RGB')),pair[1])
# E12 only the large 4x9 title inherits the old 4x7 double stems.
e12=R/'monorail-receiving';p=e12/'E12_receiving_v01_314x206.png'
r12=json.loads((e12/'CH7_E12_RECEIVING_RECEIPT.json').read_text())
line=next(x for x in r12['labels'] if x['text']=='RECEIVING DEPARTMENT')
m,w=points(line['text'],*line['glyphOrigin'],stretch=[0,1,1,2,3,4,5,5,6])
blank=arr(e12/'qa/E12_blank_native_314x206.png')
install('e12',p,'E12_receiving_v02_regular_stems',blank,m,(36,44,43))
assert len(frames)==13
out=dict(schema='ch7-native-typography-regular-stems-v1',status='candidate-pending-owner-review',scope='I/T only, no scene, approved art, source, palette or narrative changes; E11 already single-stem.',font=rec(O/'font4x7_regular.json'),frames=frames,e06RevisedShell=rec(shellpath),e06HistoricalProofsRecomposed=proofs,e09OriginalOverlayStillExact=True,allNatives314x206=True,allPreviewsExactNN4x=True,allOutsideAffectedGlyphsUnchanged=True,noNewColors=True)
(O/'CH7_TYPOGRAPHY_REVISION_RECEIPT.json').write_text(json.dumps(out,indent=2)+'\n')
print([(x['family'],x['deltaPixels']) for x in frames],len(proofs))
