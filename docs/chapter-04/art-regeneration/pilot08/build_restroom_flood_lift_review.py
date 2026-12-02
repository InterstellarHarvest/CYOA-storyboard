#!/usr/bin/env python3
"""Register conditional flood and crane source-derived sprites to v04 room.

These are ImageGen concept proxies, not independently hand-authored pixels.
Only sampling, palette mapping, masking, composition, review and QA occur here.
"""

from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P7 = HERE.parent / "pilot07"
P6 = HERE.parent / "pilot06"
P5 = HERE.parent / "pilot05"
REF = ROOT / "tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-04/b2-18"
SIZE = (314, 206)
BG = (14, 31, 37)
LIGHT = (233, 230, 219)
GOLD = (224, 187, 127)
MINT = (164, 205, 194)

ACTIVE = P7 / "restroom_active_leak_v05_1x.png"
CONTAINED = P7 / "restroom_contained_workers_v05_1x.png"
FLOOD_SOURCE = HERE / "restroom_flood_floor_transparent_source_v06.png"
EDDIE_SOURCE = HERE / "restroom_eddie_basket_transparent_source_v06.png"
STALL_SOURCE = HERE / "restroom_lifted_stall_transparent_source_v06.png"


def rgb(p):
    with Image.open(p) as im:
        return im.convert("RGB")


def label(draw, point, content, size=17, color=LIGHT):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(point, content, font=font, fill=color)


def cutout(source, target, palette, label_name):
    """Crop alpha, sample nearest, clip to 314x206 and match existing colors."""
    x, y, w, h = target
    with Image.open(source) as im:
        assert im.mode == "RGBA" and im.width > 1500
        a = im.getchannel("A").point(lambda value: 255 if value >= 128 else 0)
        bbox = a.getbbox()
        assert bbox is not None, source
        crop = im.crop(bbox)
        crop.putalpha(a.crop(bbox))
    crop = crop.resize((w, h), Image.Resampling.NEAREST)
    alpha = crop.getchannel("A").point(lambda value: 255 if value >= 128 else 0)
    sampled = crop.convert("RGB")
    # Match the existing active-leak's 57 colors; no reprofiling of room pixels.
    color_cache = {}
    mapped = Image.new("RGB", (w, h))
    for py in range(h):
        for px in range(w):
            col = sampled.getpixel((px, py))
            if col not in color_cache:
                color_cache[col] = min(palette, key=lambda c: (
                    (c[0] - col[0]) ** 2 + (c[1] - col[1]) ** 2 + (c[2] - col[2]) ** 2
                ))
            mapped.putpixel((px, py), color_cache[col])
    crop = mapped.convert("RGBA")
    crop.putalpha(alpha)
    full = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    full.paste(crop, (x, y))
    assert set(full.getchannel("A").get_flattened_data()) <= {0, 255}
    assert full.getchannel("A").getbbox() is not None
    full.save(HERE / f"restroom_{label_name}_registered_overlay_v06_1x.png")
    return full, bbox


def compose(background, overlays):
    assert background.size == SIZE
    original = background.convert("RGBA")
    coverage = Image.new("L", SIZE, 0)
    for overlay in overlays:
        original = Image.alpha_composite(original, overlay)
        coverage = ImageChops.lighter(coverage, overlay.getchannel("A"))
    output = original.convert("RGB")
    for py in range(SIZE[1]):
        for px in range(SIZE[0]):
            if coverage.getpixel((px, py)) == 0:
                assert output.getpixel((px, py)) == background.getpixel((px, py))
    assert len(output.getcolors(65536)) <= 64
    return output, coverage


def save_pair(stem, im):
    im.save(HERE / f"{stem}_1x.png")
    zoom = im.resize((1256, 824), Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    assert ImageChops.difference(zoom, im.resize((1256, 824), Image.Resampling.NEAREST)).getbbox() is None


def overview():
    canvas = Image.new("RGB", (1430, 836), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 22), "CHAPTER 4 / RESTROOM / FLOOD + CRANE CONDITIONAL v06", 26)
    label(d, (26, 63), "True native 1x — two extra states, same accepted layout and fixed local workers", 17, MINT)
    xs = [28, 378, 728, 1078]
    rows = [
        [("MUTED EMPTY", P6 / "restroom_empty_approved_layout_muted_v04_1x.png"),
         ("ACTIVE LEAK v05", ACTIVE),
         ("FLOOD ONSET v06", HERE / "restroom_flood_eddie_v06_1x.png"),
         ("STALL LIFT v06", HERE / "restroom_crane_stall_v06_1x.png")],
        [("CH5 B10 APPROVED", P5 / "reference_ch5_b10_service_depot_approved_1x.png"),
         ("B2-18 ORIGINAL FLOOD", REF / "restroom-flood-onset-main.png"),
         ("B2-18 ORIGINAL LIFT", REF / "restroom-stall-lifting-main.png"),
         ("CH5 B11 FENCE APPROVED", P7 / "reference_ch5_b11_perimeter_owner_approved_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 151 + ri * 319
        for x, (name, path) in zip(xs, row):
            label(d, (x, y - 32), name, 15, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(d, (28, 742), "New foreground water, Eddie/basket and craned third stall remain separate RGBA layers.", 17, MINT)
    label(d, (28, 777), "SOURCE-DERIVED STUDY / no selected or approved B2-18 image modified / native craft pending.", 17)
    canvas.save(HERE / "restroom_v06_flood_lift_1x_overview.png")


def four_x(stem, title_text, original_path, bullets):
    canvas = Image.new("RGB", (1650, 1060), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (25, 18), f"CH4 RESTROOM / {title_text} / EXACT 4x PIXEL QA", 27)
    label(d, (25, 62), "UNSELECTED source-derived proxy, NOT hand-authored native-grid final art", 17, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 116))
    label(d, (1321, 118), "New native 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1321, 150))
    label(d, (1321, 386), "Original approved 1x", 18, MINT)
    canvas.paste(rgb(original_path), (1321, 420))
    for i, item in enumerate(bullets):
        label(d, (1321, 670 + i * 32), item, 14)
    label(d, (28, 974), "Room geometry/color unchanged outside these temporary layers; exact nearest 4x has no scaling blur.", 16, GOLD)
    label(d, (28, 1008), "Hand-clean cluster edges, validate staging and story state before any canonical selection.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    active = rgb(ACTIVE)
    contained = rgb(CONTAINED)
    palette = sorted(set(active.get_flattened_data()))
    assert len(palette) == 57
    flood_overlay, bbox_flood = cutout(FLOOD_SOURCE, (0, 158, 314, 48), palette, "flood_floor")
    eddie_overlay, bbox_eddie = cutout(EDDIE_SOURCE, (187, 142, 49, 54), palette, "eddie_basket")
    # The third stall rises at the right frame edge, in line with selected B2-18;
    # avoid visually covering either of the two reusable central stall doors.
    lift_overlay, bbox_lift = cutout(STALL_SOURCE, (260, 11, 68, 83), palette, "crane_stall")
    flooded, flood_mask = compose(active, (flood_overlay, eddie_overlay))
    lifted, lift_mask = compose(contained, (lift_overlay,))
    save_pair("restroom_flood_eddie_v06", flooded)
    save_pair("restroom_crane_stall_v06", lifted)
    overview()
    four_x("restroom_flood_eddie_v06", "FLOOD + EDDIE", REF / "restroom-flood-onset-main.png", [
        "Shallow moving flood field", "Eddie rides towel basket", "Workers/leak from v05", "Original room unmodified",
    ])
    four_x("restroom_crane_stall_v06", "THIRD STALL LIFT", REF / "restroom-stall-lifting-main.png", [
        "Two fixed doors untouched", "Extra third stall suspended", "Workers from v05", "Crane-hook staging proxy",
    ])
    print(f"source mask boxes: flood {bbox_flood}, Eddie {bbox_eddie}, lift {bbox_lift}")
    print(f"masked pixels: flood {sum(flood_mask.get_flattened_data())//255}, lift {sum(lift_mask.get_flattened_data())//255}")
    print(f"colors: flood {len(flooded.getcolors(65536))}, lift {len(lifted.getcolors(65536))}")
    print("Unmasked background bytes match v05 state scenes exactly. No canonical art changed.")


if __name__ == "__main__":
    main()
