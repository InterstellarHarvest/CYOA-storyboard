#!/usr/bin/env python3
"""Render the v02 sharp-style experiments for composition/art direction review.

The generated images remain source-derived, *not native-authored game assets*.
Nearest sampling and a no-dither 64-colour trial help evaluate the concepts,
but do not satisfy the independent native-pixel craft gate.
"""

from io import BytesIO
from pathlib import Path
import subprocess

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
PILOT01 = HERE.parent / "pilot01"
ROOT = HERE.parents[3]
CH2 = ROOT / "assets/selected/art/scenes/biology_park"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = "#10212b"
WHITE = "#f3ecdf"
SEA = "#a6dccd"
GOLD = "#eac284"
MUTED = "#b6c9cb"

SCENES = [
    {
        "id": "lobby",
        "title": "LOBBY",
        "v01": PILOT01 / "lobby_concept_downscaled_1x_v01.png",
        "source": HERE / "lobby_pixel_style_source_v02.png",
        "ch2": CH2 / "conveniences_bureau.png",
        "ch5": PILOT01 / "reference_ch5_b08_internal_gate_v03.png",
        "notes": [
            "Crisper restroom symbols and deliberate panel edges.",
            "Flat wall and carpet areas no longer show soft shading.",
            "Podium/flowers remain; no temporary worker action.",
            "New drawback: hotel sign is now a blank plaque.",
            "Next gate: re-author details in real 314x206 clusters.",
        ],
    },
    {
        "id": "service_passage",
        "title": "SERVICE PASSAGE / BASE",
        "v01": PILOT01 / "service_passage_concept_downscaled_1x_v01.png",
        "source": HERE / "service_passage_pixel_style_source_v02.png",
        "ch2": CH2 / "lower_irrigation.png",
        "ch5": PILOT01 / "reference_ch5_b08_bin_recess_v03.png",
        "notes": [
            "Less gritty wall/floor noise and stronger silhouettes.",
            "Stairs, staff route and boiler door retain geography.",
            "Empty master leaves moving lane clear for chair state.",
            "Boiler door still dominates right side; decide later.",
            "Final native pixel placement remains unverified.",
        ],
    },
    {
        "id": "service_passage_action",
        "title": "SERVICE PASSAGE / ACTION",
        "v01": PILOT01 / "service_passage_action_concept_downscaled_1x_v01.png",
        "source": HERE / "service_passage_action_pixel_style_source_v02.png",
        "ch2": CH2 / "concourse_crash.png",
        "ch5": PILOT01 / "reference_ch5_b08_internal_gate_v03.png",
        "notes": [
            "Porter and chair are now crisp separate shapes at 1x.",
            "Human/chair ratio is plausible; dolly has clear wheels.",
            "Action image is conditional, never the reused base.",
            "Still test the anatomy and fabric clusters natively.",
            "No portrait/background/focus asset is in scope.",
        ],
    },
]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def label(draw, x, y, value, fill=WHITE, size=17):
    draw.text((x, y), value, fill=fill, font=font(size, True))


def lines(draw, value, max_width, selected_font):
    words = value.split()
    current, result = "", []
    for word in words:
        proposed = f"{current} {word}".strip()
        if draw.textbbox((0, 0), proposed, font=selected_font)[2] < max_width:
            current = proposed
        else:
            result.append(current)
            current = word
    if current:
        result.append(current)
    return result


def make_previews(scene):
    # Nearest sampling and no-dither quantisation are a *style diagnostic* only.
    result = subprocess.run(
        ["magick", str(scene["source"]), "-filter", "point", "-resize", "314x206!",
         "-dither", "none", "-colors", "64", "png:-"],
        check=True, stdout=subprocess.PIPE,
    )
    with Image.open(BytesIO(result.stdout)) as image:
        preview = image.convert("RGB")
    assert preview.size == SIZE
    assert len(preview.getcolors(65536) or []) <= 64
    one = HERE / f'{scene["id"]}_v02_sharp_style_1x.png'
    four = HERE / f'{scene["id"]}_v02_sharp_style_exact4x.png'
    preview.save(one)
    zoom = preview.resize(ZOOM, Image.Resampling.NEAREST)
    zoom.save(four)
    assert ImageChops.difference(rgb(four), preview.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    scene["one"] = one
    scene["four"] = four


def make_sheet(scene):
    canvas = Image.new("RGB", (1600, 1360), BG)
    d = ImageDraw.Draw(canvas)
    label(d, 34, 25, f'CHAPTER 4 / {scene["title"]} / v02 SHARPNESS PILOT', size=30)
    d.text((34, 73), "Source-derived pixel-style test — NO native-grid production approval", fill=GOLD, font=font(18))
    heads = ["v01 / SOFT 1x", "v02 / CRISP 1x", "CH2 / CRAFT", "CH5 B08 / DESIGN"]
    files = [scene["v01"], scene["one"], scene["ch2"], scene["ch5"]]
    for x, head, path in zip([34, 364, 694, 1024], heads, files):
        label(d, x, 120, head, SEA if "CH" in head else WHITE, 15)
        im = rgb(path)
        assert im.size == SIZE
        canvas.paste(im, (x, 149))
    label(d, 34, 392, "v02 / EXACT 4x / NEAREST-NEIGHBOR", size=23)
    d.text((34, 431), "Each 1x preview pixel occupies an exact 4x4 block; no enlargement interpolation.", fill=MUTED, font=font(17))
    canvas.paste(rgb(scene["four"]), (34, 471))
    x, y = 1313, 486
    label(d, x, y, "ART-DIRECTION CHECK", SEA, 18)
    y += 49
    for n in scene["notes"]:
        for line in lines(d, "• " + n, 250, font(17)):
            d.text((x, y), line, fill=WHITE, font=font(17))
            y += 26
        y += 18
    label(d, x, y + 5, "UNSELECTED", GOLD, 19)
    d.text((34, 1320), "64-COLOR, NO-DITHER PROCESSING IS DIAGNOSTIC — THE PIXEL GRID IS NOT INDEPENDENTLY AUTHORED", fill=GOLD, font=font(14, True))
    canvas.save(HERE / f'{scene["id"]}_v02_1x_4x_comparison.png')


def make_overview():
    canvas = Image.new("RGB", (1400, 1055), BG)
    d = ImageDraw.Draw(canvas)
    label(d, 30, 23, "CHAPTER 4 / SHARPENING EXPERIMENT v02", size=30)
    d.text((30, 65), "Paired architecture pilot plus chair action, at 1x display size; Chapter 2 and approved Chapter 5 benchmarks.", fill=GOLD, font=font(17))
    xs = [30, 375, 720, 1065]
    for x, h in zip(xs, ["v01 / LANCZOS", "v02 / 64-COLOR PROXY", "CH2 / SELECTED", "CH5 / APPROVED B08"]):
        label(d, x, 120, h, SEA if "CH" in h else WHITE, 14)
    for scene, y in zip(SCENES, [169, 465, 761]):
        label(d, 30, y - 30, scene["title"], GOLD, 17)
        for x, path in zip(xs, [scene["v01"], scene["one"], scene["ch2"], scene["ch5"]]):
            canvas.paste(rgb(path), (x, y))
        d.text((30, y + 218), "CRISP CONCEPT DISPLAY ONLY — no independent native pixel craft, selection or registration", fill=MUTED, font=font(15))
    canvas.save(HERE / "pilot02_v01_v02_ch2_ch5_overview.png")


if __name__ == "__main__":
    for item in SCENES:
        make_previews(item)
        make_sheet(item)
    make_overview()
    print("Built v02 1x/4x diagnostics for Lobby, Service Passage and chair action; overview ready.")
