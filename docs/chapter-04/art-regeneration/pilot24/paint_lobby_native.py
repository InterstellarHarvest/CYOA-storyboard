#!/usr/bin/env python3
"""314x206 *native-grid paintover* of the accepted Lobby composition.

This edits deliberate clusters on the actual logical-pixel grid. It is a
hybrid from a source-derived concept, not an independently redrawn master.
No selected/registered scene is written or modified.
"""

import colorsys
from collections import Counter
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
BASE = HERE.parent / "pilot04/lobby_bell_v04_1x.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/lobby.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = (16, 34, 42)
WHITE, GOLD, MINT = (238, 231, 219), (218, 179, 122), (155, 202, 190)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def muted_color(rgb_value):
    r, g, b = (x / 255 for x in rgb_value)
    hue, light, sat = colorsys.rgb_to_hls(r, g, b)
    if sat < 0.06:
        return rgb_value
    # Deliberate warm hotel ramps with less candy-red and bright gold. The
    # source's material grouping stays intact; no pixel is spatially blurred.
    if hue < 0.10 or hue >= 0.96:  # maroon curtain/carpet
        sat *= 0.79
        light *= 0.965
    elif 0.10 <= hue < 0.21:  # brass, wood and gilding
        sat *= 0.75
        light *= 0.955
    elif 0.21 <= hue < 0.48:  # green leaves, paneling and bronze
        sat *= 0.83
    else:  # cool windows and steel
        sat *= 0.85
    return tuple(max(0, min(255, round(v * 255))) for v in colorsys.hls_to_rgb(hue, light, sat))


def label(d, xy, words, size=16, color=WHITE):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(xy, words, font=f, fill=color)


def paint():
    base = rgb(BASE)
    assert base.size == SIZE and len(base.getcolors(65536)) <= 64
    color_map = {c: muted_color(c) for _, c in base.getcolors(65536)}
    image = Image.new("RGB", SIZE)
    image.putdata([color_map[p] for p in base.get_flattened_data()])
    graded = image.copy()
    palette = set(color_map.values())

    def pick(target):
        return min(palette, key=lambda c: sum((c[i] - target[i]) ** 2 for i in range(3)))

    ink = pick((28, 44, 43))
    plaque_green = pick((39, 65, 57))
    plaque_hl = pick((77, 102, 83))
    brass = pick((186, 144, 81))
    brass_dark = pick((106, 80, 44))
    brass_light = pick((217, 187, 127))
    ivory = pick((218, 213, 190))
    dark_wood = pick((85, 48, 43))
    mid_wood = pick((124, 72, 49))
    shadow = pick((64, 41, 39))
    d = ImageDraw.Draw(image)

    # Re-author the left hotel's service-bell plaque inside its original
    # frame. Connected 1x clusters replace source-derived fringe pixels.
    d.rectangle((35, 76, 62, 95), fill=plaque_green)
    d.line([(35, 76), (62, 76)], fill=plaque_hl, width=1)
    d.line([(35, 95), (62, 95)], fill=ink, width=1)
    d.rectangle((47, 78, 50, 79), fill=brass_dark)
    d.rectangle((48, 77, 49, 78), fill=brass_light)
    d.line((43, 80, 54, 80), fill=brass_light, width=1)
    d.polygon([(43, 81), (54, 81), (56, 87), (41, 87)], fill=brass)
    d.line((43, 82, 43, 85), fill=brass_light, width=1)
    d.line((54, 82, 55, 85), fill=brass_dark, width=1)
    d.line((39, 88, 58, 88), fill=brass_dark, width=1)
    d.line((40, 89, 57, 89), fill=brass_light, width=1)
    d.rectangle((47, 90, 51, 91), fill=brass_dark)
    d.rectangle((48, 90, 50, 90), fill=brass_light)

    # Clear only each restroom symbol's local field, preserving the doors,
    # perspective frames and handles. Paint exact small integer-pixel forms.
    # Male / left door.
    d.rectangle((159, 94, 171, 115), fill=plaque_green)
    d.rectangle((164, 95, 166, 97), fill=ivory)
    d.rectangle((163, 98, 167, 105), fill=ivory)
    d.rectangle((161, 100, 162, 106), fill=ivory)
    d.rectangle((168, 100, 169, 106), fill=ivory)
    d.rectangle((163, 106, 164, 113), fill=ivory)
    d.rectangle((166, 106, 167, 113), fill=ivory)
    d.point((163, 114), fill=plaque_hl)
    d.point((167, 114), fill=plaque_hl)
    # Female / right door; distinct triangular dress is unmistakable at 1x.
    d.rectangle((201, 94, 213, 115), fill=plaque_green)
    d.rectangle((206, 95, 208, 97), fill=ivory)
    d.rectangle((206, 98, 208, 102), fill=ivory)
    d.line((204, 101, 202, 107), fill=ivory, width=2)
    d.line((210, 101, 212, 107), fill=ivory, width=2)
    d.polygon([(206, 102), (208, 102), (213, 109), (201, 109)], fill=ivory)
    d.rectangle((204, 110, 205, 114), fill=ivory)
    d.rectangle((209, 110, 210, 114), fill=ivory)

    # Auction podium's front inset: re-paint a compact gavel emblem with
    # correct perspective on its already-defined wooden face. Avoid a flat
    # pasted-on object extending beyond the original front panel.
    d.polygon([(34, 124), (64, 124), (64, 150), (34, 151)], fill=dark_wood)
    d.line((35, 125, 63, 125), fill=brass, width=1)
    d.line((35, 125, 35, 150), fill=brass_dark, width=1)
    d.line((64, 126, 64, 149), fill=shadow, width=1)
    d.line((35, 150, 63, 149), fill=brass_dark, width=1)
    d.polygon([(43, 134), (48, 130), (51, 133), (46, 137)], fill=brass_light)
    d.line((42, 135, 47, 139), fill=brass_dark, width=2)
    d.line((48, 136, 56, 145), fill=brass, width=2)
    d.line((55, 145, 58, 145), fill=brass_light, width=1)
    d.line((41, 145, 57, 145), fill=mid_wood, width=2)

    # Discrete visible native strokes around the lobby's central door frames:
    # one-pixel hinges/thresholds for real material boundaries at 1x.
    d.line((148, 133, 178, 133), fill=brass_dark, width=1)
    d.line((189, 133, 219, 133), fill=brass_dark, width=1)
    for x in (149, 177, 190, 218):
        d.rectangle((x, 107, x + 1, 109), fill=brass_dark)
    # Decorative carpet crosses are kept from v04; only material ramp changes.

    count_manual = sum(a != b for a, b in zip(graded.get_flattened_data(), image.get_flattened_data()))
    count_total = sum(a != b for a, b in zip(base.get_flattened_data(), image.get_flattened_data()))
    actual_colors = len(image.getcolors(65536))
    assert image.size == SIZE and image.mode == "RGB" and actual_colors <= 64
    assert 400 <= count_manual <= 2500, count_manual
    image.save(HERE / "lobby_native_grid_paintover_v01_1x.png")
    exact = image.resize(ZOOM, Image.Resampling.NEAREST)
    exact.save(HERE / "lobby_native_grid_paintover_v01_exact4x.png")
    assert ImageChops.difference(exact, image.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    print(f"Lobby grid edits: {count_manual} pixels; recolor+paint: {count_total}; colors: {actual_colors}")
    return count_manual, count_total, actual_colors


def sheets():
    current = rgb(HERE / "lobby_native_grid_paintover_v01_1x.png")
    before = rgb(BASE)
    old = rgb(OLD)
    ch2 = rgb(CH2)
    ch5 = rgb(CH5)
    grid = Image.new("RGB", (1430, 845), BG)
    d = ImageDraw.Draw(grid)
    label(d, (26, 17), "CH4 / LOBBY / NATIVE-GRID PAINTOVER TEST v01", 25)
    label(d, (26, 57), "Same architecture and camera / moderated palette / redrawn 1x bell, icons and auction seal", 16, MINT)
    rows = [
        [("OLD / SELECTED", old), ("v04 / CONCEPT", before),
         ("v01 / NATIVE OVERPAINT", current), ("CH2 / CONVENIENCES", ch2)],
        [("CH5 B10 / APPROVED", ch5), ("v04 / CONCEPT", before),
         ("v01 / NATIVE OVERPAINT", current), ("CH2 / CONVENIENCES", ch2)],
    ]
    for ri, row in enumerate(rows):
        y = 145 + 309 * ri
        for x, (name, im) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), name, 14, GOLD)
            grid.paste(im, (x, y))
    label(d, (27, 749), "NATIVE WORK: directly painted at 314x206; no interpolation, custom connected cluster shapes", 16, MINT)
    label(d, (27, 784), "STILL HYBRID: underlying architectural source is generated; final image selection remains open", 16, GOLD)
    grid.save(HERE / "lobby_native_grid_v01_1x_ch2_ch5_comparison.png")

    zoom = Image.new("RGB", (1660, 1110), BG)
    z = ImageDraw.Draw(zoom)
    label(z, (26, 17), "CH4 / LOBBY / FIRST NATIVE-GRID PAINTOVER", 25)
    label(z, (26, 57), "314x206 actual pixels at exact 1256x824 nearest 4x (no source enlargement blur)", 16, GOLD)
    zoom.paste(current.resize(ZOOM, Image.Resampling.NEAREST), (26, 112))
    label(z, (1305, 115), "GRID v01 / 1x", 18, MINT)
    zoom.paste(current, (1305, 151))
    label(z, (1305, 418), "CONCEPT v04 / 1x", 17, GOLD)
    zoom.paste(before, (1305, 455))
    label(z, (26, 989), "Direct paint: bell, two restroom silhouettes, podium gavel, small door hardware; muted ramps", 16, MINT)
    label(z, (26, 1027), "This is a production method study and is NOT yet a byte-selected, independently redrawn master.", 16, GOLD)
    zoom.save(HERE / "lobby_native_grid_v01_1x_exact4x_review.png")


if __name__ == "__main__":
    paint()
    sheets()
