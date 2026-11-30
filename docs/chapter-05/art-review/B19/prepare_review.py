#!/usr/bin/env python3
"""Reproducible B19 native-grid design proofs, not hand-authored masters.

The base palette is sampled from approved B03/B07/B09. The cordon machine's
beacon uses two independently approved B10 red swatches in its small area.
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


def preserve_beacon_red(source: Image.Image, result: Image.Image):
    """Restore B10-approved reds only to the B19 cart's tiny beacon.

    The geometric window is deliberately explicit to avoid coloring accidental
    brown foliage or signs red. Input reds are identified by hue, not paint-by-
    number geometry, and all else keeps the approved base palette.
    """
    source_pixels = source.load()
    pixels = result.load()
    count = 0
    for y in range(82, 104):
        for x in range(197, 220):
            r, g, b = source_pixels[x, y]
            if r > 180 and r > 1.65*g and r > 1.45*b:
                pixels[x, y] = RED_DARK if r < 165 else RED_LIGHT
                count += 1
    assert 15 <= count <= 75, f"Beacon red not isolated: {count} px"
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
    for batch in ("b03", "b07", "b09", "b10", "b18"):
        parser.add_argument("--" + batch + "-dir", required=True, type=Path)
    args = parser.parse_args()
    b03 = load_native(args.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = load_native(args.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = load_native(args.b09_dir / "property_return_design_v02_314x206.png")
    b10 = load_native(args.b10_dir / "foam_lawn_design_v02_314x206.png")
    b18_walkway = load_native(args.b18_dir / "anti_loitering_walkway_design_v02_314x206.png")
    b18_yard = load_native(args.b18_dir / "intrusion_yard_design_v01_314x206.png")
    approved_reds = {rgb for _n, rgb in b10.getcolors(1000000) or []}
    assert {RED_LIGHT, RED_DARK} <= approved_reds
    palette, approved = economical_ch5_palette((b03, b07, b09))
    large_font = ImageFont.truetype(BOLD, 25)
    small_font = ImageFont.truetype(FONT, 15)
    reviewed = []
    rejected = {}
    for stem, label, version in (("intrusion_underside", "TEST-PLATFORM UNDERSIDE", "v01"),
                                 ("cordon_lawn", "AUTOMATED CORDON LAWN", "v01"),
                                 ("cordon_lawn", "AUTOMATED CORDON LAWN", "v02"),
                                 ("cordon_lawn", "AUTOMATED CORDON LAWN", "v03"),
                                 ("cordon_lawn", "AUTOMATED CORDON LAWN", "v04")):
        source = Image.open(HERE / f"{stem}_source_{version}.png").convert("RGB")
        native_source = source.resize(SIZE, Image.Resampling.NEAREST)
        design = native_source.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        red_count = 0
        if stem == "cordon_lawn":
            design, red_count = preserve_beacon_red(native_source, design)
        design, n1 = clean_near_tone_islands(design, 10)
        design, n2 = clean_near_tone_islands(design, 18)
        swatches = {rgb for _n, rgb in design.getcolors(1000000) or []}
        assert swatches <= approved | {RED_LIGHT, RED_DARK}
        assert len(swatches) <= 26
        save_new(design, HERE / f"{stem}_design_{version}_314x206.png")
        zoom = design.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(zoom, HERE / f"{stem}_design_{version}_4x.png")
        proof = Image.new("RGB", (1712, 994), BG)
        draw = ImageDraw.Draw(proof)
        heading = (f"B19 / {label} / NATIVE + EXACT 4X" if version == "v01"
                   else f"B19 / {label} {version.upper()} / NATIVE + EXACT 4X")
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
        if stem == "cordon_lawn" and version != "v04":
            rejected[version] = (label, design)
        else:
            reviewed.append((label, design))
        print(f"PASS {stem} {version}: {len(swatches)} approved Ch5 colors; {red_count} red-beacon px; "
              f"cleaned {n1+n2} native near-tone pixels; 314x206 RGB; exact 4x")

    variants = (
        ("b19_v01_vs_approved_ch5_true_native.png",
         "B19 / TWO NEW SCENES VS APPROVED CH5 / TRUE NATIVE 1X",
         [reviewed[0], rejected["v01"], ("B18 / YARD", b18_yard),
          ("B18 / WALKWAY", b18_walkway), ("B09 / RETURN", b09), ("B03 / POND", b03)]),
        ("b19_active_vs_approved_ch5_true_native.png",
         "B19 / TWO NEW SCENES VS APPROVED CH5 / TRUE NATIVE 1X",
         [reviewed[0], rejected["v03"], ("B18 / YARD", b18_yard),
          ("B18 / WALKWAY", b18_walkway), ("B09 / RETURN", b09), ("B03 / POND", b03)]),
        ("b19_v04_vs_approved_ch5_true_native.png",
         "B19 / REEL DETAIL RESTORED VS APPROVED CH5 / NATIVE 1X",
         [*reviewed, ("B18 / YARD", b18_yard), ("B18 / WALKWAY", b18_walkway),
          ("B09 / RETURN", b09), ("B03 / POND", b03)]),
        ("b19_lawn_texture_correction_true_native.png",
         "B19 / CORDON LAWN TEXTURE EDITS VS APPROVED CH5 / NATIVE 1X",
         [("V01 / BUSY GROUND", rejected["v01"][1]),
          ("V02 / BLOB FOLIAGE", rejected["v02"][1]),
          ("V03 / CURRENT", rejected["v03"][1]),
          ("B18 / YARD", b18_yard), ("B09 / RETURN", b09), ("B03 / POND", b03)]),
    )
    for filename, title, cards in variants:
        comparison = Image.new("RGB", (2060, 340), BG)
        draw = ImageDraw.Draw(comparison)
        draw.text((26, 20), title, font=large_font, fill=INK)
        for i, (label, art) in enumerate(cards):
            x = 26 + i*340
            draw.text((x, 77), label, font=small_font, fill=MINT)
            comparison.paste(art, (x, 108))
        save_new(comparison, HERE / filename)

    reel_crop = (190, 84, 250, 136)
    detail = Image.new("RGB", (1040, 530), BG)
    d = ImageDraw.Draw(detail)
    d.text((25, 20), "B19 / REEL DETAIL V03 VS V04 / TRUE NATIVE PIXELS AT 8X",
           font=large_font, fill=INK)
    for i, (label, art) in enumerate((("V03 / FLATTENED WINDING", rejected["v03"][1]),
                                     ("V04 / RESTORED GROOVES + HUB", reviewed[1][1]))):
        x = 25 + 510*i
        d.text((x, 72), label, font=small_font, fill=MINT)
        detail.paste(art.crop(reel_crop).resize((480, 416), Image.Resampling.NEAREST),
                     (x, 105))
    save_new(detail, HERE / "b19_reel_detail_v03_vs_v04_8x.png")


if __name__ == "__main__":
    main()
