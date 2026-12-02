#!/usr/bin/env python3
"""Local material restraint of the exact selected Ch4 Boiler compositions.

Preserves all selected artwork inputs byte-for-byte, uses only their original
colors, retains all main silhouette geometry and existing narrative staging.
This is an unselected style-alignment candidate, not a silent replacement.
"""

import hashlib
from collections import Counter
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SEL = ROOT / "assets/selected/art/scenes/grand_bellevue"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (16, 34, 42), (238, 231, 219), (218, 179, 122), (155, 202, 190)
HASH = {
    "boiler_access": "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f",
    "boiler_room": "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c",
}


def rgb(path):
    with Image.open(path) as f:
        out = f.convert("RGB")
    assert out.size == SIZE
    return out


def source(name):
    path = SEL / (name + ".png")
    assert hashlib.sha256(path.read_bytes()).hexdigest() == HASH[name]
    return rgb(path)


def nearest(palette, target):
    return min(palette, key=lambda c: sum((c[i] - target[i])**2 for i in range(3)))


def diff(a, b):
    return sum(p != q for p, q in zip(a.get_flattened_data(), b.get_flattened_data()))


def exact4(im, path):
    im.resize(ZOOM, Image.Resampling.NEAREST).save(path)
    with Image.open(path) as check:
        assert check.convert("RGB").resize(SIZE, Image.Resampling.NEAREST).tobytes() == im.tobytes()


def label(d, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(xy, words, font=font, fill=color)


def material_nearby(src, x, y, predicate):
    return [src[x+dx,y+dy] for dx,dy in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,-1),(-1,1),(1,1))
            if predicate(src[x+dx,y+dy])]


def access():
    base = source("boiler_access")
    palette = set(base.get_flattened_data())
    out = base.copy()
    src, dst = base.load(), out.load()
    done = Counter()

    # Quiet fine plaster texture inside the established tan wall, leaving
    # the grille, towel hooks, wiring and every doorway/porter boundary.
    def wall(c):
        r,g,b = c
        return 115 <= r <= 230 and 105 <= g <= 218 and 80 <= b <= 185 and abs((r-g)-13) < 28
    for y in range(32, 154):
        for x in range(110, 183):
            v = src[x,y]
            if not wall(v):
                continue
            ns = material_nearby(src,x,y,wall)
            if len(ns) >= 6:
                common,n = Counter(ns).most_common(1)[0]
                if n >= 4 and common != v and sum((common[i]-v[i])**2 for i in range(3)) < 2100:
                    dst[x,y] = common
                    done["plaster near-tone clusters"] += 1

    # Keep the original yellow aisle boundary and boiler shell silhouette;
    # only remove small floor grayscale specks when four nearby tiles agree.
    def floor(c):
        r,g,b = c
        return 65 <= r <= 171 and abs(r-g) < 21 and abs(g-b) < 24
    for y in range(160, 204):
        for x in range(101, 296):
            v = src[x,y]
            if not floor(v):
                continue
            ns = material_nearby(src,x,y,floor)
            if len(ns) >= 7:
                common,n = Counter(ns).most_common(1)[0]
                if n >= 4 and common != v and sum((common[i]-v[i])**2 for i in range(3)) < 2300:
                    dst[x,y] = common
                    done["floor near-tone specks"] += 1

    changes = diff(base,out)
    assert 50 <= changes <= 1700, (changes,done)
    assert set(out.get_flattened_data()) <= palette
    out.save(HERE / "boiler_access_material_restraint_v01_1x.png")
    exact4(out, HERE / "boiler_access_material_restraint_v01_exact4x.png")
    print("access",changes,dict(done))
    return base,out,done


def room():
    base = source("boiler_room")
    palette = set(base.get_flattened_data())
    out = base.copy()
    src,dst = base.load(),out.load()
    done = Counter()

    # Keep original pressure gauge, text plaques, engineer, grille framing,
    # big wheel and chain. Only merge near-tone plaster patches around them.
    def plaster(c):
        r,g,b=c
        return 147 <= r <= 245 and 118 <= g <= 222 and 82 <= b <= 187 and r-g >= 10 and g-b >= 10
    for y in range(20, 114):
        for x in range(86, 174):
            if (86 <= x <= 162 and 64 <= y <= 96) or (125 <= x <= 171 and 29 <= y <= 55):
                continue  # preserve both text plaques and wall ventilation
            v=src[x,y]
            if not plaster(v):
                continue
            ns=material_nearby(src,x,y,plaster)
            if len(ns) >= 6:
                common,n=Counter(ns).most_common(1)[0]
                if n>=4 and common!=v and sum((v[i]-common[i])**2 for i in range(3))<3600:
                    dst[x,y]=common
                    done["plaster material clusters"]+=1

    # Gate lattice remains exactly in place. Reduce only tiny bright
    # brass-tone sparkles *between* structural bars in the lower grille.
    mids = [nearest(palette,c) for c in ((139,96,49),(169,139,108),(178,126,56))]
    for y in range(123,161):
        for x in range(185,227):
            r,g,b=src[x,y]
            if r>205 and g>151 and r-g>21:
                adjacent=[src[x+dx,y+dy] for dx,dy in ((-1,0),(1,0),(0,-1),(0,1))]
                bright=sum(c[0]>205 and c[1]>151 and c[0]-c[1]>21 for c in adjacent)
                if bright <= 1:
                    chosen=nearest(mids,src[x,y])
                    if chosen!=src[x,y]:
                        dst[x,y]=chosen
                        done["isolated grille glints"]+=1

    # Subdue scattered warm floor flashes while retaining the larger
    # lamp reflections and dark floor-joint/central drainage trajectories.
    def warm(c):
        r,g,b=c
        return r>153 and r-g>19 and g-b>12
    neutral=[nearest(palette,c) for c in ((124,117,110),(131,129,125),(140,129,120),(129,123,113))]
    reflected_gold=nearest(palette,(169,139,108))
    for y in range(155,204):
        for x in range(116,308):
            v=src[x,y]
            if not warm(v):
                continue
            # Existing floor lamp streaks remain in place, but their
            # overbright multicolor facets coalesce into one restrained
            # warm reflection shade, like the calmer Ch2 floor clusters.
            if v[0]>190 and v[1]>143:
                if reflected_gold!=v:
                    dst[x,y]=reflected_gold
                    done["excess lamp-reflection facets"]+=1
                continue
            ns=[src[x+dx,y+dy] for dx,dy in ((-1,0),(1,0),(0,-1),(0,1),(-1,-1),(1,-1),(-1,1),(1,1))]
            if sum(warm(c) for c in ns)<=2:
                chosen=nearest(neutral,v)
                if chosen!=v:
                    dst[x,y]=chosen
                    done["isolated floor glints"]+=1

    changes=diff(base,out)
    assert 75 <= changes <= 1800, (changes,done)
    assert set(out.get_flattened_data()) <= palette
    out.save(HERE / "boiler_room_material_restraint_v01_1x.png")
    exact4(out, HERE / "boiler_room_material_restraint_v01_exact4x.png")
    print("room",changes,dict(done))
    return base,out,done


def sheets(access_pair,room_pair):
    ab,ap,_=access_pair
    rb,rp,_=room_pair
    ch2,ch5=rgb(CH2),rgb(CH5)
    board=Image.new("RGB",(1430,815),BG)
    d=ImageDraw.Draw(board)
    label(d,(24,17),"CH4 / SELECTED BOILER MATERIAL RESTRAINT",25)
    label(d,(24,56),"No new scene design; controlled 1x material cleanup from exact approved source bytes",16,MINT)
    rows=[[("ACCESS / SELECTED",ab),("ACCESS / LESS NOISE",ap),("ROOM / SELECTED",rb),("ROOM / LESS NOISE",rp)],
          [("CH2 / SELECTED",ch2),("CH5 B10 / APPROVED",ch5),("ACCESS / LESS NOISE",ap),("ROOM / LESS NOISE",rp)]]
    for ri,row in enumerate(rows):
        y=155+ri*309
        for j,(head,img) in enumerate(row):
            x=26+j*350
            label(d,(x,y-34),head,14,GOLD)
            board.paste(img,(x,y))
    label(d,(26,752),"Brightness and palette are not globally changed; selected masters remain untouched.",16,MINT)
    label(d,(26,787),"UNSELECTED texture-restraint tests. Keep approved gauge, Lot 31, actor and room geometry.",16,GOLD)
    board.save(HERE/"boiler_pair_material_restraint_ch2_ch5_1x_comparison.png")

    for name,orig,clean in (("boiler_access",ab,ap),("boiler_room",rb,rp)):
        zoom=Image.new("RGB",(1650,1030),BG)
        z=ImageDraw.Draw(zoom)
        label(z,(24,17),name.upper().replace("_"," ")+" / MATERIAL RESTRAINT v01",24)
        label(z,(24,54),"Selected composition / native 314x206 + nearest 4x",16,MINT)
        zoom.paste(clean.resize(ZOOM,Image.Resampling.NEAREST),(24,103))
        label(z,(1300,106),"LESS NOISE / 1x",17,MINT)
        zoom.paste(clean,(1300,145))
        label(z,(1300,414),"SELECTED / 1x",17,GOLD)
        zoom.paste(orig,(1300,453))
        label(z,(24,967),"UNSELECTED native texture review, not a selected-art modification.",16,GOLD)
        zoom.save(HERE/f"{name}_material_restraint_v01_1x_exact4x_review.png")


if __name__ == "__main__":
    a=access()
    b=room()
    sheets(a,b)
