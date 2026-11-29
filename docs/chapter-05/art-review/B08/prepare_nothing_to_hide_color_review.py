#!/usr/bin/env python3
"""Non-destructive 32-color B08 death vignette hue correction and 2x proof."""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
NATIVE = (314, 206)
DISPLAY_2X = (628, 412)
REVIEW_4X = (1256, 824)
COLORS = 32
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
BOLD = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 23)
NORMAL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 17)


def save_new(im: Image.Image, path: Path) -> None:
    if path.exists():
        old = Image.open(path).convert("RGB")
        assert old.size == im.size and old.tobytes() == im.tobytes(), path
    else:
        im.save(path, optimize=True)


def checked_native(path: Path) -> Image.Image:
    im = Image.open(path)
    assert im.mode == "RGB" and im.size == NATIVE
    assert len(im.getcolors(100000) or []) <= COLORS
    return im


def warm_32_colors(sampled: Image.Image, preserve_neutral_ash: bool) -> Image.Image:
    """Source-derived leather and optional neutral ash in 32 colors.

    Under plain global median-cut, the broad wall/bin/paving dominate and the
    two relatively tiny leather shoes get mapped to grey and olive. V02 uses
    28 environment + four leather colors. Active V03 uses 26 environment + four
    leather + two true-neutral ash colors to prevent a green-ash tint.
    """
    result = sampled.quantize(colors=26 if preserve_neutral_ash else 28,
                              method=Image.Quantize.MEDIANCUT,
                              dither=Image.Dither.NONE).convert("RGB")
    raw, dst = sampled.load(), result.load()
    if preserve_neutral_ash:
        ash = ((92, 88, 86), (143, 139, 136))
        for y in range(116, 190):
            for x in range(125, 290):
                r, g, b = raw[x, y]
                if 64 <= r < 175 and abs(r - g) <= 15 and abs(g - b) <= 15:
                    dst[x, y] = ash[0 if r < 116 else 1]
    leather = ((72, 39, 30), (112, 59, 40), (157, 84, 54), (206, 138, 93))
    # The two shoes only. Only warm-brown input pixels are changed; ash, smoke,
    # wall, footwear holes and paving retain the environment quantization.
    bounds = ((159, 126, 216, 174), (203, 131, 252, 182))
    for x0, y0, x1, y1 in bounds:
        for y in range(y0, y1):
            for x in range(x0, x1):
                r, g, b = raw[x, y]
                if r >= 53 and r > 1.32 * g and g > 1.10 * b:
                    dst[x, y] = leather[0 if r < 93 else 1 if r < 139 else 2 if r < 189 else 3]
    return result


def main() -> None:
    original = checked_native(HERE / "nothing_to_hide_vignette_design_v01_314x206.png")
    sampled = Image.open(HERE / "nothing_to_hide_vignette_source_v02.png").convert("RGB")
    sampled = sampled.resize(NATIVE, Image.Resampling.NEAREST)
    earlier = warm_32_colors(sampled, preserve_neutral_ash=False)
    save_new(earlier, HERE / "nothing_to_hide_vignette_design_v02_314x206.png")
    corrected = warm_32_colors(sampled, preserve_neutral_ash=True)
    save_new(corrected, HERE / "nothing_to_hide_vignette_design_v03_314x206.png")
    assert checked_native(HERE / "nothing_to_hide_vignette_design_v03_314x206.png").tobytes() == corrected.tobytes()

    for version, candidate in (("v02", earlier), ("v03", corrected)):
        native2x = candidate.resize(DISPLAY_2X, Image.Resampling.NEAREST)
        native4x = candidate.resize(REVIEW_4X, Image.Resampling.NEAREST)
        save_new(native2x, HERE / f"nothing_to_hide_vignette_design_{version}_2x.png")
        save_new(native4x, HERE / f"nothing_to_hide_vignette_design_{version}_4x.png")
        assert Image.open(HERE / f"nothing_to_hide_vignette_design_{version}_2x.png").convert("RGB").tobytes() == native2x.tobytes()
        assert Image.open(HERE / f"nothing_to_hide_vignette_design_{version}_4x.png").convert("RGB").tobytes() == native4x.tobytes()

        # Both logical 1x assets above exact in-game 2x displays.
        sheet = Image.new("RGB", (1330, 780), BG)
        draw = ImageDraw.Draw(sheet)
        draw.text((26, 19), "B08 / NOTHING TO HIDE / COLOR CORRECTION / NATIVE + GAMEPLAY 2X", font=BOLD, fill=INK)
        for i, (name, im) in enumerate((("ORIGINAL APPROVED V01", original),
                                       (f"COLOR CORRECTION {version.upper()} / AWAITING APPROVAL", candidate))):
            x = 26 + i * 654
            draw.text((x, 71), f"{name} / 314x206", font=NORMAL, fill=MINT)
            sheet.paste(im, (x, 102))
            draw.text((x, 324), "IN-GAME 628x412 / NEAREST-NEIGHBOR 2X", font=NORMAL, fill=MINT)
            sheet.paste(im.resize(DISPLAY_2X, Image.Resampling.NEAREST), (x, 358))
        save_new(sheet, HERE / f"nothing_to_hide_v01_vs_{version}_native_and_gameplay_2x.png")

        sheet = Image.new("RGB", (1712, 996), BG)
        draw = ImageDraw.Draw(sheet)
        draw.text((30, 21), f"B08 / NOTHING TO HIDE {version.upper()} / NATIVE + EXACT 4X DETAIL", font=BOLD, fill=INK)
        draw.text((30, 96), "TRUE 314x206", font=NORMAL, fill=MINT)
        draw.text((405, 96), "1256x824 NEAREST-NEIGHBOR", font=NORMAL, fill=MINT)
        sheet.paste(candidate, (30, 134))
        sheet.paste(native4x, (405, 134))
        save_new(sheet, HERE / f"nothing_to_hide_vignette_{version}_1x_4x_review.png")

    print("PASS B08 Nothing to Hide v03: 314x206 opaque RGB <=32 colors")
    print("PASS display: exact nearest-neighbor 628x412 2x and 1256x824 4x")


if __name__ == "__main__":
    main()
