#!/usr/bin/env python3
"""Publish B02 hard-edge native candidates and exact Chapter 2 review checks."""

from __future__ import annotations

import hashlib
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park"
NATIVE = (314, 206)
FOUR = (1256, 824)
SCENES = ("pavilion_lawn", "brick_restroom_front")
TITLES = ("PAVILION LAWN", "BRICK RESTROOM FRONT")
REFS = ("spore_garden.png", "formal_entrance.png")


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def label(d, xy, t, size=23, col="#a9bdbe", bold=False):
    d.text(xy, t, font=font(size, bold), fill=col)


def paste(canvas, path, where, expected):
    im = Image.open(path).convert("RGB")
    assert im.size == expected, (path, im.size)
    canvas.paste(im, where)
    d = ImageDraw.Draw(canvas)
    x, y = where
    d.rectangle((x - 1, y - 1, x + expected[0], y + expected[1]), outline="#97acaa")


def write_candidates():
    for scene in SCENES:
        image = Image.open(HERE / f"{scene}_sharp_point_review_v02_314x206.png").convert("RGB")
        assert image.size == NATIVE
        native = HERE / f"{scene}_native_sharp_candidate_v02_314x206.png"
        zoom = HERE / f"{scene}_native_sharp_candidate_v02_4x.png"
        image.save(native, optimize=True)
        image.resize(FOUR, Image.Resampling.NEAREST).save(zoom, optimize=True)
        assert ImageChops.difference(Image.open(zoom), image.resize(FOUR, Image.Resampling.NEAREST)).getbbox() is None
        assert len(image.getcolors(100_000) or []) == 64
        print(scene, "RGB 314×206", "sha256", hashlib.sha256(native.read_bytes()).hexdigest())


def compact_sheet():
    W, H = 2720, 1877
    canvas = Image.new("RGB", (W, H), "#101a24")
    d = ImageDraw.Draw(canvas)
    label(d, (67, 28), "OUT OF ORDER / CH05 B02 / CRISP PIXEL REVIEW", 42, "#f5e8cd", True)
    label(d, (67, 97), "APPROVED COMPOSITIONS  •  V02 HARD EDGE  •  UNSELECTED", 24, "#e6b58b", True)
    d.rounded_rectangle((39, 158, 2680, 589), radius=14, fill="#1e2e39")
    d.rounded_rectangle((39, 612, 2680, 1522), radius=14, fill="#1e2e39")
    d.rounded_rectangle((39, 1547, 2680, 1820), radius=14, fill="#1e2e39")
    for i, scene in enumerate(SCENES):
        x = 74 if i == 0 else 1388
        label(d, (x, 176), TITLES[i], 30, "#f5e8cd", True)
        label(d, (x, 231), "V01 SOFTER DESIGN / 1×", 21)
        label(d, (x + 347, 231), "V02 CRISP POINT / 1×", 21, "#96debd", True)
        paste(canvas, HERE / f"{scene}_design_v01_314x206.png", (x, 270), NATIVE)
        paste(canvas, HERE / f"{scene}_native_sharp_candidate_v02_314x206.png", (x + 347, 270), NATIVE)
        label(d, (x, 501), "Both 314 × 206 RGB; originals shown without scaling", 20)
        label(d, (x, 631), TITLES[i] + "  /  V02 EXACT 4×", 28, "#96debd", True)
        label(d, (x, 672), "1256 × 824 nearest-neighbor; no smoothing", 21)
        paste(canvas, HERE / f"{scene}_native_sharp_candidate_v02_4x.png", (x, 709), FOUR)
    label(d, (75, 1568), "APPROVED CHAPTER 2  /  NATIVE REFERENCES", 25, "#f5e8cd", True)
    paste(canvas, CH2 / "spore_garden.png", (75, 1610), NATIVE)
    paste(canvas, CH2 / "moving_forest.png", (415, 1610), NATIVE)
    label(d, (790, 1618), "SHARPNESS FIX", 25, "#96debd", True)
    label(d, (790, 1662), "Point-sampled virtual-pixel source; 64 colors", 21)
    label(d, (790, 1707), "No antialiasing/downscale softening in native export", 21)
    label(d, (1388, 1618), "REUSE", 25, "#f5e8cd", True)
    label(d, (1388, 1662), "Pavilion = stand + cabinet story beats", 21)
    label(d, (1388, 1707), "Restroom exterior = interior text-led transition", 21)
    label(d, (73, 1837), "V02 remains source-guided; owner design approval does not yet select final native art.", 20, "#e6b58b")
    out = HERE / "b02_v02_1x_4x_crisp_review_sheet.png"
    canvas.save(out, optimize=True)
    print(out)


def equal_four():
    W, H = 2720, 1985
    canvas = Image.new("RGB", (W, H), "#101a24")
    d = ImageDraw.Draw(canvas)
    label(d, (65, 26), "OUT OF ORDER / B02 V02 / CH2 PIXEL CRAFT", 42, "#f5e8cd", True)
    label(d, (65, 94), "ALL IMAGES: exact 4× nearest-neighbor of original 314 × 206. Compare material pixels at identical scale.", 21)
    for i, (scene, title, ch2) in enumerate(zip(SCENES, TITLES, REFS)):
        top = 153 + i * 903
        d.rounded_rectangle((39, top, 2680, top + 875), radius=14, fill="#1e2e39")
        label(d, (75, top + 17), "CH5 " + title + "  /  V02", 27, "#e6b58b", True)
        label(d, (1388, top + 17), "CH2 " + ch2.removesuffix(".png").upper().replace("_", " ") + "  /  SELECTED", 27, "#96debd", True)
        paste(canvas, HERE / f"{scene}_native_sharp_candidate_v02_4x.png", (75, top + 48), FOUR)
        ref = Image.open(CH2 / ch2).convert("RGB")
        assert ref.size == NATIVE
        canvas.paste(ref.resize(FOUR, Image.Resampling.NEAREST), (1388, top + 48))
    label(d, (75, 1951), "Candidate source was AI pixel-style edit + point resample; no claim of native-grid hand-authorship.", 20, "#e6b58b")
    out = HERE / "b02_v02_equal_4x_ch2_craft_compare.png"
    canvas.save(out, optimize=True)
    print(out)


if __name__ == "__main__":
    write_candidates()
    compact_sheet()
    equal_four()
