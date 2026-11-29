#!/usr/bin/env python3
"""B08 source-derived 32-color review sheets, not native-grid final masters.

Do not overwrite owner-reviewed files. Each 4x display is a pixel-exact
nearest-neighbor expansion of the corresponding 314x206 opaque RGB preview.
"""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
SCALE = (1256, 824)
COLOR_COUNT = 32
SCENES = (
    ("bin_recess", "INCINERATOR BIN / BEFORE", "v03"),
    ("internal_gate", "PEDESTRIAN GATE", "v03"),
    ("nothing_to_hide_vignette", "NOTHING TO HIDE / DEATH VIGNETTE", "v01"),
)
VERSIONS = {
    "bin_recess": ("v01", "v02", "v03"),
    "internal_gate": ("v01", "v02", "v03"),
    "nothing_to_hide": ("v01", "v03", "v04"),
    "nothing_to_hide_vignette": ("v01",),
}
BG = "#101d27"
CREAM = "#f4e7d2"
MINT = "#a1ddc0"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def read_native(path: Path) -> Image.Image:
    im = Image.open(path)
    assert im.size == SIZE and im.mode == "RGB", (path, im.size, im.mode)
    assert len(im.getcolors(100000) or []) <= COLOR_COUNT, path
    return im


def new_native(source: Path) -> Image.Image:
    # Deliberately source-derived: point-sample at game resolution, then
    # quantize WITHOUT Floyd-Steinberg or patterned dithering.
    img = Image.open(source).convert("RGB")
    small = img.resize(SIZE, Image.Resampling.NEAREST)
    return small.quantize(colors=COLOR_COUNT, method=Image.Quantize.MEDIANCUT,
                          dither=Image.Dither.NONE).convert("RGB")


def save_if_missing(image: Image.Image, path: Path) -> None:
    if path.exists():
        return
    image.save(path, optimize=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b07-reference", type=Path,
                        help="optional approved B07 native PNG for comparison")
    args = parser.parse_args()

    strong = ImageFont.truetype(FONT_BOLD, 26)
    minor = ImageFont.truetype(FONT_NORMAL, 19)
    tiny = ImageFont.truetype(FONT_NORMAL, 15)
    natives = []
    for stem, title, active_version in SCENES:
        for version in VERSIONS[stem]:
            native_path = HERE / f"{stem}_design_{version}_314x206.png"
            native = new_native(HERE / f"{stem}_source_{version}.png")
            save_if_missing(native, native_path)

            zoom_path = HERE / f"{stem}_design_{version}_4x.png"
            native = read_native(native_path)
            zoom = native.resize(SCALE, Image.Resampling.NEAREST)
            save_if_missing(zoom, zoom_path)
            assert Image.open(zoom_path).convert("RGB").tobytes() == zoom.tobytes()

        native_path = HERE / f"{stem}_design_{active_version}_314x206.png"
        native = read_native(native_path)
        zoom = native.resize(SCALE, Image.Resampling.NEAREST)

        sheet_path = HERE / f"{stem}_{active_version}_1x_4x_review.png"
        if not sheet_path.exists():
            sheet = Image.new("RGB", (1712, 996), BG)
            draw = ImageDraw.Draw(sheet)
            draw.text((30, 21), f"B08 / {title} / NATIVE + EXACT 4X", font=strong, fill=CREAM)
            draw.text((30, 96), "TRUE 314x206", font=minor, fill=MINT)
            draw.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=minor, fill=MINT)
            sheet.paste(native, (30, 134))
            sheet.paste(zoom, (405, 134))
            sheet.save(sheet_path, optimize=True)
        natives.append((title, native))

    compare = HERE / "b08_active_vignette_native_b07_ch2_comparison.png"
    if not compare.exists():
        columns = natives[:]
        if args.b07_reference:
            columns.append(("APPROVED B07 / 32 COLORS", read_native(args.b07_reference)))
        ch2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
        if ch2.exists():
            columns.append(("SELECTED CH2 / CRAFT", Image.open(ch2).convert("RGB")))
        gap = 26
        width = 32 + len(columns) * (SIZE[0] + gap)
        sheet = Image.new("RGB", (width, 345), BG)
        draw = ImageDraw.Draw(sheet)
        draw.text((32, 20), "CHAPTER 5 / B08 / NATIVE STYLE CHECK", font=strong, fill=CREAM)
        for i, (title, native) in enumerate(columns):
            x = 32 + i * (SIZE[0] + gap)
            draw.text((x, 78), title, font=tiny, fill=MINT)
            sheet.paste(native, (x, 110))
        sheet.save(compare, optimize=True)

    deaths = [
        ("CH5 / B08 / NEW VIGNETTE", read_native(HERE / "nothing_to_hide_vignette_design_v01_314x206.png")),
        ("CH4 / PRESSED AND STEAMED", Image.open(ROOT / "assets/selected/art/deaths/pressed_and_steamed.png").convert("RGB")),
        ("CH4 / FOLDED FOR CONVENIENCE", Image.open(ROOT / "assets/selected/art/deaths/folded_for_convenience.png").convert("RGB")),
        ("CH4 / MADE TO MEASURE", Image.open(ROOT / "assets/selected/art/deaths/made_to_measure.png").convert("RGB")),
    ]
    death_compare = HERE / "b08_death_vignette_vs_approved_ch4_native.png"
    if not death_compare.exists():
        width = 32 + 4 * (SIZE[0] + 25)
        sheet = Image.new("RGB", (width, 350), BG)
        draw = ImageDraw.Draw(sheet)
        draw.text((32, 20), "B08 / FATALITY AS VIGNETTE / APPROVED CH4 COMPARISON", font=strong, fill=CREAM)
        for i, (label, pic) in enumerate(deaths):
            x = 32 + i * (SIZE[0] + 25)
            draw.text((x, 80), label, font=tiny, fill=MINT)
            sheet.paste(pic, (x, 115))
        sheet.save(death_compare, optimize=True)

    zoom_compare = HERE / "b08_death_vignette_vs_ch4_pressed_exact4x.png"
    if not zoom_compare.exists():
        sheet = Image.new("RGB", (2580, 940), BG)
        draw = ImageDraw.Draw(sheet)
        draw.text((32, 20), "B08 / NOTHING TO HIDE", font=strong, fill=CREAM)
        draw.text((1316, 20), "CH4 / PRESSED AND STEAMED / SELECTED", font=strong, fill=CREAM)
        for i in range(2):
            sheet.paste(deaths[i][1].resize(SCALE, Image.Resampling.NEAREST), (32 + i * 1284, 80))
        sheet.save(zoom_compare, optimize=True)

    for stem, _, _ in SCENES:
        print(f"PASS {stem}: 314x206 RGB <=32 colors, exact 4x")


if __name__ == "__main__":
    main()
