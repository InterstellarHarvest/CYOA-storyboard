#!/usr/bin/env python3
"""Reproducible B23 OFF TARGET death-vignette design and review proofs.

Native canvas is 314x206. Fatality gameplay uses nearest 2x (628x412),
while the nearest 4x version is inspection-only. This is a source-derived
design study, not a hand-pixeled production master.
"""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
SIZE = (314, 206)
GAMEPLAY = (628, 412)
INSPECTION = (1256, 824)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
RED = (192, 49, 36)  # Approved B10/B22 red-mat accent.
SHOE_LEATHERS = ((74, 38, 27), (107, 55, 35),
                 (150, 78, 48), (190, 111, 65))  # Approved B11 shoe shades.


def checked_native(path: Path) -> Image.Image:
    image = Image.open(path)
    assert image.mode == "RGB" and image.size == SIZE, (path, image.mode, image.size)
    return image


def save_new(image: Image.Image, path: Path) -> None:
    if path.exists():
        old = Image.open(path).convert("RGB")
        assert old.size == image.size and old.tobytes() == image.tobytes(), path
    else:
        image.save(path, optimize=True)


def reduce_native(source: Image.Image) -> Image.Image:
    sample = source.resize(SIZE, Image.Resampling.NEAREST)
    # Reserve a handful of approved saturated accents so a mostly pale
    # still-life cannot wash out the mat or the single dropped leather shoe.
    result = sample.quantize(colors=34, method=Image.Quantize.MEDIANCUT,
                             dither=Image.Dither.NONE).convert("RGB")
    original, dest = sample.load(), result.load()
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            r, g, b = original[x, y]
            if x < 192 and r > 120 and r > 1.6*g and r > 1.5*b:
                dest[x, y] = RED
            elif 177 <= x < 306 and 115 <= y < 197 and r >= 55 and r > 1.32*g and g > 1.05*b:
                dest[x, y] = SHOE_LEATHERS[0 if r < 85 else 1 if r < 124 else 2 if r < 174 else 3]
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b22-dir", type=Path, required=True)
    parser.add_argument("--b11-dir", type=Path, required=True)
    parser.add_argument("--b08-dir", type=Path, required=True)
    args = parser.parse_args()

    source = Image.open(HERE / "off_target_source_v01.png").convert("RGB")
    native = reduce_native(source)
    used = {color for _count, color in native.getcolors(1000000) or []}
    assert len(used) <= 40, len(used)
    assert RED in used and all(c in used for c in SHOE_LEATHERS[1:]), used
    save_new(native, HERE / "off_target_vignette_design_v01_314x206.png")
    assert checked_native(HERE / "off_target_vignette_design_v01_314x206.png").tobytes() == native.tobytes()

    two = native.resize(GAMEPLAY, Image.Resampling.NEAREST)
    four = native.resize(INSPECTION, Image.Resampling.NEAREST)
    save_new(two, HERE / "off_target_vignette_design_v01_2x.png")
    save_new(four, HERE / "off_target_vignette_design_v01_4x.png")
    assert Image.open(HERE / "off_target_vignette_design_v01_2x.png").convert("RGB").tobytes() == two.tobytes()
    assert Image.open(HERE / "off_target_vignette_design_v01_4x.png").convert("RGB").tobytes() == four.tobytes()

    large = ImageFont.truetype(BOLD, 24)
    small = ImageFont.truetype(NORMAL, 15)
    detailed = Image.new("RGB", (1712, 994), BG)
    d = ImageDraw.Draw(detailed)
    d.text((30, 22), "B23 / OFF TARGET / AFTERMATH VIGNETTE / NATIVE + EXACT 4X", font=large, fill=INK)
    d.text((30, 92), f"TRUE 314x206 / {len(used)} COLORS", font=small, fill=MINT)
    d.text((405, 92), "1256x824 / INSPECTION ONLY / NEAREST", font=small, fill=MINT)
    detailed.paste(native, (30, 134))
    detailed.paste(four, (405, 134))
    save_new(detailed, HERE / "off_target_v01_native_and_4x_review.png")

    actual = Image.new("RGB", (940, 538), BG)
    d = ImageDraw.Draw(actual)
    d.text((26, 18), "B23 / OFF TARGET / ACTUAL GAMEPLAY 2X", font=large, fill=INK)
    d.text((26, 78), "628x412 / EXACT NEAREST-NEIGHBOR / NO TEXT BAKED IN", font=small, fill=MINT)
    actual.paste(two, (26, 110))
    save_new(actual, HERE / "off_target_v01_actual_gameplay_2x_review.png")

    refs = [
        ("B23 / OFF TARGET", native),
        ("B22 / LANDING", checked_native(args.b22_dir / "service_road_landing_design_v02_314x206.png")),
        ("B11 / FENCE DEATH", checked_native(args.b11_dir / "perimeter_complete_design_v03_314x206.png")),
        ("B11 / FOAM DEATH", checked_native(args.b11_dir / "please_remain_dispersed_design_v01_314x206.png")),
        ("B08 / BIN DEATH", checked_native(args.b08_dir / "nothing_to_hide_vignette_design_v03_314x206.png")),
    ]
    comparison = Image.new("RGB", (1740, 340), BG)
    d = ImageDraw.Draw(comparison)
    d.text((26, 20), "B23 / VIGNETTE VS APPROVED CH5 DEATHS + LANDING / TRUE NATIVE 1X", font=large, fill=INK)
    for i, (label, picture) in enumerate(refs):
        x = 26 + i*340
        d.text((x, 78), label, font=small, fill=MINT)
        comparison.paste(picture, (x, 110))
    save_new(comparison, HERE / "b23_off_target_vs_approved_ch5_native.png")
    print(f"PASS OFF TARGET: 314x206 opaque RGB, {len(used)} colors; gameplay nearest 2x, inspection nearest 4x")


if __name__ == "__main__":
    main()
