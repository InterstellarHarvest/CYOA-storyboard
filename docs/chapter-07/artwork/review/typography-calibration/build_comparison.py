from pathlib import Path
from PIL import Image,ImageDraw
import json
O=Path(__file__).parent
r=json.loads((O/'CH7_TYPOGRAPHY_REVISION_RECEIPT.json').read_text())
rows=[('E01 / station title',(103,77,230,90)),('E06 / trim warning',(94,151,249,164)),('E09 / door warning',(195,119,269,146)),('E12 / receiving title',(132,26,294,57))]
panels=[];h=0
for family,box in rows:
 x=next(i for i in r['frames'] if i['family']==family[:3])
 b=Image.open(x['previous']['path']).crop(box);b=b.resize((b.width*4,b.height*4),Image.Resampling.NEAREST)
 v=Image.open(x['native']['path']).crop(box).resize(b.size,Image.Resampling.NEAREST)
 panels.append((family,b,v));h+=b.height+34
im=Image.new('RGB',(1344,h+34),(33,39,40));d=ImageDraw.Draw(im)
d.text((18,9),'BEFORE - double stems',fill='white');d.text((688,9),'AFTER - regular weight',fill='white')
y=29
for label,b,a in panels:
 d.text((18,y),label,fill=(226,225,208));y+=18
 im.paste(b,(18,y));im.paste(a,(688,y));y+=b.height+16
im.save(O/'CH7_typography_before_after_4x.png')
