"""Native E11 playback cabinet and six readable raster plaques."""
from pathlib import Path
from PIL import Image, ImageDraw
import numpy as np, hashlib, json, subprocess
O=Path(__file__).parent
Q=O/'qa'
SIZE=(314,206)
SRC=O/'sources/E11_video_imagegen.png'
def rec(p):
    return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):
    im.save(p);return rec(p)
blank=Image.open(SRC).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST).quantize(colors=78,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
master=blank.copy()
# Native typography: 3x7 condensed caps based on the established E04 3x5 glyphs,
# extended vertically, with wider proportional N/M/W and em dash glyphs.
base=json.loads((O.parent/'monorail-pressure/font3x5.json').read_text())
font={c:[rows[i] for i in [0,1,1,2,3,3,4]] for c,rows in base.items()}
font.update({
    'N':['1001','1101','1101','1011','1011','1001','1001'],
    'M':['10001','11011','10101','10101','10001','10001','10001'],
    'W':['10001','10001','10001','10101','10101','11011','01010'],
    'S':['011','100','100','010','001','001','110'],
    'Z':['111','001','001','010','100','100','111'],
    '—':['00000','00000','00000','11111','00000','00000','00000'],
})
# The six rectangles follow the existing ImageGen cream plaques. Keep the source
# artwork intact apart from exact hard-edged native lettering.
labels=[
    ('REWIND DESTINATION AFTER EACH JOURNEY',(72,5,241,19)),
    ('CITY CENTER',(50,30,148,38)),
    ('RESIDENTIAL DISTRICT',(167,30,264,38)),
    ('TRANSPORTATION EXCHANGE',(50,86,148,93)),
    ('RIVERSIDE RECREATION',(168,86,265,93)),
    ('ARRIVAL — ALL DESTINATIONS',(85,140,228,147)),
]
ink=(34,44,45)
D=ImageDraw.Draw(master);mask=Image.new('L',SIZE);MD=ImageDraw.Draw(mask)
records=[]
for label,(x0,y0,x1,y1) in labels:
    width=sum(len(font[c][0])+1 for c in label)-1
    height=7
    x=x0+(x1-x0+1-width)//2;y=y0+(y1-y0+1-height)//2
    assert x>=x0 and x+width-1<=x1 and y>=y0 and y+height-1<=y1,(label,x,y,width)
    MD.rectangle((x0,y0,x1,y1),fill=255)
    cursor=x
    for c in label:
        for j,row in enumerate(font[c]):
            for k,p in enumerate(row):
                if p=='1':D.point((cursor+k,y+j),fill=ink)
        cursor+=len(font[c][0])+1
    records.append(dict(text=label,plaque=[x0,y0,x1,y1],glyphOrigin=[x,y],glyphHeight=7,glyphWidths=[3,4,5],letterSpacing=1))
A=np.array(blank);B=np.array(master);M=np.array(mask)>0;delta=(A!=B).any(axis=-1)
assert not(delta&~M).any()
n=O/'E11_video_cabinet_v01_314x206.png';p=O/'E11_video_cabinet_v01_4x.png';q=Q/'E11_blank_native_314x206.png'
receipt=dict(productionId='E11',status='candidate-pending-owner-review',source=rec(SRC),blank=save(blank,q),native=save(master,n),preview=save(master.resize((1256,824),Image.Resampling.NEAREST),p),mask=save(mask,Q/'E11_plaques_allowed_mask_314x206.png'),delta=save(Image.fromarray(delta.astype('uint8')*255),Q/'E11_lettering_delta_314x206.png'),nativeSize=list(SIZE),exact4x=True,colors=len(master.getcolors(100000)),changedLetterPixels=int(delta.sum()),unchangedPixels=int((~delta).sum()),labels=records,scope='Five distinct playback decks, one fixed camera; no additional variants or runtime binding.')
assert np.array_equal(np.array(Image.open(p)),np.repeat(np.repeat(B,4,0),4,1))
(O/'CH7_E11_VIDEO_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
print(receipt['colors'],receipt['changedLetterPixels'],receipt['labels'])
