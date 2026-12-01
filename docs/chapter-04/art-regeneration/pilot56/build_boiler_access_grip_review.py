#!/usr/bin/env python3
"""Pilot 56 — constrained Boiler Access actor-grip art review.

Only generates unselected preview assets within this directory.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "boiler_access_grip_source_v02.png"
SELECTED = ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_access.png"
PRIOR = HERE.parent / "pilot31/boiler_access_rebuild_v01_48c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
ROOM = HERE.parent / "pilot30/boiler_room_rebuild_v02_48c_1x.png"
SOURCE_HASH = "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = (16, 29, 35)
GOLD = (210, 180, 119)
MINT = (147, 204, 181)
WHITE = (235, 237, 231)


def rgb(path):
    with Image.open(path) as opened:
        return opened.convert("RGB")


def label(draw, xy, caption, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, caption, font=font, fill=color)


def verify():
    assert sha256(SELECTED.read_bytes()).hexdigest() == SOURCE_HASH
    for path in (SELECTED, PRIOR, CH2, CH5, ROOM):
        with Image.open(path) as im:
            assert im.mode == "RGB" and im.size == SIZE, path
    with Image.open(SOURCE) as im:
        assert im.mode == "RGB" and im.width >= 1000 and im.height >= 700


def build():
    verify()
    sampled = rgb(SOURCE).resize(SIZE, Image.Resampling.NEAREST)
    for colors in (48, 64):
        stem = f"boiler_access_grip_v02_{colors}c"
        frame = sampled.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                 dither=Image.Dither.NONE).convert("RGB")
        assert frame.size == SIZE and frame.mode == "RGB"
        assert len(frame.getcolors(65536)) <= colors
        frame.save(HERE / f"{stem}_1x.png")
        large = frame.resize(ZOOM, Image.Resampling.NEAREST)
        assert ImageChops.difference(large, frame.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
        large.save(HERE / f"{stem}_exact4x.png")
        detail(stem)
        print(f"{stem}: {len(frame.getcolors(65536))} colors, 314x206 opaque RGB / exact 4x")
    comparison()


def comparison():
    canvas = Image.new("RGB", (1406, 680), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), "CH4 BOILER ACCESS / PORTER GRIP FINISH TEST / REVIEW ONLY", 21)
    label(d, (20, 57), "Approved Pilot 31 layout; new v02 actor contact study is UNSELECTED", 15, MINT)
    rows = [
        [("CH4 / SELECTED ORIGINAL", SELECTED),
         ("P31 / v01 48C APPROVED LAYOUT", PRIOR),
         ("P56 / v02 48C GRIP TEST", HERE / "boiler_access_grip_v02_48c_1x.png"),
         ("CH2 / APPROVED CRAFT", CH2)],
        [("CH5 B10 / APPROVED STYLE", CH5),
         ("BOILER ROOM / LIKED BASE", ROOM),
         ("P56 / v02 64C ALT", HERE / "boiler_access_grip_v02_64c_1x.png"),
         ("P56 / v02 48C", HERE / "boiler_access_grip_v02_48c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        for i, (caption, path) in enumerate(row):
            x, y = 24 + 346 * i, 141 + 272 * ri
            label(d, (x, y - 28), caption, 12, GOLD)
            canvas.paste(rgb(path), (x, y))
    label(d, (24, 644), "314x206 native review | no selected assets or registrations updated", 15, MINT)
    canvas.save(HERE / "boiler_access_grip_v02_ch2_ch5_1x_comparison.png")


def detail(stem):
    canvas = Image.new("RGB", (1620, 1040), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), f"CH4 BOILER ACCESS / {stem} / UNSELECTED EXACT 4x", 21)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (20, 76))
    label(d, (1305, 82), "v02 at true 1x", 16, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 112))
    label(d, (1305, 361), "Approved-layout v01 1x", 15, GOLD)
    canvas.paste(rgb(PRIOR), (1305, 391))
    label(d, (20, 942), "Inspect hands, chair support, body scale, Lot 31 tag, left door geometry.", 16)
    label(d, (20, 976), "ImageGen source-derived study; not independent native-grid final art.", 15, GOLD)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
