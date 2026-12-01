#!/usr/bin/env python3
"""Correct CH4 NPC size by perspective, keeping all accepted room pixels.

Figures are re-registered from the same P71 reference-guided source art at
larger *native* sizes (not a blurred enlargement of P72 cutouts), with floor
soles anchored and prop overlap recomposed. Quiet room sources are P63/P64.
This remains an unselected, review-only scale candidate.
"""

from hashlib import sha256
from importlib.machinery import SourceFileLoader
import json
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont


HERE=Path(__file__).resolve().parent
ART=HERE.parent
sys.dont_write_bytecode=True
p72=SourceFileLoader("ch04_p72_reference_actors",str(ART/"pilot72/build_grounded_npcs.py")).load_module()
p74=SourceFileLoader("ch04_p74_working_plates",str(ART/"pilot74/build_action_backplate_reconciliation.py")).load_module()
p71=p72.p71
p70=p72.p70
SIZE,FOUR=p72.SIZE,p72.FOUR

# Relative actor heights respond to floor-plane depth, not uniform scale:
# foreground carriers, movers and guests are 20-37% taller, the clerk on the
# back mezzanine is only ~15% taller; the seated/cropped van driver is fixed.
# Source crops, palette and identity remain the approved P71 references.
PLACEMENTS=[
    [(152,114,44,80),(248,112,47,81),(74,124,53,74)],
    [(149,131,17,19),(184,110,55,81)],
    [(70,116,54,77),(178,116,55,77)],
    [(95,100,52,75),(123,105,57,73)],
    [(107,115,49,85),(158,115,62,85)],
    [(164,88,36,62)],
]

STEMS=[
    "service_alley_sofa_perspective_scale_v09",
    "service_alley_delivery_perspective_scale_v09",
    "loading_lane_stair_crew_perspective_scale_v09",
    "loading_dock_cake_trolley_perspective_scale_v09",
    "ballroom_organizer_florist_perspective_scale_v09",
    "upper_salvage_clerk_perspective_scale_v09",
]

# Input art is deliberately pinned. A future edit to a previous pilot must
# fail instead of silently producing a different accepted-working comparison.
SOURCE_SHA={
    "ballroom_refguided_quarter.png":"81d934d03a4eb2eaf100dee9b442a9ac277ca3633db1940666fd111a3481f8cb",
    "cake_refguided_quarter.png":"05416ea0362583dfed9b75135fd2e84d4743c893faaf193badc94d115ed3f9cc",
    "clerk_refguided_quarter.png":"fb605173ba0e4d7a796d18750b6c575e709cc9fdc71a1590781a53ffa1e92720",
    "delivery_refguided_quarter.png":"4ca06bc7e7bd44152e8b95dd2f0a5c049218b7b06e60e16975ef7f92a234b941",
    "sofa_refguided_quarter.png":"94d4701911af10f160696ff51cc81cda35480bb7dfe87022453784a4919c3478",
    "stair_refguided_quarter.png":"073fb7b9a67af534107933290145269e5392124313eb1acf84ea6c9762532bb9",
}
PRIOR_SHA=[
    "f9fd6ef485de746fc43115684fc24c265aaa72c962666ff65861c4d8b173ef6f",
    "b4259ef6e9f3d3290c1de238de23bc93799aa6bd7186677bf3c918d874715e5c",
    "6c9af9bf2ab58d26bb39a3766c943cbc612adb4342357c0a5c8e1b8ccd3d72bb",
    "6f8e75797fc45e4d44b79c8c6c246d444f55752b71443c139d3795163ca4514e",
    "ec7b0820dfb9bb013adc6295ff7b4ca0d61057c8ccf7b0d622f5b0f066166d6b",
    "94ea0c04033d6f16b7cb1b9e6fa3e06597d3bb15c8f2da99b08559acd4db12de",
]


def font(size,bold=False):
    path="/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
    return ImageFont.truetype(path,size)


def load_sources():
    sources={}
    for name,file in p71.SOURCE.items():
        source=ART/"pilot71"/"sources"/file
        assert sha256(source.read_bytes()).hexdigest()==SOURCE_SHA[file],source
        with Image.open(source) as im:
            sources[name]=im.convert("RGBA")
    return sources


def relative_feet(sprite,rect):
    """Find the *actual shoe rows*, not the opaque bounding rectangle edge."""
    x,y,w,h=rect
    a=sprite.getchannel("A")
    found=[]
    for low,high in ((0,w//2),(w//2,w)):
        bottom=[]
        for xx in range(low,high):
            ys=[yy for yy in range(h//2,h) if a.getpixel((xx,yy))]
            if ys:bottom.append((xx,max(ys)))
        if not bottom:continue
        maxy=max(yy for _,yy in bottom)
        candidates=[xx for xx,yy in bottom if yy>=maxy-2]
        center=(min(candidates)+max(candidates))//2
        found.append((x+center,y+maxy+1,4))
    return found


def source_actors(scene,sources,base):
    actors=[]
    feet=[]
    for i,((name,crop,original),(x,y,w,h)) in enumerate(zip(p71.CUTS[scene],PLACEMENTS[scene])):
        assert 0<=x and 0<=y and x+w<=SIZE[0] and y+h<=SIZE[1]
        sprite=p71.medium_actor(sources[name],crop,(w,h))
        canvas=Image.new("RGBA",SIZE)
        canvas.alpha_composite(sprite,(x,y))
        actors.append(p70.match_plate_palette(canvas,base))
        if not(scene==1 and i==0):
            feet.extend(relative_feet(sprite,(x,y,w,h)))
    return actors,feet


def contacts(base,scene,feet):
    layer=Image.new("RGBA",SIZE)
    d=ImageDraw.Draw(layer)
    unique=[]
    for x,y,span in feet:
        assert 0<=x<SIZE[0] and 0<=y<SIZE[1],(scene,x,y)
        if any(abs(x-u)<5 and abs(y-v)<3 for u,v in unique):continue
        unique.append((x,y))
        shade=p72.ink(base,x,y,.72)
        d.line([(x-span,y),(x+span,y)],fill=(*shade,255),width=1)
        if y+1<SIZE[1]:
            d.line([(x,y+1),(x+span//2,y+1)],fill=(*p72.ink(base,x,y+1,.84),255),width=1)
    if scene==0:
        # Shared projected couch shadow remains an environmental cue while the
        # taller lifters' planted boots take over the load-bearing read.
        color=p72.ink(base,222,187,.81)
        d.polygon([(197,187),(242,184),(257,186),(251,189),(210,190)],fill=(*color,255))
    if scene==3:
        shade=p72.ink(base,174,179,.82)
        d.line([(151,179),(196,179)],fill=(*shade,255),width=1)
    return layer,unique


def regrip(layer,base,scene):
    d=ImageDraw.Draw(layer)
    palette={c for _,c in base.getcolors(65536)}
    skin=(*p70.nearest_palette((205,157,124),palette),255)
    dark=(*p70.nearest_palette((82,69,56),palette),255)
    metal=(*p70.nearest_palette((75,89,83),palette),255)
    if scene==0:
        d.line([(192,167),(194,165)],fill=dark,width=1)
        d.line([(191,166),(194,164)],fill=skin,width=1)
        d.line([(258,164),(261,161)],fill=skin,width=2)
    elif scene==2:
        d.line([(107,137),(114,144)],fill=metal,width=1)
        d.line([(175,138),(182,145)],fill=metal,width=1)
    elif scene==3:
        d.line([(154,157),(154,163)],fill=metal,width=1)
        d.point((154,157),fill=skin)
    return layer


def build_scene(scene,base,actors,feet):
    layer,sole_points=contacts(base,scene,feet)
    prop=p70.carry_forward_props(scene)
    if scene==0:
        layer.alpha_composite(prop)
        p72.over(layer,actors)
        layer.alpha_composite(p72.depth_slice(prop,[
            [(185,162),(268,162),(268,170),(184,170)],
            [(109,174),(145,174),(145,190),(108,190)],
        ]))
    elif scene==1:
        layer.alpha_composite(prop)
        layer.alpha_composite(p72.window_only(actors[0]))
        layer.alpha_composite(actors[1])
    elif scene==3:
        p72.over(layer,actors)
        layer.alpha_composite(prop)
    else:
        p72.over(layer,actors)
    regrip(layer,base,scene)
    alpha=layer.getchannel("A")
    result=Image.composite(layer.convert("RGB"),base,alpha)
    if scene==5:
        result,alpha=p72.rail_depth(base,result,alpha)
        layer.putalpha(alpha)
    assert set(alpha.get_flattened_data())<={0,255}
    assert Image.composite(layer.convert("RGB"),base,alpha).tobytes()==result.tobytes()
    return result,layer,sole_points


def sheets(rows):
    # Native 1x before/after images are composed side by side so silhouette
    # scale, relative furniture size and floor plane are visible together.
    page=Image.new("RGB",(1315,1000),(16,29,35))
    d=ImageDraw.Draw(page)
    d.text((12,7),"CH4 NPC SCALE / ROOM PERSPECTIVE CORRECTION",font=font(19,True),fill=(242,224,191))
    d.text((12,33),"Pilot 74 smaller people LEFT / perspective-sized native figures RIGHT / same room plates",font=font(12),fill=(186,212,202))
    for i,(name,old,new,base,crop,feet) in enumerate(rows):
        x=10+(i%2)*651
        y=72+(i//2)*305
        d.text((x,y),f"{i+1}. {name}",font=font(13,True),fill=(236,213,168))
        page.paste(old,(x,y+26))
        page.paste(new,(x+319,y+26))
        d.text((x,y+239),"P74 / TOO SMALL",font=font(11),fill=(182,206,201))
        d.text((x+319,y+239),"P75 / DEPTH-CALIBRATED",font=font(11),fill=(236,211,167))
    page.save(HERE/"pilot75_six_npc_perspective_scale_1x_comparison.png",optimize=True)

    details=Image.new("RGB",(1600,1620),(16,29,35))
    dd=ImageDraw.Draw(details)
    dd.text((10,8),"P74 VS P75 / NATIVE PIXEL DETAIL EXACT 4x",font=font(18,True),fill=(242,224,191))
    for i,(name,old,new,base,crop,feet) in enumerate(rows):
        x=10+(i%2)*790
        y=45+(i//2)*510
        cx,cy,cw,ch=crop
        dd.text((x,y),name,font=font(13,True),fill=(236,213,168))
        # One crop per stage; full-size sheet above is the primary size gate.
        cut=new.crop((cx,cy,cx+cw,cy+ch))
        zoom=cut.resize((cw*4,ch*4),Image.Resampling.NEAREST)
        details.paste(zoom,(x,y+26))
        dd.text((x,y+494),"P75 / NEAREST 4x / NO DITHER",font=font(11),fill=(182,206,201))
    details.save(HERE/"pilot75_six_npc_perspective_exact4x_detail.png",optimize=True)


def main():
    sources=load_sources()
    rows=[]
    receipt=[]
    for i,spec in enumerate(p74.STUDIES):
        base=p74.locked(spec["new"],spec["new_sha"],"RGB")
        old=p74.locked("pilot74/"+spec["stem"]+"_1x.png",PRIOR_SHA[i],"RGB")
        actors,feet=source_actors(i,sources,base)
        output,layer,soles=build_scene(i,base,actors,feet)
        assert set(output.get_flattened_data()) <= set(base.get_flattened_data()),spec["name"]
        assert len(output.getcolors(65536))<=(64 if i==4 else 40)
        stem=STEMS[i]
        output.save(HERE/(stem+"_1x.png"),optimize=True)
        layer.save(HERE/(stem+"_rgba.png"),optimize=True)
        four=output.resize(FOUR,Image.Resampling.NEAREST)
        four.save(HERE/(stem+"_exact4x.png"),optimize=True)
        assert four.resize(SIZE,Image.Resampling.NEAREST).tobytes()==output.tobytes()
        rows.append((spec['name'],old,output,base,spec['crop'],soles))
        receipt.append({
            "scene":spec["name"],"latest_quiet_source":spec["new"],"latest_quiet_sha256":spec["new_sha"],
            "previous_action_source":"pilot74/"+spec["stem"]+"_1x.png","previous_action_sha256":PRIOR_SHA[i],
            "placements_xywh":PLACEMENTS[i],"shoe_contacts_xy":soles,
            "result_1x":stem+"_1x.png","result_1x_sha256":sha256((HERE/(stem+"_1x.png")).read_bytes()).hexdigest(),
            "rgba_sha256":sha256((HERE/(stem+"_rgba.png")).read_bytes()).hexdigest(),
            "exact4x_sha256":sha256((HERE/(stem+"_exact4x.png")).read_bytes()).hexdigest(),
            "colors":len(output.getcolors(65536)),"binary_alpha":True,"nearest4x":True,
        })
        print(spec['name'],"actor shoe contacts",soles,"palette",len(output.getcolors(65536)))
    sheets(rows)
    (HERE/"pilot75_perspective_scale_receipt.json").write_text(json.dumps({
        "status":"review-only, not canonical, no final signoff",
        "native_size":list(SIZE),"exact4x_size":list(FOUR),"source_actor_sha256":SOURCE_SHA,
        "scenes":receipt,
    },indent=2)+"\n")
    print("PASS: six 314x206 RGB action renders, source-plate palette, binary alpha, strict 4x")


if __name__=="__main__":
    main()
