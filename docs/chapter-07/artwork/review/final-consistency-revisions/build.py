from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import numpy as np,json,hashlib,subprocess,copy,importlib.util
O=Path(__file__).resolve().parent;ROOT=O.parents[4];R=O.parent;S=O/'sources';Q=O/'qa'
REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json';j=json.loads(REG.read_text())
m=json.loads((R/'final-owner-review/REVIEW_MANIFEST.json').read_text())
byid={a['reviewID']:a for l in m['groups'].values() for a in l}
def rec(p):
 return dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],cwd=ROOT,text=True).strip())
def save(im,p):
 im.save(p,optimize=True);return rec(p)
def asset(im,stem,scale,scope,extra={}):
 n=save(im,O/(stem+f'_{im.width}x{im.height}.png'));pr=save(im.resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST),O/(stem+f'_{scale}x.png'))
 assert Image.open(ROOT/pr['path']).tobytes()==im.resize((im.width*scale,im.height*scale),Image.Resampling.NEAREST).tobytes()
 a=dict(revision=Path(n['path']).stem,status='candidate-pending-owner-review',nativeSize=list(im.size),format='RGBA PNG hard0/255 alpha' if im.mode=='RGBA' else 'RGB PNG',repositoryPNG=n['path'],repositoryGitBlob=n['gitBlob'],nativeSHA256=n['sha256'],preview=pr['path'],previewGitBlob=pr['gitBlob'],previewSHA256=pr['sha256'],displayScale=scale,scope=scope,**extra)
 if scale==4 and im.size==(564,278):a['preview2x']=save(im.resize((1128,556),Image.Resampling.NEAREST),O/(stem+'_2x.png'))['path']
 return a
def quant(im,n):return im.quantize(colors=n,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
changes={};portraits={};beforeafter=[]
for id,who,review in [('P06','ch7_monorail_attendant:default','P01-03'),('P07','ch7_pneumatic_attendant:default','P01-04'),('P08','ch7_baggage_attendant:default','P01-05')]:
 x=next(x for x in j['portraits'] if x['id']==who);old=x['proposedCalibrated'];oldfg=Image.open(ROOT/old['foreground']['repositoryPNG']).convert('RGBA');bg=Image.open(ROOT/old['background']['repositoryPNG']).convert('RGB')
 raw=Image.open(S/(id+'.png')).convert('RGBA');box=raw.getchannel('A').point(lambda a:255 if a>=128 else 0).getbbox();target=oldfg.getchannel('A').getbbox()
 maxw,maxh=target[2]-target[0],target[3]-target[1]
 w,h=box[2]-box[0],box[3]-box[1];scale=min(maxw/w,maxh/h);w,h=round(w*scale),round(h*scale)
 piece=raw.crop(box).resize((w,h),Image.Resampling.NEAREST)
 placed=Image.new('RGBA',(564,278));placed.paste(piece,(target[0]+(maxw-w)//2,target[3]-h))
 a=np.array(placed);alpha=(a[:,:,3]>=128).astype('uint8')*255
 samples=Image.fromarray(a[alpha==255,:3].reshape(1,-1,3));palette=samples.quantize(colors=144,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
 rgb=np.array(placed.convert('RGB').quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB'));rgb[alpha==0]=0
 fg=Image.fromarray(np.dstack([rgb,alpha]),'RGBA');comp=Image.alpha_composite(bg.convert('RGBA'),fg).convert('RGB')
 assert set(np.unique(alpha))=={0,255} and not np.any(rgb[alpha==0]);assert np.array_equal(np.array(comp)[alpha==0],np.array(bg)[alpha==0])
 save(Image.fromarray(alpha),Q/(id+'_alpha.png'))
 scope='Natural material edges; revised foreground only. Existing background, identity, dialogue placement and same-layer reuse retained.'
 f=asset(fg,id+'_foreground_natural_edges_v02',4,scope);c=asset(comp,id+'_composite_natural_edges_v02',4,'Review proof of exact existing opaque background plus revised hard-alpha foreground.')
 portraits[who]={'background':old['background'],'foreground':f,'composite':c,'source':rec(S/(id+'.png')),'oldBounds':list(target),'newBounds':list(fg.getchannel('A').getbbox())}
 beforeafter.append((review,Image.open(ROOT/byid[review]['path']).convert('RGB'),comp))
# ImageGen-produced local aftermath overlays; preserve established camera and fixed end plate exactly outside bounded local region.
for id,review,base,polys in [
 ('J04','J01-04','C04a_automatic_sanitation_v02_end_panel_sage_calibrated_314x206.png',[
 [(245,99),(272,99),(272,117),(245,117)],
 [(196,115),(239,113),(252,127),(244,139),(196,133)],
 [(204,132),(264,132),(264,159),(248,159),(247,170),(235,180),(230,193),(198,200),(164,203),(164,183),(188,169),(205,156)],
 [(90,177),(122,177),(122,201),(90,201)]
 ]),
 ('J05','J01-05','C04c_purge_obstruction_v02_end_panel_sage_calibrated_314x206.png',[
 [(203,129),(258,127),(280,137),(280,157),(247,163),(210,160),(203,149)]
 ])]:
 src=quant(Image.open(S/(id+'.png')).convert('RGB').resize((314,206),Image.Resampling.NEAREST),144)
 bp=R/'approved-material-palette-audit/dependent-revisions'/base;orig=Image.open(bp).convert('RGB')
 mask=Image.new('L',orig.size);d=ImageDraw.Draw(mask)
 for poly in polys:d.polygon(poly,fill=255)
 # The chrome-bordered control plate and its immediate surround remain byte-identical.
 d.rectangle((253,159,290,195),fill=0)
 im=Image.composite(src,orig,mask);a=np.array(im);b=np.array(orig);delta=np.any(a!=b,2);assert not np.any(delta & (np.array(mask)==0))
 assert im.crop((253,159,291,196)).tobytes()==orig.crop((253,159,291,196)).tobytes()
 old=byid[review]['path'];proof=dict(base=str(bp.relative_to(ROOT)),source=rec(S/(id+'.png')),allowedMask=save(mask,Q/(id+'_allowed.png')),deltaMask=save(Image.fromarray(delta.astype('uint8')*255),Q/(id+'_delta.png')),exactOutsideMask=True,controlPlateIdentical=True)
 changes[old]=asset(im,id+'_afterstate_fixed_cabin_v02',2,'Same established camera and fixed end panel; generated environmental aftermath locally composited.',{'continuityProof':proof})
 beforeafter.append((review,Image.open(ROOT/old).convert('RGB'),im))
# Exact native lettering correction. Restore the E08 blank source plate under its old ink, then re-typeset the seven lines with improved breathing room.
spec=importlib.util.spec_from_file_location('letter',R/'parcel-visual-calibration/build_review.py');pc=importlib.util.module_from_spec(spec);spec.loader.exec_module(pc);b=pc.b
def ink_mask(im,box,ink):
 a=np.array(im);x,y,X,Y=box;mask=np.zeros(a.shape[:2],bool);mask[y:Y+1,x:X+1]=np.all(a[y:Y+1,x:X+1]==ink,axis=2);return mask
def apply_letter(review,stem,operation,scope,scale=4):
 old=byid[review]['path'];orig=Image.open(ROOT/old).convert('RGB');im=orig.copy();mask=Image.new('L',im.size);labels=operation(im,mask);delta=np.any(np.array(im)!=np.array(orig),2)
 assert delta.any() and not np.any(delta&(np.array(mask)==0))
 changes[old]=asset(im,stem,scale,scope,{'letteringProof':dict(previous=old,labels=labels,allowedMask=save(mask,Q/(stem+'_allowed.png')),deltaMask=save(Image.fromarray(delta.astype('uint8')*255),Q/(stem+'_delta.png')),exactOutsideMask=True)})
 beforeafter.append((review,orig,im))
def motion(im,mask):
 blank=quant(Image.open(R/'monorail-motion/sources/E08_assembly_imagegen.png').convert('RGB').resize((628,412),Image.Resampling.BOX).resize((314,206),Image.Resampling.NEAREST),64)
 ink=(43,47,46);old=np.array(im);a=old.copy();m=ink_mask(im,(38,49,129,92),ink);a[m]=np.array(blank)[m];im.paste(Image.fromarray(a));d=ImageDraw.Draw(mask);d.rectangle((38,47,129,92),fill=255)
 # First two lines remain larger; body is compact with explicit blank baseline before border.
 rows=[('PASSENGER','regular',49),('MOTION ASSEMBLY','tiny',57),('SIMULATED ACCELERATION','tiny',63),('SIMULATED BRAKING','tiny',69),('SIMULATED CORNERING','tiny',75),('KEEP CLEAR DURING','tiny',81),('TRANSPORTATION.','tiny',87)]
 return [b.text(im,w,(38,47,129,92),kind=k,ink=ink,gap=1,y=y) for w,k,y in rows]
for id,st in [('E06-01','E08a_motion_run'),('E06-02','E08b_motion_stop')]:apply_letter(id,st+'_v02_plaque_spacing',motion,'Motion assembly wording unchanged; last line raised clear of lower frame.')
# Reposition existing raster lettering without changing glyph shapes. Erase only the old ink and use local sign-face color; keep physical frame.
def raise_line(box,ink,dy=-1):
 def edit(im,mask):
  a=np.array(im);x,y,X,Y=box
  part=a[y:Y+1,x:X+1];m=np.all(part==ink,axis=2)
  # row-wise local background, restricted to existing ink pixels
  for yy in range(part.shape[0]):
   row=part[yy];bg=row[~m[yy]]
   if len(bg):
    colors,count=np.unique(bg,axis=0,return_counts=True);part[yy,m[yy]]=colors[count.argmax()]
  yy,xx=np.where(m);a[yy+y+dy,xx+x]=ink
  ImageDraw.Draw(mask).rectangle((x,y+dy,X,Y),fill=255);im.paste(Image.fromarray(a))
  return [{'operation':'existing glyphs shifted','dy':dy,'oldBox':list(box)}]
 return edit
for n,id in enumerate(['GHI01-02','GHI01-03','GHI01-04','GHI01-05']):
 old=Image.open(ROOT/byid[id]['path']);ink=old.getpixel((155,56)); # determine expected title ink by known recipe
 apply_letter(id,byid[id]['revision'].split('_314x206')[0]+'_spacing',raise_line((132,53,203,60),(128,42,33)), 'Lift lower TRANSPORT line by one native pixel; identical lettering across all intake states.')
def office(im,mask):
 x,y,X,Y=(177,53,221,60);a=np.array(im);part=a[y:Y+1,x:X+1];sel=np.all(part==[128,42,33],axis=2)
 for yy,row in enumerate(part):
  colors,count=np.unique(row[~sel[yy]],axis=0,return_counts=True);row[sel[yy]]=colors[count.argmax()]
 im.paste(Image.fromarray(a));ImageDraw.Draw(mask).rectangle((x,y,X,Y),fill=255)
 # Explicit compact 6-pixel capitals; maintain two-pixel strokes with a readable counter in O.
 b.fonts['compactBold']={'O':['01110','11011','11011','11011','11011','01110'],'F':['11111','11111','11000','11110','11000','11000'],'I':['11']*6,'C':['01111','11000','11000','11000','11000','01111'],'E':['11111','11000','11110','11110','11000','11111']}
 return [b.text(im,'OFFICE',(x,y,X,Y),kind='compactBold',ink=(128,42,33),gap=2,y=53)]
apply_letter('F02-10','F09_central_parcel_office_v03_title_spacing',office,'Six-pixel secondary OFFICE line with consistent weight, clear of title and lower frame.')
def solid(im,mask):
 x,y,X,Y=(139,145,179,151);a=np.array(im);m=ink_mask(im,(x,y,X,Y),(29,67,64));part=a[y:Y+1,x:X+1];sel=m[y:Y+1,x:X+1]
 for yy,row in enumerate(part):
  colors,count=np.unique(row[~sel[yy]],axis=0,return_counts=True);row[sel[yy]]=colors[count.argmax()]
 im.paste(Image.fromarray(a));ImageDraw.Draw(mask).rectangle((x,y,X,Y),fill=255)
 return [b.text(im,'SOLID',(x,y,X,Y),kind='tiny',ink=(29,67,64),y=146)]
apply_letter('J01-03','J03_display_model_only_v02_plaque_spacing',solid,'Center small SOLID label with one-pixel breathing room; preserve angled DISPLAY placard.',scale=2)
receipt=dict(sourceCommit='c445244a2abafc525840f86c98bed60cb21c5e81',status='candidate-pending-owner-review',portraits=portraits,replacements=changes)
(O/'RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
# Before/after sheets in exact native samples, compact.
for group,rows in [('PORTRAITS',beforeafter[:3]),('AFTERMATH',beforeafter[3:5]),('LETTERING',beforeafter[5:])]:
 w,h=rows[0][1].size;sh=Image.new('RGB',(2*w+20,len(rows)*(h+30)+8),'#272a2c');d=ImageDraw.Draw(sh)
 for i,(label,old,new) in enumerate(rows):
  yy=8+i*(h+30);d.text((5,yy),label+' prior',fill='white');d.text((w+15,yy),label+' revised',fill='white');sh.paste(old,(5,yy+20));sh.paste(new,(w+15,yy+20))
 save(sh,O/(group+'_COMPARISON_1x.png'))
print('portraits',len(portraits),'replacements',len(changes))
