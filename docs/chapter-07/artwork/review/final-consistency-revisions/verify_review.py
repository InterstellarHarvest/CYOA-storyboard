from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib
O=Path(__file__).resolve().parent;ROOT=O.parents[4]
r=json.loads((O/'RECEIPT.json').read_text())
m=json.loads((O.parent/'final-owner-review/REVIEW_MANIFEST.json').read_text())
ids={a['path']:a for l in m['groups'].values() for a in l}
lines=['# Revised review index','','These replace the corresponding entries in the original consolidated review, without changing their review IDs. Other review entries remain unchanged.','']
for who,p in r['portraits'].items():
 a=next(a for a in m['groups']['P'] if a['record']==who);v=p['composite'];lines.append(f"- **{a['reviewID']}** — [{v['revision']}]({Path(v['preview']).name})")
for k,v in r['replacements'].items():lines.append(f"- **{ids[k]['reviewID']}** — [{v['revision']}]({Path(v['preview']).name})")
(O/'REVISED_REVIEW_INDEX.md').write_text('\n'.join(lines)+'\n')
# Exact 4× representative crops.
samples=[]
for k,v in r['replacements'].items():
 n=Path(k).name;box=(34,43,135,95) if n.startswith('E08a') else (105,40,230,63) if n.startswith('G02a') else (142,42,254,62) if n.startswith('F09') else (137,143,181,154) if n.startswith('J03') else None
 if box:
  a,b=Image.open(ROOT/k).crop(box),Image.open(ROOT/v['repositoryPNG']).crop(box)
  samples.append((ids[k]['reviewID'],a,b))
o=Image.new('RGB',(1020,sum(a.height*4+30 for _,a,b in samples)+10),'#272a2c');d=ImageDraw.Draw(o);y=6
for label,a,b in samples:
 for i,im in enumerate([a,b]):
  x=6+i*510;d.text((x,y),label+(' prior' if i==0 else ' revised'),fill='white');o.paste(im.resize((im.width*4,im.height*4),Image.Resampling.NEAREST),(x,y+20))
 y+=a.height*4+30
o.save(O/'TYPE_DETAIL_COMPARISON_4x.png')
print('updated review IDs',len(r['replacements'])+len(r['portraits']))
