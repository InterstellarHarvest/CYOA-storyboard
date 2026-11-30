#!/usr/bin/env python3
"""Reproducible B21 native-grid design proofs, not hand-authored masters.

The palette is sampled from approved B03/B07/B09 native artwork. Both new
environments use exactly that source palette without additional dither.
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
    for batch in ("b03", "b07", "b09", "b19", "b20"):
        parser.add_argument("--" + batch + "-dir", required=True, type=Path)
    args = parser.parse_args()
    b03 = load_native(args.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = load_native(args.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = load_native(args.b09_dir / "property_return_design_v02_314x206.png")
    b19_lawn = load_native(args.b19_dir / "cordon_lawn_design_v04_314x206.png")
    b20_garden = load_native(args.b20_dir / "quiet_garden_design_v01_314x206.png")
    palette, approved = economical_ch5_palette((b03, b07, b09))
    large_font = ImageFont.truetype(BOLD, 25)
    small_font = ImageFont.truetype(FONT, 15)
    reviewed = []
    for stem, label, version, active in (
        ("boundary_walk", "BOUNDARY WALK AND STAIR", "v01", False),
        ("boundary_walk", "BOUNDARY WALK AND STAIR", "v02", False),
        ("boundary_walk", "BOUNDARY WALK AND STAIR", "v03", False),
        ("boundary_walk", "BOUNDARY WALK AND STAIR", "v04", True),
        ("canal_towpath", "CANAL TOWPATH EXIT", "v01", True),
    ):
        source = Image.open(HERE / f"{stem}_source_{version}.png").convert("RGB")
        native_source = source.resize(SIZE, Image.Resampling.NEAREST)
        design = native_source.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        design, n1 = clean_near_tone_islands(design, 10)
        design, n2 = clean_near_tone_islands(design, 18)
        swatches = {rgb for _n, rgb in design.getcolors(1000000) or []}
        assert swatches <= approved
        assert len(swatches) <= 24
        save_new(design, HERE / f"{stem}_design_{version}_314x206.png")
        zoom = design.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(zoom, HERE / f"{stem}_design_{version}_4x.png")
        proof = Image.new("RGB", (1712, 994), BG)
        draw = ImageDraw.Draw(proof)
        heading = f"B21 / {label} / NATIVE + EXACT 4X"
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
              f"cleaned {n1+n2} native near-tone pixels; 314x206 RGB; exact 4x")

    comparison = Image.new("RGB", (2060, 340), BG)
    draw = ImageDraw.Draw(comparison)
    draw.text((26, 20), "B21 / NEW BOUNDARY SCENES VS APPROVED CH5 / TRUE NATIVE 1X",
              font=large_font, fill=INK)
    cards = [*reviewed, ("B20 / GARDEN", b20_garden), ("B19 / CORDON", b19_lawn),
             ("B09 / RETURN", b09), ("B03 / POND", b03)]
    for i, (label, art) in enumerate(cards):
        x = 26 + i*340
        draw.text((x, 77), label, font=small_font, fill=MINT)
        comparison.paste(art, (x, 108))
    save_new(comparison, HERE / "b21_v04_vs_approved_ch5_true_native.png")

    cleanup = Image.new("RGB", (1740, 335), BG)
    draw = ImageDraw.Draw(cleanup)
    draw.text((26, 18), "B21 / BOUNDARY TEXTURE CLEANUP / TRUE NATIVE 1X",
              font=large_font, fill=INK)
    for i, (label, art) in enumerate((
        ("V01 / BUSY TOP + PATH", load_native(HERE / "boundary_walk_design_v01_314x206.png")),
        ("V02 / GREEN LOST", load_native(HERE / "boundary_walk_design_v02_314x206.png")),
        ("V03 / SKY FLECKS", load_native(HERE / "boundary_walk_design_v03_314x206.png")),
        ("V04 / ACTIVE SKY", load_native(HERE / "boundary_walk_design_v04_314x206.png")),
        ("B19 / APPROVED LEAVES", b19_lawn),
    )):
        x = 26 + i*340
        draw.text((x, 75), label, font=small_font, fill=MINT)
        cleanup.paste(art, (x, 107))
    save_new(cleanup, HERE / "b21_boundary_texture_v01_to_v04_native.png")


if __name__ == "__main__":
    main()
