#!/usr/bin/env python3
"""Build B11 native-resolution death-vignette candidates and review sheets."""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
DISPLAY_2X = (628, 412)
ZOOM = (1256, 824)
COLORS = 40
VIGNETTES = (
    ("perimeter_complete", "PERIMETER COMPLETE", "v01", "v01"),
    ("perimeter_complete", "PERIMETER COMPLETE", "v02", "v02"),
    ("perimeter_complete", "PERIMETER COMPLETE", "v03", "v02"),
    ("please_remain_dispersed", "PLEASE REMAIN DISPERSED", "v01", "v01"),
)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def save_new(im: Image.Image, path: Path) -> None:
    """Keep each generated version immutable and reproducible."""
    if path.exists():
        previous = Image.open(path).convert("RGB")
        assert previous.size == im.size and previous.tobytes() == im.tobytes(), path
    else:
        im.save(path, optimize=True)


def checked_native(path: Path) -> Image.Image:
    im = Image.open(path)
    assert im.mode == "RGB" and im.size == SIZE, (path, im.mode, im.size)
    return im


def fence_with_warm_leather(sampled: Image.Image) -> Image.Image:
    """Preserve small shoe and fabric accents in a 40-color scene palette.

    Global median cut spends almost all colors on the much larger green fence,
    mapping chestnut leather to gray-brown. Reserve six colors in tightly
    bounded source-derived regions: four shoe leathers and two coat fabrics.
    The other 34 colors describe the fence and pavement, without dithering.
    """
    result = sampled.quantize(colors=34, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).convert("RGB")
    original, dest = sampled.load(), result.load()
    leather = ((74, 38, 27), (107, 55, 35), (150, 78, 48), (190, 111, 65))
    for y in range(163, 200):
        for x in range(153, 230):
            r, g, b = original[x, y]
            if r >= 55 and r > g * 1.32 and g > b * 1.09:
                dest[x, y] = leather[0 if r < 85 else 1 if r < 124 else 2 if r < 174 else 3]
    cloth = ((174, 108, 73), (211, 148, 94))
    for y in range(54, 146):
        for x in range(107, 165):
            r, g, b = original[x, y]
            if r >= 125 and r > g * 1.2 and g > b * 1.12:
                dest[x, y] = cloth[0 if r < 188 else 1]
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b08-dir", type=Path, required=True)
    parser.add_argument("--b10-dir", type=Path, required=True)
    args = parser.parse_args()
    title = ImageFont.truetype(BOLD, 25)
    label = ImageFont.truetype(NORMAL, 16)
    small = ImageFont.truetype(NORMAL, 14)
    active = []

    for stem, name, version, source_version in VIGNETTES:
        source = Image.open(HERE / f"{stem}_source_{source_version}.png").convert("RGB")
        sample = source.resize(SIZE, Image.Resampling.NEAREST)
        im = (fence_with_warm_leather(sample) if stem == "perimeter_complete" and version == "v03"
              else sample.quantize(colors=COLORS, method=Image.Quantize.MEDIANCUT,
                                   dither=Image.Dither.NONE).convert("RGB"))
        native_path = HERE / f"{stem}_design_{version}_314x206.png"
        save_new(im, native_path)
        assert checked_native(native_path).tobytes() == im.tobytes()
        assert len(im.getcolors(100000) or []) <= COLORS
        enlarged = im.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(enlarged, HERE / f"{stem}_design_{version}_4x.png")
        assert Image.open(HERE / f"{stem}_design_{version}_4x.png").convert("RGB").tobytes() == enlarged.tobytes()

        sheet = Image.new("RGB", (1712, 996), BG)
        d = ImageDraw.Draw(sheet)
        d.text((30, 21), f"B11 / {name} / FATALITY VIGNETTE / NATIVE + EXACT 4X",
               font=title, fill=INK)
        d.text((30, 96), "TRUE 314x206", font=label, fill=MINT)
        d.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=label, fill=MINT)
        sheet.paste(im, (30, 134))
        sheet.paste(enlarged, (405, 134))
        save_new(sheet, HERE / f"{stem}_{version}_1x_4x_review.png")
        if stem != "perimeter_complete" or version == "v03":
            active.append((f"B11 / {name}", im))
        print(f"PASS {stem} {version}: native RGB {SIZE}, <= {COLORS} colors, exact nearest-neighbor 4x")

    precedents = active + [
        ("APPROVED B08 / NOTHING TO HIDE", checked_native(args.b08_dir / "nothing_to_hide_vignette_design_v01_314x206.png")),
        ("SELECTED CH4 / PRESSED", checked_native(ROOT / "assets/selected/art/deaths/pressed_and_steamed.png")),
        ("SELECTED CH4 / FOLDED", checked_native(ROOT / "assets/selected/art/deaths/folded_for_convenience.png")),
    ]
    width = 32 + len(precedents) * (SIZE[0] + 26)
    sheet = Image.new("RGB", (width, 340), BG)
    d = ImageDraw.Draw(sheet)
    d.text((32, 20), "B11 / TWO DEATH VIGNETTES VS APPROVED B08 + SELECTED CH4 / NATIVE 1X", font=title, fill=INK)
    for i, (name, im) in enumerate(precedents):
        x = 32 + i * (SIZE[0] + 26)
        d.text((x, 76), name, font=small, fill=MINT)
        sheet.paste(im, (x, 106))
    save_new(sheet, HERE / "b11_v03_death_vignettes_vs_b08_ch4_native.png")

    revision = [
        ("B11 / FENCE V01 / MUTED", checked_native(HERE / "perimeter_complete_design_v01_314x206.png")),
        ("B11 / FENCE V03 / GREEN + BROWN", checked_native(HERE / "perimeter_complete_design_v03_314x206.png")),
        ("APPROVED B10 / FENCE", checked_native(args.b10_dir / "rising_fence_design_v01_314x206.png")),
        ("APPROVED B08 / FATALITY", checked_native(args.b08_dir / "nothing_to_hide_vignette_design_v01_314x206.png")),
    ]
    sheet = Image.new("RGB", (32 + len(revision) * (SIZE[0] + 26), 340), BG)
    d = ImageDraw.Draw(sheet)
    d.text((32, 20), "B11 / PERIMETER COMPLETE / COLOR REVISION VS APPROVED REFERENCES / NATIVE 1X", font=title, fill=INK)
    for i, (name, im) in enumerate(revision):
        x = 32 + i * (SIZE[0] + 26)
        d.text((x, 76), name, font=small, fill=MINT)
        sheet.paste(im, (x, 106))
    save_new(sheet, HERE / "perimeter_complete_v01_vs_v03_native.png")

    # Fatality popup convention: native 314x206 displays at exactly 2x
    # (628x412), not the 4x detail-review enlargement above.
    gameplay = (
        ("PERIMETER COMPLETE V03", checked_native(HERE / "perimeter_complete_design_v03_314x206.png"), "perimeter_complete_design_v03_2x.png"),
        ("PLEASE REMAIN DISPERSED V01", checked_native(HERE / "please_remain_dispersed_design_v01_314x206.png"), "please_remain_dispersed_design_v01_2x.png"),
    )
    sheet = Image.new("RGB", (1330, 530), BG)
    d = ImageDraw.Draw(sheet)
    d.text((26, 16), "B11 / FATALITY VIGNETTES / ACTUAL IN-GAME 2X DISPLAY / 628x412", font=title, fill=INK)
    for i, (name, im, filename) in enumerate(gameplay):
        enlarged = im.resize(DISPLAY_2X, Image.Resampling.NEAREST)
        save_new(enlarged, HERE / filename)
        assert Image.open(HERE / filename).convert("RGB").tobytes() == enlarged.tobytes()
        x = 26 + i * 654
        d.text((x, 74), name, font=label, fill=MINT)
        sheet.paste(enlarged, (x, 107))
    save_new(sheet, HERE / "b11_both_fatalities_actual_gameplay_2x.png")


if __name__ == "__main__":
    main()
