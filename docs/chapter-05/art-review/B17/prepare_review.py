#!/usr/bin/env python3
"""B17 scene-design proofs: 314x206 and byte-exact nearest-neighbor 4x.

Source-derived review candidates only, not independent hand-authored masters.
Uses a compact palette of actual approved Chapter 5 RGB swatches and removes
only tiny, near-tone islands at native grid size, not physical object edges.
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


def economical_ch5_palette(b03: Image.Image, b07: Image.Image,
                            b09: Image.Image) -> tuple[Image.Image, set]:
    all_colors = set()
    for image in (b03, b07, b09):
        all_colors.update(rgb for _n, rgb in image.getcolors(1000000) or [])
    sample = Image.new("RGB", (628, 412))
    for xy, image in zip(((0, 0), (314, 0), (0, 206), (314, 206)),
                         (b03, b07, b09, b03)):
        sample.paste(image, xy)
    med = sample.quantize(colors=20, method=Image.Quantize.MEDIANCUT,
                          dither=Image.Dither.NONE)
    centers = [tuple(med.getpalette()[i*3:i*3+3]) for i in range(20)]
    anchors = ((215, 177, 32), (54, 161, 222), (30, 128, 165), (32, 78, 57))
    chosen = []
    for c in (*anchors, *centers):
        remaining = all_colors - set(chosen)
        chosen.append(min(remaining, key=lambda p: sum((a-b)**2 for a, b in zip(c, p))))
    assert len(set(chosen)) == 24
    palette = Image.new("P", (1, 1))
    palette.putpalette([v for rgb in chosen for v in rgb] + list(chosen[0])*232)
    return palette, set(chosen)


def clean_near_tone_islands(image: Image.Image, max_area: int,
                            max_delta: int = 56) -> tuple[Image.Image, int]:
    """Merge only small same-color islands into a similar adjacent swatch."""
    width, height = image.size
    old = list(image.getdata())
    new = old.copy()
    seen = bytearray(width * height)
    replacements = 0

    def neighbors(index):
        x, y = index % width, index // width
        if x:
            yield index - 1
        if x + 1 < width:
            yield index + 1
        if y:
            yield index - width
        if y + 1 < height:
            yield index + width

    for start in range(width * height):
        if seen[start]:
            continue
        swatch = old[start]
        seen[start] = 1
        queue = deque([start])
        component = [start]
        while queue:
            idx = queue.popleft()
            for nxt in neighbors(idx):
                if not seen[nxt] and old[nxt] == swatch:
                    seen[nxt] = 1
                    queue.append(nxt)
                    component.append(nxt)
        if len(component) > max_area:
            continue
        adjacent = Counter()
        for idx in component:
            for nxt in neighbors(idx):
                other = old[nxt]
                if other != swatch and sum((a-b)**2 for a, b in zip(swatch, other)) <= max_delta**2:
                    adjacent[other] += 1
        if adjacent:
            replacement, votes = adjacent.most_common(1)[0]
            if votes >= max(2, len(component)//2):
                for idx in component:
                    new[idx] = replacement
                replacements += len(component)
    result = Image.new("RGB", image.size)
    result.putdata(new)
    return result, replacements


def main():
    parser = argparse.ArgumentParser()
    for batch in ("b03", "b07", "b09", "b10", "b16"):
        parser.add_argument("--" + batch + "-dir", type=Path, required=True)
    args = parser.parse_args()
    b03 = load_native(args.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = load_native(args.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = load_native(args.b09_dir / "property_return_design_v02_314x206.png")
    b10 = load_native(args.b10_dir / "service_depot_design_v02_314x206.png")
    b16 = load_native(args.b16_dir / "dispatch_yard_design_v04_314x206.png")
    palette, approved_colors = economical_ch5_palette(b03, b07, b09)
    title = ImageFont.truetype(BOLD, 25)
    small = ImageFont.truetype(FONT, 15)
    for version in ("v01", "v02"):
        reviewed = []
        for stem, label in (("dispatch_gate", "DISPATCH LOADING EXIT"),
                            ("service_gate", "PEDESTRIAN SERVICE EXIT")):
            source = Image.open(HERE / f"{stem}_source_{version}.png").convert("RGB")
            draft = source.resize(SIZE, Image.Resampling.NEAREST)
            draft = draft.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
            design, count1 = clean_near_tone_islands(draft, 10)
            design, count2 = clean_near_tone_islands(design, 18)
            swatches = set(rgb for _n, rgb in design.getcolors(1000000) or [])
            assert len(swatches) <= 24 and swatches <= approved_colors
            save_new(design, HERE / f"{stem}_design_{version}_314x206.png")
            zoom = design.resize(ZOOM, Image.Resampling.NEAREST)
            save_new(zoom, HERE / f"{stem}_design_{version}_4x.png")
            proof = Image.new("RGB", (1712, 994), BG)
            draw = ImageDraw.Draw(proof)
            heading = (f"B17 / {label} / NATIVE + EXACT 4X" if version == "v01"
                       else f"B17 / {label} {version.upper()} / NATIVE + EXACT 4X")
            draw.text((30, 20), heading, font=title, fill=INK)
            draw.text((30, 94), "TRUE 314x206 / 24 OR FEWER CH5 COLORS", font=small, fill=MINT)
            draw.text((405, 94), "1256x824 / NO DITHER / NEAREST", font=small, fill=MINT)
            proof.paste(design, (30, 134))
            proof.paste(zoom, (405, 134))
            save_new(proof, HERE / f"{stem}_{version}_native_and_4x_review.png")
            assert Image.open(HERE / f"{stem}_design_{version}_4x.png").convert("RGB").tobytes() == zoom.tobytes()
            reviewed.append((label, design))
            print(f"PASS {stem} {version}: RGB {SIZE}, {len(swatches)} approved Ch5 colors, cleaned {count1+count2} near-tone island pixels, exact 4x")

        comparison = Image.new("RGB", (2060, 340), BG)
        d = ImageDraw.Draw(comparison)
        heading = ("B17 / DISTINCT EXITS VS APPROVED CH5 / TRUE NATIVE 314x206"
                   if version == "v01" else
                   "B17 / REVISED FOLIAGE VS APPROVED CH5 / TRUE NATIVE 314x206")
        d.text((26, 20), heading, font=title, fill=INK)
        fifth = ("B07 / STORAGE", b07) if version == "v01" else ("B09 / RETURN", b09)
        for i, (label, native) in enumerate([*reviewed, ("B16 / DISPATCH", b16),
                                             ("B10 / DEPOT", b10),
                                             fifth, ("B03 / POND", b03)]):
            x = 26 + i*340
            d.text((x, 77), label, font=small, fill=MINT)
            comparison.paste(native, (x, 108))
        save_new(comparison, HERE / f"b17_{version}_vs_approved_ch5_true_native.png")

    old_dispatch = load_native(HERE / "dispatch_gate_design_v01_314x206.png")
    new_dispatch = load_native(HERE / "dispatch_gate_design_v02_314x206.png")
    old_service = load_native(HERE / "service_gate_design_v01_314x206.png")
    new_service = load_native(HERE / "service_gate_design_v02_314x206.png")
    before_after = Image.new("RGB", (2060, 340), BG)
    bdraw = ImageDraw.Draw(before_after)
    bdraw.text((26, 20), "B17 / LEAVES + PALETTE BEFORE AND AFTER / TRUE NATIVE 1X", font=title, fill=INK)
    cards = (("DISPATCH / V01", old_dispatch), ("DISPATCH / V02", new_dispatch),
             ("SERVICE / V01", old_service), ("SERVICE / V02", new_service),
             ("B09 / APPROVED", b09), ("B03 / APPROVED", b03))
    for i, (label, art) in enumerate(cards):
        x = 26 + i*340
        bdraw.text((x, 77), label, font=small, fill=MINT)
        before_after.paste(art, (x, 108))
    save_new(before_after, HERE / "b17_v02_foliage_palette_correction_true_native.png")


if __name__ == "__main__":
    main()
