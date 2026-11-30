#!/usr/bin/env python3
"""Reproducible Bridal Dressing Room *composition* review, not final art.

Keep the existing approved scene untouched.  The ImageGen source is sampled
for a visual test only; no quantized sample is represented as native-painted.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont, ImageChops


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "bridal_dressing_room_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/bridal_dressing_room.png"
CH2_A = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH2_B = ROOT / "assets/selected/art/scenes/biology_park/authorization_archive.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
STAFF = HERE.parent / "pilot16/staff_lavatory_v05_empty_integrated_64c_1x.png"
SIZE = (314, 206)
EXACT4 = (1256, 824)
BG = (17, 32, 39)
WHITE = (236, 231, 219)
GOLD = (221, 182, 123)
MINT = (159, 206, 192)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def caption(draw, xy, message, size=16, color=WHITE):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, message, font=f, fill=color)


def source_proxies():
    high = rgb(SOURCE)
    assert high.width > 1000 and high.height > 700
    sampled = high.resize(SIZE, Image.Resampling.NEAREST)
    for n in (48, 64):
        proxy = sampled.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        assert proxy.size == SIZE and proxy.mode == "RGB"
        count = len(proxy.getcolors(65536))
        assert count <= n
        name = f"bridal_dressing_room_v01_{n}c"
        proxy.save(HERE / f"{name}_1x.png")
        enlarged = proxy.resize(EXACT4, Image.Resampling.NEAREST)
        enlarged.save(HERE / f"{name}_exact4x.png")
        assert ImageChops.difference(
            enlarged, proxy.resize(EXACT4, Image.Resampling.NEAREST)
        ).getbbox() is None
        print(f"{name}: {count} colors, 314x206 opaque RGB, exact 4x")


def overview():
    canvas = Image.new("RGB", (1430, 843), BG)
    d = ImageDraw.Draw(canvas)
    caption(d, (24, 17), "CHAPTER 4 / BRIDAL DRESSING ROOM / CONTROLLED REDRAW TEST", 25)
    caption(d, (24, 56), "14 story-node uses / preserve gown, camera and locked bathroom door; no people baked in", 16, MINT)
    rows = [
        [("OLD / SELECTED", OLD),
         ("v01 / 48 COLORS", HERE / "bridal_dressing_room_v01_48c_1x.png"),
         ("v01 / 64 COLORS", HERE / "bridal_dressing_room_v01_64c_1x.png"),
         ("CH2 / CONVENIENCES", CH2_A)],
        [("CH2 / AUTHORIZATION", CH2_B),
         ("CH5 B10 / APPROVED", CH5),
         ("CH4 STAFF v05 / DIRECTION", STAFF),
         ("v01 / 64C / REVIEW", HERE / "bridal_dressing_room_v01_64c_1x.png")],
    ]
    for row_idx, row in enumerate(rows):
        y = 143 + row_idx * 310
        for x, (label, path) in zip((27, 377, 727, 1077), row):
            caption(d, (x, y - 28), label, 14, GOLD)
            image = rgb(path)
            assert image.size == SIZE, path
            canvas.paste(image, (x, y))
    caption(d, (27, 749), "IMPROVEMENTS: joined fabric-fold clusters, legible narrow-waist gown, architectural room paneling", 16, MINT)
    caption(d, (27, 781), "REMAINING: source-derived pixels, final native-grid fabric detail and door/panel legibility", 16, GOLD)
    canvas.save(HERE / "bridal_dressing_room_v01_1x_ch2_ch5_comparison.png")


def zoom_review():
    stem = "bridal_dressing_room_v01_64c"
    canvas = Image.new("RGB", (1660, 1110), BG)
    d = ImageDraw.Draw(canvas)
    caption(d, (26, 17), "CH4 / BRIDAL DRESSING ROOM / SOURCE-DERIVED REVIEW v01", 24)
    caption(d, (26, 58), "Actual 314x206 pixels at exact 4x nearest-neighbor / compare old selected at 1x", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (26, 114))
    caption(d, (1305, 115), "NEW / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 151))
    caption(d, (1305, 410), "OLD / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1305, 446))
    caption(d, (26, 991), "14 shared nodes / no actor / locked smart door has no handle / gown retained at left", 16, MINT)
    caption(d, (26, 1028), "UNSELECTED composition proxy. Nearest sampling + median cut is NOT native-grid pixel authoring.", 16, GOLD)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


if __name__ == "__main__":
    source_proxies()
    overview()
    zoom_review()
