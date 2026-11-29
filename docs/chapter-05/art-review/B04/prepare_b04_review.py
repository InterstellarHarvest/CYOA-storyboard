#!/usr/bin/env python3
"""B04 crisp 314×206 design previews, reuse/continuity and Chapter-2 checks.

These are AI-reference-derived composition candidates, not independently
authored native pixel masters or game-selected art.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
B02 = HERE.parent / "B02"
CH2 = ROOT / "assets/selected/art/scenes/biology_park"
SIZE = (314, 206)
FOUR = (1256, 824)
SOURCES = {
    "behind_stands": HERE / "behind_stands_source_v01.webp",
    "demonstration_yard": HERE / "demonstration_yard_source_v01.webp",
}
REFERENCES = {
    "behind_stands": B02 / "pavilion_lawn_native_sharp_candidate_v02_314x206.png",
    "demonstration_yard": None,
}
CH2REF = {"behind_stands": "moving_forest.png", "demonstration_yard": "spore_garden.png"}


def ft(n, bold=False):
    face = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{face}", n)


def txt(d, xy, s, size=21, color="#a9bec0", bold=False):
    d.text(xy, s, font=ft(size, bold), fill=color)


def place(c, path, xy, expected):
    image = Image.open(path).convert("RGB")
    assert image.size == expected
    c.paste(image, xy)
    x, y = xy
    ImageDraw.Draw(c).rectangle((x-1, y-1, x+expected[0], y+expected[1]), outline="#91aeae")


def export():
    for name, src in SOURCES.items():
        source = Image.open(src).convert("RGB")
        native = source.resize(SIZE, Image.Resampling.NEAREST).quantize(
            colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE
        ).convert("RGB")
        out = HERE / f"{name}_crisp_design_v01_314x206.png"
        up = HERE / f"{name}_crisp_design_v01_4x.png"
        native.save(out, optimize=True)
        native.resize(FOUR, Image.Resampling.NEAREST).save(up, optimize=True)
        assert native.mode == "RGB" and native.size == SIZE
        assert len(native.getcolors(1_000_000) or []) == 64
        assert ImageChops.difference(Image.open(up), native.resize(FOUR, Image.Resampling.NEAREST)).getbbox() is None
        print(name, "RGB 314×206 / 64 colors", hashlib.sha256(out.read_bytes()).hexdigest())


def contact_sheet():
    w, h = 2720, 1877
    c = Image.new("RGB", (w, h), "#101b25")
    d = ImageDraw.Draw(c)
    txt(d, (67, 26), "OUT OF ORDER / CH05 B04 / ART REVIEW", 43, "#f4e6cb", True)
    txt(d, (67, 97), "PUBLIC PROTECTOR + MECHANICAL DOG  •  NEW COMPOSITIONS  •  UNSELECTED", 22, "#e4b68c", True)
    for r in ((39, 157, 2680, 591), (39, 612, 2680, 1523), (39, 1546, 2680, 1820)):
        d.rounded_rectangle(r, radius=14, fill="#1e303b")
    names = ("BEHIND THE STANDS / PROTECTOR", "MECHANICAL DOG DEMONSTRATION")
    for i, key in enumerate(SOURCES):
        x = 75 if i == 0 else 1388
        comparison = REFERENCES[key] or HERE / "behind_stands_crisp_design_v01_314x206.png"
        txt(d, (x, 174), names[i], 28, "#f4e6cb", True)
        txt(d, (x, 231), "B04 DESIGN / NATIVE 1×", 21, "#8cddbc", True)
        txt(d, (x+350, 231), "AREA CONTINUITY / NATIVE 1×", 20)
        place(c, HERE / f"{key}_crisp_design_v01_314x206.png", (x, 273), SIZE)
        place(c, comparison, (x+350, 273), SIZE)
        txt(d, (x, 505), "314 × 206 RGB; sharp source pixels; no smoothing", 20)
        txt(d, (x, 632), names[i] + " / EXACT 4×", 27, "#8cddbc", True)
        txt(d, (x, 675), "1256 × 824 nearest-neighbor • hard pixels", 20)
        place(c, HERE / f"{key}_crisp_design_v01_4x.png", (x, 710), FOUR)
    txt(d, (75, 1565), "CHAPTER 2 / APPROVED PIXEL CRAFT", 26, "#f4e6cb", True)
    place(c, CH2 / "moving_forest.png", (75, 1611), SIZE)
    place(c, CH2 / "spore_garden.png", (413, 1611), SIZE)
    txt(d, (790, 1620), "STABLE IMAGE REUSE", 25, "#8cddbc", True)
    txt(d, (790, 1667), "Stands: Protector assembly and stand-path narration", 20)
    txt(d, (790, 1711), "Yard: dog leash, heads, stunt and ball outcomes", 20)
    txt(d, (75, 1837), "Source-guided AI designs, 64-color point sampled. Hard edges are improved; native-grid craft and owner selection pending.", 19, "#e4b68c")
    out = HERE / "b04_v01_1x_4x_continuity_review.png"
    c.save(out, optimize=True)
    print(out, c.size)


def ch2_four():
    c = Image.new("RGB", (2720, 1985), "#101b25")
    d = ImageDraw.Draw(c)
    txt(d, (65, 27), "OUT OF ORDER / B04 / CHAPTER 2 STYLE CHECK", 42, "#f4e6cb", True)
    txt(d, (65, 93), "ALL FOUR IMAGES AT EXACT 4× nearest-neighbor from 314×206 RGB; identical scale", 22)
    for i, key in enumerate(SOURCES):
        top = 153 + 903*i
        d.rounded_rectangle((39, top, 2680, top+875), radius=14, fill="#1e303b")
        txt(d, (75, top+16), "CH5 " + key.upper().replace("_", " ") + " / B04 DESIGN", 26, "#e4b68c", True)
        txt(d, (1388, top+16), "CH2 " + CH2REF[key].removesuffix(".png").upper().replace("_", " ") + " / SELECTED", 26, "#8cddbc", True)
        place(c, HERE / f"{key}_crisp_design_v01_4x.png", (75, top+48), FOUR)
        ref = Image.open(CH2 / CH2REF[key]).convert("RGB")
        assert ref.size == SIZE
        c.paste(ref.resize(FOUR, Image.Resampling.NEAREST), (1388, top+48))
    txt(d, (75, 1952), "Unselected source-derived designs. Technical format does not independently validate hand-authored pixel craft.", 19, "#e4b68c")
    out = HERE / "b04_v01_equal_4x_ch2_craft_compare.png"
    c.save(out, optimize=True)
    print(out, c.size)


if __name__ == "__main__":
    export()
    contact_sheet()
    ch2_four()
