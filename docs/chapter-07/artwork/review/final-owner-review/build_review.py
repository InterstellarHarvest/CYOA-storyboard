"""Build review-only contact sheets from the current register; never modify asset bytes."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import collections,json,hashlib,os
O=Path(__file__).resolve().parent;ROOT=O.parents[4];REG=O.parents[1]/'CH7_ARTWORK_REGISTER.json'
j=json.loads(REG.read_text());groups=collections.defaultdict(list);seen={}
approved={'approved','resolved-approved-reuse','approved-to-proceed'}
def leaves(obj):
 if isinstance(obj,dict):
  if 'repositoryPNG' in obj:yield obj;return
  for v in obj.values():yield from leaves(v)
 elif isinstance(obj,list):
  for v in obj:yield from leaves(v)
def add(group,record,scope,asset):
 if asset.get('status') in approved:return
 p=asset['repositoryPNG']
 if p in seen:
  seen[p]['references'].append({'record':record,'scope':scope});return
 path=ROOT/p
 assert path.is_file(),p
 assert not asset.get('nativeSHA256') or hashlib.sha256(path.read_bytes()).hexdigest()==asset['nativeSHA256']
 v={'record':record,'scope':scope,'path':p,'preview':asset.get('preview'), 'nativeSize':asset.get('nativeSize'),'label':asset.get('label') or path.stem,'revision':asset['revision'],'references':[{'record':record,'scope':scope}]}
 seen[p]=v;groups[group].append(v)
# Collect latest calibrated candidates, then unique added state variants. Never traverse prior candidates.
for x in j['scenes']:
 if x['status'] in approved:continue
 group='CD' if x['batch'] in 'CD' else 'GHI' if x['batch'] in 'GHI' else x['batch']
 for k in ('proposedCalibrated','preBellStatusProof','proposedTravelState','proposedReuse'):
  for a in leaves(x.get(k)):add(group,x['id'],k,a)
 for v in x['variants']:
  for a in leaves(v.get('proposedCalibrated') or v.get('proposedReuse') or v.get('selected')):add(group,x['id'],v['id'],a)
for x in j['portraits']:
 if x['status'] in approved:continue
 p=x['proposedCalibrated']
 # Review the visible composite, not standalone background/foreground duplicates.
 for a in leaves(p.get('composite',p)):add('P',x['id'],'composite',a)
for x in j['focus']:
 if x['status'] not in approved:
  for a in leaves(x['proposedCalibrated']):add('FOCUS',x['id'],'focus',a)
for x in j['deaths']:
 if x['status'] not in approved:
  for a in leaves(x['proposedCalibrated']):add('J',x['id'],'ending',a)

names={'CD':'Automobile and taxi','E':'Monorail','F':'Pneumatic Express','GHI':'Baggage, city, bus and destinations','P':'Dialogue portraits','FOCUS':'Focus views','J':'Fatality aftermaths'}
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',17)
font2=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def relative(p):return os.path.relpath(ROOT/p,O)
md=['# CH7 — consolidated owner review','', 'Only latest pending candidates, with identical reused assets shown once. Earlier approved art remains unchanged. Review sheets use exact 2× nearest-neighbor main/fatality thumbnails; individual links open their registered previews (usually 4× for main scenes). Portrait and Focus contact sheets use native 1×. Portrait approval applies to the linked composite and associated current layer pair, not superseded sources. State/cue binding remains a separate integration task.','', 'Reply with sheet IDs and any frame exceptions. **No approval is inferred from a continue message.**','']
sheets=[]
for g,assets in groups.items():
 chunks=[assets[i:i+12] for i in range(0,len(assets),12)]
 if g in ('P','FOCUS'):chunks=[assets[i:i+8] for i in range(0,len(assets),8)]
 md += [f'## {names[g]} — {len(assets)} unique images','']
 for num,chunk in enumerate(chunks,1):
  sid=f'{g}{num:02d}';cols=3 if g not in ('P','FOCUS') else 2
  scale=2 if g not in ('P','FOCUS') else 1
  w,h=(628,412) if scale==2 else (564,278)
  rows=(len(chunk)+cols-1)//cols
  sheet=Image.new('RGB',(cols*(w+10)+10,rows*(h+46)+10),'#242728');d=ImageDraw.Draw(sheet)
  for i,a in enumerate(chunk):
   uid=f'{sid}-{i+1:02d}';a.update(reviewID=uid,sheet=sid)
   src=Image.open(ROOT/a['path']).convert('RGB'); assert src.size==(w//scale,h//scale)
   x=10+i%cols*(w+10);y=10+i//cols*(h+46)
   label=a['revision'].removesuffix('_314x206').removesuffix('_564x278').replace('_',' ')
   d.text((x,y),uid+' — '+label[:72],font=font2,fill='white')
   d.text((x,y+19),a['record'].rsplit('/',1)[-1]+' / '+a['scope'],font=font2,fill='#b3cdd0')
   sheet.paste(src.resize((w,h),Image.Resampling.NEAREST),(x,y+35))
  p=O/(sid+'_review.png');sheet.save(p,optimize=True)
  sheets.append({'id':sid,'group':g,'count':len(chunk),'path':p.name})
  md += [f'### {sid} ({len(chunk)} images) — [open sheet]({p.name})','']
  for a in chunk:
   md.append(f"- **{a['reviewID']}** — [{a['revision']}]({relative(a['preview'] or a['path'])})")
  md.append('')
manifest={'sourceCommit':'8ca46ec8bf1f2aa18909c661698a5e6eaee3fdc6','registerSHA256':hashlib.sha256(REG.read_bytes()).hexdigest(),'status':'review-only','uniqueCandidates':len(seen),'sheets':sheets,'groups':dict(groups)}
(O/'REVIEW_MANIFEST.json').write_text(json.dumps(manifest,indent=2)+'\n')
(O/'README.md').write_text('\n'.join(md)+'\n')
print('Counts',[(k,len(v)) for k,v in groups.items()], 'total',len(seen));print(sheets)
