#!/usr/bin/env python3
"""Native-size B03 *design* previews and exact Chapter 2 pixel-scale checks.

Distinct AI-produced high-resolution references are point-sampled to avoid
the softness Nate flagged in B02. These are crisp design candidates, not
independently painted final native-grid art or selected game assets.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
B02 = HERE.parent / "B02"
CH2 = ROOT / "assets/selected/art/scenes/biology_park"
NATIVE = (314, 206)
ZOOM = (1256, 824)
SOURCES = {
    "restroom_rear": HERE / "restroom_rear_source_v01.webp",
    "keeper_pond": HERE / "keeper_pond_source_v01.webp",
}
COMPARISONS = {
    "restroom_rear": B02 / "brick_restroom_front_native_sharp_candidate_v02_314x206.png",
    "keeper_pond": B02 / "pavilion_lawn_native_sharp_candidate_v02_314x206.png",
}
CH2_REF = {"restroom_rear": "moving_forest.png", "keeper_pond": "spore_garden.png"}


def ft(size, bold=False):
    family = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{family}", size)


def lbl(d, xy, t, size=21, c="#a6babb", bold=False):
    d.text(xy, t, font=ft(size, bold), fill=c)


def paste(canvas, source, xy, size):
    im = Image.open(source).convert("RGB")
    assert im.size == size, (source, im.size)
    canvas.paste(im, xy)
    x, y = xy
    ImageDraw.Draw(canvas).rectangle((x-1, y-1, x+size[0], y+size[1]), outline="#95aaab")


def export():
    for scene, path in SOURCES.items():
        hi = Image.open(path).convert("RGB")
        preview = hi.resize(NATIVE, Image.Resampling.NEAREST).quantize(
            colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
        ).convert("RGB")
        native = HERE / f"{scene}_crisp_design_v01_314x206.png"
        four = HERE / f"{scene}_crisp_design_v01_4x.png"
        preview.save(native, optimize=True)
        preview.resize(ZOOM, Image.Resampling.NEAREST).save(four, optimize=True)
        assert len(preview.getcolors(1_000_000) or []) == 64
        assert ImageChops.difference(Image.open(four), preview.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
        print(scene, "314x206 RGB 64 colors", hashlib.sha256(native.read_bytes()).hexdigest())


def compact():
    canvas = Image.new("RGB", (2720, 1877), "#101a24")
    d = ImageDraw.Draw(canvas)
    lbl(d, (66, 27), "OUT OF ORDER  /  CH05  /  B03 ART REVIEW", 44, "#f4e9cf", True)
    lbl(d, (66, 97), "CRISP POINT-SAMPLED CONCEPTS  •  REUSE FIRST  •  UNSELECTED", 24, "#e4b68c", True)
    d.rounded_rectangle((39, 157, 2680, 590), radius=15, fill="#20313c")
    d.rounded_rectangle((39, 612, 2680, 1523), radius=15, fill="#20313c")
    d.rounded_rectangle((39, 1546, 2680, 1820), radius=15, fill="#20313c")
    titles = ["RESTROOM REAR / SERVICE CHANNEL", "KEEPER POND / STATIC DUCK"]
    for i, scene in enumerate(SOURCES):
        x = 75 if i == 0 else 1388
        lbl(d, (x, 176), titles[i], 29, "#f4e9cf", True)
        lbl(d, (x, 232), "NEW B03 / TRUE 1×", 21, "#8fdabc", True)
        lbl(d, (x+346, 232), "B02 CONTINUITY / TRUE 1×", 20)
        paste(canvas, HERE / f"{scene}_crisp_design_v01_314x206.png", (x, 273), NATIVE)
        paste(canvas, COMPARISONS[scene], (x+347, 273), NATIVE)
        lbl(d, (x, 502), "Both 314 × 206; context is not the same viewpoint", 20)
        lbl(d, (x, 633), titles[i] + "  /  4×", 27, "#8fdabc", True)
        lbl(d, (x, 672), "1256 × 824 nearest-neighbor • no softness filter", 20)
        paste(canvas, HERE / f"{scene}_crisp_design_v01_4x.png", (x, 708), ZOOM)
    lbl(d, (74, 1567), "APPROVED CHAPTER 2  /  PIXEL CRAFT REFERENCE", 25, "#f4e9cf", True)
    paste(canvas, CH2 / "moving_forest.png", (74, 1613), NATIVE)
    paste(canvas, CH2 / "spore_garden.png", (412, 1613), NATIVE)
    lbl(d, (790, 1618), "REUSE ALIASES / UNCHANGED IMAGE", 24, "#8fdabc", True)
    lbl(d, (790, 1663), "Rear: service passage + keeper hut conversations", 21)
    lbl(d, (790, 1707), "Pond: failure, reeds, rescue narration", 21)
    lbl(d, (74, 1837), "High-res AI reference → exact-size hard-edge point sampling → 64-color. These are composition reviews, not final native artistry.", 19, "#e4b68c")
    out = HERE / "b03_v01_1x_4x_b02_continuity_review.png"
    canvas.save(out, optimize=True)
    print(out, canvas.size)


def equal_four():
    canvas = Image.new("RGB", (2720, 1985), "#101a24")
    d = ImageDraw.Draw(canvas)
    lbl(d, (66, 27), "OUT OF ORDER / B03 / CHAPTER 2 STYLE CHECK", 42, "#f4e9cf", True)
    lbl(d, (66, 93), "ALL IMAGES: 314×206 source shown at exact 4× nearest-neighbor; no resampling softness", 22)
    for i, scene in enumerate(SOURCES):
        top = 153 + i * 903
        d.rounded_rectangle((39, top, 2680, top + 875), radius=14, fill="#20313c")
        lbl(d, (75, top+16), "CH5 " + scene.upper().replace("_", " ") + " / DESIGN", 27, "#e4b68c", True)
        lbl(d, (1388, top+16), "CH2 " + CH2_REF[scene].removesuffix(".png").upper().replace("_", " ") + " / SELECTED", 27, "#8fdabc", True)
        paste(canvas, HERE / f"{scene}_crisp_design_v01_4x.png", (75, top+48), ZOOM)
        ref = Image.open(CH2 / CH2_REF[scene]).convert("RGB")
        assert ref.size == NATIVE
        canvas.paste(ref.resize(ZOOM, Image.Resampling.NEAREST), (1388, top+48))
    lbl(d, (75, 1953), "B03 is a hard-edged source-derived design candidate, not owner-selected game art.", 20, "#e4b68c")
    out = HERE / "b03_v01_equal_4x_ch2_craft_compare.png"
    canvas.save(out, optimize=True)
    print(out, canvas.size)


if __name__ == "__main__":
    export()
    compact()
    equal_four()
