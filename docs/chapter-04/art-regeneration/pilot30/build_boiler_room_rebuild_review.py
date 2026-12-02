#!/usr/bin/env python3
"""Review-only Boiler Room rebuild, sampled at actual game resolution.

This generated image has not been approved as a selected/canonical background.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "boiler_room_rebuild_source_v02.png"
SELECTED = ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_room.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE = (314, 206)
ZOOM = (1256, 824)
ORIGINAL_HASH = "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c"
BG, WHITE, GOLD, MINT = (16, 29, 35), (235, 237, 231), (210, 180, 119), (147, 204, 181)


def rgb(path):
    with Image.open(path) as opened:
        return opened.convert("RGB")


def label(draw, pos, words, size=17, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(pos, words, font=font, fill=color)


def verify():
    assert sha256(SELECTED.read_bytes()).hexdigest() == ORIGINAL_HASH
    selected = rgb(SELECTED)
    assert selected.size == SIZE
    for reference in (CH2, CH5):
        assert rgb(reference).size == SIZE
    generated = rgb(SOURCE)
    assert generated.width >= 1000 and generated.height >= 700
    return generated


def make_proxies(generated):
    # Sample source image to the actual grid. No blur / antialias / dithering.
    sampled = generated.resize(SIZE, Image.Resampling.NEAREST)
    for limit in (48, 64):
        proxy = sampled.quantize(colors=limit, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        assert proxy.size == SIZE and len(proxy.getcolors(65536)) <= limit
        stem = f"boiler_room_rebuild_v02_{limit}c"
        proxy.save(HERE / f"{stem}_1x.png")
        proxy.resize(ZOOM, Image.Resampling.NEAREST).save(HERE / f"{stem}_exact4x.png")
        print(f"{stem}: {len(proxy.getcolors(65536))} colors, 314x206 RGB, exact 4x")


def comparison():
    canvas = Image.new("RGB", (1406, 680), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), "CH4 BOILER ROOM / FULL CRAFT REBUILD / REVIEW ONLY", 23)
    label(d, (20, 57), "Locked narrative composition / source-derived mockup / not selected", 16, MINT)
    row1 = [
        ("CH4 / SELECTED ORIGINAL", SELECTED),
        ("v02 / 48-COLOR PROXY", HERE / "boiler_room_rebuild_v02_48c_1x.png"),
        ("v02 / 64-COLOR PROXY", HERE / "boiler_room_rebuild_v02_64c_1x.png"),
        ("CH2 / APPROVED CRAFT", CH2),
    ]
    for i, (caption, path) in enumerate(row1):
        x = 24 + 346 * i
        label(d, (x, 113), caption, 13, GOLD)
        canvas.paste(rgb(path), (x, 141))
    row2 = [
        ("CH5 B10 / APPROVED STYLE", CH5),
        ("v02 / 48C REBUILD", HERE / "boiler_room_rebuild_v02_48c_1x.png"),
        ("v02 / 64C REBUILD", HERE / "boiler_room_rebuild_v02_64c_1x.png"),
        ("CH4 / OLD FOR DIRECT READ", SELECTED),
    ]
    for i, (caption, path) in enumerate(row2):
        x = 24 + 346 * i
        label(d, (x, 386), caption, 13, GOLD)
        canvas.paste(rgb(path), (x, 413))
    label(d, (24, 644), "314x206 native review / do not replace selected or touch registrations", 15, MINT)
    canvas.save(HERE / "boiler_room_rebuild_v02_ch2_ch5_1x_comparison.png")


def detail(stem):
    canvas = Image.new("RGB", (1620, 1040), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), f"CH4 BOILER ROOM / {stem} / UNSELECTED EXACT 4x", 22)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (20, 76))
    label(d, (1305, 82), "New at true 1x", 16, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 112))
    label(d, (1305, 359), "Selected original 1x", 16, GOLD)
    canvas.paste(rgb(SELECTED), (1305, 388))
    label(d, (20, 942), "New illustration is source-derived. Spatial pixel grouping still needs native-grid hand finish.", 16, WHITE)
    label(d, (20, 976), "Source composition approved; rebuilt treatment is NOT approved. No game assets or code changed.", 15, GOLD)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    make_proxies(verify())
    comparison()
    for stem in ("boiler_room_rebuild_v02_48c", "boiler_room_rebuild_v02_64c"):
        detail(stem)
