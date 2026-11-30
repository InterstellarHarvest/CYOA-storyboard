#!/usr/bin/env python3
"""Reproducible B22 native-grid design proofs, not hand-authored masters.

The base palette is sampled from approved B03/B07/B09 native artwork. Active
V02+ designs preserve B10-approved red swatches for the lever and mats.
The active apron V07 also uses one B03/B07/B09-approved olive cloth swatch.
The first V01 proof retains the accidental red loss for clear review history.
Neither the game registry nor prior approved pixels are modified.
"""

import argparse
from collections import Counter, deque
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
RED_LIGHT = (192, 49, 36)
RED_DARK = (141, 42, 32)
SEAT_OLIVE = (115, 152, 61)


def load_native(path: Path) -> Image.Image:
    image = Image.open(path).convert("RGB")
    assert image.size == SIZE, (path, image.size)
    return image


def save_new(image: Image.Image, path: Path) -> None:
    if path.exists():
        previous = Image.open(path).convert("RGB")
        assert previous.size == image.size and previous.tobytes() == image.tobytes(), path
    else:
        image.save(path, optimize=True)


def economical_ch5_palette(references: tuple[Image.Image, ...]):
    all_colors = set()
    for original in references:
        all_colors.update(rgb for _count, rgb in original.getcolors(1000000) or [])
    b03, b07, b09 = references
    sample = Image.new("RGB", (628, 412))
    for xy, image in zip(((0, 0), (314, 0), (0, 206), (314, 206)),
                         (b03, b07, b09, b03)):
        sample.paste(image, xy)
    median = sample.quantize(colors=20, method=Image.Quantize.MEDIANCUT,
                             dither=Image.Dither.NONE)
    centers = [tuple(median.getpalette()[i*3:i*3+3]) for i in range(20)]
    anchors = ((215, 177, 32), (54, 161, 222), (30, 128, 165), (32, 78, 57))
    chosen = []
    for center in (*anchors, *centers):
        remaining = all_colors - set(chosen)
        chosen.append(min(remaining,
                          key=lambda color: sum((a-b)**2 for a, b in zip(center, color))))
    assert len(set(chosen)) == 24
    palette = Image.new("P", (1, 1))
    palette.putpalette([v for rgb in chosen for v in rgb] + list(chosen[0])*232)
    return palette, set(chosen)


def preserve_approved_red(source: Image.Image, result: Image.Image, stem: str):
    """Use approved B10 red only in story-specific red accent regions.

    The geometric windows stop warm park masonry or flowering plants from
    becoming red. Source pixel hue determines the masked stripe/lever areas.
    """
    windows = ((220, 67, 314, 122), (224, 86, 258, 135)) if stem == "evacuation_apron" else ((0, 92, 245, 199),)
    original, output = source.load(), result.load()
    altered = set()
    for x0, y0, x1, y1 in windows:
        for y in range(y0, y1):
            for x in range(x0, x1):
                r, g, b = original[x, y]
                if r > 135 and r > 1.55*g and r > 1.50*b:
                    output[x, y] = RED_LIGHT if r >= 185 else RED_DARK
                    altered.add((x, y))
    assert (20 <= len(altered) <= 2500) if stem == "evacuation_apron" else (2500 <= len(altered) <= 18000), (stem, len(altered))
    return result, len(altered)


def preserve_approved_seat_olive(source: Image.Image, result: Image.Image,
                                remove_warm_flecks: bool = False):
    """Protect the neutral-olive bench back from neutral grey quantization.

    A single source-approved Chapter 5 olive fixes the upholstery's bulk color
    while leaving wood, tufting, outlines and the springs unchanged.
    """
    original, output = source.load(), result.load()
    neutral = {(74, 77, 72), (83, 94, 92), (95, 112, 102)}
    if remove_warm_flecks:
        neutral |= {(148, 121, 100), (177, 138, 109)}
    count = 0
    for y in range(67, 117):
        for x in range(75, 219):
            r, g, b = original[x, y]
            if g >= 0.92*r and b < 0.67*g and output[x, y] in neutral:
                output[x, y] = SEAT_OLIVE
                count += 1
    assert 1800 <= count <= 6500, f"Bench olive not isolated: {count} pixels"
    return result, count


def clean_near_tone_islands(image: Image.Image, max_area: int,
                            max_delta: int = 56):
    width, height = image.size
    old = list(image.getdata())
    new = old.copy()
    seen = bytearray(width*height)
    replaced = 0

    def neighbors(index):
        x, y = index % width, index // width
        if x:
            yield index-1
        if x+1 < width:
            yield index+1
        if y:
            yield index-width
        if y+1 < height:
            yield index+width

    for start in range(width*height):
        if seen[start]:
            continue
        seen[start] = 1
        shade = old[start]
        queue = deque([start])
        island = [start]
        while queue:
            index = queue.popleft()
            for nxt in neighbors(index):
                if not seen[nxt] and old[nxt] == shade:
                    seen[nxt] = 1
                    queue.append(nxt)
                    island.append(nxt)
        if len(island) > max_area:
            continue
        surrounding = Counter()
        for index in island:
            for nxt in neighbors(index):
                different = old[nxt]
                if different != shade and sum((a-b)**2 for a, b in zip(shade, different)) <= max_delta**2:
                    surrounding[different] += 1
        if surrounding:
            replacement, votes = surrounding.most_common(1)[0]
            if votes >= max(2, len(island)//2):
                for index in island:
                    new[index] = replacement
                replaced += len(island)
    cleaned = Image.new("RGB", image.size)
    cleaned.putdata(new)
    return cleaned, replaced


def main():
    parser = argparse.ArgumentParser()
    for batch in ("b03", "b07", "b09", "b10", "b20", "b21"):
        parser.add_argument("--" + batch + "-dir", required=True, type=Path)
    args = parser.parse_args()
    b03 = load_native(args.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = load_native(args.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = load_native(args.b09_dir / "property_return_design_v02_314x206.png")
    assert SEAT_OLIVE in {rgb for p in (b03, b07, b09) for _n, rgb in p.getcolors(1000000) or []}
    b10 = load_native(args.b10_dir / "foam_lawn_design_v02_314x206.png")
    assert {RED_LIGHT, RED_DARK} <= {rgb for _n, rgb in b10.getcolors(1000000) or []}
    b20_incident = load_native(args.b20_dir / "incident_reception_design_v01_314x206.png")
    b21_boundary = load_native(args.b21_dir / "boundary_walk_design_v04_314x206.png")
    palette, approved = economical_ch5_palette((b03, b07, b09))
    large_font = ImageFont.truetype(BOLD, 25)
    small_font = ImageFont.truetype(FONT, 15)
    reviewed = []
    for stem, label, version, active in (
        ("evacuation_apron", "EVACUATION SPRING BENCH", "v01", False),
        ("evacuation_apron", "EVACUATION SPRING BENCH", "v02", False),
        ("evacuation_apron", "EVACUATION SPRING BENCH", "v03", False),
        ("evacuation_apron", "EVACUATION SPRING BENCH", "v04", False),
        ("evacuation_apron", "EVACUATION SPRING BENCH", "v05", False),
        ("evacuation_apron", "EVACUATION SPRING BENCH", "v06", False),
        ("evacuation_apron", "EVACUATION SPRING BENCH", "v07", True),
        ("service_road_landing", "SERVICE ROAD LANDING", "v01", False),
        ("service_road_landing", "SERVICE ROAD LANDING", "v02", True),
    ):
        source = Image.open(HERE / f"{stem}_source_{version}.png").convert("RGB")
        native_source = source.resize(SIZE, Image.Resampling.NEAREST)
        design = native_source.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        reds = 0
        if version != "v01":
            design, reds = preserve_approved_red(native_source, design, stem)
        olive = 0
        if stem == "evacuation_apron" and version in ("v04", "v05", "v06", "v07"):
            design, olive = preserve_approved_seat_olive(
                native_source, design, remove_warm_flecks=version in ("v05", "v06", "v07"))
        design, n1 = clean_near_tone_islands(design, 10)
        design, n2 = clean_near_tone_islands(design, 18)
        swatches = {rgb for _n, rgb in design.getcolors(1000000) or []}
        assert swatches <= approved | {RED_LIGHT, RED_DARK, SEAT_OLIVE}
        assert len(swatches) <= 27
        save_new(design, HERE / f"{stem}_design_{version}_314x206.png")
        zoom = design.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(zoom, HERE / f"{stem}_design_{version}_4x.png")
        proof = Image.new("RGB", (1712, 994), BG)
        draw = ImageDraw.Draw(proof)
        heading = (f"B22 / {label} / NATIVE + EXACT 4X" if version == "v01"
                   else f"B22 / {label} {version.upper()} / NATIVE + EXACT 4X")
        draw.text((30, 20), heading,
                  font=large_font, fill=INK)
        draw.text((30, 94), f"TRUE 314x206 / {len(swatches)} CH5 COLORS",
                  font=small_font, fill=MINT)
        draw.text((405, 94), "1256x824 / NO DITHER / NEAREST",
                  font=small_font, fill=MINT)
        proof.paste(design, (30, 134))
        proof.paste(zoom, (405, 134))
        save_new(proof, HERE / f"{stem}_{version}_native_and_4x_review.png")
        assert Image.open(HERE / f"{stem}_design_{version}_4x.png").convert("RGB").tobytes() == zoom.tobytes()
        if active:
            reviewed.append((label, design))
        print(f"PASS {stem} {version}: {len(swatches)} approved Ch5 colors; "
              f"restored {reds} red and {olive} olive cloth pixels; cleaned {n1+n2} native near-tone pixels; 314x206 RGB; exact 4x")

    comparison = Image.new("RGB", (2060, 340), BG)
    draw = ImageDraw.Draw(comparison)
    draw.text((26, 20), "B22 / LAUNCH SCENES VS APPROVED CH5 / TRUE NATIVE 1X",
              font=large_font, fill=INK)
    cards = [*reviewed, ("B21 / BOUNDARY", b21_boundary), ("B20 / RECEPTION", b20_incident),
             ("B09 / RETURN", b09), ("B03 / POND", b03)]
    for i, (label, art) in enumerate(cards):
        x = 26 + i*340
        draw.text((x, 77), label, font=small_font, fill=MINT)
        comparison.paste(art, (x, 108))
    save_new(comparison, HERE / "b22_v07_vs_approved_ch5_true_native.png")

    # The small lever plate is the only requested V07 change. This focused
    # view is a nearest-neighbor enlargement of the actual native-grid pixels,
    # not a sharpened or redrawn review picture.
    plate = Image.new("RGB", (1170, 525), BG)
    plate_draw = ImageDraw.Draw(plate)
    plate_draw.text((24, 18), "B22 / LEVER PLATE / NATIVE CROP AT NEAREST 8X",
                    font=large_font, fill=INK)
    for i, version in enumerate(("v06", "v07")):
        native = load_native(HERE / f"evacuation_apron_design_{version}_314x206.png")
        crop = native.crop((181, 124, 249, 174)).resize((544, 400), Image.Resampling.NEAREST)
        x = 24 + 580*i
        plate_draw.text((x, 79), f"{version.upper()} / TRUE NATIVE PIXELS", font=small_font, fill=MINT)
        plate.paste(crop, (x, 109))
    save_new(plate, HERE / "b22_lever_plate_v06_vs_v07_native_crop_8x.png")

    accents = Image.new("RGB", (1740, 335), BG)
    draw = ImageDraw.Draw(accents)
    draw.text((26, 20), "B22 / RED ACCENT PALETTE CORRECTION / TRUE NATIVE 1X",
              font=large_font, fill=INK)
    for i, (label, art) in enumerate((
        ("APRON V01 / RED LOST", load_native(HERE / "evacuation_apron_design_v01_314x206.png")),
        ("APRON V02 / SPRING DITHER", load_native(HERE / "evacuation_apron_design_v02_314x206.png")),
        ("APRON V03 / CLEAN SPRINGS", load_native(HERE / "evacuation_apron_design_v03_314x206.png")),
        ("LANDING V01 / RED LOST", load_native(HERE / "service_road_landing_design_v01_314x206.png")),
        ("LANDING V02 / RED", load_native(HERE / "service_road_landing_design_v02_314x206.png")),
    )):
        x = 26 + i*340
        draw.text((x, 77), label, font=small_font, fill=MINT)
        accents.paste(art, (x, 108))
    save_new(accents, HERE / "b22_color_and_spring_corrections_native.png")

    spring = Image.new("RGB", (1232, 420), BG)
    draw = ImageDraw.Draw(spring)
    draw.text((24, 16), "B22 / LEAF SPRING NATIVE DETAIL / V02 VS V03 AT EXACT 4X",
              font=large_font, fill=INK)
    for i, version in enumerate(("v02", "v03")):
        source = load_native(HERE / f"evacuation_apron_design_{version}_314x206.png")
        detail = source.crop((56, 123, 191, 164)).resize((540, 164), Image.Resampling.NEAREST)
        x = 24+i*600
        draw.text((x, 82), ("V02 / DOTTED BANDS" if i == 0 else "V03 / SOLID LEAF BANDS"),
                  font=small_font, fill=MINT)
        spring.paste(detail, (x, 120))
    save_new(spring, HERE / "b22_leaf_spring_v02_vs_v03_native_crop_4x.png")

    upholstery = Image.new("RGB", (1400, 335), BG)
    draw = ImageDraw.Draw(upholstery)
    draw.text((26, 20), "B22 / UPHOLSTERY PALETTE CORRECTION / TRUE NATIVE 1X",
              font=large_font, fill=INK)
    for i, (label, art) in enumerate((
        ("V03 / GREY CLOTH", load_native(HERE / "evacuation_apron_design_v03_314x206.png")),
        ("V04 / WARM FLECKS", load_native(HERE / "evacuation_apron_design_v04_314x206.png")),
        ("V05 / CLEAN OLIVE", load_native(HERE / "evacuation_apron_design_v05_314x206.png")),
        ("B20 / RECEPTION", b20_incident),
    )):
        x = 26 + i*340
        draw.text((x, 77), label, font=small_font, fill=MINT)
        upholstery.paste(art, (x, 108))
    save_new(upholstery, HERE / "b22_upholstery_v03_to_v05_native.png")


if __name__ == "__main__":
    main()
