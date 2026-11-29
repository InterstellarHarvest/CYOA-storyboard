#!/usr/bin/env python3
"""Lay out concept-only Chapter 4 pilot comparisons without altering source art.

The 314x206 concept images are *downscaled inspection previews*, not native-authored
production masters. The exact-4x files are nearest-neighbor enlargements of those
inspection previews. Source/approved/reference PNGs are kept byte-identical.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
SELECTED = ROOT / "assets/selected/art/scenes"

W, H = 314, 206
BG = "#101e27"
CARD = "#192f3a"
WHITE = "#f5eddf"
MINT = "#a3dcc9"
GOLD = "#e4bd79"
MUTED = "#b9c9cb"


def font(size: int, bold: bool = False):
    filename = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{filename}", size)


def load_rgb(path: Path) -> Image.Image:
    with Image.open(path) as img:
        return img.convert("RGB")


SCENES = [
    {
        "slug": "lobby",
        "title": "LOBBY",
        "nodes": 29,
        "old": SELECTED / "grand_bellevue/lobby.png",
        "source": HERE / "lobby_concept_source_v01.png",
        "ch2": SELECTED / "biology_park/conveniences_bureau.png",
        "ch5": HERE / "reference_ch5_b08_internal_gate_v03.png",
        "notes": [
            "Keep a walkable central route to two restroom doors.",
            "Auction podium, chandelier and flowers stay permanent.",
            "All door-removal, Lot 61 and guest events remain temporary.",
            "Composition question: is the lobby deep enough?",
            "Final craft gate: redraw clusters, lettering and textures at 314x206.",
        ],
    },
    {
        "slug": "service_passage",
        "title": "SERVICE PASSAGE",
        "nodes": 15,
        "old": SELECTED / "grand_bellevue/service_passage.png",
        "source": HERE / "service_passage_concept_source_v01.png",
        "ch2": SELECTED / "biology_park/lower_irrigation.png",
        "ch5": HERE / "reference_ch5_b08_bin_recess_v03.png",
        "notes": [
            "A coherent corridor with left stairs and right boiler access.",
            "Open center floor supports believable chair transport staging.",
            "Chair and porter should be conditional, not in the base.",
            "Composition question: is the boiler door too dominant?",
            "Final craft gate: native clusters plus human/chair scale study.",
        ],
    },
]

ACTION = {
    "slug": "service_passage_action",
    "title": "SERVICE PASSAGE / ACTION STUDY",
    "scope": "Temporary chair-transit state only",
    "old": SELECTED / "grand_bellevue/service_passage.png",
    "source": HERE / "service_passage_action_concept_source_v01.png",
    "ch2": SELECTED / "biology_park/concourse_crash.png",
    "ch5": HERE / "reference_ch5_b08_internal_gate_v03.png",
    "notes": [
        "One porter pushes a regular-sized chair on a small dolly.",
        "Readable proportions at 1x must survive the native redraw.",
        "Do not use this action image on unrelated passage nodes.",
        "Composition question: is the transport pose convincingly human?",
        "Source-derived image: no native-pixel craft approval yet.",
    ],
}


def make_native_previews():
    for scene in [*SCENES, ACTION]:
        # This is not pixel-art production; it is only a composition test.
        native = load_rgb(scene["source"]).resize((W, H), Image.Resampling.LANCZOS)
        native_path = HERE / f'{scene["slug"]}_concept_downscaled_1x_v01.png'
        exact4_path = HERE / f'{scene["slug"]}_concept_downscaled_exact4x_v01.png'
        native.save(native_path)
        native.resize((4 * W, 4 * H), Image.Resampling.NEAREST).save(exact4_path)
        scene["native"] = native_path
        scene["exact4"] = exact4_path


def label(draw, xy, text, color=WHITE, size=19):
    draw.text(xy, text, fill=color, font=font(size, True))


def wrap(draw, text, max_width, text_font):
    words = text.split()
    lines = []
    current = ""
    for word in words:
        trial = (current + " " + word).strip()
        if draw.textbbox((0, 0), trial, font=text_font)[2] <= max_width:
            current = trial
        else:
            if current:
                lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_notes(draw, scene, x, y):
    label(draw, (x, y), "DESIGN CHECK", MINT, 19)
    y += 39
    body = font(17)
    for note in scene["notes"]:
        lines = wrap(draw, "• " + note, 256, body)
        for line in lines:
            draw.text((x, y), line, fill=WHITE, font=body)
            y += 26
        y += 18
    label(draw, (x, y + 7), "UNSELECTED CONCEPT", GOLD, 17)


def scene_sheet(scene):
    canvas = Image.new("RGB", (1600, 1360), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (36, 24), f'CHAPTER 4  /  {scene["title"]}  /  PILOT v01', WHITE, 31)
    scope = scene["scope"] if "scope" in scene else f'{scene["nodes"]} scene uses'
    d.text((36, 68), f'{scope}   •   composition review only   •   source-derived, not native pixel art', fill=GOLD, font=font(18))
    x_positions = [36, 368, 700, 1032]
    images = [scene["old"], scene["native"], scene["ch2"], scene["ch5"]]
    headings = ["CH4 / SELECTED ORIGINAL", "NEW / 1x PREVIEW", "CH2 / SELECTED CRAFT", "CH5 / B08 APPROVED DESIGN"]
    for x, path, heading in zip(x_positions, images, headings):
        d.rounded_rectangle((x - 5, 111, x + 319, 370), radius=6, fill=CARD)
        label(d, (x, 120), heading, MINT if "CH2" in heading or "CH5" in heading else WHITE, 13)
        im = load_rgb(path)
        assert im.size == (W, H), f"Bad source size: {path} {im.size}"
        canvas.paste(im, (x, 149))

    label(d, (36, 396), "CONCEPT DISPLAY / EXACT 4x NEAREST-NEIGHBOR", WHITE, 21)
    d.text((36, 431), "Each downscaled preview pixel is enlarged to one 4x4 block; enlargement adds no interpolation.", fill=MUTED, font=font(16))
    exact = load_rgb(scene["exact4"])
    assert exact.size == (1256, 824)
    canvas.paste(exact, (36, 469))
    # The full 1256x824 enlargement remains intact, with notes in the side gutter.
    d.rectangle((1298, 462, 1599, 1359), fill=BG)
    draw_notes(d, scene, 1312, 484)
    d.text((36, 1320), "SCALED COMPOSITION PROXY — NOT A NATIVE-GRID MASTER — APPROVED ORIGINALS UNCHANGED", fill=GOLD, font=font(14, True))
    dest = HERE / f'{scene["slug"]}_review_v01_1x_4x.png'
    canvas.save(dest)


def overview():
    canvas = Image.new("RGB", (1420, 680), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (32, 19), "CHAPTER 4 / PAIRED PILOT / LOBBY + SERVICE PASSAGE", WHITE, 29)
    d.text((32, 66), "Original and candidate at native display size, beside Chapter 2 and approved Chapter 5; not production selection.", fill=GOLD, font=font(17))
    xs = [32, 378, 724, 1070]
    headings = ["CH4 / ORIGINAL", "v01 / LAYOUT CONCEPT", "CH2 / SELECTED", "CH5 / APPROVED B08"]
    for x, title in zip(xs, headings):
        label(d, (x, 111), title, MINT if "CH2" in title or "CH5" in title else WHITE, 15)
    for y, scene in zip([144, 419], SCENES):
        label(d, (32, y - 23), f'{scene["title"]} / {scene["nodes"]} uses', GOLD, 14)
        for x, path in zip(xs, [scene["old"], scene["native"], scene["ch2"], scene["ch5"]]):
            canvas.paste(load_rgb(path), (x, y))
        d.text((32, y + 215), "UNSELECTED CONCEPT — composition approval only; no native-craft or replacement approval implied", fill=MUTED, font=font(15))
    canvas.save(HERE / "pilot01_paired_native_overview.png")


if __name__ == "__main__":
    make_native_previews()
    for entry in [*SCENES, ACTION]:
        scene_sheet(entry)
    overview()
    print("Built 3 scene sheets (two base scenes plus action), paired overview, and 1x/exact-4x inspection files.")
