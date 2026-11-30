#!/usr/bin/env python3
"""Non-destructive lower-texture B10 depot v02 review against approved Ch5.

The source redraw removes micro-texture; native palette mapping uses only
actual RGB swatches from approved B03/B07/B09 artwork, with no spatial dither.
"""

import argparse
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def native(path):
    im = Image.open(path).convert("RGB")
    assert im.size == SIZE, (path, im.size)
    return im


def save_new(im, path):
    if path.exists():
        prior = Image.open(path).convert("RGB")
        assert prior.size == im.size and prior.tobytes() == im.tobytes(), path
    else:
        im.save(path, optimize=True)


def palette_from_approved(b03, b07, b09):
    all_swatches = set()
    for im in (b03, b07, b09):
        all_swatches.update(rgb for _count, rgb in im.getcolors(1000000) or [])
    mosaic = Image.new("RGB", (628, 412))
    for xy, im in zip(((0, 0), (314, 0), (0, 206), (314, 206)),
                      (b03, b07, b09, b03)):
        mosaic.paste(im, xy)
    centers = mosaic.quantize(colors=36, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).getpalette()
    centers = [tuple(centers[i*3:i*3+3]) for i in range(36)]
    anchors = ((215, 177, 32), (54, 161, 222), (30, 128, 165), (32, 78, 57))
    chosen = []
    for c in (*anchors, *centers):
        available = all_swatches - set(chosen)
        chosen.append(min(available, key=lambda p: sum((a-b)**2 for a, b in zip(c, p))))
    assert len(set(chosen)) == 40
    palette = Image.new("P", (1, 1))
    palette.putpalette([v for rgb in chosen for v in rgb] + list(chosen[0]) * 216)
    return palette, set(chosen)


def main():
    p = argparse.ArgumentParser()
    for batch in ("b03", "b07", "b09"):
        p.add_argument("--" + batch + "-dir", type=Path, required=True)
    a = p.parse_args()
    b03 = native(a.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = native(a.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = native(a.b09_dir / "property_return_design_v02_314x206.png")
    old = native(HERE / "service_depot_design_v01_314x206.png")
    palette, approved = palette_from_approved(b03, b07, b09)
    source = Image.open(HERE / "service_depot_source_v02.png").convert("RGB")
    revised = source.resize(SIZE, Image.Resampling.NEAREST)
    revised = revised.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
    colors = {rgb for _n, rgb in revised.getcolors(1000000) or []}
    assert colors <= approved and len(colors) <= 40
    save_new(revised, HERE / "service_depot_design_v02_314x206.png")
    zoom = revised.resize(ZOOM, Image.Resampling.NEAREST)
    save_new(zoom, HERE / "service_depot_design_v02_4x.png")
    title = ImageFont.truetype(BOLD, 25)
    lab = ImageFont.truetype(FONT, 15)
    review = Image.new("RGB", (1712, 996), BG)
    draw = ImageDraw.Draw(review)
    draw.text((30, 21), "B10 / SERVICE DEPOT V02 / LOWER TEXTURE / 1X + EXACT 4X", font=title, fill=INK)
    draw.text((30, 96), "TRUE 314x206 / REAL CH5 COLORS", font=lab, fill=MINT)
    draw.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=lab, fill=MINT)
    review.paste(revised, (30, 134))
    review.paste(zoom, (405, 134))
    save_new(review, HERE / "service_depot_v02_1x_4x_review.png")
    cards = (("B10 / DEPOT V01", old), ("B10 / DEPOT V02", revised),
             ("B07 / STORAGE", b07), ("B09 / RETURN", b09),
             ("B03 / POND", b03))
    board = Image.new("RGB", (1730, 340), BG)
    bd = ImageDraw.Draw(board)
    bd.text((26, 20), "B10 / DEPOT TEXTURE CORRECTION VS APPROVED CH5 / NATIVE 1X", font=title, fill=INK)
    for i, (label, im) in enumerate(cards):
        x = 26 + 340*i
        bd.text((x, 76), label, font=lab, fill=MINT)
        board.paste(im, (x, 106))
    save_new(board, HERE / "b10_depot_v02_vs_approved_ch5_native.png")
    print(f"PASS B10 depot V02: RGB 314x206, {len(colors)} approved swatches, exact 4x, previous approved v01 untouched")


if __name__ == "__main__":
    main()
