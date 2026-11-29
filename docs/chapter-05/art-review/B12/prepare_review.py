#!/usr/bin/env python3
"""B12: higher-density 564x278 portrait layers, separate from main-scene art."""

from pathlib import Path
import argparse

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SIZE = (564, 278)
ZOOM4 = (2256, 1112)
ZOOM2 = (1128, 556)
COLORS = 128
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
NORMAL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def save_new(im: Image.Image, path: Path) -> None:
    if path.exists():
        old = Image.open(path)
        assert old.mode == im.mode and old.size == im.size and old.tobytes() == im.tobytes(), path
    else:
        im.save(path, optimize=True)


def checkerboard(size: tuple[int, int]) -> Image.Image:
    im = Image.new("RGBA", size, (192, 200, 199, 255))
    draw = ImageDraw.Draw(im)
    for y in range(0, size[1], 24):
        for x in range(0, size[0], 24):
            if (x // 24 + y // 24) % 2:
                draw.rectangle((x, y, x + 23, y + 23), fill=(225, 227, 219, 255))
    return im


def checked_4x(native: Image.Image, filename: str) -> None:
    zoom = native.resize(ZOOM4, Image.Resampling.NEAREST)
    save_new(zoom, HERE / filename)
    assert Image.open(HERE / filename).tobytes() == zoom.tobytes()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b02-dir", type=Path, required=True)
    parser.add_argument("--version", choices=("v01", "v02"), default="v01",
                        help="v02 uses the non-presenting, hands-behind-back character")
    args = parser.parse_args()
    title = ImageFont.truetype(BOLD, 24)
    label = ImageFont.truetype(NORMAL, 16)

    # The background uses its own 564x278 camera and denser 128-color palette,
    # not the 314x206 / 40-color scene-art recipe.
    src_bg = Image.open(HERE / "park_representative_background_source_v01.png").convert("RGB")
    sampled_bg = src_bg.resize(SIZE, Image.Resampling.NEAREST)
    background = sampled_bg.quantize(colors=COLORS, method=Image.Quantize.MEDIANCUT,
                                     dither=Image.Dither.NONE).convert("RGB")
    assert background.mode == "RGB" and background.size == SIZE
    assert len(background.getcolors(1000000) or []) <= COLORS
    save_new(background, HERE / "park_representative_portrait_background_v01_564x278.png")
    checked_4x(background, "park_representative_portrait_background_v01_4x.png")

    # Native RGBA foreground: point-sample a dedicated transparent source,
    # quantize color without dithering, then hard-threshold alpha to 0 or 255.
    src_fg = Image.open(HERE / f"park_representative_foreground_source_{args.version}.png").convert("RGBA")
    sampled_fg = src_fg.resize(SIZE, Image.Resampling.NEAREST)
    rgb = sampled_fg.convert("RGB").quantize(colors=COLORS,
            method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE).convert("RGB")
    alpha = sampled_fg.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    colored = rgb.convert("RGBA")
    colored.putalpha(alpha)
    foreground = Image.composite(colored, Image.new("RGBA", SIZE, (0, 0, 0, 0)), alpha)
    assert foreground.mode == "RGBA" and foreground.size == SIZE
    assert set(foreground.getchannel("A").get_flattened_data()).issubset({0, 255})
    assert len(foreground.convert("RGB").getcolors(1000000) or []) <= COLORS + 1
    save_new(foreground, HERE / f"park_representative_portrait_foreground_{args.version}_564x278.png")
    checked_4x(foreground, f"park_representative_portrait_foreground_{args.version}_4x.png")

    composite = Image.alpha_composite(background.convert("RGBA"), foreground).convert("RGB")
    save_new(composite, HERE / f"park_representative_portrait_composite_{args.version}_564x278.png")
    checked_4x(composite, f"park_representative_portrait_composite_{args.version}_4x.png")

    sheet_suffix = "" if args.version == "v01" else f"_{args.version}"

    # Show both reviewable layers and their exact assembled view on one canvas.
    sheet = Image.new("RGB", (1760, 404), BG)
    d = ImageDraw.Draw(sheet)
    d.text((26, 19), "B12 / 564x278 PORTRAIT / SEPARATE BACKGROUND + BINARY-ALPHA FIGURE", font=title, fill=INK)
    for i, (name, im) in enumerate((
        ("OPAQUE BACKGROUND / 128 COLORS", background),
        ("TRANSPARENT FOREGROUND / BINARY ALPHA", Image.alpha_composite(checkerboard(SIZE), foreground).convert("RGB")),
        ("COMPOSITE / GAME DIALOGUE LAYERS", composite),
    )):
        x = 26 + 579 * i
        d.text((x, 76), name, font=label, fill=MINT)
        sheet.paste(im, (x, 111))
    save_new(sheet, HERE / f"b12_portrait_separate_layers_native{sheet_suffix}.png")

    # Practical readability proof: composite at true 564x278 and exact 2x.
    sheet = Image.new("RGB", (1775, 690), BG)
    d = ImageDraw.Draw(sheet)
    d.text((26, 21), "B12 / REPRESENTATIVE / TRUE NATIVE 1X + EXACT 2X DETAIL", font=title, fill=INK)
    d.text((26, 90), "564x278 / PORTRAIT, NOT 314x206 SCENE", font=label, fill=MINT)
    d.text((620, 90), "1128x556 / NEAREST-NEIGHBOR REVIEW", font=label, fill=MINT)
    sheet.paste(composite, (26, 124))
    sheet.paste(composite.resize(ZOOM2, Image.Resampling.NEAREST), (620, 124))
    save_new(sheet, HERE / f"b12_portrait_native_and_2x_review{sheet_suffix}.png")

    selected_bg = Image.open(ROOT / "assets/selected/art/portraits/pavilion_reboot/backgrounds/human_verification_stage.png").convert("RGBA")
    selected_fg = Image.open(ROOT / "assets/selected/art/portraits/pavilion_reboot/pavilion_presenter/idle.png").convert("RGBA")
    selected_composite = Image.alpha_composite(selected_bg, selected_fg).convert("RGB")
    b02_scene = Image.open(args.b02_dir / "pavilion_lawn_clean_v03_314x206.png").convert("RGB")
    assert b02_scene.size == (314, 206)
    sheet = Image.new("RGB", (1510, 424), BG)
    d = ImageDraw.Draw(sheet)
    d.text((26, 20), "B12 / PORTRAIT DENSITY VS SELECTED CH3 + B02 SCENE / TRUE NATIVE", font=title, fill=INK)
    for x, name, im in ((26, "B12 / NEW LAYERED PORTRAIT", composite),
                        (615, "SELECTED CH3 / HUMAN PRESENTER", selected_composite),
                        (1202, "B02 / MAIN SCENE", b02_scene)):
        d.text((x, 82), name, font=label, fill=MINT)
        sheet.paste(im, (x, 117))
    save_new(sheet, HERE / f"b12_portrait_vs_selected_ch3_b02_native{sheet_suffix}.png")

    if args.version == "v02":
        original = Image.open(HERE / "park_representative_portrait_composite_v01_564x278.png").convert("RGB")
        sheet = Image.new("RGB", (1760, 424), BG)
        d = ImageDraw.Draw(sheet)
        d.text((26, 20), "B12 / CHARACTER POSE CORRECTION / NATIVE 564x278", font=title, fill=INK)
        for x, name, im in ((26, "V01 / WELCOMING GESTURE / RETIRED", original),
                            (605, "V02 / HANDS BEHIND BACK / PROPOSED", composite),
                            (1184, "CH3 PRESENTER / OPEN-PALM POSE", selected_composite)):
            d.text((x, 82), name, font=label, fill=MINT)
            sheet.paste(im, (x, 117))
        save_new(sheet, HERE / "b12_v01_vs_v02_and_ch3_native.png")

    print("PASS B12 background: RGB 564x278, <=128 colors, exact nearest 4x")
    print("PASS B12 foreground: RGBA 564x278, binary alpha, <=129 RGB colors, exact nearest 4x")
    print("PASS B12 composite/layers: native 564x278 and exact nearest 2x/4x")


if __name__ == "__main__":
    main()
