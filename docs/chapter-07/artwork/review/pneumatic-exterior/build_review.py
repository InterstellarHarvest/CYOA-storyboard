"""F01 native main-scene conversion and exact lettering overlay."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib,subprocess,numpy as np
O=Path(__file__).parent; Q=O/'qa'; Q.mkdir(exist_ok=True)
SIZE=(314,206); ROOT=O.parent
SRC=O/'sources/F01_exterior_imagegen.png'
def rec(p):
    return dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):
    im.save(p);return rec(p)
blank=Image.open(SRC).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST).quantize(colors=88,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
master=blank.copy(); draw=ImageDraw.Draw(master); mask=Image.new('L',SIZE)
font=json.loads((ROOT/'monorail-pressure/font3x5.json').read_text())
font.update({'N':['1001','1101','1011','1001','1001'],'M':['1001','1111','1111','1001','1001'],'W':['10001','10001','10101','10101','01010'],'I':['111','010','010','010','111'],'?':['110','001','010','000','010'],' ':['00']*5})
small=dict(font)
small.update({'I':['1']*5,' ':['0']*5})
# I and T have one center column in the small bitmap, two only with uniform 2x title glyph scale.
for f in [font,small]:
    for c in 'IT':
        assert all(row.count('1')==1 for row in f[c][1:4]),(c,f[c])
# A deliberately bold display face: expand the established regular 5x7 font
# one pixel to the right and one down, uniformly on every glyph.
regular=json.loads((ROOT/'monorail-pressure/font5x7.json').read_text())
bold={}
for c,rows in regular.items():
    h=len(rows); w=len(rows[0]); a=np.zeros((h+1,w+1),dtype=np.uint8)
    for j,row in enumerate(rows):
        for k,p in enumerate(row):
            if p=='1':a[j:j+2,k:k+2]=1
    bold[c]=[''.join(str(int(v)) for v in row) for row in a]
for c in 'IT':
    assert all(row.count('1')==2 for row in bold[c][2:6])
# Slightly oblique plaque, use only safe central area inside its border.
box=(93,83,234,106); ImageDraw.Draw(mask).rectangle(box,fill=255)
records=[]
def line(label,f,y,ink,scale,gap):
    width=sum(len(f[c][0])*scale+gap for c in label)-gap
    x=box[0]+(box[2]-box[0]+1-width)//2
    height=len(f[label[0]])*scale
    assert x>=box[0] and x+width-1<=box[2] and y>=box[1] and y+height-1<=box[3],(label,width)
    cursor=x
    for c in label:
        for j,row in enumerate(f[c]):
            for k,p in enumerate(row):
                if p=='1':
                    draw.rectangle((cursor+k*scale,y+j*scale,cursor+(k+1)*scale-1,y+(j+1)*scale-1),fill=ink)
        cursor+=len(f[c][0])*scale+gap
    records.append(dict(text=label,glyphOrigin=[x,y],height=height,width=width,uniformScale=scale,ink=list(ink)))
line('PNEUMATIC EXPRESS',bold,85,(137,43,29),1,2)
# Split the exact primary slogan across two lines, preserving word order.
line('WHY TRAVEL WHEN YOU CAN',small,96,(25,73,74),1,1)
line('BE DELIVERED?',small,102,(25,73,74),1,1)
A=np.array(blank);B=np.array(master);M=np.array(mask)>0;delta=(A!=B).any(axis=-1)
assert not(delta&~M).any()
native=O/'F01_pneumatic_exterior_v01_314x206.png';preview=O/'F01_pneumatic_exterior_v01_4x.png'
receipt=dict(productionId='F01',status='candidate-pending-owner-review',narrativeAuthority='dea106f26e3a43323376993105b88e48e8050a6d',source=rec(SRC),blank=save(blank,Q/'F01_blank_native_314x206.png'),native=save(master,native),preview=save(master.resize((1256,824),Image.Resampling.NEAREST),preview),mask=save(mask,Q/'F01_sign_allowed_mask_314x206.png'),delta=save(Image.fromarray(delta.astype('uint8')*255),Q/'F01_sign_letter_delta_314x206.png'),nativeSize=list(SIZE),exact4x=True,colors=len(master.getcolors(100000)),changedLetterPixels=int(delta.sum()),labels=records,scope='One pneumatic pavilion exterior for ch7_pneumatic, all approach choices share it. Full secondary slogan remains readable in unchanged narrative; no fake microtext.')
assert np.array_equal(np.array(Image.open(preview)),np.repeat(np.repeat(B,4,0),4,1))
(O/'CH7_F01_EXTERIOR_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(receipt['colors'],receipt['changedLetterPixels'],records)
