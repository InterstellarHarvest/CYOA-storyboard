"""Rebuild the original eight native candidates from saved ImageGen sources.
Run from repository root. Masters remain read only. Recovery after scratch reset.
"""
from pathlib import Path
import hashlib,json,subprocess
from PIL import Image,ImageDraw
import numpy as np
R=Path('docs/chapter-07/artwork/review')
def load(p):return Image.open(p).convert('RGB')
def pal(im):return np.unique(np.asarray(im).reshape(-1,3),axis=0)
def fit(im,colors):
 a=np.array(im.resize((314,206),Image.Resampling.NEAREST));f=a.reshape(-1,3).astype(np.int32);out=np.empty_like(f)
 for n in range(0,len(f),2048):out[n:n+2048]=colors[((f[n:n+2048,None]-colors.astype(np.int32)[None])**2).sum(2).argmin(1)]
 return Image.fromarray(out.reshape(a.shape).astype('uint8'))
def mask(polys=[],rects=[],ellipses=[]):
 m=Image.new('L',(314,206));d=ImageDraw.Draw(m)
 for p in polys:d.polygon(p,fill=255)
 for p in rects:d.rectangle(p,fill=255)
 for p in ellipses:d.ellipse(p,fill=255)
 return m
def patch(base,new,m):
 z=base.copy();z.paste(new,(0,0),m);return z
def combine(*m):return Image.fromarray(np.maximum.reduce([np.array(z) for z in m]))
def delta(a,b):return np.any(np.array(a)!=np.array(b),axis=2)
class Review:
 def __init__(self,folder):self.o=R/folder;self.q=self.o/'qa';self.q.mkdir(exist_ok=True);self.records=[];self.renders=[]
 def receipt(self,p):
  data=p.read_bytes();return dict(path=str(p.relative_to(self.o)),bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
 def save(self,stem,label,parent,im,allowed,parentpath):
  changed=delta(parent,im);assert not np.any(changed&~(np.array(allowed)>0));assert set(map(tuple,np.array(im).reshape(-1,3)))<=set(map(tuple,pal(parent)))
  n=self.o/(stem+'_314x206.png');p=self.o/(stem+'_4x.png');dm=self.q/(stem+'_delta_mask_314x206.png');am=self.q/(stem+'_allowed_mask_314x206.png')
  im.save(n);im.resize((1256,824),Image.Resampling.NEAREST).save(p);Image.fromarray(changed.astype('uint8')*255).save(dm);allowed.save(am)
  assert np.array_equal(np.array(load(p)),np.array(im).repeat(4,0).repeat(4,1))
  a=dict(label=label,native=self.receipt(n),preview=self.receipt(p),deltaMask=self.receipt(dm),allowedMask=self.receipt(am),deltaParent=str(parentpath),deltaPixels=int(changed.sum()),paletteColors=len(pal(im)),unchangedOutsideMask=True,nearestNeighbor4xExact=True)
  self.records.append(a);self.renders.append((label,im));return im
 def sheet(self,name):
  sheet=Image.new('RGB',(648,464),'#222222');d=ImageDraw.Draw(sheet)
  for i,(label,im) in enumerate(self.renders):
   x=8+(i%2)*322;y=6+(i//2)*230;d.text((x,y),label,fill='white');sheet.paste(im,(x,y+17))
  sheet.save(self.o/(name+'_1x.png'));sheet.resize((1296,928),Image.Resampling.NEAREST).save(self.o/(name+'_2x.png'))
 def report(self,name,checks):
  data=dict(schema='ch7-native-review-recovered-v1',date='2026-12-17',sourceCommit='ea664b23aa879be4ecc095e515050c182f55da6d',status='candidate-pending-owner-review',notForGameplay=True,method='Built-in ImageGen saved sources; exact original native sampling, source-palette mapping and explicit local masks. Recovered after workspace scratch reset. No master bytes altered.',artwork=self.records,checks=checks)
  (self.o/name).write_text(json.dumps(data,indent=2)+'\n')
C=Review('c03-c04-consistency');O=C.o
underpath=R/'style-calibration-20261217/C03e_underseat_balanced_314x206.png';under=load(underpath);u=fit(load(O/'sources/underseat_imagegen.png'),pal(under));um=mask(rects=[(285,103,311,116)],ellipses=[(287,41,297,54),(301,44,309,56)])
C.save('C03e_underseat_mechanism_v02_end_panel','C03e: underseat, lamps inactive',under,patch(under,u,um),um,underpath)
basepath=R/'cabin-control-fix/C03_toilet_reveal_v02_end_panel_314x206.png';base=load(basepath);colors=pal(base);a=fit(load(O/'sources/sanitation_imagegen.png'),colors)
am=mask(polys=[[(212,134),(222,126),(225,126),(234,134),(234,143),(229,146),(227,142),(230,138),(229,136),(223,130),(217,135),(217,145),(211,146)],[(244,134),(254,127),(258,127),(264,138),(264,150),(256,150),(257,141),(253,131),(248,135),(246,140),(242,140)],[(244,137),(248,138),(242,151),(236,153),(235,149)]],ellipses=[(226,147,248,153),(270,171,275,175)])
C.save('C04a_automatic_sanitation_v02_end_panel','C04a: automatic sanitation',base,patch(base,a,am),am,basepath)
p=fit(load(O/'sources/purge_warning_imagegen.png'),colors)
pm=mask(polys=[[(210,149),(210,142),(212,142),(212,135),(215,133),(224,133),(227,136),(227,139),(224,139),(222,136),(217,136),(216,141),(216,148)],[(244,137),(246,134),(256,134),(260,138),(260,148),(263,149),(263,152),(253,152),(252,150),(255,148),(255,138),(248,137),(246,139)]],ellipses=[(270,171,275,175)])
pi=patch(base,p,pm);selector=load(R/'c03-states-calibrated/C03d_selector_purge_v02_end_panel_314x206.png');sel=Image.fromarray(delta(base,selector).astype('uint8')*255);pi=patch(pi,selector,sel);pm=combine(pm,sel)
pi=C.save('C04b_purge_warning_v02_end_panel','C04b: purge warning',base,pi,pm,basepath)
o=fit(load(O/'sources/obstruction_imagegen.png'),colors);om=mask(polys=[[(225,137),(227,138),(236,150),(232,152)],[(244,138),(247,138),(238,152),(235,152)]],ellipses=[(226,146,248,153)])
oi=C.save('C04c_purge_obstruction_v02_end_panel','C04c: obstruction removal',pi,patch(pi,o,om),om,O/'C04b_purge_warning_v02_end_panel_314x206.png')
assert np.array_equal(np.array(pi)[167:191,260:281],np.array(oi)[167:191,260:281]);assert not np.any(np.array(om)[0:136]);C.sheet('C03e_C04_review')
roadbase=load(R/'cabin-control-fix/C02_car_interior_v05_end_panel_314x206.png');road=load(R/'cabin-control-fix/C02c_cobbled_road_v03_end_panel_314x206.png');wind=delta(roadbase,road)
for ar in C.records[1:]:
 im=load(O/ar['native']['path']);m=np.array(Image.open(O/ar['deltaMask']['path']))>0;assert not np.any(wind&m);z=np.array(im).copy();z[wind]=np.array(road)[wind];Image.fromarray(z).resize((1256,824),Image.Resampling.NEAREST).save(C.q/(Path(ar['native']['path']).stem+'_cobbles_4x.png'))
C.report('CH7_C03E_C04_CONSISTENCY_RECEIPT.json',dict(warningAndActiveControlPlateIdentical=True,warningAndActiveNozzleMountsIdentical=True,windowMasksDisjointFromHazards=True,nativeDimensions=[314,206],previewDimensions=[1256,824],privacyRule='Approved curtain-closed frame conceals fixture/hazards.'))
S=Review('c05-suspension');O=S.o;basepath=R/'cabin-control-fix/C02c_cobbled_road_v03_end_panel_314x206.png';base=load(basepath);raw=fit(load(O/'sources/suspension_two_cylinders_imagegen.png'),pal(base))
wm=mask(ellipses=[(39,84,57,88),(79,84,97,89),(118,84,141,90),(182,84,202,89),(222,84,244,89)]);low=patch(base,raw,wm)
lm=mask(polys=[[(0,103),(11,100),(61,94),(72,94),(78,103),(80,116),(98,115),(106,119),(107,127),(101,141),(96,170),(95,184),(83,205),(9,205),(9,194),(0,139)]],rects=[(10,195,60,205)])
rm=mask(polys=[[(192,120),(197,115),(224,115),(230,99),(239,94),(280,101),(284,114),(282,151),(284,191),(284,205),(230,205),(196,157),(192,136)]],rects=[(246,193,282,205)])
assert not np.any((np.array(lm)>0)&(np.array(rm)>0));assert not np.any((np.array(wm)>0)&((np.array(lm)>0)|(np.array(rm)>0)))
plate=base.crop((259,169,279,190));raw.paste(plate,(259,156));left=patch(low,raw,lm);right=patch(low,raw,rm);both=patch(left,raw,rm);assert np.array_equal(np.array(both.crop((259,156,279,177))),np.array(plate))
for stem,label,im,m in [('C05a_suspension_lowered_v01','C05a: lowered, pothole road',low,wm),('C05b_suspension_left_raised_v01','C05b: left bench raised',left,combine(wm,lm)),('C05c_suspension_right_raised_v01','C05c: right bench raised',right,combine(wm,rm)),('C05d_suspension_both_raised_v01','C05d: both benches raised',both,combine(wm,lm,rm))]:S.save(stem,label,base,im,m,basepath)
S.sheet('C05_suspension_review');S.report('CH7_C05_SUSPENSION_RECEIPT.json',dict(nativeDimensions=[314,206],previewDimensions=[1256,824],independentBenchMasks=True,windowMaskDisjointFromBenchMasks=True,rightControlPlateExactApprovedPixels=True,controlPlateTranslationNativePixels=[0,-13],cylindersPerRaisedBench=2,cushionClosed=True,noProtagonistOrDriver=True))
expected=[531,667,346,205,486,9928,7938,17380];actual=[a['deltaPixels'] for a in C.records+S.records];assert actual==expected,(actual,expected);print('Recovered all eight native candidates; exact original delta counts:',actual)
