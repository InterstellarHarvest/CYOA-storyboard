#!/usr/bin/env python3
"""Ground Pilot 71's approved-reference NPCs in their actual room geometry.

This is a staging/occlusion pass, not another character-density redesign:
the source figure crops, actor palettes, quiet backplates and retained props
remain the same.  It replaces P70's detached generic ground strokes with
foot-specific contacts and orders objects in the correct depth layer.
"""

from hashlib import sha256
from importlib.machinery import SourceFileLoader
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
sys.dont_write_bytecode = True
p71 = SourceFileLoader("ch04_p71_npc_sources", str(ART / "pilot71/build_approved_reference_npcs.py")).load_module()
p70 = p71.prior
SIZE, FOUR = p71.SIZE, p71.FOUR

# Only position and scene geometry change.  The designs and original reference-
# guided cutouts are reused unchanged in texture/detail and native dimensions.
PLACEMENTS = [
    [(157, 130, 35, 64), (252, 128, 39, 65), (80, 140, 42, 56)],
    [(149, 131, 17, 19), (190, 125, 45, 66)],
    [(77, 136, 40, 56), (184, 136, 43, 56)],
    [(102, 119, 39, 55), (128, 125, 41, 52)],
    [(113, 137, 37, 63), (165, 137, 48, 63)],
    [(166, 96, 31, 54)],
]

STEMS = [
    "service_alley_sofa_grounded_v07",
    "service_alley_delivery_grounded_v07",
    "loading_lane_stair_crew_grounded_v07",
    "loading_dock_cake_trolley_grounded_v07",
    "ballroom_organizer_florist_grounded_v07",
    "upper_salvage_clerk_grounded_v07",
]

# (x, y directly beneath a shoe or wheel, half-width).  Each pair is on its
# OWN local plane: a pushed cart in the alley, pavement beside the truck,
# sidewalk/road at the stair van, dock tiles, carpet and salvage mezzanine.
# These are measured from the last actual opaque shoe row of each P71 figure.
FEET = [
    [(165, 191, 3), (181, 193, 4), (258, 192, 4), (282, 190, 4),
     (103, 194, 3), (115, 192, 3), (136, 193, 3)],
    [(194, 189, 3), (211, 189, 4), (245, 198, 4), (284, 198, 4)],
    [(84, 191, 4), (106, 191, 4), (198, 191, 4), (221, 191, 4)],
    [(110, 173, 3), (128, 172, 3), (136, 175, 3), (164, 175, 3),
     (161, 179, 3), (189, 179, 3)],
    [(118, 199, 3), (133, 198, 3), (171, 199, 3), (190, 198, 4)],
    [(174, 149, 3), (189, 150, 3)],
]


def ink(base, x, y, ratio=0.72):
    """Floor-matched ink from the existing approved plate palette only."""
    palette = {rgb for _, rgb in base.getcolors(65536)}
    old = base.getpixel((x, y))
    return p70.nearest_palette(tuple(round(channel * ratio) for channel in old), palette)


def contacts(base, scene):
    ground = Image.new("RGBA", SIZE)
    draw = ImageDraw.Draw(ground)
    for x, y, reach in FEET[scene]:
        # A solid, restrained one-pixel contact (not a cast-shadow sticker).
        shade = ink(base, x, y)
        draw.line([(x-reach, y), (x+reach, y)], fill=(*shade, 255), width=1)
        # A short one-pixel return confirms the weight of the planted shoe.
        if y + 1 < SIZE[1]:
            edge = ink(base, x, y+1, .84)
            draw.line([(x, y+1), (x+reach//2, y+1)], fill=(*edge, 255), width=1)

    if scene == 0:
        # The carried sofa casts a directional shape on the alley paving.  It
        # is above the pavement intentionally, but not weightless.
        d = ink(base, 222, 187, .81)
        draw.polygon([(197, 187), (242, 184), (257, 186), (251, 189),
                      (210, 190)], fill=(*d, 255))
    elif scene == 3:
        # Wheelset and trolley bed are loaded; the contact is under the wheels,
        # not an unrelated line two pixels below the movers.
        d = ink(base, 174, 179, .82)
        draw.line([(151, 179), (196, 179)], fill=(*d, 255), width=1)

    return ground


def source_people(scene, sources, base):
    actors = []
    for (name, crop, original), (x, y, w, h) in zip(p71.CUTS[scene], PLACEMENTS[scene]):
        assert (w, h) == original[2:]  # no actor silhouette/detail scaling
        assert 0 <= x < SIZE[0] and 0 <= y < SIZE[1] and x+w <= SIZE[0] and y+h <= SIZE[1]
        sprite = p71.medium_actor(sources[name], crop, (w, h))
        canvas = Image.new("RGBA", SIZE)
        canvas.alpha_composite(sprite, (x, y))
        actors.append(p70.match_plate_palette(canvas, base))
    return actors


def over(base_layer, layers):
    for layer in layers:
        base_layer.alpha_composite(layer)
    return base_layer


def depth_slice(prop, polygons):
    """Retain only genuine near-side prop pixels, never a rectangular erase."""
    region = Image.new("L", SIZE)
    painter = ImageDraw.Draw(region)
    for points in polygons:
        painter.polygon(points, fill=255)
    occluded = prop.copy()
    prop_alpha = prop.getchannel("A")
    prop_alpha.putdata([
        255 if a and m else 0
        for a,m in zip(prop_alpha.get_flattened_data(),region.get_flattened_data())
    ])
    occluded.putalpha(prop_alpha)
    return occluded


def window_only(actor):
    """Driver sits *inside* the van window; the truck cab owns its trim."""
    mask = Image.new("L", SIZE)
    ImageDraw.Draw(mask).polygon(
        [(149, 131), (161, 131), (162, 143), (156, 146), (150, 143)],
        fill=255,
    )
    alpha = actor.getchannel("A")
    alpha.putdata([255 if a and b else 0 for a,b in zip(alpha.get_flattened_data(), mask.get_flattened_data())])
    result = actor.copy()
    result.putalpha(alpha)
    return result


def palette_grips(layer, base, scene):
    """Subpixel-scale contact cues: hands touch LOAD, not empty air."""
    d = ImageDraw.Draw(layer)
    palette = {c for _, c in base.getcolors(65536)}
    skin = (*p70.nearest_palette((205, 157, 124), palette), 255)
    shadow = (*p70.nearest_palette((82, 69, 56), palette), 255)
    metal = (*p70.nearest_palette((75, 89, 83), palette), 255)
    if scene == 0:
        # The two carriers' palms wrap the sofa lower front and right leg.
        d.line([(190, 171), (192, 170), (193, 169)], fill=shadow, width=1)
        d.line([(190, 169), (191, 168)], fill=skin, width=1)
        d.line([(260, 168), (261, 166)], fill=skin, width=2)
    elif scene == 2:
        # Workmen grasp the *existing* staircase cart/lip on both sides.
        d.line([(108, 151), (112, 155)], fill=metal, width=1)
        d.line([(181, 150), (186, 153)], fill=metal, width=1)
    elif scene == 3:
        # The cake carrier's hand goes around the trolley pushbar.
        d.line([(155, 157), (154, 161)], fill=metal, width=1)
        d.line([(153, 160), (154, 160)], fill=skin, width=1)
    return layer


def build_layer(scene, base, actors):
    layer = contacts(base, scene)
    prop = p70.carry_forward_props(scene)
    if scene == 0:
        # The carriers' heads and grasping hands must stay visible.  Only the
        # LOWER cushion rail and front face of the supplies trolley are nearer
        # than their bodies.  Putting the whole couch in front decapitates the
        # lifters, a failure explicitly prevented by this selective mask.
        layer.alpha_composite(prop)
        over(layer, actors)
        layer.alpha_composite(depth_slice(prop, [
            [(185, 162),(268,162),(268,170),(184,170)],
            [(109, 174),(145,174),(145,190),(108,190)],
        ]))
    elif scene == 1:
        # The driver is clipped into the glass, while the florist is in front
        # of the box van and handling the crate in the open alley.
        layer.alpha_composite(prop)
        layer.alpha_composite(window_only(actors[0]))
        layer.alpha_composite(actors[1])
    elif scene == 3:
        # Trolley and three-tier cake occupy the foreground of the mover's arm.
        over(layer, actors)
        layer.alpha_composite(prop)
    else:
        over(layer, actors)
    palette_grips(layer, base, scene)
    return layer


def rail_depth(base, output, alpha):
    """Preserve the original front handrail and stair-facing side rail."""
    return p70.restore_salvage_rails(base, output, alpha)


def label_font(size=12):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", size)


def review_sheets(rows):
    sheet = Image.new("RGB", (1293, 758), (15, 29, 35))
    d = ImageDraw.Draw(sheet)
    for i, (title, old, revised, _, _) in enumerate(rows):
        x, y = 10+(i%2)*644, 7+(i//2)*251
        d.text((x, y), f"{i+1}. {title}", font=label_font(12), fill=(240,225,197))
        sheet.paste(old, (x,y+21))
        sheet.paste(revised, (x+319,y+21))
        d.text((x,y+231), "P71 / CUTOUT STAGING", font=label_font(10), fill=(187,207,203))
        d.text((x+319,y+231), "P72 / CONTACT + DEPTH", font=label_font(10), fill=(242,214,157))
    sheet.save(HERE / "pilot72_six_grounded_1x_comparison.png", optimize=True)

    # Native-pixel ×4 crops, for honest review of feet, rails and prop seams.
    details = Image.new("RGB", (2296, 1615), (15,29,35))
    dd = ImageDraw.Draw(details)
    for i,(title,old,revised,_,crop) in enumerate(rows):
        x,y = 8+(i%2)*1144,8+(i//2)*536
        dd.text((x,y),f"{i+1}. {title} / nearest-neighbor 4x",font=label_font(15),fill=(240,225,197))
        cx,cy,cw,ch=crop
        a=old.crop((cx,cy,cx+cw,cy+ch)).resize((cw*4,ch*4),Image.Resampling.NEAREST)
        b=revised.crop((cx,cy,cx+cw,cy+ch)).resize((cw*4,ch*4),Image.Resampling.NEAREST)
        details.paste(a,(x,y+28))
        details.paste(b,(x+570,y+28))
        dd.text((x,y+496),"P71 / CHARACTER ONLY",font=label_font(11),fill=(187,207,203))
        dd.text((x+570,y+496),"P72 / GROUNDED IN SCENE",font=label_font(11),fill=(242,214,157))
    details.save(HERE / "pilot72_six_grounded_exact4x_comparison.png", optimize=True)


def main():
    sources = {}
    for name, path in p71.SOURCE.items():
        with Image.open(ART / "pilot71" / "sources" / path) as src:
            sources[name] = src.convert("RGBA")
    rows = []
    for idx, (title, relpath, digest, _, _, _, _, crop) in enumerate(p70.concepts.STUDIES):
        plate_path = ART / relpath
        original_bytes_hash = sha256(plate_path.read_bytes()).hexdigest()
        assert original_bytes_hash == digest, relpath
        base = p70.concepts.load(plate_path, digest, SIZE)
        with Image.open(ART / "pilot71" / (p71.STEMS[idx] + "_1x.png")) as old:
            before = old.convert("RGB")
        layer = build_layer(idx, base, source_people(idx, sources, base))
        alpha = layer.getchannel("A")
        assert set(alpha.get_flattened_data()) <= {0,255}
        result = Image.composite(layer.convert("RGB"), base, alpha)
        if idx == 5:
            result, alpha = rail_depth(base, result, alpha)
            layer.putalpha(alpha)
        assert Image.composite(layer.convert("RGB"), base, alpha).tobytes() == result.tobytes(), title
        assert all(p == b for p,b,a in zip(result.get_flattened_data(),base.get_flattened_data(),alpha.get_flattened_data()) if not a), title
        assert set(result.get_flattened_data()) <= set(base.get_flattened_data()), title
        assert len(result.getcolors(65536)) <= (64 if idx==4 else 40), title
        assert sha256(plate_path.read_bytes()).hexdigest() == digest, title
        stem = STEMS[idx]
        layer.save(HERE / f"{stem}_rgba.png", optimize=True)
        result.save(HERE / f"{stem}_1x.png", optimize=True)
        result.resize(FOUR, Image.Resampling.NEAREST).save(HERE / f"{stem}_exact4x.png", optimize=True)
        assert result.resize(FOUR,Image.Resampling.NEAREST).resize(SIZE,Image.Resampling.NEAREST).tobytes()==result.tobytes()
        print(f"{idx+1}. {title}: {len(result.getcolors(65536))} approved colors, "
              f"{sum(bool(x) for x in alpha.get_flattened_data())} opaque action pixels; "
              "approved plate SHA and exact4x verified")
        rows.append((title,before,result,base,crop))
    review_sheets(rows)


if __name__ == "__main__":
    main()
