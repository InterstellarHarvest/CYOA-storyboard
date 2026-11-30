#!/usr/bin/env python3
"""Bridal Lavatory v03 quiet source — 1x/4x palette and reference comparison."""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "bridal_lavatory_quiet_source_v03.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/bridal_lavatory.png"
PRIOR = HERE.parent / "pilot17/bridal_lavatory_v02_muted_64c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
STAFF = HERE.parent / "pilot45/staff_lavatory_quiet_v06_sold_40c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def caption(draw, pos, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(pos, words, font=font, fill=color)


def name(n):
    return f"bridal_lavatory_quiet_v03_{n}c"


def save_pair(im, stem, n):
    assert im.size == SIZE and im.mode == "RGB"
    assert len(im.getcolors(65536)) <= n
    im.save(HERE / f"{stem}_1x.png")
    enlarged = im.resize(ZOOM, Image.Resampling.NEAREST)
    enlarged.save(HERE / f"{stem}_exact4x.png")
    assert enlarged.size == ZOOM
    assert ImageChops.difference(enlarged, im.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    print(stem, len(im.getcolors(65536)), "colors / native 314x206 / exact 4x")


def palette_studies():
    source = rgb(SOURCE)
    assert abs(source.width / source.height - SIZE[0] / SIZE[1]) < 0.006
    sampled = source.resize(SIZE, Image.Resampling.NEAREST)
    for n in (32, 40, 48):
        reduced = sampled.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                                   dither=Image.Dither.NONE).convert("RGB")
        save_pair(reduced, name(n), n)


def compare():
    canvas = Image.new("RGB", (1418, 704), BG)
    pen = ImageDraw.Draw(canvas)
    caption(pen, (22, 18), "CH4 BRIDAL LAVATORY / EXACTLY THREE SEASHELLS / QUIET v03", 22)
    caption(pen, (22, 54), "One reusable bathroom-without-fixtures background, calmer Chapter 5-style pixel density", 15, MINT)
    rows = [
        [("OLD SELECTED", OLD), ("PRIOR / v02 MUTED 64C", PRIOR),
         ("NEW / v03 40C", HERE / f"{name(40)}_1x.png"),
         ("NEW / v03 48C", HERE / f"{name(48)}_1x.png")],
        [("CH2 / SELECTED", CH2), ("CH5 / APPROVED B10", CH5),
         ("CH4 / STAFF APPROVED", STAFF),
         ("NEW / v03 32C", HERE / f"{name(32)}_1x.png")],
    ]
    for ri, row in enumerate(rows):
        title_y, image_y = (112, 141) if ri == 0 else (394, 423)
        for ci, (title, path) in enumerate(row):
            x = 24 + 347 * ci
            caption(pen, (x, title_y), title, 13, GOLD)
            canvas.paste(rgb(path), (x, image_y))
    caption(pen, (24, 666), "No toilet, sink, drain or other plumbing fixture. Exactly three distinct shells on a real counter.", 14, MINT)
    canvas.save(HERE / "bridal_lavatory_quiet_v03_ch2_ch5_1x_comparison.png")


def large_review():
    canvas = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(canvas)
    caption(pen, (20, 18), "CH4 BRIDAL LAVATORY / THREE SEASHELLS / v03 / 40 COLORS", 22)
    caption(pen, (20, 52), "Quiet Art Deco space: 1x native, no dithering, exact nearest-neighbor 4x", 16, MINT)
    canvas.paste(rgb(HERE / f"{name(40)}_exact4x.png"), (20, 86))
    caption(pen, (1305, 88), "NEW / 1x", 16, MINT)
    canvas.paste(rgb(HERE / f"{name(40)}_1x.png"), (1305, 119))
    caption(pen, (1305, 370), "PRIOR / 1x", 16, GOLD)
    canvas.paste(rgb(PRIOR), (1305, 400))
    caption(pen, (20, 947), "Three visually distinct shells; shell inspection itself remains a separate Focus A asset.", 16)
    caption(pen, (20, 978), "Review candidate only; selected art, story and game remain unchanged.", 15, GOLD)
    canvas.save(HERE / "bridal_lavatory_quiet_v03_40c_1x_exact4x_review.png")


if __name__ == "__main__":
    palette_studies()
    compare()
    large_review()
