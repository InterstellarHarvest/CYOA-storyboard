"""F02–04 production pass. Native 314×206 and exact nearest 4× previews."""
from native_tools import *
S=O/'sources'
records={}
# Shared family palettes prevent independent source ramps from doubling colors
# when exact regional state patches are composed.
pov_palette=joint_palette([S/'F03b_loaded_imagegen.png',S/'F02b_returned_imagegen.png'],98)
demo_palette=joint_palette([S/'F04a_receiving_closed_imagegen.png',S/'F04c_receiving_open_imagegen.png'],96)
def indicator_color(im,p,box,kind):
    # Quantization may otherwise turn a small vivid lamp gray. Preserve a
    # constrained native material ramp using the actual source pixel cluster.
    raw=Image.open(p).convert('RGB').resize((628,412),Image.Resampling.BOX).resize(SIZE,Image.Resampling.NEAREST)
    x0,y0,x1,y1=box; a=np.array(raw,dtype=int); q=a[y0:y1,x0:x1]
    if kind=='amber':
        m=(q[:,:,0]>130)&(q[:,:,0]-q[:,:,1]>35)&(q[:,:,1]-q[:,:,2]>25)
        pal=np.array([(126,77,33),(183,109,25),(225,151,33),(249,194,71),(255,222,128)])
    else:
        m=(q[:,:,1]>85)&(q[:,:,1]-q[:,:,0]>12)&(q[:,:,1]-q[:,:,2]>35)
        pal=np.array([(43,87,35),(67,125,38),(102,166,48),(145,197,70),(185,224,105)])
    b=np.array(im); c=b[y0:y1,x0:x1].copy()
    near=((q[:,:,None,:]-pal[None,None,:,:])**2).sum(3).argmin(2)
    c[m]=pal[near[m]]; b[y0:y1,x0:x1]=c
    return Image.fromarray(b),int(m.sum())
def initial(name,source,labels,colors=92,indicator=None,counter=False,palette=None):
    p=S/source; im=native(p,colors,palette); src=rec(p); indicator_record=None
    if indicator:
        im,n=indicator_color(im,p,*indicator)
        indicator_record={'box':list(indicator[0]),'kind':indicator[1],'sourceClusterPixels':n}
    blank=im.copy()
    blankrec=save(blank,Q/(name+'_blank.png'))
    lr=[]
    for t,box,f,y,ink in labels:lr.append(letter(im,box,t,f=f,y=y,ink=ink))
    if counter:
        # Replace the generated four blank windows with five cells in the same
        # physical opening, matching the actual five-digit narrative counter.
        b=(266,77,295,86)
        d=ImageDraw.Draw(im);d.rectangle(b,fill=(27,45,45))
        text='00847';w=width(text,font3);x=b[0]+(b[2]-b[0]+1-w)//2
        for j in range(5):
            d.rectangle((x-1+j*4,78,x+2+j*4,85),fill=(38,58,56))
        lr.append(letter(im,b,text,font3,y=79,ink=(229,214,177)))
    allowed=Image.new('L',SIZE)
    for l in lr:ImageDraw.Draw(allowed).rectangle(l['allowedBox'],fill=255)
    delta=(np.array(blank)!=np.array(im)).any(axis=2); assert not (delta&~(np.array(allowed)>0)).any()
    ar=save(allowed,Q/(name+'_lettering_mask.png')); dr=save(Image.fromarray(delta.astype('uint8')*255),Q/(name+'_lettering_delta.png'))
    r=dict(source=src,blank=blankrec,**frame(im,name),labels=lr,letteringMask=ar,letteringDelta=dr,letteringPixels=int(delta.sum()),indicatorColor=indicator_record)
    records[name]=r
    return im
ink=(29,66,64); red=(138,45,30)
# Consistently bold large cap treatment; no double I/T in regular labels.
bold={}
for c,rs in font5.items():
    a=np.zeros((len(rs)+1,len(rs[0])+1),dtype=np.uint8)
    for j,row in enumerate(rs):
        for k,v in enumerate(row):
            if v=='1':a[j:j+2,k:k+2]=1
    bold[c]=[''.join(str(int(v)) for v in row) for row in a]
for c in 'IT':assert all(row.count('1')==2 for row in bold[c][2:6])
f02a=initial('F02a_dispatch_v01','F02a_dispatch_imagegen.png',[
 ('DISPATCH',(96,44,179,58),bold,47,red),
 ('HANDLING',(46,126,100,139),font3,127,ink),
 ('CLASSIFICATION',(46,126,100,139),font3,133,ink),
 ('CAPSULE',(211,133,242,142),font3,136,ink),
],indicator=((245,86,253,97),'amber'))
f03a=initial('F03a_capsule_inspection_v01','F03a_inspection_imagegen.png',[
 ('PERSONAL',(110,139,173,150),font3,139,ink),
 ('DISPATCH CAPSULE',(110,139,173,150),font3,145,ink),
 ('NOTICE',(193,63,224,71),font3,65,ink),
],indicator=((173,59,184,71),'amber'))
f03b=initial('F03b_capsule_loaded_POV_v01','F03b_loaded_imagegen.png',[
 ('NOTICE',(94,36,116,43),font3,37,ink)
],indicator=((76,23,90,43),'amber'),palette=pov_palette)

# Return is the same loaded POV; only the attendant is added to the rim.
p=S/'F02b_returned_imagegen.png'; patch=native(p,palette=pov_palette)
patched,delta=bounded(f03b,patch,[(214,19),(245,19),(256,33),(277,34),(306,49),(313,59),(313,114),(298,113),(277,107),(247,94),(215,89),(215,77),(224,72),(224,57),(216,47)],'F02b_returned_POV_v01')
records['F02b_returned_POV_v01']=dict(source=rec(p),patchSource=save(patch,Q/'F02b_patch_source.png'),**frame(patched,'F02b_returned_POV_v01'),**delta,deltaParent='F03b_capsule_loaded_POV_v01_314x206.png',scope='Same capsule interior, restraint, notice and hall; localized returning attendant.')

# F04 arrival: one closed capsule camera, status text only for pre/post bell.
f04a=initial('F04a_demo_awaiting_delivery_v01','F04a_receiving_closed_imagegen.png',[
 ('PASSENGER',(107,31,235,50),bold,32,red),
 ('COLLECTION POINT',(107,31,235,50),bold,41,red),
 ('AWAITING DELIVERY',(117,71,227,85),font5,74,ink),
 ('COUNT',(268,63,295,71),font3,64,ink),
 ('FRAGILE',(146,104,180,114),font3,107,ink),
 ('CAPSULE',(142,130,182,140),font3,133,ink),
 ('PRESS',(272,150,293,160),font3,153,ink),
],indicator=((276,124,295,140),'green'),counter=True,palette=demo_palette)
status_blank=Image.open(Q/'F04a_demo_awaiting_delivery_v01_blank.png').convert('RGB')
status_patch=f04a.copy();b=(117,71,227,85)
status_patch.paste(status_blank.crop((b[0],b[1],b[2]+1,b[3]+1)),(b[0],b[1]))
delivered_label=letter(status_patch,b,'DELIVERED',font5,y=74,ink=ink)
f04b,delta=bounded(f04a,status_patch,[(117,71),(227,71),(227,85),(117,85)],'F04b_demo_delivered_closed_v01')
records['F04b_demo_delivered_closed_v01']=dict(**frame(f04b,'F04b_demo_delivered_closed_v01'),**delta,labels=[delivered_label],deltaParent='F04a_demo_awaiting_delivery_v01_314x206.png',scope='Post-bell status only, same closed capsule.')
# F04 open: use only the mechanical capsule area, protect cabinet, tube and button.
p=S/'F04c_receiving_open_imagegen.png';patch=native(p,palette=demo_palette)
patch,lamp=indicator_color(patch,p,(169,80,180,94),'amber')
lid_label=letter(patch,(187,83,215,93),'NOTICE',font3,y=85,ink=ink)
lower_label=letter(patch,(142,145,176,155),'CAPSULE',font3,y=147,ink=ink)
f04c,delta=bounded(f04b,patch,[(81,62),(242,62),(250,67),(254,89),(264,101),(267,126),(267,150),(257,160),(233,164),(90,164),(75,159),(69,151),(68,128),(69,106),(75,95),(76,78)],'F04c_demo_capsule_open_v01')
records['F04c_demo_capsule_open_v01']=dict(source=rec(p),patchSource=save(patch,Q/'F04c_patch_source.png'),**frame(f04c,'F04c_demo_capsule_open_v01'),**delta,deltaParent='F04b_demo_delivered_closed_v01_314x206.png',labels=[lid_label,lower_label],scope='Capsule lid opens, mannequin revealed. Status is physically occluded by raised lid; collection button, counter, tube and rest of hall remain exact.')
assert all(v['colors']<=112 for v in records.values()),[(k,v['colors']) for k,v in records.items()]
receipt=dict(sharedFamilyPalettes={'F03b_F02b':98,'F04a_b_c':96},batch='F02–F04',status='candidate-pending-owner-review',narrativeAuthority='dea106f26e3a43323376993105b88e48e8050a6d',records=records,notes=['F03b loading is intentional first-person viewpoint. F02b return shares its exact camera and localized clerk patch.','F04a status pre-bell proof; F04b delivered closed base; F04c open. No binding or production activation.'])
(O/'CH7_F02_F04_RECEIPT.json').write_text(json.dumps(receipt,indent=2,ensure_ascii=False)+'\n')
