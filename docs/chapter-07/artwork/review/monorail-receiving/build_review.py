"""E12 native receiving approach; lettering on two existing blank plaques."""
from pathlib import Path
from PIL import Image,ImageDraw
import json,hashlib,subprocess,numpy as np
O=Path(__file__).parent
Q=O/'qa';SIZE=(314,206)
SRC=O/'sources/E12_receiving_imagegen.png'
def rec(p):
    return dict(path=str(p.relative_to(O.parent)),bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest(),gitBlob=subprocess.check_output(['git','hash-object',str(p)],text=True).strip())
def save(im,p):
    im.save(p);return rec(p)
blank=Image.open(SRC).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST).quantize(colors=92,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
master=blank.copy()
base=json.loads((O.parent/'monorail-pressure/font3x5.json').read_text())
# Condensed proportional glyphs for large and small plaques, with the
# distinctive 4-pixel N, plus narrow serifless I in small freight lettering.
base.update({'Q':['010','101','101','111','011'],'N':['1001','1101','1101','1011','1001'],'M':['1001','1111','1111','1001','1001'],'W':['10001','10001','10101','11011','01010'],'I':['1','1','1','1','1'],' ':[ '00']*5})
font7={c:[rows[i] for i in [0,1,1,2,3,3,4]] for c,rows in base.items()}
font7.update({'N':['1001','1101','1101','1011','1011','1001','1001'],'I':['111','010','010','010','010','010','111'],'M':['10001','11011','10101','10101','10001','10001','10001'],'W':['10001','10001','10001','10101','10101','11011','01010']})
font4=json.loads((O.parent/'monorail-station-pilot/title-v02/font4x7.json').read_text())
# 4x9 main title is a vertical extension of the existing E01 condensed caps.
font4.update({'C':['0111','1000','1000','1000','1000','1000','0111'],'D':['1110','1001','1001','1001','1001','1001','1110'],'P':['1110','1001','1001','1110','1000','1000','1000'],'M':['1001','1111','1111','1001','1001','1001','1001'],'V':['1001','1001','1001','1001','1001','0110','0110'],'G':['0111','1000','1000','1011','1001','1001','0111']})
font9={c:[rows[i] for i in [0,1,1,2,3,4,5,5,6]] for c,rows in font4.items()}
ink=(36,44,43);D=ImageDraw.Draw(master)
mask=Image.new('L',SIZE);MD=ImageDraw.Draw(mask)
records=[]
def plaque(box,lines):
    x0,y0,x1,y1=box;MD.rectangle(box,fill=255)
    for label,font,y in lines:
        width=sum(len(font[c][0])+1 for c in label)-1
        height=len(font[label[0]])
        x=x0+(x1-x0+1-width)//2
        assert x>=x0 and x+width-1<=x1 and y>=y0 and y+height-1<=y1,(label,x,width,box)
        cursor=x
        for c in label:
            for j,row in enumerate(font[c]):
                for k,p in enumerate(row):
                    if p=='1':D.point((cursor+k,y+j),fill=ink)
            cursor+=len(font[c][0])+1
        records.append(dict(text=label,plaque=list(box),glyphOrigin=[x,y],height=height,width=width))
plaque((134,28,292,55),[
    ('AUTOMATIC BAGGAGE TRANSPORTATION',font7,29),
    ('RECEIVING DEPARTMENT',font9,38),
    ('BAGGAGE ARRIVALS ONLY',font7,49),
])
plaque((34,47,103,71),[
    ('SIMULATION',base,48),
    ('EQUIPMENT DELIVERY',base,54),
    ('FREIGHT AND',base,61),
    ('MATERIALS HANDLING',base,67),
])
A=np.array(blank);B=np.array(master);M=np.array(mask)>0;delta=(A!=B).any(axis=-1)
assert not(delta&~M).any()
native=O/'E12_receiving_v01_314x206.png';preview=O/'E12_receiving_v01_4x.png'
receipt=dict(productionId='E12',status='candidate-pending-owner-review',source=rec(SRC),blank=save(blank,Q/'E12_blank_native_314x206.png'),native=save(master,native),preview=save(master.resize((1256,824),Image.Resampling.NEAREST),preview),mask=save(mask,Q/'E12_plaques_allowed_mask_314x206.png'),delta=save(Image.fromarray(delta.astype('uint8')*255),Q/'E12_lettering_delta_314x206.png'),nativeSize=list(SIZE),exact4x=True,colors=len(master.getcolors(100000)),changedLetterPixels=int(delta.sum()),unchangedPixels=int((~delta).sum()),labels=records,scope='One receiving approach with crate, trolley, pedestrian path and conveyor; no independent inspection or result scene.')
assert np.array_equal(np.array(Image.open(preview)),np.repeat(np.repeat(B,4,0),4,1))
(O/'CH7_E12_RECEIVING_RECEIPT.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(receipt['colors'],receipt['changedLetterPixels'],receipt['unchangedPixels'],records)
