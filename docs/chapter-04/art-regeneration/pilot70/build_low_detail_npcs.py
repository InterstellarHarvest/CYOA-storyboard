#!/usr/bin/env python3
"""Build six truly new, deliberately low-detail conditional NPC states.

The six source sprite sheets were newly generated for this pass, then saved at
one-quarter source size under sources/. No NPC pixels are copied from P68/P69.
Approved quiet plates are loaded with SHA checks and never altered on disk.

The native art is 314x206, overlays have exact 0/255 alpha and use only colors
from their approved plates; enlargements are strict nearest-neighbour 4x.
"""

from hashlib import sha256
from importlib.machinery import SourceFileLoader
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
sys.dont_write_bytecode = True
concepts = SourceFileLoader(
    "ch04_pilot67_specs_for_low_detail", str(ART / "pilot67/build_six_conditional_action_concepts.py")
).load_module()

SIZE = (314, 206)
FOUR = (1256, 824)

# Crop coordinates are on the *quartered* image-generation source sheets;
# each piece is intentionally placed at a small, fixed native-pixel size.
# Format: source name, crop, native destination (x,y,w,h).
PARTS = [
    [
        ("sofa", (13, 16, 66, 171), (157, 130, 30, 64)),
        ("sofa", (269, 16, 335, 171), (254, 130, 34, 64)),
        ("sofa", (348, 16, 433, 172), (83, 144, 35, 52)),
    ],
    [
        ("delivery", (286, 30, 401, 175), (189, 127, 44, 62)),
    ],
    [
        ("stair_workers", (52, 60, 125, 210), (77, 139, 39, 52)),
        ("stair_workers", (361, 112, 439, 222), (185, 146, 39, 48)),
    ],
    [
        ("cake", (6, 68, 124, 209), (104, 118, 39, 56)),
        ("cake", (112, 82, 210, 210), (134, 125, 38, 51)),
    ],
    [
        ("ballroom", (53, 7, 159, 251), (110, 137, 36, 62)),
        ("ballroom", (196, 14, 359, 251), (170, 137, 46, 62)),
    ],
    [
        ("clerk", (62, 20, 221, 307), (196, 132, 30, 53)),
    ],
]

SOURCES = {
    "sofa": "sofa_source_quarter.png",
    "delivery": "delivery_source_quarter.png",
    "stair_workers": "stair_workers_source_quarter.png",
    "cake": "cake_source_quarter.png",
    "ballroom": "ballroom_source_quarter.png",
    "clerk": "clerk_source_quarter.png",
}

NAMES = [
    "service_alley_sofa_lowdetail_v05",
    "service_alley_delivery_lowdetail_v05",
    "loading_lane_stair_crew_lowdetail_v05",
    "loading_dock_cake_trolley_lowdetail_v05",
    "ballroom_organizer_florist_lowdetail_v05",
    "upper_salvage_clerk_lowdetail_v05",
]

# A few restrained floor-contact pixels; these are native pixel blocks, not
# cast-soft shadows. There is no generated environmental backplate.
CONTACTS = [
    [(87, 193, 5), (141, 195, 5), (168, 195, 4), (276, 195, 4)],
    [(84, 190, 5), (174, 191, 5), (210, 189, 4), (270, 191, 4)],
    [(96, 190, 4), (207, 193, 4)],
    [(122, 174, 3), (150, 175, 3), (175, 176, 5)],
    [(128, 199, 4), (190, 199, 4)],
    [(212, 184, 3)],
]

# Retain ONLY the existing large props from P69. The masks deliberately
# omit NPC bodies; every human-shaped sprite above is newly authored in P70.
# These are conditional foreground pixels, never changes to the quiet plates.
PROP_REGIONS = [
    [("poly", [(184, 144), (190, 131), (206, 122), (247, 122), (261, 129),
                (269, 143), (268, 158), (261, 170), (193, 170), (183, 159)]),
     ("rect", (107, 164, 146, 192))],
    [("rect", (54, 121, 188, 195)), ("rect", (233, 164, 293, 197))],
    [],
    [("rect", (151, 114, 196, 179))],
    [],
    [],
]


def read_source(name):
    with Image.open(HERE / "sources" / SOURCES[name]) as image:
        return image.convert("RGBA")


def isolate_part(source, box, destination):
    piece = source.crop(box)
    # Hard binary alpha makes the smallest sprites clean, and rejects the
    # faint generator glow, halos, and partial transparency entirely.
    a = piece.getchannel("A").point(lambda v: 255 if v >= 210 else 0)
    piece.putalpha(a)
    piece = piece.resize((destination[2], destination[3]), Image.Resampling.NEAREST)
    # Limit the ENTIRE actor (skin, hair, jacket, trousers, props) to no more
    # than nine flat native colors before the scene-palette mapping. Never
    # dither: scattered pixels are precisely what this replacement avoids.
    hard_alpha = piece.getchannel("A")
    limited = piece.convert("RGB").quantize(
        colors=9, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
    ).convert("RGBA")
    limited.putalpha(hard_alpha)
    assert len({c for c,a in zip(limited.convert("RGB").get_flattened_data(), hard_alpha.get_flattened_data()) if a}) <= 9
    return limited


def nearest_palette(c, palette):
    return min(palette, key=lambda color: sum((color[i] - c[i]) ** 2 for i in range(3)))


def match_plate_palette(layer, plate):
    palette = {rgb for _, rgb in plate.getcolors(65536)}
    assert len(palette) <= 64
    rgb = layer.convert("RGB")
    source_colors = {c for c, a in zip(rgb.get_flattened_data(), layer.getchannel("A").get_flattened_data()) if a}
    lut = {c: nearest_palette(c, palette) for c in source_colors}
    out = Image.new("RGBA", SIZE)
    out.putdata([
        (*lut[c], 255) if a else (0, 0, 0, 0)
        for c, a in zip(rgb.get_flattened_data(), layer.getchannel("A").get_flattened_data())
    ])
    return out


def carry_forward_props(idx):
    prop_layer = Image.new("RGBA", SIZE)
    if not PROP_REGIONS[idx]:
        return prop_layer
    source_path = ART / "pilot69" / (concepts.STUDIES[idx][5] + "_native_contacts_v04_rgba.png")
    with Image.open(source_path) as image:
        source = image.convert("RGBA")
    assert source.size == SIZE
    region = Image.new("L", SIZE)
    d = ImageDraw.Draw(region)
    for typ, shape in PROP_REGIONS[idx]:
        if typ == "poly":
            d.polygon(shape, fill=255)
        else:
            d.rectangle(shape, fill=255)
    alpha = Image.new("L", SIZE)
    alpha.putdata([
        255 if m and a else 0
        for m,a in zip(region.get_flattened_data(), source.getchannel("A").get_flattened_data())
    ])
    source.putalpha(alpha)
    return source


def add_contacts(layer, base, points):
    # Contacts are composited *behind* the clean sprite, and colored with a
    # dark ink color that already exists in the accepted scene palette.
    palette = {c for _, c in base.getcolors(65536)}
    ground = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(ground)
    for x, y, span in points:
        underneath = base.getpixel((x, y))
        shadow = nearest_palette(tuple(int(v * .58) for v in underneath), palette)
        d.rectangle((x - span, y, x + span, y), fill=(*shadow, 255))
    ground.alpha_composite(layer)
    return ground


def restore_salvage_rails(base, candidate, action):
    # The clerk passes *behind* the original room's front rail, not over it.
    rail = Image.new("L", SIZE)
    d = ImageDraw.Draw(rail)
    d.line([(63, 121), (153, 145), (236, 166), (313, 188)], fill=255, width=4)
    d.line([(196, 162), (235, 124), (284, 80)], fill=255, width=3)
    mask = Image.new("L", SIZE)
    mask.putdata([255 if a and r else 0 for a, r in zip(action.get_flattened_data(), rail.get_flattened_data())])
    candidate = Image.composite(base, candidate, mask)
    action.putdata([0 if r else a for a, r in zip(action.get_flattened_data(), mask.get_flattened_data())])
    return candidate, action


def font(size):
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", size)


def main():
    all_sources = {key: read_source(key) for key in SOURCES}
    rows = []
    for i, (title, rel, digest, _, _, _, _, crop) in enumerate(concepts.STUDIES):
        plate = concepts.load(ART / rel, digest, SIZE)
        raw = Image.new("RGBA", SIZE)
        for source_name, source_box, position in PARTS[i]:
            x, y, w, h = position
            assert 0 <= x < 314 and 0 <= y < 206 and x + w <= 314 and y + h <= 206
            raw.alpha_composite(isolate_part(all_sources[source_name], source_box, position), (x, y))
        new_people = match_plate_palette(raw, plate)
        layer = carry_forward_props(i)
        layer.alpha_composite(new_people)
        layer = add_contacts(layer, plate, CONTACTS[i])
        alpha = layer.getchannel("A")
        assert set(alpha.get_flattened_data()) <= {0, 255}
        result = Image.composite(layer.convert("RGB"), plate, alpha)
        if i == 5:
            result, alpha = restore_salvage_rails(plate, result, alpha)
            layer.putalpha(alpha)
        assert set(result.get_flattened_data()) <= set(plate.get_flattened_data()), title
        assert Image.composite(layer.convert("RGB"), plate, alpha).tobytes() == result.tobytes(), title
        assert any(a for a in alpha.get_flattened_data()), title
        assert all(p == q for p,q,a in zip(result.get_flattened_data(), plate.get_flattened_data(), alpha.get_flattened_data()) if not a), title
        assert result.size == SIZE and result.mode == "RGB"
        name = NAMES[i]
        layer.save(HERE / (name + "_rgba.png"), optimize=True)
        result.save(HERE / (name + "_1x.png"), optimize=True)
        result.resize(FOUR, Image.Resampling.NEAREST).save(HERE / (name + "_exact4x.png"), optimize=True)
        assert result.resize(FOUR, Image.Resampling.NEAREST).resize(SIZE, Image.Resampling.NEAREST).tobytes() == result.tobytes()
        print(f"{i+1}. {title}: {sum(1 for a in alpha.get_flattened_data() if a)} action px; {len(result.getcolors(65536))} approved colors")
        rows.append((title, plate, result, crop))

    sheet = Image.new("RGB", (1970, 516), (15, 30, 35))
    d = ImageDraw.Draw(sheet)
    details = Image.new("RGB", (2280, 1600), (15, 30, 35))
    dd = ImageDraw.Draw(details)
    for i, (title, before, after, crop) in enumerate(rows):
        x, y = 8 + (i % 3) * 654, 8 + (i // 3) * 251
        d.text((x, y), f"{i+1}. {title}", font=font(13), fill=(245, 229, 204))
        sheet.paste(before, (x, y + 23))
        sheet.paste(after, (x + 326, y + 23))
        d.text((x, y + 233), "UNCHANGED EMPTY PLATE", font=font(11), fill=(205, 214, 206))
        d.text((x + 326, y + 233), "P70 / CLEAN NPC REDRAW", font=font(11), fill=(244, 218, 167))
        ax, ay = 8 + (i % 2) * 1138, 8 + (i // 2) * 530
        dd.text((ax, ay), f"{i+1}. {title} / exact native 4x", font=font(17), fill=(245,229,204))
        cx, cy, cw, ch = crop
        a = before.crop((cx, cy, cx+cw, cy+ch)).resize((cw*4, ch*4), Image.Resampling.NEAREST)
        b = after.crop((cx, cy, cx+cw, cy+ch)).resize((cw*4, ch*4), Image.Resampling.NEAREST)
        details.paste(a, (ax, ay+26))
        details.paste(b, (ax+570, ay+26))
        dd.text((ax, ay+489), "EMPTY", font=font(13), fill=(205,214,206))
        dd.text((ax+570, ay+489), "P70 LOW-DETAIL", font=font(13), fill=(244,218,167))
    sheet.save(HERE / "pilot70_six_lowdetail_1x_review.png", optimize=True)
    details.save(HERE / "pilot70_six_lowdetail_exact4x_review.png", optimize=True)


if __name__ == "__main__":
    main()
