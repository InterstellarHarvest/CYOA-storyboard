#!/usr/bin/env python3
"""B09 v02 source-derived native designs and comparisons; not native hand-pixel art."""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
ZOOM = (1256, 824)
SCENES = (
    ("property_return", "PROPERTY RETURN STATION", 40),
    ("later_park_paths", "THREE-WAY PARK JUNCTION", 40),
    ("closed_to_public_vignette", "CLOSED TO THE PUBLIC / DEATH VIGNETTE", 40),
)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load_native(path: Path, max_colors: int | None = None) -> Image.Image:
    im = Image.open(path)
    assert im.mode == "RGB" and im.size == SIZE, (path, im.mode, im.size)
    if max_colors is not None:
        assert len(im.getcolors(100000) or []) <= max_colors, path
    return im


def save_new(im: Image.Image, path: Path) -> None:
    if path.exists():
        existing = Image.open(path).convert("RGB")
        if existing.size == im.size and existing.tobytes() == im.tobytes():
            return
        raise FileExistsError(f"Refusing to overwrite differing review artifact: {path}")
    im.save(path, optimize=True)


def review_sheet(name: str, im: Image.Image, zoom: Image.Image,
                 title: ImageFont.FreeTypeFont, label: ImageFont.FreeTypeFont) -> Image.Image:
    sheet = Image.new("RGB", (1712, 996), BG)
    d = ImageDraw.Draw(sheet)
    d.text((30, 21), f"B09 V02 / {name} / NATIVE + EXACT 4X", font=title, fill=INK)
    d.text((30, 96), "TRUE 314x206", font=label, fill=MINT)
    d.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=label, fill=MINT)
    sheet.paste(im, (30, 134))
    sheet.paste(zoom, (405, 134))
    return sheet


def compact_sheet(title_text: str, images: list[tuple[str, Image.Image]],
                  title: ImageFont.FreeTypeFont,
                  small: ImageFont.FreeTypeFont) -> Image.Image:
    width = 32 + len(images) * (SIZE[0] + 26)
    sheet = Image.new("RGB", (width, 340), BG)
    d = ImageDraw.Draw(sheet)
    d.text((32, 20), title_text, font=title, fill=INK)
    for i, (name, im) in enumerate(images):
        x = 32 + i * (SIZE[0] + 26)
        d.text((x, 76), name, font=small, fill=MINT)
        sheet.paste(im, (x, 106))
    return sheet


def before_after(active: list[tuple[str, Image.Image]],
                 title: ImageFont.FreeTypeFont,
                 small: ImageFont.FreeTypeFont) -> Image.Image:
    sheet = Image.new("RGB", (740, 880), BG)
    d = ImageDraw.Draw(sheet)
    d.text((30, 16), "B09 / V01 VS V02 / NATIVE PIXEL DETAIL", font=title, fill=INK)
    d.text((30, 65), "V01 / PREVIOUS", font=small, fill=MINT)
    d.text((382, 65), "V02 / REVISED", font=small, fill=MINT)
    for i, (stem, im) in enumerate(active):
        y = 101 + i * 258
        old = load_native(HERE / f"{stem}_design_v01_314x206.png")
        sheet.paste(old, (30, y))
        sheet.paste(im, (382, y))
        d.text((30, y + 211), stem.upper().replace("_", " "), font=small, fill=MINT)
    return sheet


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b05-dir", type=Path, required=True)
    parser.add_argument("--b08-dir", type=Path, required=True)
    args = parser.parse_args()
    title = ImageFont.truetype(BOLD, 25)
    label = ImageFont.truetype(NORMAL, 16)
    small = ImageFont.truetype(NORMAL, 14)
    active = []

    for stem, name, colors in SCENES:
        source = Image.open(HERE / f"{stem}_source_v02.png").convert("RGB")
        sampled = source.resize(SIZE, Image.Resampling.NEAREST)
        im = sampled.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).convert("RGB")
        native_path = HERE / f"{stem}_design_v02_314x206.png"
        save_new(im, native_path)
        assert len(im.getcolors(100000) or []) <= colors
        assert load_native(native_path, colors).tobytes() == im.tobytes()
        zoom = im.resize(ZOOM, Image.Resampling.NEAREST)
        zoom_path = HERE / f"{stem}_design_v02_4x.png"
        save_new(zoom, zoom_path)
        assert Image.open(zoom_path).convert("RGB").tobytes() == zoom.tobytes()
        sheet = review_sheet(name, im, zoom, title, label)
        save_new(sheet, HERE / f"{stem}_v02_1x_4x_review.png")
        active.append((stem, im))
        print(f"PASS {stem} — 314x206 RGB <= {colors} colors; byte-exact 4x")

    b05 = args.b05_dir
    b08 = args.b08_dir
    mains = [
        ("B09 V02 / RETURN", active[0][1]),
        ("B09 V02 / PARK PATHS", active[1][1]),
        ("APPROVED B05 / PARK MAP", load_native(b05 / "park_map_clean_design_v01_314x206.png")),
        ("APPROVED B05 / LAKE", load_native(b05 / "lake_landing_clean_design_v02_314x206.png")),
        ("APPROVED B08 / BIN", load_native(b08 / "bin_recess_design_v03_314x206.png")),
        ("SELECTED CH2 / CRAFT", load_native(ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png")),
    ]
    save_new(compact_sheet("B09 V02 / SCENES WITH APPROVED CHAPTER 5 REFERENCES", mains,
                           title, small), HERE / "b09_v02_native_vs_approved_ch5_ch2.png")

    deaths = [
        ("B09 V02 / GATE FATALITY", active[2][1]),
        ("APPROVED B08 / BIN FATAL", load_native(b08 / "nothing_to_hide_vignette_design_v01_314x206.png")),
        ("SELECTED CH4 / PRESSED", load_native(ROOT / "assets/selected/art/deaths/pressed_and_steamed.png")),
        ("SELECTED CH4 / FOLDED", load_native(ROOT / "assets/selected/art/deaths/folded_for_convenience.png")),
    ]
    save_new(compact_sheet("B09 V02 / DEATH VIGNETTE WITH APPROVED FATALITIES", deaths,
                           title, small), HERE / "b09_v02_death_vs_approved.png")
    save_new(before_after(active, title, small), HERE / "b09_v01_v02_before_after_native.png")


if __name__ == "__main__":
    main()
