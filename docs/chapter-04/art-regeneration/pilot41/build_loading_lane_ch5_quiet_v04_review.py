#!/usr/bin/env python3
"""Build quieter Loading Lane art with native perspective signage at game resolution."""

import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.dont_write_bytecode = True
sys.path.insert(0, str(HERE.parent / "pilot13"))
from build_loading_lane_review import FONT, write_pixels  # noqa: E402

SOURCE = HERE / "loading_lane_ch5_quiet_source_v04.png"
PREVIOUS = HERE.parent / "pilot40/loading_lane_depth_v03_40c_native_signs_1x.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/loading_lane.png"
DOCK = HERE.parent / "pilot39/loading_dock_quiet_v03_40c_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/maintenance_exit.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
BALLROOM = HERE.parent / "pilot38/ballroom_depth_v05_64c_1x.png"
SIZE, FOUR = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (17, 32, 39), (238, 232, 222), (224, 180, 112), (158, 207, 190)


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def label(draw, xy, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, value, font=font, fill=color)


def nearest_color(palette, goal):
    return min(palette, key=lambda candidate: sum((candidate[i] - goal[i]) ** 2 for i in range(3)))


def facade_text(draw, text, x, y, slope, color):
    """Follow the facade fascia's perspective, not a horizontal screen-space line."""
    for idx, letter in enumerate(text):
        x_pos = x + idx * 4
        y_pos = round(y - idx * 4 * slope)
        for dy, row in enumerate(FONT[letter]):
            for dx, point in enumerate(row):
                if point == "1":
                    draw.point((x_pos + dx, y_pos + dy), fill=color)


def paint_native_signs(image):
    result = image.copy()
    palette = {value for _, value in result.getcolors(65536)}
    cream = nearest_color(palette, (240, 225, 190))
    draw = ImageDraw.Draw(result)
    # The hotel nameplate is integral to the wall. One readable line rises
    # along its fascia; a second line did not fit without crossing the trim.
    # The fascia's inner field spans roughly x=192..289. Fourteen 3x5 glyphs
    # with 1px spacing occupy 55px: x=213..268 centers them at x=240.5.
    # Raise the baseline one pixel for the signboard's upward right slope.
    facade_text(draw, "GRAND BELLEVUE", 213, 36, 0.11, cream)
    # Small inset sign inside the right service arch, above the WC room.
    write_pixels(draw, "RESTROOMS", 249, 81, cream)
    assert set(result.get_flattened_data()) <= palette
    return result


def save_pair(image, name):
    assert image.mode == "RGB" and image.size == SIZE
    image.save(HERE / f"{name}_1x.png")
    zoom = image.resize(FOUR, Image.Resampling.NEAREST)
    assert zoom.size == FOUR
    zoom.save(HERE / f"{name}_exact4x.png")
    print(name, len(image.getcolors(65536)), "colors / 314x206 / exact 4x")


def build():
    src = rgb(SOURCE)
    assert src.size == (1547, 1016)
    for ref in (PREVIOUS, OLD, DOCK, CH2, CH5, BALLROOM):
        assert rgb(ref).size == SIZE, ref
    sampled = src.resize(SIZE, Image.Resampling.NEAREST)
    for colors in (32, 40):
        base = sampled.quantize(colors=colors, method=Image.Quantize.MEDIANCUT,
                                dither=Image.Dither.NONE).convert("RGB")
        save_pair(base, f"loading_lane_ch5_quiet_v04_{colors}c_blank")
        save_pair(paint_native_signs(base), f"loading_lane_ch5_quiet_v04_{colors}c_signs")

    compare = Image.new("RGB", (1418, 704), BG)
    pen = ImageDraw.Draw(compare)
    label(pen, (22, 18), "CH4 LOADING LANE / CH5-LIKE QUIETER REDRAW v04", 22)
    label(pen, (22, 54), "Simpler broad surfaces, 32/40 colors, attached perspective fascia and native-grid signs", 15, MINT)
    rows = [
        [("v03 / TOO DETAILED", PREVIOUS), ("v04 / 32 COLORS", HERE / "loading_lane_ch5_quiet_v04_32c_signs_1x.png"),
         ("v04 / 40 COLORS", HERE / "loading_lane_ch5_quiet_v04_40c_signs_1x.png"), ("SELECTED / OLD", OLD)],
        [("CH5 / APPROVED B10", CH5), ("CH2 / MAINT. EXIT", CH2),
         ("CH4 / DOCK 40C", DOCK), ("CH4 / BALLROOM", BALLROOM)],
    ]
    for ri, row in enumerate(rows):
        y_label, y_img = (112, 141) if ri == 0 else (394, 423)
        for ci, (heading, path) in enumerate(row):
            x = 24 + 347 * ci
            label(pen, (x, y_label), heading, 14, GOLD)
            compare.paste(rgb(path), (x, y_img))
    label(pen, (24, 667), "Review-only concept: no story/registry/game or canonical art changes", 14, MINT)
    compare.save(HERE / "loading_lane_ch5_quiet_v04_ch2_ch5_1x_comparison.png")

    review = Image.new("RGB", (1620, 1040), BG)
    pen = ImageDraw.Draw(review)
    label(pen, (20, 18), "CH4 LOADING LANE / CH5-LIKE v04 / 40C / EXACT 4x", 22)
    label(pen, (20, 52), "Fewer wall and paving details; fascia and labels painted on native grid", 16, MINT)
    review.paste(rgb(HERE / "loading_lane_ch5_quiet_v04_40c_signs_exact4x.png"), (20, 86))
    label(pen, (1305, 88), "v04 / 1x", 16, MINT)
    review.paste(rgb(HERE / "loading_lane_ch5_quiet_v04_40c_signs_1x.png"), (1305, 119))
    label(pen, (1305, 370), "v03 / 1x", 16, GOLD)
    review.paste(rgb(PREVIOUS), (1305, 400))
    label(pen, (20, 947), "No dither or blur; native 3x5 pixels on the signs; simplified generated source.", 16)
    label(pen, (20, 978), "Awaiting owner review; not a canonical game asset.", 15, GOLD)
    review.save(HERE / "loading_lane_ch5_quiet_v04_40c_1x_exact4x_review.png")


if __name__ == "__main__":
    build()
