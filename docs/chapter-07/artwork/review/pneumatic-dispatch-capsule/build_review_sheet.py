"""Owner review contact sheet (2× display; individually linked 4× scenes remain authoritative)."""
from PIL import Image,ImageDraw,ImageFont
from native_tools import O,R,SIZE,rec
import json
entries=[
 ('F01 — Pneumatic Express exterior (prior pending pilot)',R/'pneumatic-exterior/F01_pneumatic_exterior_v01_314x206.png'),
 ('F02a — Dispatch counter',O/'F02a_dispatch_v01_314x206.png'),
 ('F03a — Capsule inspection',O/'F03a_capsule_inspection_v01_314x206.png'),
 ('F03b — Loaded capsule / first-person',O/'F03b_capsule_loaded_POV_v01_314x206.png'),
 ('F02b — Returned to sender / first-person',O/'F02b_returned_POV_v01_314x206.png'),
 ('F04a — Awaiting delivery / closed',O/'F04a_demo_awaiting_delivery_v01_314x206.png'),
 ('F04b — Delivered / closed',O/'F04b_demo_delivered_closed_v01_314x206.png'),
 ('F04c — Demonstration capsule opened',O/'F04c_demo_capsule_open_v01_314x206.png'),
]
w,h=628,412; g=12; label=28; out=Image.new('RGB',(2*w+3*g,4*(h+label)+5*g),(39,44,44)); d=ImageDraw.Draw(out)
font=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',18)
for i,(title,p) in enumerate(entries):
    im=Image.open(p).convert('RGB'); assert im.size==SIZE
    x=g+(i%2)*(w+g); y=g+(i//2)*(h+label+g)
    d.text((x+2,y+2),title,font=font,fill=(245,239,222))
    out.paste(im.resize((w,h),Image.Resampling.NEAREST),(x,y+label))
out.save(O/'CH7_F01_F04_REVIEW_2x.png')
p=O/'CH7_F02_F04_RECEIPT.json'; data=json.loads(p.read_text());data['reviewSheet']=rec(O/'CH7_F01_F04_REVIEW_2x.png');p.write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
