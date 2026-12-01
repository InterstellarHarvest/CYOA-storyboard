#!/usr/bin/env python3
"""Bound six art-direction action concepts to immutable approved 1× plates.

These are *coarse action-mask previews*, NOT final actor matte extraction.
Outside each explicit mask, the source-approved background is byte-identical.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

from build_six_conditional_action_concepts import ART, HERE, SIZE, FOUR, STUDIES


# Region bounding polygons deliberately exclude architecture signage and
# unrelated props; still need manual sprite-edge alpha extraction later.
MASKS = [
    [
        [(75,175),(84,143),(101,130),(127,131),(140,119),(155,111),(181,108),(218,107),(257,120),(268,138),(269,174),(248,186),(83,188)],
    ],
    [
        [(51,89),(89,81),(133,82),(171,96),(174,115),(196,108),(217,109),(231,142),(279,142),(285,184),(54,186)],
    ],
    [
        [(72,173),(77,143),(90,124),(108,128),(120,145),(124,182),(80,187)],
        [(176,149),(188,131),(202,128),(219,142),(229,178),(212,185),(177,184)],
    ],
    [
        [(75,110),(84,91),(102,95),(112,119),(112,153),(85,158)],
        [(123,134),(131,107),(148,89),(168,93),(179,111),(188,151),(176,167),(126,166)],
    ],
    [
        [(108,134),(113,106),(131,96),(149,109),(156,147),(154,205),(108,205)],
        [(162,121),(177,96),(198,100),(224,120),(234,205),(172,205)],
    ],
    [
        [(180,108),(192,93),(213,94),(232,109),(246,139),(251,175),(235,192),(199,190),(184,160)],
    ],
]


def native(path):
    with Image.open(path) as im:
        assert im.mode == "RGB" and im.size == SIZE, path
        return im.copy()


def recolor_to_approved_palette(image, base):
    colors = [rgb for _, rgb in base.getcolors(65536)]
    lut = {}
    for rgb in image.get_flattened_data():
        if rgb not in lut:
            lut[rgb] = min(colors, key=lambda c: sum((c[k]-rgb[k])**2 for k in range(3)))
    out = Image.new("RGB", SIZE)
    out.putdata([lut[p] for p in image.get_flattened_data()])
    assert set(out.get_flattened_data()) <= set(colors)
    return out


def build():
    rows = []
    for i, (name, old_rel, _, _, _, stem, max_colors, _) in enumerate(STUDIES):
        old = native(ART / old_rel)
        concept = native(HERE / f"{stem}_1x.png")
        mapped = recolor_to_approved_palette(concept, old)
        mask = Image.new("L", SIZE)
        d = ImageDraw.Draw(mask)
        for poly in MASKS[i]:
            d.polygon(poly, fill=255)
        output = Image.composite(mapped, old, mask)
        alpha_out = mapped.convert("RGBA")
        alpha_out.putalpha(mask)
        alpha_out.save(HERE / f"{stem}_coarse_action_mask_v02_rgba.png", optimize=True)
        assert output.size == SIZE and output.mode == "RGB"
        assert set(output.get_flattened_data()) <= set(old.get_flattened_data())
        # Every unchanged pixel is byte-for-byte approved source. A full
        # scene redraw can NEVER silently enter the registered candidate.
        changed=0
        for y in range(206):
            for x in range(314):
                if mask.getpixel((x,y)) == 0:
                    assert output.getpixel((x,y)) == old.getpixel((x,y))
                elif output.getpixel((x,y)) != old.getpixel((x,y)):
                    changed+=1
        assert 150 <= changed < 23000, (name,changed)
        stem2=f"{stem}_registered_v02"
        output.save(HERE/f"{stem2}_1x.png", optimize=True)
        four=output.resize(FOUR,Image.Resampling.NEAREST)
        four.save(HERE/f"{stem2}_exact4x.png", optimize=True)
        assert four.resize(SIZE,Image.Resampling.NEAREST).tobytes()==output.tobytes()
        print(f"{stem2}: {changed} changed pixels within action alpha; {len(output.getcolors(65536))} approved colors; exact4x")
        rows.append((name,old,output))
    tw,th=648,247
    panel=Image.new("RGB",(tw*3+18,th*2+18),(16,29,34))
    d=ImageDraw.Draw(panel)
    font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",13)
    for i,(name,old,candidate) in enumerate(rows):
        x,y=10+(i%3)*tw,9+(i//3)*th
        d.text((x,y),f"{i+1}. {name}",font=font,fill=(238,232,220))
        panel.paste(old,(x,y+24))
        panel.paste(candidate,(x+321,y+24))
    panel.save(HERE/"pilot67_six_registered_1x_approved_vs_action_review.png")

    cw,ch=1128,520
    detail=Image.new("RGB",(cw*2+16,ch*3+10),(16,29,34))
    dd=ImageDraw.Draw(detail)
    ff=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",17)
    for i,(name,old,candidate) in enumerate(rows):
        x,y=9+(i%2)*cw,8+(i//2)*ch
        dd.text((x,y),f"{i+1}. {name} / native nearest 4x",font=ff,fill=(238,232,220))
        ox,oy,w,h=STUDIES[i][7]
        rect=(ox,oy,ox+w,oy+h)
        a=old.crop(rect).resize((w*4,h*4),Image.Resampling.NEAREST)
        b=candidate.crop(rect).resize((w*4,h*4),Image.Resampling.NEAREST)
        detail.paste(a,(x,y+30));detail.paste(b,(x+570,y+30))
        dd.text((x,y+488),"APPROVED EMPTY",font=ff,fill=(207,209,193))
        dd.text((x+570,y+488),"REGISTERED ACTION V02",font=ff,fill=(220,214,175))
    detail.save(HERE/"pilot67_six_registered_exact4x_action_detail_review.png")


if __name__=="__main__":
    build()
