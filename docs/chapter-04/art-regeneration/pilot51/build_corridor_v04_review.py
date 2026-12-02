#!/usr/bin/env python3
"""Rebuild source-derived Ch4 Public Corridor sign/color v04 review exports."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
P35 = ART / "pilot35"
SIZE, FOUR = (314, 206), (1256, 824)
BG, TEXT, GOLD, MINT = (14, 31, 37), (233, 230, 219), (224, 187, 127), (164, 205, 194)
SCENES = {
    "dry": (
        HERE / "public_corridor_dry_sign_color_source_v04.png",
        P35 / "public_corridor_quiet_rebuild_source_v02.png",
    ),
    "flood": (
        HERE / "public_corridor_flood_sign_color_source_v04.png",
        P35 / "public_corridor_flood_attendant_edge_source_v03.png",
    ),
}


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def caption(draw, pos, message, size=16, color=TEXT):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(pos, message, font=font, fill=color)


def quantize(source, colors):
    im = rgb(source)
    assert im.width > 1000 and im.height > 700
    assert abs(im.width / im.height - SIZE[0] / SIZE[1]) < 0.01
    out = im.resize(SIZE, Image.Resampling.NEAREST).quantize(
        colors=colors, method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE,
    ).convert("RGB")
    assert out.size == SIZE and out.mode == "RGB"
    assert len(out.getcolors(65536)) <= colors
    return out


def export():
    for state, (source, _) in SCENES.items():
        for colors in (40, 48):
            native = quantize(source, colors)
            stem = f"public_corridor_sign_color_v04_{state}_{colors}c"
            native.save(HERE / f"{stem}_1x.png")
            exact = native.resize(FOUR, Image.Resampling.NEAREST)
            exact.save(HERE / f"{stem}_exact4x.png")
            assert ImageChops.difference(
                exact, native.resize(FOUR, Image.Resampling.NEAREST)
            ).getbbox() is None
            print(stem, len(native.getcolors(65536)), "colors, 314x206 RGB, exact 4x")


def compare():
    canvas = Image.new("RGB", (1430, 820), BG)
    draw = ImageDraw.Draw(canvas)
    caption(draw, (27, 17), "CH4 / PUBLIC CORRIDOR / STAFF SIGN + COLOR CORRECTION v04", 23)
    caption(draw, (27, 55), "Same dry + flooded room / prior 40c versus richer, legible sign v04", 16, MINT)
    rows = [
        [
            ("PRIOR DRY / 40C", quantize(SCENES["dry"][1], 40)),
            ("v04 DRY / 48C", rgb(HERE / "public_corridor_sign_color_v04_dry_48c_1x.png")),
            ("v04 DRY / 40C", rgb(HERE / "public_corridor_sign_color_v04_dry_40c_1x.png")),
            ("CH2 / SELECTED", rgb(ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png")),
        ],
        [
            ("PRIOR FLOOD / 40C", quantize(SCENES["flood"][1], 40)),
            ("v04 FLOOD / 48C", rgb(HERE / "public_corridor_sign_color_v04_flood_48c_1x.png")),
            ("v04 FLOOD / 40C", rgb(HERE / "public_corridor_sign_color_v04_flood_40c_1x.png")),
            ("CH5 B10 / APPROVED", rgb(ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png")),
        ],
    ]
    for i, row in enumerate(rows):
        y = 145 + 304 * i
        for x, (name, image) in zip((27, 377, 727, 1077), row):
            caption(draw, (x, y - 28), name, 14, GOLD)
            assert image.size == SIZE
            canvas.paste(image, (x, y))
    caption(draw, (27, 734), "Larger brass STAFF plaque / deeper maroon + green / blue-teal flood glints", 15, MINT)
    caption(draw, (27, 768), "UNSELECTED review concept / no selected story, art, game or registry edits", 15, GOLD)
    canvas.save(HERE / "public_corridor_sign_color_v04_1x_ch2_ch5_comparison.png")


def zoom(state):
    stem = f"public_corridor_sign_color_v04_{state}_40c"
    canvas = Image.new("RGB", (1660, 1100), BG)
    draw = ImageDraw.Draw(canvas)
    caption(draw, (27, 17), f"CH4 / PUBLIC CORRIDOR / {state.upper()} v04 / 40 COLORS / EXACT 4x", 22)
    caption(draw, (27, 58), "Inspect STAFF lettering at native 1x and corrected carpet/water colors", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (27, 105))
    caption(draw, (1318, 110), "NEW / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1318, 145))
    caption(draw, (1318, 392), "PRIOR 40C / 1x", 17, MINT)
    canvas.paste(quantize(SCENES[state][1], 40), (1318, 430))
    caption(draw, (27, 981), "314x206 opaque RGB / undithered 40 colors / exact 1256x824 nearest", 16, GOLD)
    caption(draw, (27, 1021), "Source-derived; not a hand-authored production master", 16)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    export()
    compare()
    zoom("dry")
    zoom("flood")
