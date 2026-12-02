#!/usr/bin/env python3
"""Unselected Service Stairs v04 color/depth pass with native-size visual QA."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ART = HERE.parent
P34 = ART / "pilot34"
P39 = ART / "pilot39"
SIZE = (314, 206)
FOUR = (1256, 824)
SOURCE = HERE / "service_stairs_material_depth_source_v04.png"
BG = (14, 31, 37)
WHITE = (233, 230, 219)
MINT = (164, 205, 194)
GOLD = (224, 187, 127)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, pos, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(pos, value, font=font, fill=color)


def build_variants():
    source = rgb(SOURCE)
    assert source.width >= 1000 and source.height >= 700
    assert abs(source.width / source.height - SIZE[0] / SIZE[1]) < 0.01
    for palette in (40, 48):
        frame = source.resize(SIZE, Image.Resampling.NEAREST).quantize(
            colors=palette,
            method=Image.Quantize.MEDIANCUT,
            dither=Image.Dither.NONE,
        ).convert("RGB")
        frame.save(HERE / f"service_stairs_material_v04_{palette}c_1x.png")
        zoom = frame.resize(FOUR, Image.Resampling.NEAREST)
        zoom.save(HERE / f"service_stairs_material_v04_{palette}c_exact4x.png")
        assert frame.mode == "RGB" and frame.size == SIZE
        assert len(frame.getcolors(65536)) <= palette
        assert ImageChops.difference(zoom, frame.resize(FOUR, Image.Resampling.NEAREST)).getbbox() is None
        print(f"v04 {palette}c: {len(frame.getcolors(65536))} colors; 314x206 opaque RGB; exact 4x")


def overview():
    canvas = Image.new("RGB", (1430, 820), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), "CH4 / SERVICE STAIRS / MATERIAL-DEPTH v04 / UNSELECTED", 23)
    label(d, (27, 55), "Same foreman scale, sign angle, two lifts, piano, cake and stair; richer copper/green/wood", 16, MINT)
    rows = [
        [
            ("OLD / SELECTED", ROOT / "assets/selected/art/scenes/grand_bellevue/service_stairs.png"),
            ("RECOVERED v03 / 48C", P34 / "service_stairs_scale_sign_v03_48c_1x.png"),
            ("NEW v04 / 40C", HERE / "service_stairs_material_v04_40c_1x.png"),
            ("NEW v04 / 48C", HERE / "service_stairs_material_v04_48c_1x.png"),
        ],
        [
            ("CH2 / LOWER IRRIGATION", ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"),
            ("CH5 B10 / APPROVED", ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"),
            ("CH4 DOCK v03 / APPROVED", P39 / "loading_dock_quiet_v03_40c_1x.png"),
            ("v04 40C / REPEAT", HERE / "service_stairs_material_v04_40c_1x.png"),
        ],
    ]
    for row_idx, row in enumerate(rows):
        y = 145 + 304 * row_idx
        for x, (name, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), name, 14, GOLD)
            img = rgb(path)
            assert img.size == SIZE, (path, img.size)
            canvas.paste(img, (x, y))
    label(d, (27, 734), "Revised treatment remains quiet and industrial; original recovered source retained", 15, MINT)
    label(d, (27, 767), "UNSELECTED comparison only; not included in canonical game art", 15, GOLD)
    canvas.save(HERE / "service_stairs_material_v04_1x_ch2_ch5_comparison.png")


def zoom(palette):
    canvas = Image.new("RGB", (1660, 1100), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 17), f"CH4 / SERVICE STAIRS / v04 {palette}C / EXACT NEAREST 4x", 22)
    label(d, (27, 58), "Check foreground rails, sign perspective, worker scale, cake and piano clearance", 16, GOLD)
    canvas.paste(rgb(HERE / f"service_stairs_material_v04_{palette}c_exact4x.png"), (27, 105))
    label(d, (1318, 110), f"NEW {palette}C / 1x", 17, MINT)
    canvas.paste(rgb(HERE / f"service_stairs_material_v04_{palette}c_1x.png"), (1318, 145))
    label(d, (1318, 392), "RECOVERED v03 / 48C", 17, MINT)
    canvas.paste(rgb(P34 / "service_stairs_scale_sign_v03_48c_1x.png"), (1318, 430))
    label(d, (27, 981), f"314x206 opaque RGB / undithered <= {palette} colors / exact 1256x824 nearest", 16, GOLD)
    label(d, (27, 1021), "Native raster sampled from high-resolution material/depth edit; unselected", 16)
    canvas.save(HERE / f"service_stairs_material_v04_{palette}c_1x_exact4x_review.png")


if __name__ == "__main__":
    build_variants()
    overview()
    for count in (40, 48):
        zoom(count)
