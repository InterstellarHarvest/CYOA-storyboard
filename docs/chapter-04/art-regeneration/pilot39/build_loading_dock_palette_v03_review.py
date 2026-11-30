#!/usr/bin/env python3
"""Tighten the Loading Dock v02 palette without changing its native pixels or layout."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "loading_dock_quiet_source_v02.png"
V02_48 = HERE / "loading_dock_quiet_v02_48c_1x.png"
V02_64 = HERE / "loading_dock_quiet_v02_64c_1x.png"
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, text, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, text, font=font, fill=color)


def build():
    nearest = rgb(SOURCE).resize(SIZE, Image.Resampling.NEAREST)
    for count in (32, 40):
        image = nearest.quantize(colors=count, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        stem = f"loading_dock_quiet_v03_{count}c"
        assert image.size == SIZE and len(image.getcolors(65536)) <= count
        image.save(HERE / f"{stem}_1x.png")
        enlarged = image.resize(ZOOM, Image.Resampling.NEAREST)
        assert enlarged.size == ZOOM
        enlarged.save(HERE / f"{stem}_exact4x.png")
        print(f"{stem}: {len(image.getcolors(65536))} RGB colors; native 1x and exact 4x")

    comparison = Image.new("RGB", (1418, 704), BG)
    pen = ImageDraw.Draw(comparison)
    label(pen, (22, 17), "CH4 LOADING DOCK / PALETTE TUNING v03", 23)
    label(pen, (22, 55), "Same geometry and pixel clusters / 32, 40, 48 and 64 colors / no dither", 16, MINT)
    rows = [
        [("32C / TIGHTEST", HERE / "loading_dock_quiet_v03_32c_1x.png"),
         ("40C / PROPOSED", HERE / "loading_dock_quiet_v03_40c_1x.png"),
         ("48C / v02", V02_48), ("64C / v02", V02_64)],
        [("CH2 / MAINTENANCE", CH2), ("CH5 / APPROVED B10", CH5),
         ("40C / PROPOSED", HERE / "loading_dock_quiet_v03_40c_1x.png"),
         ("64C / PREVIOUS", V02_64)],
    ]
    for row_index, row in enumerate(rows):
        y_caption, y_scene = (112, 141) if row_index == 0 else (395, 424)
        for col_index, (caption, path) in enumerate(row):
            x = 24 + 347 * col_index
            assert rgb(path).size == SIZE
            label(pen, (x, y_caption), caption, 14, GOLD)
            comparison.paste(rgb(path), (x, y_scene))
    label(pen, (24, 667), "No change to source, selected images, scene layout or story data", 14, MINT)
    comparison.save(HERE / "loading_dock_quiet_v03_palette_1x_comparison.png")

    review = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(review)
    label(pen, (20, 18), "CH4 LOADING DOCK / 40 COLORS / NATIVE 1x + EXACT 4x", 22)
    label(pen, (20, 52), "Identical detail and staging; narrower warm/cool tone palette", 16, MINT)
    review.paste(rgb(HERE / "loading_dock_quiet_v03_40c_exact4x.png"), (20, 86))
    label(pen, (1305, 88), "NEW 40C / 1x", 16, MINT)
    review.paste(rgb(HERE / "loading_dock_quiet_v03_40c_1x.png"), (1305, 119))
    label(pen, (1305, 370), "OLD 64C / 1x", 16, GOLD)
    review.paste(rgb(V02_64), (1305, 400))
    label(pen, (20, 947), "Zero imagegen redraw, blur, smoothing or dither in this pass.", 16)
    label(pen, (20, 978), "Candidate only; all canonical artwork and narrative unchanged.", 15, GOLD)
    review.save(HERE / "loading_dock_quiet_v03_40c_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
