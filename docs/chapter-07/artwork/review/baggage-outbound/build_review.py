"""Reconstructed exact native export from saved original ImageGen sources after workspace reset."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
from collections import defaultdict
import numpy as np
import hashlib,json,subprocess,importlib.util
O=Path(__file__).resolve().parent;R=O.parent;S=O/'sources';Q=O/'qa';ROOT=O.parents[4];SIZE=(314,206)
Q.mkdir(exist_ok=True)
spec=importlib.util.spec_from_file_location('parcel_calibration',R/'parcel-visual-calibration/build_review.py')
pc=importlib.util.module_from_spec(spec);spec.loader.exec_module(pc);b=pc.b
assert all(row.count('1')==2 for row in b.fonts['display']['I'])
assert all(row.count('1')==2 for row in b.fonts['display']['T'][2:6])
sources={'wrapping':'G05_wrapping_imagegen.png','loading':'G06_loading_imagegen.png','vehicle':'G07_vehicle_pov_imagegen.png'}
stems={'wrapping':'G05_wrapping_drums_v01','loading':'G06_loading_platform_v01','vehicle':'G07_baggage_vehicle_POV_v01'}
raw={k:np.array(Image.open(S/v).convert('RGB').resize(SIZE,Image.Resampling.NEAREST)) for k,v in sources.items()}
def rec(p):
 p=Path(p);return dict(path=str(p.relative_to(O)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip())
def save(im,p):
 if isinstance(im,np.ndarray):im=Image.fromarray(im)
 im.save(p,optimize=True);return rec(p)
def fm(k,a):
 im=Image.fromarray(a);n=O/f'{stems[k]}_314x206.png';v=O/f'{stems[k]}_4x.png';rn=save(im,n);rv=save(im.resize((1256,824),Image.Resampling.NEAREST),v)
 assert im.mode=='RGB' and im.size==SIZE and Image.open(v).size==(1256,824)
 assert np.array_equal(np.array(Image.open(v)),a.repeat(4,0).repeat(4,1))
 return dict(native=rn,preview4x=rv,nativeDimensions=list(SIZE),format='RGB',colors=len(im.getcolors(314*206)),exactNearest=True)
def poly(p):
 im=Image.new('L',SIZE);ImageDraw.Draw(im).polygon(p,fill=255);return np.array(im)>0
# Identical native material bounds and ramp algorithm from pre-reset review.
specs={
 'wrapping':[('chestnut',[(153,130),(155,126),(161,126),(164,130),(166,130),(166,137),(153,137)])],
 'loading':[
 ('chestnut',[(108,102),(112,100),(116,98),(129,98),(132,103),(136,103),(136,121),(132,124),(108,123)]),
 ('red',[(83,131),(85,128),(94,126),(97,124),(104,124),(108,129),(114,130),(114,150),(109,153),(84,151)]),
 ('teal',[(110,132),(115,130),(118,127),(126,127),(128,131),(136,131),(136,152),(110,154)]),
 ('gold',[(132,129),(136,127),(138,125),(146,124),(150,126),(158,129),(160,134),(158,147),(134,149)]),
 ('skin',[(14,74),(44,74),(51,87),(49,97),(40,102),(52,106),(55,116),(48,126),(15,129),(14,101)]),
 ('khaki',[(15,89),(31,90),(44,99),(47,111),(49,123),(42,131),(19,129),(13,120),(13,103)]),
 ('uniform',[(16,74),(46,74),(47,87),(37,92),(35,123),(45,126),(44,186),(47,190),(20,194),(17,179),(18,128),(15,113)])],
 'vehicle':[
 ('chestnut',[(0,133),(17,129),(18,120),(23,117),(56,117),(58,122),(61,128),(76,130),(85,134),(88,139),(88,177),(72,194),(52,205),(0,205)]),
 ('red',[(225,137),(227,132),(234,129),(250,126),(254,120),(259,117),(286,117),(291,120),(295,128),(312,132),(313,205),(226,205)]),
 ('teal',[(254,168),(257,160),(266,151),(283,146),(288,139),(295,137),(313,137),(313,205),(254,205)]),
 ('gold',[(162,147),(166,142),(182,139),(185,136),(201,136),(207,140),(213,142),(224,143),(225,148)])]}
case_groups={'chestnut','red','teal','gold'}
limits={'chestnut':14,'red':11,'teal':11,'gold':11,'caseTrim':9,'skin':11,'khaki':9,'uniform':10}
def select(a,k):
 r,g,z=a.astype(np.int16).transpose(2,0,1)
 trim=(r>=164)&(g>=122)&(z>=88)&(r>=g+2)&(g>=z+5)&(2*z>=r-9)
 if k=='caseTrim':return trim
 if k=='chestnut':return (r>=g+8)&(g>=z+3)&(r>=z+14)&(r>=47)&~trim
 if k=='red':return (r>=g+13)&(r>=z+16)&(r>=45)&~trim
 if k=='gold':return (r>=g+5)&(g>=z+12)&(r>=z+27)&(r>=66)&~trim
 if k=='teal':return (g>=r+8)&(z>=r+4)&(g>=32)
 if k=='skin':return (r>=g+15)&(g>=z+12)&(r>=135)&(r-z>=51)&~trim
 if k=='khaki':return trim&(r>=g+12)
 if k=='uniform':return (g>=r+8)&(z>=r+4)&(g>=27)
 raise ValueError(k)
masks={};samples=defaultdict(list)
for k,regions in specs.items():
 claimed=np.zeros((206,314),bool);masks[k]={};props=[]
 for g,p in regions:
  m=poly(p)&select(raw[k],g)&~claimed;assert m.sum()>2
  claimed|=m;masks[k].setdefault(g,np.zeros_like(claimed));masks[k][g]|=m
  if g in case_groups:props.append(poly(p))
 if props:
  m=np.logical_or.reduce(props)&select(raw[k],'caseTrim')&~claimed
  if m.any():masks[k]['caseTrim']=m;claimed|=m
 for g,m in masks[k].items():
  v=raw[k][m]
  if len(v)>1600:v=v[np.linspace(0,len(v)-1,1600).round().astype(int)]
  samples[g].append(v)
ramps={}
for g,v in samples.items():
 vals=np.concatenate(v,axis=0)
 q=Image.fromarray(vals.reshape(1,-1,3)).quantize(colors=min(limits[g],len(vals)),method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
 ramps[g]=np.unique(np.array(q).reshape(-1,3),axis=0).astype(np.int32)
 assert len(ramps[g])>2
records={};comparison=[]
for k,a in raw.items():
 base=np.array(Image.fromarray(a).quantize(colors=90,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB'))
 out=base.copy();allowed=np.zeros((206,314),bool);stats={}
 for g,m in masks[k].items():
  v=a[m].astype(np.int32);pal=ramps[g];dist=np.sum((v[:,None,:]-pal[None,:,:])**2,axis=2);after=pal[dist.argmin(1)].astype('uint8')
  bm=float(np.abs(v-base[m].astype(int)).mean());am=float(np.abs(v-after.astype(int)).mean());used=am<bm
  if used:out[m]=after;allowed|=m
  stats[g]=dict(pixels=int(m.sum()),sourceRGBMAEBefore=round(bm,3),sourceRGBMAEAfter=round(am if used else bm,3),adopted=used)
 dif=np.any(base!=out,axis=2);assert not np.any(dif&~allowed)
 proof=dict(baseColors=len(np.unique(base.reshape(-1,3),axis=0)),changedPixels=int(dif.sum()),allowedMask=save((allowed*255).astype('uint8'),Q/f'{k}_material_allowed.png'),deltaMask=save((dif*255).astype('uint8'),Q/f'{k}_material_delta.png'),exactOutsideMask=True,groups=stats)
 labels=[];letterproof=None
 if k=='loading':
  before=out.copy();im=Image.fromarray(out);letter=np.zeros((206,314),bool);box=(201,48,292,65);letter[box[1]:box[3]+1,box[0]:box[2]+1]=True
  labels=[b.text(im,'PEDESTRIAN',box,kind='display',ink=(29,67,64),gap=1,y=49),b.text(im,'EXIT',box,kind='display',ink=(29,67,64),gap=1,y=58)]
  out=np.array(im);d=np.any(before!=out,2);assert not np.any(d&~letter) and not np.any(letter&allowed)
  letterproof=dict(allowedMask=save((letter*255).astype('uint8'),Q/'loading_letter_allowed.png'),deltaMask=save((d*255).astype('uint8'),Q/'loading_letter_delta.png'),changedPixels=int(d.sum()),exactOutsideMask=True)
 records[k]=dict(**fm(k,out),source=rec(S/sources[k]),materialProof=proof,labels=labels,letterProof=letterproof)
 comparison.append((k,a,base,out))
names={'wrapping':'G05 — Wrapping drums / maintenance platform','loading':'G06 — Loading dock and attendant','vehicle':'G07 — Baggage-bed POV / service gate'}
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',16)
sheet=Image.new('RGB',(1292,902),'#252728');dr=ImageDraw.Draw(sheet)
for i,(k,a,base,out) in enumerate(comparison):
 x=6+i%2*640;y=6+i//2*445;dr.text((x,y),names[k],font=f,fill='white');sheet.paste(Image.fromarray(out).resize((628,412),Image.Resampling.NEAREST),(x,y+24))
prev=R/'baggage-material-calibration/G04_industrial_baggage_sorting_v02_material_ramps_314x206.png'
dr.text((646,451),'G04 — Prior pending sorting-area continuity reference',font=f,fill='white')
sheet.paste(Image.open(prev).resize((628,412),Image.Resampling.NEAREST),(646,475));sheetrec=save(sheet,O/'CH7_G05_G07_REVIEW_2x.png')
sh=Image.new('RGB',(966,3*230+8),'#252728');dr=ImageDraw.Draw(sh)
for i,(k,a,base,out) in enumerate(comparison):
 for j,(label,img) in enumerate([('Source sample',a),('Global 90 colors',base),('Material-calibrated native',out)]):
  x=6+j*320;y=6+i*230;dr.text((x,y),stems[k][:3]+' '+label,fill='white');sh.paste(Image.fromarray(img),(x,y+16))
comparerec=save(sh,O/'CH7_G05_G07_MATERIAL_SOURCE_COMPARISON_1x.png')
d=Image.fromarray(comparison[1][3]).crop((194,43,299,71));save(d.resize((d.width*4,d.height*4),Image.Resampling.NEAREST),O/'G06_EXIT_LETTERING_DETAIL_4x.png')
nodes=json.loads((ROOT/'story/chapters/chapter-07.draft.json').read_text())['nodes']
assert nodes['ch7_baggage_wrap']['scene']==nodes['ch7_f08']['scene']=='transportation/baggage_wrapping'
assert nodes['ch7_baggage_loading']['scene']=='transportation/baggage_loading'
assert nodes['ch7_baggage_vehicle']['scene']=='transportation/baggage_vehicle'
assert nodes['ch7_exchange_arrival']['scene']=='transportation/transportation_exchange'
r=dict(schema='ch7-native-baggage-outbound-review-v1',status='candidates-pending-owner-review',snapshot='52b70d80abc9af93003a63e22ff1fc882eeac5ae',notForGameplay=True,scope='G05-G07 independent main scene cameras. G05 active state uses same image because there is no separate node or persistent wrapping state. F08 aftermath separately planned; G07 uses transit view; I01 separate Exchange arrival.',method='Nearest source sampling; no dither. Shared material-specific ramp across physical cases and a local attendant color ramp only when sampled fidelity improves. Exact native lettering. No scene reuse beyond G05 active/static cue.',materialRamps={g:p.tolist() for g,p in ramps.items()},artwork=records,reviewSheet=sheetrec,sourceComparison=comparerec,priorFoundation=str(prev.relative_to(ROOT)))
(O/'CH7_G05_G07_OUTBOUND_RECEIPT.json').write_text(json.dumps(r,indent=2)+'\n')
assert [(v['colors'],v['materialProof']['changedPixels']) for v in records.values()]==[(94,52),(136,2152),(126,9149)],'Pre-reset native export metrics differ'
for k,v in records.items():print(k,v['colors'],v['materialProof']['changedPixels'],v['native']['gitBlob'])
