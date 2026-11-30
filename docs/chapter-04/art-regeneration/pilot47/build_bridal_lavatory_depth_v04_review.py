#!/usr/bin/env python3
"""Bridal Lavatory v04 — depth-restored, low-noise three-shell review."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "bridal_lavatory_depth_source_v04.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/bridal_lavatory.png"
EARLIER = HERE.parent / "pilot17/bridal_lavatory_v02_muted_64c_1x.png"
PRIOR = HERE.parent / "pilot46/bridal_lavatory_quiet_v03_40c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
STAFF = HERE.parent / "pilot45/staff_lavatory_quiet_v06_sold_40c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(pen, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    pen.text(xy, words, font=font, fill=color)


def name(n):
    return f"bridal_lavatory_depth_v04_{n}c"


def outputs():
    source = rgb(SOURCE)
    assert abs(source.width / source.height - SIZE[0] / SIZE[1]) < 0.006
    sampled = source.resize(SIZE, Image.Resampling.NEAREST)
    for n in (32, 40, 48):
        im = sampled.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).convert("RGB")
        assert im.size == SIZE and len(im.getcolors(65536)) <= n
        im.save(HERE / f"{name(n)}_1x.png")
        enlarged = im.resize(ZOOM, Image.Resampling.NEAREST)
        enlarged.save(HERE / f"{name(n)}_exact4x.png")
        assert ImageChops.difference(enlarged, im.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
        print(name(n), len(im.getcolors(65536)), "colors / native 314x206 / exact 4x")


def comparison():
    canvas = Image.new("RGB", (1418, 704), BG)
    pen = ImageDraw.Draw(canvas)
    label(pen, (22, 18), "CH4 BRIDAL LAVATORY / v04 / RESTORED DEPTH AT 40 COLORS", 22)
    label(pen, (22, 54), "Exactly three shells, no fixtures, simple Art Deco and broad directional light", 15, MINT)
    rows = [
        [("OLD SELECTED", OLD), ("PREVIOUS / v02 64C", EARLIER),
         ("QUIETER / v03 40C", PRIOR), ("DEPTH / v04 40C", HERE / f"{name(40)}_1x.png")],
        [("CH2 / SELECTED", CH2), ("CH5 / APPROVED B10", CH5),
         ("CH4 / STAFF APPROVED", STAFF), ("DEPTH / v04 48C", HERE / f"{name(48)}_1x.png")],
    ]
    for ri, row in enumerate(rows):
        text_y, image_y = (112, 141) if ri == 0 else (394, 423)
        for ci, (title, path) in enumerate(row):
            x = 24 + 347 * ci
            label(pen, (x, text_y), title, 13, GOLD)
            canvas.paste(rgb(path), (x, image_y))
    label(pen, (24, 667), "One stable scene for seven story nodes; Focus A shell inspection remains a separate future asset.", 14, MINT)
    canvas.save(HERE / "bridal_lavatory_depth_v04_ch2_ch5_1x_comparison.png")


def review():
    canvas = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(canvas)
    label(pen, (20, 18), "CH4 BRIDAL LAVATORY / THREE SEASHELLS / v04 / 40 COLORS", 22)
    label(pen, (20, 52), "Warm lamp pool, shadowed teal wainscot, real counter brackets and sparse floor seams", 16, MINT)
    canvas.paste(rgb(HERE / f"{name(40)}_exact4x.png"), (20, 86))
    label(pen, (1305, 88), "NEW / 1x", 16, MINT)
    canvas.paste(rgb(HERE / f"{name(40)}_1x.png"), (1305, 119))
    label(pen, (1305, 370), "PRIOR / 1x", 16, GOLD)
    canvas.paste(rgb(PRIOR), (1305, 400))
    label(pen, (20, 947), "314x206 RGB; 40 undithered colors; exact 1256x824 nearest-neighbor.", 16)
    label(pen, (20, 978), "No protagonist, NPC, toilet, sink, drain or extra shells. Review candidate only.", 15, GOLD)
    canvas.save(HERE / "bridal_lavatory_depth_v04_40c_1x_exact4x_review.png")


if __name__ == "__main__":
    outputs()
    comparison()
    review()
