#!/usr/bin/env python3
"""Make a single compact visual approval checkpoint, with exact 1× and 4× art.

The canvas is presentation only. Original PNGs are pasted pixel-for-pixel;
no resizing takes place in this sheet generator. Adapt the same layout for
later item/NPC/dialogue-background batches with their locked native sizes.
"""

from __future__ import annotations

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
OUT = HERE / "b01_v06_1x_4x_production_review_sheet.png"
W, H = 2720, 1890
BG = "#111b25"
SURFACE = "#1d2c37"
INK = "#f2e5ca"
MUTED = "#9eafb3"
MINT = "#92d9bb"
ORANGE = "#e0af7e"


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    face = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{face}", size)


def label(draw: ImageDraw.ImageDraw, xy, value: str, *, size: int = 23, color: str = MUTED, bold: bool = False) -> None:
    draw.text(xy, value, font=font(size, bold), fill=color)


def paste_native(canvas: Image.Image, path: Path, xy, expected=(314, 206)) -> None:
    image = Image.open(path).convert("RGB")
    assert image.size == expected, (path.name, image.size)
    canvas.paste(image, xy)
    border = ImageDraw.Draw(canvas)
    x, y = xy
    border.rectangle((x - 1, y - 1, x + expected[0], y + expected[1]), outline="#a6b8b0", width=1)


def render() -> None:
    canvas = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(canvas)
    d.rounded_rectangle((40, 160, W - 40, 585), radius=15, fill=SURFACE)
    d.rounded_rectangle((40, 605, W - 40, 1516), radius=15, fill=SURFACE)
    d.rounded_rectangle((40, 1537, W - 40, 1833), radius=15, fill=SURFACE)
    label(d, (65, 35), "OUT OF ORDER  /  CHAPTER 05  /  B01", size=49, color=INK, bold=True)
    label(d, (65, 109), "V06 NATIVE MATERIAL PASS  •  CANDIDATES ONLY  •  NOT SELECTED", size=24, color=ORANGE, bold=True)

    col_x = [75, 1388]
    ids = ["park_edge", "secluded_shrubs"]
    names = ["A  PARK EDGE", "B  SECLUDED SHRUBS"]
    for x, scene, title in zip(col_x, ids, names):
        label(d, (x, 182), title, size=34, color=INK, bold=True)
        label(d, (x, 237), "APPROVED DESIGN v05 — 1×", size=21)
        label(d, (x + 350, 237), "NATIVE PASS v06 — 1×", size=22, color=MINT, bold=True)
        paste_native(canvas, HERE / f"{scene}_detail_concept_v05_314x206.png", (x, 274))
        paste_native(canvas, HERE / f"{scene}_native_material_review_v06_314x206.png", (x + 350, 274))
        label(d, (x, 503), "Both 314 × 206 RGB. True source pixel size.", size=21)
        label(d, (x, 624), title + "  /  NATIVE v06", size=30, color=MINT, bold=True)
        label(d, (x, 670), "4× nearest-neighbor  •  1256 × 824", size=22)
        paste_native(canvas, HERE / f"{scene}_native_material_review_v06_4x.png", (x, 712), (1256, 824))

    label(d, (75, 1555), "APPROVED CHAPTER 2 STYLE REFERENCE  /  ORIGINAL 1×", size=26, color=INK, bold=True)
    ref = ROOT / "assets/selected/art/scenes/biology_park"
    paste_native(canvas, ref / "formal_entrance.png", (75, 1605))
    paste_native(canvas, ref / "moving_forest.png", (415, 1605))
    label(d, (770, 1611), "Formal Entrance + Moving Forest", size=24, color=MINT)
    label(d, (770, 1651), "Compare outline density, small clusters, material ramps.", size=20)
    label(d, (1388, 1600), "REUSE PLAN", size=25, color=INK, bold=True)
    label(d, (1388, 1642), "A: ordinary arrival • no visible hazard", size=23)
    label(d, (1388, 1686), "B: discovery, squirrels, pre-fatality", size=23)
    label(d, (1388, 1730), "Same PNG across each narrative beat; no overlay.", size=20)
    label(d, (75, 1855), "v06 is a native-grid material paintover, still source-guided and unselected. Nothing registered or merged.", size=19)
    canvas.save(OUT, optimize=True)
    print(f"{OUT}: {W}×{H} RGB")


if __name__ == "__main__":
    render()
