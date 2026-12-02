#!/usr/bin/env python3
"""Render paired Lobby/Passage v04 diagnostics and prove overlay registration.

Both new visual elements originated in image-generation edits. This script only
samples, masks, shares palettes, composites, checks and presents those images;
the outputs do NOT constitute independently authored native pixel art.
"""

from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
P2 = HERE.parent / "pilot02"
P3 = HERE.parent / "pilot03"
P1 = HERE.parent / "pilot01"
ROOT = HERE.parents[3]
CH2 = ROOT / "assets/selected/art/scenes/biology_park"
SIZE = (314, 206)
ZOOM = (1256, 824)
BG = "#10222b"
GOLD = "#eec185"
MINT = "#a7d9d0"
LIGHT = "#f5eee4"
MUTED = "#b9c9cb"

LOBBY_SOURCE = HERE / "lobby_bell_plaque_source_v04.png"
PASSAGE_FOREGROUND_SOURCE = HERE / "porter_chair_extracted_foreground_source_v04.png"
LOBBY_OLD = P2 / "lobby_v02_sharp_style_1x.png"
PASSAGE_OLD = P2 / "service_passage_v02_sharp_style_1x.png"
ACTION_OLD = P3 / "service_passage_action_scale_corrected_v03_1x.png"

LOBBY = HERE / "lobby_bell_v04_1x.png"
EMPTY = HERE / "service_passage_empty_v04_1x.png"
ACTION = HERE / "service_passage_action_registered_v04_1x.png"
OVERLAY = HERE / "porter_chair_overlay_registered_v04_1x.png"
OVERVIEW = HERE / "pilot04_paired_1x_overview.png"


def rgb(path):
    with Image.open(path) as image:
        return image.convert("RGB")


def font(size, bold=False):
    face = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{face}", size)


def title(draw, xy, string, size=18, color=LIGHT, bold=True):
    draw.text(xy, string, font=font(size, bold), fill=color)


def lines(draw, sentence, width, size=17):
    result, current = [], ""
    for word in sentence.split():
        possible = f"{current} {word}".strip()
        if draw.textbbox((0, 0), possible, font=font(size))[2] <= width:
            current = possible
        else:
            if current:
                result.append(current)
            current = word
    return result + ([current] if current else [])


def exact_zoom(input_path):
    image = rgb(input_path)
    assert image.size == SIZE
    output = input_path.with_name(input_path.stem.replace("_1x", "_exact4x") + ".png")
    image.resize(ZOOM, Image.Resampling.NEAREST).save(output)
    assert ImageChops.difference(rgb(output), image.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    return output


def build_lobby():
    """Transfer only the gold bell from the generated edit to the fixed v02 proxy.

    All unmasked Lobby pixels remain byte-identical to the prior 1x preview.
    This is a constrained mock-up edit, not an independently drawn emblem.
    """
    base = rgb(LOBBY_OLD)
    with Image.open(LOBBY_SOURCE) as source:
        edited = source.convert("RGB").resize(SIZE, Image.Resampling.NEAREST)

    palette = base.quantize(colors=64, dither=Image.Dither.NONE)
    colors = [rgb for _, rgb in base.getcolors(65536)]
    assert len(colors) <= 64
    result = base.copy()
    modified = []
    # Hand-constrained interior of the dark plaque: exclude the plaque's frame,
    # the top crest, and all other set dressing.
    for y in range(76, 94):
        for x in range(36, 62):
            r, g, b = edited.getpixel((x, y))
            if r > 145 and g > 95 and b < 155 and r > g * 1.1:
                selected = min(colors, key=lambda c: (c[0]-r)**2 + (c[1]-g)**2 + (c[2]-b)**2)
                result.putpixel((x, y), selected)
                modified.append((x, y))
    assert 100 <= len(modified) <= 250, len(modified)
    assert len(result.getcolors(65536)) <= 64
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            if not (36 <= x < 62 and 76 <= y < 94):
                assert result.getpixel((x, y)) == base.getpixel((x, y))
    result.save(LOBBY)
    exact_zoom(LOBBY)
    return len(modified)


def build_passage():
    """Register a genuine binary-alpha action cutout to the empty 1x scene.

    A common palette keeps empty and conditional action at <=64 colours, and
    the same pixel coordinates guarantee no changes outside the action mask.
    """
    base = rgb(PASSAGE_OLD)
    with Image.open(PASSAGE_FOREGROUND_SOURCE) as source:
        assert source.size == (1548, 1016) and source.mode == "RGBA"
        rgba = source.resize(SIZE, Image.Resampling.NEAREST)
    alpha = rgba.getchannel("A").point(lambda a: 255 if a >= 128 else 0)
    bounds = alpha.getbbox()
    assert bounds and 40 < bounds[0] < 75 and 75 < bounds[1] < 100, bounds
    assert bounds[2] < 145 and bounds[3] < 170, bounds

    overlay_rgb = rgba.convert("RGB")
    overlay = overlay_rgb.convert("RGBA")
    overlay.putalpha(alpha)
    base_rgba = base.convert("RGBA")
    flat = Image.alpha_composite(base_rgba, overlay).convert("RGB")
    # Train a common 64-colour palette on the complete, flattened action scene.
    palette = flat.quantize(colors=64, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE)
    empty = base.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
    foreground = overlay_rgb.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGBA")
    foreground.putalpha(alpha)
    action = Image.alpha_composite(empty.convert("RGBA"), foreground).convert("RGB")
    assert action.size == empty.size == SIZE
    assert set(alpha.get_flattened_data()) <= {0, 255}
    assert len(empty.getcolors(65536)) <= 64
    assert len(action.getcolors(65536)) <= 64
    for position, (e, a) in enumerate(zip(empty.get_flattened_data(), action.get_flattened_data())):
        if alpha.getpixel((position % SIZE[0], position // SIZE[0])) == 0:
            assert e == a, f"Background changed at pixel {position}"

    empty.save(EMPTY)
    action.save(ACTION)
    foreground.save(OVERLAY)
    exact_zoom(EMPTY)
    exact_zoom(ACTION)
    return bounds, sum(1 for a in alpha.get_flattened_data() if a)


def overview():
    canvas = Image.new("RGB", (1420, 1170), BG)
    draw = ImageDraw.Draw(canvas)
    title(draw, (28, 22), "CHAPTER 4 / PAIRED PILOT v04 / LOCALIZED PIXEL REGISTRATION", 28)
    title(draw, (28, 68), "1x display previews; clean sign; empty and conditional action share a 64-color palette.", 17, GOLD, False)
    x_positions = [28, 376, 724, 1072]
    headings = ["v02 / PREVIOUS", "v04 / CORRECTED", "CH2 / CRAFT", "CH5 B08 / DESIGN"]
    for x, head in zip(x_positions, headings):
        title(draw, (x, 117), head, 15, MINT if "CH" in head else LIGHT)

    rows = [
        ("LOBBY / PICTOGRAM", [LOBBY_OLD, LOBBY, CH2 / "conveniences_bureau.png", P1 / "reference_ch5_b08_internal_gate_v03.png"]),
        ("PASSAGE / REUSABLE EMPTY", [PASSAGE_OLD, EMPTY, CH2 / "lower_irrigation.png", P1 / "reference_ch5_b08_bin_recess_v03.png"]),
        ("PASSAGE / CONDITIONAL PORTER", [ACTION_OLD, ACTION, CH2 / "concourse_crash.png", P1 / "reference_ch5_b08_internal_gate_v03.png"]),
    ]
    for name, paths, y in [(name, paths, y) for (name, paths), y in zip(rows, [170, 488, 806])]:
        title(draw, (28, y-31), name, 17, GOLD)
        for x, path in zip(x_positions, paths):
            picture = rgb(path)
            assert picture.size == SIZE
            canvas.paste(picture, (x, y))
        title(draw, (28, y+221), "Review proxy: exact 1x display only; still requires independently authored native pixel craft.", 15, MUTED, False)
    title(draw, (28, 1130), "PASSAGE v04: empty/actor composite is IDENTICAL outside a binary-alpha action mask. Original selected art unchanged.", 16, GOLD)
    canvas.save(OVERVIEW)


def full_sheet(name, image_path, old_path, notes):
    canvas = Image.new("RGB", (1700, 1360), BG)
    draw = ImageDraw.Draw(canvas)
    title(draw, (28, 24), f"CHAPTER 4 / {name} / v04 REVIEW", 30)
    title(draw, (28, 73), "UNSELECTED SOURCE-DERIVED PROXY — 1x and exact 4x, NOT NATIVE-PIXEL PRODUCTION SIGNOFF", 17, GOLD, False)
    title(draw, (28, 116), "BEFORE / 1x", 16)
    title(draw, (376, 116), "v04 / 1x", 16, MINT)
    canvas.paste(rgb(old_path), (28, 146))
    canvas.paste(rgb(image_path), (376, 146))
    title(draw, (28, 395), "v04 / EXACT 4x / NEAREST", 24)
    zoom = image_path.with_name(image_path.stem.replace("_1x", "_exact4x") + ".png")
    canvas.paste(rgb(zoom), (28, 464))
    x, y = 1320, 468
    title(draw, (x, y), "ART-DIRECTION GATE", 19, MINT)
    y += 54
    for note in notes:
        for line in lines(draw, note, 340, 17):
            title(draw, (x, y), line, 17, LIGHT, False)
            y += 26
        y += 18
    title(draw, (x, y + 30), "UNSELECTED", 20, GOLD)
    title(draw, (28, 1328), "4x is a mathematical nearest enlargement, not proof of individual native-pixel cluster authorship.", 15, GOLD)
    canvas.save(HERE / f"{name.lower().replace(' ', '_')}_v04_1x_4x_review.png")


if __name__ == "__main__":
    changed = build_lobby()
    bounds, mask_size = build_passage()
    overview()
    full_sheet("LOBBY BELL", LOBBY, LOBBY_OLD, [
        "The empty left plaque now holds one unmistakable hotel-service bell symbol.",
        "Only the bell pixels were transferred. All other Lobby pixels match v02 exactly.",
        "Restroom pictograms, podium, rug, flowers and room architecture are unchanged.",
        "This pictogram remains a source-derived color-cluster proxy, not native-drawn final art.",
    ])
    full_sheet("PASSAGE ACTION", ACTION, ACTION_OLD, [
        "Approved porter-to-door scale is carried into a transparent action element.",
        "The reused empty scene and conditional action have one shared 64-color palette.",
        "Outside the binary-alpha porter/chair/dolly mask, every pixel matches the empty scene.",
        "Actor boundary, palette and pose still need native artist polish before selection.",
    ])
    print(f"Lobby changed bell pixels: {changed}; action bounds 1x: {bounds}; masked pixels: {mask_size}.")
    print("Built exact-4x and side-by-side paired review; no canonical selected asset changes.")
