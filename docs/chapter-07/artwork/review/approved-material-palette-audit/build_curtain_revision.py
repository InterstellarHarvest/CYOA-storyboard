"""Localized C02/C03 curtain material correction. No selections or historical files edited."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np
from scipy.ndimage import binary_erosion
import json,hashlib,subprocess
O=Path(__file__).resolve().parent; R=O.parent; C=R/'cabin-control-fix'; S=O/'source-samples'; Q=O/'qa'; D=O/'revisions'
SIZE=(314,206)
def load(p):return np.asarray(Image.open(p).convert('RGB')).copy()
def polygon(points):
 im=Image.new('L',SIZE);ImageDraw.Draw(im).polygon(points,fill=255);return np.asarray(im)>0
def rec(p):
 return dict(path=str(p.relative_to(O)) if p.is_relative_to(O) else str(p.relative_to(O.parents[4])),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(a,p):
 Image.fromarray(a).save(p,optimize=True);return rec(p)
def save_mask(m,p):return save((m*255).astype('uint8'),p)
specs={
 'open': ('C03_toilet_reveal_v02_end_panel_314x206.png',polygon([(272,9),(294,9),(308,30),(303,70),(302,85),(296,135),(290,163),(278,160),(276,150),(282,109),(286,84),(281,65),(278,43)])),
 'closed': ('C02a_curtain_closed_v03_end_panel_314x206.png',np.asarray(Image.open(R/'cabin-remaster/qa/C02_curtain_overlay_v02_mask_314x206.png').convert('L'))>0),
}
# Restrict the change to the original fabric color clusters, not neutral rail,
# window glass, control plate, upholstery or altered seat state. Source green
# test excludes adjacent metal rails; fixed polygon/overlay bounds isolate fabric.
fabric_colors=np.array([(172,205,185),(168,191,143),(128,142,122),(78,118,100),(176,185,154),(125,170,135)])
sources={k:load(S/f'{k}_curtain_source_native.png') for k in specs}
base={k:load(C/s[0]) for k,s in specs.items()}
masks={}
for k,(name,region) in specs.items():
 s=sources[k].astype(int); r,g,b=s.transpose(2,0,1)
 mask=region & (g>r+5)&(g>b+4)&(r>40)
 allowed=np.any(np.all(base[k][:,:,None,:]==fabric_colors[None,None,:,:],axis=3),axis=2)
 # Gray speckle within the unequivocal cloth interior came from the
 # global palette as well. Include those interior pixels, but not the edge.
 masks[k]=mask & (allowed | binary_erosion(mask,iterations=1))
 if k=='open':
  for p in C.glob('*_end_panel_314x206.png'):
   if 'curtain_closed' not in p.name:
    masks[k]&=np.all(load(p)==base[k],axis=2)
 assert masks[k].sum()>1000
# Same fabric across open and drawn states: equal-size source sample sets,
# shared 12-color local ramp. No additional global palette cap.
samples=np.concatenate([sources[k][masks[k]][np.linspace(0,masks[k].sum()-1,2000).round().astype(int)] for k in specs])
quant=Image.fromarray(samples.reshape(1,-1,3)).quantize(colors=12,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
ramp=np.unique(np.asarray(quant).reshape(-1,3),axis=0).astype(np.int32)
patch={};proof={}
for k in specs:
 m=masks[k]; vals=sources[k][m].astype(np.int32); dist=np.sum((vals[:,None,:]-ramp[None,:,:])**2,axis=2)
 a=base[k].copy();a[m]=ramp[dist.argmin(1)].astype('uint8')
 p=np.zeros((*m.shape,4),np.uint8);p[m,:3]=a[m];p[m,3]=255;patch[k]=p
 diff=np.any(a!=base[k],axis=2);assert not (diff&~m).any()
 proof[k]=dict(mask=save_mask(m,Q/f'{k}_fabric_allowed_mask.png'),delta=save_mask(diff,Q/f'{k}_fabric_delta_mask.png'),overlay=save(p,Q/f'{k}_fabric_overlay.png'),pixels=int(m.sum()),changedPixels=int(diff.sum()),sourceRGBMAEBefore=round(float(np.abs(sources[k].astype(int)-base[k].astype(int))[m].mean()),3),sourceRGBMAEAfter=round(float(np.abs(sources[k].astype(int)-a.astype(int))[m].mean()),3))
 assert proof[k]['sourceRGBMAEAfter']<proof[k]['sourceRGBMAEBefore']
records=[]; corrections={}
for n in ['C02_car_interior_v05','C02a_curtain_closed_v03','C02b_ideal_road_v03','C02c_cobbled_road_v03','C02d_cup_present_v03','C02e_cup_covered_v03','C02f_coffee_spilled_v03','C03_toilet_reveal_v02']:
 stem=n+'_end_panel';k='closed' if 'curtain_closed' in n else 'open';m=masks[k];old=load(C/f'{stem}_314x206.png')
 assert np.array_equal(old[m],base[k][m]),f'{n}: curtain pixels differ from shared camera'
 a=old.copy();a[m]=patch[k][m,:3];diff=np.any(a!=old,axis=2);assert not (diff&~m).any()
 p=D/f'{stem}_sage_candidate_314x206.png';pv=D/f'{stem}_sage_candidate_4x.png'
 native=save(a,p);im=Image.fromarray(a);im.resize((1256,824),Image.Resampling.NEAREST).save(pv,optimize=True)
 assert Image.open(pv).tobytes()==im.resize((1256,824),Image.Resampling.NEAREST).tobytes()
 colors=lambda x:len(np.unique(x.reshape(-1,3),axis=0))
 records.append(dict(state=n,previous=rec(C/f'{stem}_314x206.png'),candidate=native,preview=rec(pv),material=k,changedPixels=int(diff.sum()),paletteBefore=colors(old),paletteAfter=colors(a),exactOutsideMaterial=True,exactNearestNeighbor=True,status='candidate-pending-owner-review'))
 corrections[n]=(old,a)
# Pairwise state deltas remain exactly the previous state-dependent deltas for all open curtain states.
open_states=[n for n in corrections if 'curtain_closed' not in n]
for n in open_states:
 for z in open_states:
  x,y=corrections[n];a,b=corrections[z]
  assert np.array_equal(np.any(x!=a,2),np.any(y!=b,2))
# For review: whole main at 1x, details at real 4x (not interpolated).
sheet=Image.new('RGB',(644,464),'#24292b');d=ImageDraw.Draw(sheet)
for i,key in enumerate(['C02a_curtain_closed_v03','C03_toilet_reveal_v02']):
 for j,(label,arr) in enumerate(zip(['Approved historical','Proposed sage calibration'],corrections[key])):
  x=j*322+4;y=i*230+4;d.text((x,y),label+' / '+key.split('_')[0],fill='white');sheet.paste(Image.fromarray(arr),(x,y+16))
sheet.save(O/'CH7_C02_C03_CURTAIN_COMPARISON_1x.png',optimize=True)
# Two separate details: exact game pixels from fixed crop, source-only left is reference.
for k,n,box in [('closed','C02a_curtain_closed_v03',(195,5,306,204)),('open','C03_toilet_reveal_v02',(268,5,309,168))]:
 w=(box[2]-box[0])*4;h=(box[3]-box[1])*4
 out=Image.new('RGB',(3*(w+8)+8,h+26),'#24292b');dr=ImageDraw.Draw(out)
 for i,(label,arr) in enumerate(zip(['Original source','Historically approved','Proposed correction'],[sources[k],*corrections[n]])):
  x=8+i*(w+8);dr.text((x,5),label,fill='white');p=Image.fromarray(arr).crop(box).resize((w,h),Image.Resampling.NEAREST);out.paste(p,(x,20))
 out.save(O/f'CH7_{k.upper()}_CURTAIN_DETAIL_4x.png',optimize=True)
receipt=dict(scope='Review candidates only; selections and original approved files unchanged.',localRamp=ramp.tolist(),proof=proof,frames=records,openStatePairwiseDeltaMasksUnchanged=True,sourceSamples={k:rec(S/f'{k}_curtain_source_native.png') for k in specs})
(O/'CH7_CURTAIN_MATERIAL_REVISION_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(proof,indent=2)[:2000]);print('8 candidates; paired open states verified')
