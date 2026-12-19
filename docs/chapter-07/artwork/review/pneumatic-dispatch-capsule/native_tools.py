"""Native conversion, regular bitmap signs and bounded state compositing."""
from pathlib import Path
from PIL import Image,ImageDraw
import numpy as np,json,hashlib,subprocess
O=Path(__file__).parent; R=O.parent; Q=O/'qa'; SIZE=(314,206)
Q.mkdir(exist_ok=True)
def rec(p):
    p=Path(p)
    return {'path':str(p.relative_to(R)),'bytes':p.stat().st_size,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'gitBlob':subprocess.check_output(['git','hash-object',str(p)],text=True).strip()}
def save(im,p):
    im.save(p); return rec(p)
def raw_native(source):
    return Image.open(source).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST)
def joint_palette(sources,colors=96):
    combined=Image.new('RGB',(314*len(sources),206))
    for i,s in enumerate(sources):combined.paste(raw_native(s),(314*i,0))
    return combined.quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE)
def native(source,colors=90,palette=None):
    a=raw_native(source)
    if palette is not None:return a.quantize(palette=palette,dither=Image.Dither.NONE).convert('RGB')
    return a.quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
def nearest(im):
    return im.resize((1256,824),Image.Resampling.NEAREST)
def frame(im,name):
    assert im.size==SIZE and im.mode=='RGB'
    p=O/(name+'_314x206.png'); q=O/(name+'_4x.png')
    a=save(im,p); b=save(nearest(im),q)
    assert np.array_equal(np.array(Image.open(q)),np.repeat(np.repeat(np.array(im),4,0),4,1))
    return {'native':a,'preview':b,'nativeSize':list(SIZE),'exact4x':True,'colors':len(im.getcolors(100000))}
font5=json.loads((R/'monorail-pressure/font5x7.json').read_text())
font3=json.loads((R/'monorail-pressure/font3x5.json').read_text())
font3.update({'N':['1001','1101','1011','1001','1001'],'M':['1001','1111','1111','1001','1001'],'W':['10001','10001','10101','10101','01010'],'I':['1']*5,' ':['0']*5,'?':['110','001','010','000','010'],'-':['000','000','111','000','000'],'0':['111','101','101','101','111'],'8':['111','101','111','101','111'],'4':['101','101','111','001','001'],'7':['111','001','010','010','010']})
for f in (font3,font5):
    for c in 'IT':
        assert all(s.count('1')==1 for s in f[c][1:-1])
def width(t,f,gap=1):
    return sum(len(f[c][0])+gap for c in t)-gap
def letter(im,box,t,f=font3,y=None,ink=(29,66,64),gap=1):
    x0,y0,x1,y1=box; w=width(t,f,gap); h=len(f[t[0]])
    x=x0+(x1-x0+1-w)//2; y=y0+(y1-y0+1-h)//2 if y is None else y
    assert x>=x0 and x+w-1<=x1 and y>=y0 and y+h-1<=y1,(box,t,x,w,y,h)
    d=ImageDraw.Draw(im); start=x
    for c in t:
        for j,r in enumerate(f[c]):
            for k,v in enumerate(r):
                if v=='1': d.point((x+k,y+j),fill=ink)
        x+=len(f[c][0])+gap
    return dict(text=t,glyphOrigin=[start,y],width=w,height=h,allowedBox=list(box))
def bounded(base,patch,polygon,name,source_box=None,target_box=None,colors=None):
    """Paste only reviewed polygon, exact continuity outside allowed region."""
    mask=Image.new('L',SIZE);ImageDraw.Draw(mask).polygon(polygon,fill=255)
    if source_box is not None:
        local=patch.crop(source_box).resize((target_box[2]-target_box[0],target_box[3]-target_box[1]),Image.Resampling.NEAREST)
        aligned=Image.new('RGB',SIZE);aligned.paste(local,target_box[:2]);patch=aligned
    if colors is not None:
        patch=patch.quantize(colors=colors,method=Image.Quantize.MEDIANCUT,dither=Image.Dither.NONE).convert('RGB')
    out=Image.composite(patch,base,mask)
    d=(np.array(out)!=np.array(base)).any(axis=2); m=np.array(mask)>0
    assert not (d&~m).any()
    mr=save(mask,Q/(name+'_allowed_mask.png'))
    dr=save(Image.fromarray(d.astype('uint8')*255),Q/(name+'_delta_mask.png'))
    return out,{'allowedMask':mr,'deltaMask':dr,'changedPixels':int(d.sum()),'unchangedPixels':int((~d).sum()),'exactOutsideMask':True}
