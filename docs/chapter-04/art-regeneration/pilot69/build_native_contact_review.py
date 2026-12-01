#!/usr/bin/env python3
"""Pixel-grid contact and cluster studies for Pilot 68 conditional overlays.

No approved plate is rewritten. All edits are conditional foreground details,
with byte-identical approved pixels everywhere outside the new action alpha.
This is not a claim of final hand-authored native pixel artwork.
"""

from hashlib import sha256
from importlib.machinery import SourceFileLoader
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFilter, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
P68 = ART / "pilot68"
SIZE, FOUR = (314, 206), (1256, 824)
sys.dont_write_bytecode = True
previous = SourceFileLoader(
    "pilot67_concepts_for_pilot69", str(ART / "pilot67/build_six_conditional_action_concepts.py")
).load_module()

# Only nonsemantic material interiors are lightly regularized: faces, hands,
# typography, silhouette and meaningful one-pixel props keep their source.
MATERIAL_RECTS = [
    [(157, 131, 266, 165)],  # sofa upholstery; leave carved frame/feet
    [],  # van panel seams/hinges must stay exactly as registered in P68
    [(87, 149, 103, 173), (190, 151, 211, 177)],
    [(108, 141, 128, 163), (165, 139, 183, 160)],
    [(120, 149, 138, 179), (189, 154, 213, 179)],
    [(205, 130, 224, 158)],
]

# Short restrained native contact dabs below shoes and wheels, not a blanket
# drop shadow. All coordinates refer to the native 314x206 scene.
CONTACTS = [
    [(87, 194, 3, 1), (110, 194, 4, 1), (158, 193, 3, 1), (276, 190, 4, 1)],
    [(90, 187, 5, 1), (180, 190, 6, 1), (221, 190, 3, 1), (275, 187, 4, 1)],
    [(88, 188, 4, 1), (109, 184, 3, 1), (188, 186, 3, 1), (217, 189, 3, 1)],
    [(117, 171, 3, 1), (138, 172, 3, 1), (174, 174, 4, 1), (189, 174, 3, 1)],
    [(125, 197, 4, 1), (139, 197, 3, 1), (187, 197, 4, 1), (206, 197, 4, 1)],
    [],
]

ROI = [
    (65, 108, 289, 202), (52, 82, 290, 199),
    (74, 126, 229, 199), (91, 98, 200, 181),
    (106, 116, 240, 204), (193, 104, 239, 191),
]


def native(path):
    with Image.open(path) as im:
        assert im.size == SIZE
        return im.copy()


def nearest_palette_color(base, rgb):
    colors = [color for _, color in base.getcolors(65536)]
    return min(colors, key=lambda c: sum((c[k] - rgb[k]) ** 2 for k in range(3)))


def shaded_ground(base, contacts):
    ground = base.copy()
    mask = Image.new("L", SIZE)
    d = ImageDraw.Draw(ground)
    m = ImageDraw.Draw(mask)
    for cx, cy, rx, ry in contacts:
        under = base.getpixel((cx, cy))
        target = tuple(max(0, int(c * 0.71)) for c in under)
        ink = nearest_palette_color(base, target)
        rect = (cx-rx, cy-ry, cx+rx, cy+ry)
        d.ellipse(rect, fill=ink)
        m.ellipse(rect, fill=255)
    return ground, mask


def simplify_materials(layer, rects, base):
    """One native 3x3 majority pass on selected opaque material interiors."""
    assert layer.mode == "RGBA"
    a = layer.getchannel("A")
    assert set(a.get_flattened_data()) <= {0, 255}
    interior = a.filter(ImageFilter.MinFilter(3))
    rgb = layer.convert("RGB")
    smoothed = rgb.filter(ImageFilter.ModeFilter(3))
    mutable = rgb.copy()
    eligible = Image.new("L", SIZE)
    d = ImageDraw.Draw(eligible)
    for box in rects:
        d.rectangle(box, fill=255)
    allowed = Image.new("L", SIZE)
    allowed.putdata([
        255 if region and opaque else 0
        for region, opaque in zip(eligible.get_flattened_data(), interior.get_flattened_data())
    ])
    mutable.paste(smoothed, (0, 0), allowed)
    base_colors = set(base.get_flattened_data())
    extra = {
        rgb for rgb, opaque in zip(mutable.get_flattened_data(), a.get_flattened_data())
        if opaque and rgb not in base_colors
    }
    remap = {rgb: nearest_palette_color(base, rgb) for rgb in extra}
    if remap:
        mutable.putdata([
            remap.get(rgb, rgb) if opaque else rgb
            for rgb, opaque in zip(mutable.get_flattened_data(), a.get_flattened_data())
        ])
    result = mutable.convert("RGBA")
    result.putalpha(a)
    changed = sum(
        1 for old, new, opaque in zip(rgb.get_flattened_data(), mutable.get_flattened_data(), a.get_flattened_data())
        if opaque and old != new
    )
    return result, changed


def protect_salvage_rail(base, composite, actor_alpha):
    """Reveal the actual approved rail in front of the walking clerk.

    The action remains behind both handrails. Only rail crossing pixels in
    the actor footprint are restored, using the immutable plate itself.
    """
    rail = Image.new("L", SIZE)
    d = ImageDraw.Draw(rail)
    # Mezzanine outer rail with original 1x geometry.
    d.line([(63, 121), (153, 145), (236, 166), (313, 188)], fill=255, width=4)
    # Stair handrail in front of the clerk's right side.
    d.line([(196, 162), (235, 124), (284, 80)], fill=255, width=3)
    restored = Image.new("L", SIZE)
    restored.putdata([
        255 if r and a else 0
        for r, a in zip(rail.get_flattened_data(), actor_alpha.get_flattened_data())
    ])
    final = Image.composite(base, composite, restored)
    return final, restored


def build():
    rows = []
    for index, (label, plate, plate_hash, _, _, stem, _, crop) in enumerate(previous.STUDIES):
        base = previous.load(ART / plate, plate_hash, SIZE)
        old = native(P68 / f"{stem}_isolated_v03_1x.png")
        layer = native(P68 / f"{stem}_isolated_v03_rgba.png")
        assert layer.mode == "RGBA" and old.mode == "RGB"
        assert Image.composite(layer.convert("RGB"), base, layer.getchannel("A")).tobytes() == old.tobytes()

        cleaned, cluster_changes = simplify_materials(layer, MATERIAL_RECTS[index], base)
        ground, ground_alpha = shaded_ground(base, CONTACTS[index])
        output = Image.composite(cleaned.convert("RGB"), ground, cleaned.getchannel("A"))
        action = Image.new("L", SIZE)
        action.putdata([
            255 if a or b else 0
            for a,b in zip(cleaned.getchannel("A").get_flattened_data(), ground_alpha.get_flattened_data())
        ])
        rail_pixels = 0
        if index == 5:
            output, restored = protect_salvage_rail(base, output, cleaned.getchannel("A"))
            rail_pixels = sum(1 for value in restored.get_flattened_data() if value)
            action.putdata([
                0 if restore else alpha
                for restore, alpha in zip(restored.get_flattened_data(), action.get_flattened_data())
            ])

        # Turn the final conditional state into a re-usable exact binary-alpha
        # layer; no hidden opaque generated-room pixels can enter.
        output_layer = output.convert("RGBA")
        output_layer.putalpha(action)
        assert set(action.get_flattened_data()) <= {0,255}
        extra = set(output.get_flattened_data()) - set(base.get_flattened_data())
        assert not extra, (label, extra)
        assert Image.composite(output_layer.convert("RGB"), base, action).tobytes() == output.tobytes()

        # The only changes from the prior action state are tiny material,
        # floor-contact, or explicit rail-occlusion ROIs.
        x0, y0, x1, y1 = ROI[index]
        changes=0
        for y in range(SIZE[1]):
            for x in range(SIZE[0]):
                if action.getpixel((x, y)) == 0:
                    assert output.getpixel((x,y)) == base.getpixel((x,y))
                if output.getpixel((x,y)) != old.getpixel((x,y)):
                    assert x0 <= x < x1 and y0 <= y < y1, (label, x, y)
                    changes += 1
        assert 4 <= changes < 3500, (label, changes)

        name = f"{stem}_native_contacts_v04"
        output_layer.save(HERE / f"{name}_rgba.png", optimize=True)
        output.save(HERE / f"{name}_1x.png", optimize=True)
        four = output.resize(FOUR, Image.Resampling.NEAREST)
        four.save(HERE / f"{name}_exact4x.png", optimize=True)
        assert four.resize(SIZE, Image.Resampling.NEAREST).tobytes() == output.tobytes()
        print(f"{stem}: {changes} net local changes; {cluster_changes} cluster touches, {rail_pixels} rail pixels; {len(output.getcolors(65536))} approved colors")
        rows.append((label, old, output, crop))

    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 13)
    overview = Image.new("RGB", (1970, 516), (15, 30, 35))
    d = ImageDraw.Draw(overview)
    details = Image.new("RGB", (2280, 1600), (15,30,35))
    dd = ImageDraw.Draw(details)
    for i,(label,old,new,crop) in enumerate(rows):
        x,y=8+(i%3)*654,8+(i//3)*251
        d.text((x,y),f"{i+1}. {label}",font=font,fill=(240,230,205))
        overview.paste(old,(x,y+23));overview.paste(new,(x+326,y+23))
        d.text((x,y+233),"P68 TRANSPARENT V03",font=font,fill=(201,210,195))
        d.text((x+326,y+233),"P69 CONTACT V04",font=font,fill=(240,217,164))
        dx,dy=8+(i%2)*1138,8+(i//2)*530
        dd.text((dx,dy),f"{i+1}. {label} / exact 4x",font=font,fill=(240,230,205))
        cx,cy,w,h=crop
        a=old.crop((cx,cy,cx+w,cy+h)).resize((w*4,h*4),Image.Resampling.NEAREST)
        b=new.crop((cx,cy,cx+w,cy+h)).resize((w*4,h*4),Image.Resampling.NEAREST)
        details.paste(a,(dx,dy+26));details.paste(b,(dx+570,dy+26))
        dd.text((dx,dy+491),"P68 V03",font=font,fill=(201,210,195))
        dd.text((dx+570,dy+491),"P69 V04",font=font,fill=(240,217,164))
    overview.save(HERE / "pilot69_six_native_contacts_1x_review.png", optimize=True)
    details.save(HERE / "pilot69_six_native_contacts_exact4x_review.png", optimize=True)


if __name__ == "__main__":
    build()
