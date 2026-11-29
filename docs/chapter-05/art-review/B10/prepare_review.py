#!/usr/bin/env python3
"""B10 source-derived outdoor scene review, not native hand-pixel authorship."""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (314, 206)
ZOOM = (1256, 824)
COLORS = 40
SCENES = (
    ("rising_fence", "SELF-ESTABLISHING FENCE", "v01", Image.Quantize.MEDIANCUT),
    # Keep the red safety valve deliberately, without max-coverage's extra
    # scattered palette noise in the paving and foam.
    ("foam_lawn", "FOAM DISPERSAL LAWN", "v02", Image.Quantize.MEDIANCUT),
    ("service_depot", "SERVICE DEPOT", "v01", Image.Quantize.MEDIANCUT),
)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def save_new(im: Image.Image, path: Path) -> None:
    if path.exists():
        old = Image.open(path).convert("RGB")
        assert old.size == im.size and old.tobytes() == im.tobytes(), path
    else:
        im.save(path, optimize=True)


def native(path: Path) -> Image.Image:
    im = Image.open(path)
    assert im.mode == "RGB" and im.size == SIZE, (path, im.mode, im.size)
    return im


def foam_with_signal_red(sampled: Image.Image) -> Image.Image:
    """Reserve two reds for the tiny authored shutoff valve, <=40 total colors.

    Pure global median-cut loses this safety accent because the wheel occupies
    only ~200 native pixels. The mask is limited to its known native rectangle;
    all other pixels use the undithered 38-color median-cut environment.
    """
    result = sampled.quantize(colors=38, method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).convert("RGB")
    source_px, target_px = sampled.load(), result.load()
    for y in range(108, 148):
        for x in range(211, 249):
            r, g, b = source_px[x, y]
            if r >= 110 and r > g * 1.45 and r > b * 1.4:
                target_px[x, y] = (192, 49, 36) if r >= 160 else (141, 42, 32)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b09-dir", type=Path, required=True)
    parser.add_argument("--b05-dir", type=Path, required=True)
    args = parser.parse_args()
    title = ImageFont.truetype(BOLD, 25)
    label = ImageFont.truetype(NORMAL, 16)
    small = ImageFont.truetype(NORMAL, 14)
    active = []

    for stem, name, version, quant_method in SCENES:
        source = Image.open(HERE / f"{stem}_source_v01.png").convert("RGB")
        sampled = source.resize(SIZE, Image.Resampling.NEAREST)
        im = (foam_with_signal_red(sampled) if stem == "foam_lawn" else
              sampled.quantize(colors=COLORS, method=quant_method,
                               dither=Image.Dither.NONE).convert("RGB"))
        native_path = HERE / f"{stem}_design_{version}_314x206.png"
        save_new(im, native_path)
        assert native(native_path).tobytes() == im.tobytes()
        assert len(im.getcolors(100000) or []) <= COLORS
        zoom = im.resize(ZOOM, Image.Resampling.NEAREST)
        zoom_path = HERE / f"{stem}_design_{version}_4x.png"
        save_new(zoom, zoom_path)
        assert Image.open(zoom_path).convert("RGB").tobytes() == zoom.tobytes()

        sheet = Image.new("RGB", (1712, 996), BG)
        d = ImageDraw.Draw(sheet)
        d.text((30, 21), f"B10 / {name} / NATIVE + EXACT 4X", font=title, fill=INK)
        d.text((30, 96), "TRUE 314x206", font=label, fill=MINT)
        d.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=label, fill=MINT)
        sheet.paste(im, (30, 134))
        sheet.paste(zoom, (405, 134))
        save_new(sheet, HERE / f"{stem}_{version}_1x_4x_review.png")
        active.append((name, im))
        print(f"PASS {stem} — 314x206 RGB <= {COLORS} colors, byte-exact 4x")

    comparable = active + [
        ("APPROVED B09 / JUNCTION", native(args.b09_dir / "later_park_paths_design_v02_314x206.png")),
        ("APPROVED B05 / PARK MAP", native(args.b05_dir / "park_map_clean_design_v01_314x206.png")),
        ("SELECTED CH2 / CRAFT", native(ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png")),
    ]
    width = 32 + len(comparable) * (SIZE[0] + 26)
    sheet = Image.new("RGB", (width, 340), BG)
    d = ImageDraw.Draw(sheet)
    d.text((32, 20), "B10 / THREE ROUTES FROM B09 / NATIVE 1X COMPARISON", font=title, fill=INK)
    for i, (name, im) in enumerate(comparable):
        x = 32 + i * (SIZE[0] + 26)
        d.text((x, 76), name, font=small, fill=MINT)
        sheet.paste(im, (x, 106))
    save_new(sheet, HERE / "b10_v02_native_vs_b09_b05_ch2.png")


if __name__ == "__main__":
    main()
