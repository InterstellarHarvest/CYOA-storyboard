#!/usr/bin/env python3
"""Boiler Room v04 dark-grille edit; source-derived review only."""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "boiler_room_grille_source_v04.png"
SELECTED = ROOT / "assets/selected/art/scenes/grand_bellevue/boiler_room.png"
P30 = HERE.parent / "pilot30/boiler_room_rebuild_v02_48c_1x.png"
P55 = HERE.parent / "pilot55/boiler_room_detail_v03_48c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SELECTED_HASH = "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, GOLD, MINT, WHITE = (16, 29, 35), (210, 180, 119), (147, 204, 181), (235, 237, 231)


def rgb(path):
    with Image.open(path) as opened:
        return opened.convert("RGB")


def label(d, pos, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(pos, words, font=font, fill=color)


def verify():
    assert sha256(SELECTED.read_bytes()).hexdigest() == SELECTED_HASH
    for p in (SELECTED, P30, P55, CH2, CH5):
        with Image.open(p) as im:
            assert im.mode == "RGB" and im.size == SIZE, p
    with Image.open(SOURCE) as im:
        assert im.mode == "RGB" and im.width >= 1000 and im.height >= 700


def build():
    verify()
    native = rgb(SOURCE).resize(SIZE, Image.Resampling.NEAREST)
    for colors in (48, 64):
        stem = f"boiler_room_grille_v04_{colors}c"
        img = native.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).convert("RGB")
        assert img.size == SIZE and len(img.getcolors(65536)) <= colors
        img.save(HERE / f"{stem}_1x.png")
        zoomed = img.resize(ZOOM, Image.Resampling.NEAREST)
        assert zoomed.resize(SIZE, Image.Resampling.NEAREST).tobytes() == img.tobytes()
        zoomed.save(HERE / f"{stem}_exact4x.png")
        detail(stem)
        print(f"{stem}: {len(img.getcolors(65536))} RGB colors; exact nearest 4x")
    compare()


def compare():
    canvas = Image.new("RGB", (1406, 680), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), "CH4 BOILER ROOM / CHAINED DOOR GRILLE REPAIR / REVIEW ONLY", 21)
    label(d, (20, 57), "P30 liked style preserved; P55 checkerboard replaced with quiet steel bars", 15, MINT)
    rows = [
        [("CH4 / SELECTED ORIGINAL", SELECTED), ("P30 / v02 48C BASE", P30),
         ("P55 / v03 CHECKER", P55),
         ("P57 / v04 48C GRILLE", HERE / "boiler_room_grille_v04_48c_1x.png")],
        [("CH2 / APPROVED CRAFT", CH2), ("CH5 B10 / APPROVED", CH5),
         ("P57 / v04 48C", HERE / "boiler_room_grille_v04_48c_1x.png"),
         ("P57 / v04 64C ALT", HERE / "boiler_room_grille_v04_64c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        for i, (caption, path) in enumerate(row):
            x, y = 24 + 346 * i, 141 + 272 * ri
            label(d, (x, y - 28), caption, 12, GOLD)
            canvas.paste(rgb(path), (x, y))
    label(d, (24, 644), "Actual 314x206 | source-derived | no selected art or game changes", 15, MINT)
    canvas.save(HERE / "boiler_room_grille_v04_ch2_ch5_1x_comparison.png")


def detail(stem):
    canvas = Image.new("RGB", (1620, 1040), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (20, 18), f"CH4 BOILER ROOM / {stem} / UNSELECTED EXACT 4x", 21)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (20, 76))
    label(d, (1305, 82), "v04 at true 1x", 15, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1305, 112))
    label(d, (1305, 361), "Pilot 55 v03 / 1x", 15, GOLD)
    canvas.paste(rgb(P55), (1305, 391))
    label(d, (20, 943), "Inspect dark grille bars and chain connection against P30/P55 at true 1x.", 16)
    label(d, (20, 977), "New generated-source variant; not owner-selected or independently native-painted.", 15, GOLD)
    canvas.save(HERE / f"{stem}_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
