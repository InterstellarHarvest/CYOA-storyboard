#!/usr/bin/env python3
"""Build B16 Chapter 5 main-scene proofs from real approved RGB swatches."""

import argparse
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont
from cluster_clean import clean_small_clusters


HERE = Path(__file__).resolve().parent
SIZE = (314, 206)
ZOOM = (1256, 824)
BG, INK, MINT = "#101d27", "#f4e7d2", "#a1ddc0"
FONT_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT_SMALL = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SCENES = (
    ("foam_rear_restroom", "FOAM-SIDE RESTROOM"),
    ("dispatch_yard", "DISPATCH YARD"),
)


def save_new(im: Image.Image, path: Path) -> None:
    if path.exists():
        previous = Image.open(path)
        assert (im.mode, im.size, im.tobytes()) == (
            previous.mode, previous.size, previous.tobytes()
        ), f"Existing PNG differs: {path}"
    else:
        im.save(path, optimize=True)


def load_native(path: Path) -> Image.Image:
    im = Image.open(path).convert("RGB")
    assert im.size == SIZE, (path, im.size)
    return im


def approved_palette(b03: Image.Image, b07: Image.Image, b09: Image.Image) -> tuple[Image.Image, set[tuple[int, int, int]]]:
    """Same 40 actual Chapter 5 scene swatches as approved B14/B15."""
    full: set[tuple[int, int, int]] = set()
    for im in (b03, b07, b09):
        full.update(rgb for _n, rgb in im.getcolors(1000000) or [])
    samples = Image.new("RGB", (SIZE[0]*2, SIZE[1]*2))
    for xy, im in zip(((0, 0), (314, 0), (0, 206), (314, 206)),
                      (b03, b07, b09, b03)):
        samples.paste(im, xy)
    med = samples.quantize(colors=36, method=Image.Quantize.MEDIANCUT,
                           dither=Image.Dither.NONE)
    centers = [tuple(med.getpalette()[i*3:i*3+3]) for i in range(36)]

    def closest(c: tuple[int, int, int], available: set[tuple[int, int, int]]) -> tuple[int, int, int]:
        return min(available, key=lambda x: sum((a-b)**2 for a, b in zip(c, x)))

    anchors = ((215, 177, 32), (54, 161, 222), (30, 128, 165), (32, 78, 57))
    chosen: list[tuple[int, int, int]] = []
    for desired in (*anchors, *centers):
        chosen.append(closest(desired, full - set(chosen)))
    assert len(chosen) == len(set(chosen)) == 40
    pal = Image.new("P", (1, 1))
    pal.putpalette([n for rgb in chosen for n in rgb] + list(chosen[0])*(256-40))
    return pal, set(chosen)


def economical_palette(b03: Image.Image, b07: Image.Image, b09: Image.Image) -> tuple[Image.Image, set[tuple[int, int, int]]]:
    """Broadly separated subset of *actual* reference colors for flat redraws.

    Dense 40-swatch palettes had too many near-neighbor cream and green tones;
    smooth ImageGen gradients mapped them into single-pixel peppering. Use a
    smaller reference-sourced palette rather than pretending no Floyd-Steinberg
    diffusion alone guarantees clean pixel clusters.
    """
    all_colors = set()
    for im in (b03, b07, b09):
        all_colors.update(rgb for _n, rgb in im.getcolors(1000000) or [])
    sample = Image.new("RGB", (628, 412))
    for xy, im in zip(((0, 0), (314, 0), (0, 206), (314, 206)),
                      (b03, b07, b09, b03)):
        sample.paste(im, xy)
    med = sample.quantize(colors=20, method=Image.Quantize.MEDIANCUT,
                          dither=Image.Dither.NONE)
    centers = [tuple(med.getpalette()[i*3:i*3+3]) for i in range(20)]
    anchors = ((215, 177, 32), (54, 161, 222), (30, 128, 165), (32, 78, 57))
    chosen = []
    for c in (*anchors, *centers):
        remaining = all_colors - set(chosen)
        chosen.append(min(remaining, key=lambda p: sum((a-b)**2 for a, b in zip(c, p))))
    assert len(set(chosen)) == 24
    pal = Image.new("P", (1, 1))
    pal.putpalette([v for rgb in chosen for v in rgb] + list(chosen[0])*232)
    return pal, set(chosen)


def main() -> None:
    parser = argparse.ArgumentParser()
    for flag in ("b03", "b07", "b09", "b10", "b15"):
        parser.add_argument(f"--{flag}-dir", type=Path, required=True)
    args = parser.parse_args()
    b03 = load_native(args.b03_dir / "keeper_pond_clean_v02_314x206.png")
    b07 = load_native(args.b07_dir / "boathouse_storage_design_v03_314x206.png")
    b09 = load_native(args.b09_dir / "property_return_design_v02_314x206.png")
    b10 = load_native(args.b10_dir / "service_depot_design_v01_314x206.png")
    b10_foam = load_native(args.b10_dir / "foam_lawn_design_v02_314x206.png")
    b07_wc = load_native(args.b07_dir / "boathouse_restroom_design_v03_314x206.png")
    b15_fence = load_native(args.b15_dir / "fence_side_building_design_v02_314x206.png")
    b15_control = load_native(args.b15_dir / "control_hut_design_v03_314x206.png")
    palette, swatches = approved_palette(b03, b07, b09)
    title = ImageFont.truetype(FONT_BOLD, 25)
    small = ImageFont.truetype(FONT_SMALL, 15)
    proposed = []

    for name, display in SCENES:
        source = Image.open(HERE / f"{name}_source_v01.png").convert("RGB")
        native = source.resize(SIZE, Image.Resampling.NEAREST)
        native = native.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        used = {rgb for _n, rgb in native.getcolors(1000000) or []}
        assert 0 < len(used) <= 40 and used <= swatches
        save_new(native, HERE / f"{name}_design_v01_314x206.png")
        enlarged = native.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(enlarged, HERE / f"{name}_design_v01_4x.png")
        assert Image.open(HERE / f"{name}_design_v01_4x.png").tobytes() == enlarged.tobytes()

        sheet = Image.new("RGB", (1712, 994), BG)
        d = ImageDraw.Draw(sheet)
        d.text((30, 20), f"B16 / {display} / APPROVED CH5 PALETTE / 1X + EXACT 4X", font=title, fill=INK)
        d.text((30, 94), "TRUE 314x206 / MAX 40 CH5 COLORS", font=small, fill=MINT)
        d.text((405, 94), "1256x824 / NEAREST-NEIGHBOR", font=small, fill=MINT)
        sheet.paste(native, (30, 134))
        sheet.paste(enlarged, (405, 134))
        save_new(sheet, HERE / f"{name}_v01_native_and_4x_review.png")
        proposed.append(native)
        print(f"PASS B16 {name}: RGB 314x206, {len(used)} Ch5 RGB swatches, exact 4x")

    cards = (
        ("B16 / FOAM RESTROOM", proposed[0]),
        ("B16 / DISPATCH YARD", proposed[1]),
        ("B15 / FENCE", b15_fence),
        ("B15 / CONTROL", b15_control),
        ("B07 / WC", b07_wc),
        ("B10 / DEPOT", b10),
    )
    board = Image.new("RGB", (2060, 340), BG)
    d = ImageDraw.Draw(board)
    d.text((26, 20), "B16 / NEW SCENES VS APPROVED CH5 / TRUE NATIVE 314x206", font=title, fill=INK)
    for i, (caption, native) in enumerate(cards):
        x = 26 + 340*i
        d.text((x, 77), caption, font=small, fill=MINT)
        board.paste(native, (x, 108))
    save_new(board, HERE / "b16_v01_vs_approved_ch5_true_native.png")

    # Focused ImageGen V02: the incipient soap bubbles had merged with the
    # white porcelain at true 1x. Keep the same room and toilet exposed but
    # make the foam's cool-edge clusters clearly perceptible at logical size.
    foam_src = Image.open(HERE / "foam_rear_restroom_source_v02.png").convert("RGB")
    foam_v02 = foam_src.resize(SIZE, Image.Resampling.NEAREST)
    foam_v02 = foam_v02.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
    foam_colors = set(rgb for _n, rgb in foam_v02.getcolors(1000000) or [])
    assert len(foam_colors) <= 40 and foam_colors <= swatches
    save_new(foam_v02, HERE / "foam_rear_restroom_design_v02_314x206.png")
    foam_large = foam_v02.resize(ZOOM, Image.Resampling.NEAREST)
    save_new(foam_large, HERE / "foam_rear_restroom_design_v02_4x.png")
    foam_sheet = Image.new("RGB", (1712, 994), BG)
    d = ImageDraw.Draw(foam_sheet)
    d.text((30, 20), "B16 / FOAM RESTROOM V02 / APPROVED CH5 PALETTE / 1X + 4X", font=title, fill=INK)
    d.text((30, 94), "TRUE 314x206 / MAX 40 CH5 COLORS", font=small, fill=MINT)
    d.text((405, 94), "1256x824 / NEAREST-NEIGHBOR", font=small, fill=MINT)
    foam_sheet.paste(foam_v02, (30, 134))
    foam_sheet.paste(foam_large, (405, 134))
    save_new(foam_sheet, HERE / "foam_rear_restroom_v02_native_and_4x_review.png")

    review_cards = list(cards)
    review_cards[0] = ("B16 / FOAM RESTROOM V02", foam_v02)
    next_board = Image.new("RGB", (2060, 340), BG)
    d = ImageDraw.Draw(next_board)
    d.text((26, 20), "B16 / PROPOSED SCENES VS APPROVED CH5 / TRUE NATIVE 1X", font=title, fill=INK)
    for i, (caption, native) in enumerate(review_cards):
        x = 26 + 340*i
        d.text((x, 77), caption, font=small, fill=MINT)
        next_board.paste(native, (x, 108))
    save_new(next_board, HERE / "b16_v02_vs_approved_ch5_true_native.png")
    print(f"PASS B16 foam_rear_restroom V02: {len(foam_colors)} approved Ch5 colors, enlarged foam clusters, true native and exact 4x")

    # Exact color-continuity accent: B10's *approved foam itself* has a cool
    # blue-gray shadow which is absent from the outdoor B03/B07/B09 40-color
    # subset. Reserve a single swatch from B10 for the few genuinely bluish
    # foam-edge pixels and retire the least-used original color (2 sky pixels).
    # All geometry and other regions stay as ImageGen V02; no spatial dither.
    foam_shadow = (176, 197, 223)
    assert foam_shadow in {rgb for _n, rgb in b10_foam.getcolors(1000000) or []}
    least_n, dropped = min(foam_v02.getcolors(1000000) or [], key=lambda pair: pair[0])
    assert least_n <= 10
    remaining = foam_colors - {dropped}
    nearest = min(remaining, key=lambda rgb: sum((a-b)**2 for a, b in zip(dropped, rgb)))
    foam_v03 = foam_v02.copy()
    for y in range(SIZE[1]):
        for x in range(SIZE[0]):
            if foam_v03.getpixel((x, y)) == dropped:
                foam_v03.putpixel((x, y), nearest)
    original_native = foam_src.resize(SIZE, Image.Resampling.NEAREST)
    accents = 0
    for left, top, right, bottom in ((183, 112, 217, 130), (169, 178, 205, 199)):
        for y in range(top, bottom):
            for x in range(left, right):
                r, g, b = original_native.getpixel((x, y))
                if b >= r+8 and g >= r+5 and b > 160:
                    foam_v03.putpixel((x, y), foam_shadow)
                    accents += 1
    final_colors = set(rgb for _n, rgb in foam_v03.getcolors(1000000) or [])
    assert 8 <= accents <= 35 and len(final_colors) <= 40
    assert final_colors <= (swatches | {foam_shadow})
    save_new(foam_v03, HERE / "foam_rear_restroom_design_v03_314x206.png")
    foam_big_v03 = foam_v03.resize(ZOOM, Image.Resampling.NEAREST)
    save_new(foam_big_v03, HERE / "foam_rear_restroom_design_v03_4x.png")
    final_sheet = Image.new("RGB", (1712, 994), BG)
    d = ImageDraw.Draw(final_sheet)
    d.text((30, 20), "B16 / FOAM RESTROOM V03 / APPROVED CH5 PALETTE / 1X + 4X", font=title, fill=INK)
    d.text((30, 94), "TRUE 314x206 / MAX 40 CH5 COLORS", font=small, fill=MINT)
    d.text((405, 94), "1256x824 / NEAREST-NEIGHBOR", font=small, fill=MINT)
    final_sheet.paste(foam_v03, (30, 134))
    final_sheet.paste(foam_big_v03, (405, 134))
    save_new(final_sheet, HERE / "foam_rear_restroom_v03_native_and_4x_review.png")
    final_cards = list(review_cards)
    final_cards[0] = ("B16 / FOAM RESTROOM V03", foam_v03)
    final_compare = Image.new("RGB", (2060, 340), BG)
    d = ImageDraw.Draw(final_compare)
    d.text((26, 20), "B16 / PROPOSED SCENES VS APPROVED CH5 / TRUE NATIVE 1X", font=title, fill=INK)
    for i, (caption, native) in enumerate(final_cards):
        x = 26 + 340*i
        d.text((x, 77), caption, font=small, fill=MINT)
        final_compare.paste(native, (x, 108))
    save_new(final_compare, HERE / "b16_v03_vs_approved_ch5_true_native.png")
    print(f"PASS B16 foam_rear_restroom V03: {len(final_colors)} real approved Ch5 swatches, {accents} cool B10 foam-shadow pixels; {least_n} sky pixels remapped")

    # V04 revision after owner flagged both B16 renders as too detailed and
    # dither-like. These are redrawn sources with intentional flat contiguous
    # shapes rather than another color-only reduction of the busy V01 inputs.
    simpler = []
    for stem, label, src_version, version in (
        ("foam_rear_restroom", "FOAM RESTROOM", "v03", "v04"),
        ("dispatch_yard", "DISPATCH YARD", "v02", "v02"),
    ):
        simple_source = Image.open(HERE / f"{stem}_source_{src_version}.png").convert("RGB")
        simple = simple_source.resize(SIZE, Image.Resampling.NEAREST)
        simple = simple.quantize(palette=palette, dither=Image.Dither.NONE).convert("RGB")
        simple_colors = {rgb for _n, rgb in simple.getcolors(1000000) or []}
        assert 0 < len(simple_colors) <= 40 and simple_colors <= swatches
        save_new(simple, HERE / f"{stem}_design_{version}_314x206.png")
        simple_zoom = simple.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(simple_zoom, HERE / f"{stem}_design_{version}_4x.png")
        simple_sheet = Image.new("RGB", (1712, 994), BG)
        sd = ImageDraw.Draw(simple_sheet)
        sd.text((30, 20), f"B16 / {label} {version.upper()} / LOW-TEXTURE 1X + 4X", font=title, fill=INK)
        sd.text((30, 94), "TRUE 314x206 / CH5 REFERENCE COLORS", font=small, fill=MINT)
        sd.text((405, 94), "1256x824 / EXACT NEAREST-NEIGHBOR", font=small, fill=MINT)
        simple_sheet.paste(simple, (30, 134))
        simple_sheet.paste(simple_zoom, (405, 134))
        save_new(simple_sheet, HERE / f"{stem}_{version}_native_and_4x_review.png")
        simpler.append((f"B16 / {label} {version.upper()}", simple))
        print(f"PASS B16 {stem} {version}: {len(simple_colors)} actual Ch5 colors, lower-texture redraw, exact 4x")

    revision_cards = [*simpler,
                      ("B15 / FENCE", b15_fence),
                      ("B15 / CONTROL", b15_control),
                      ("B07 / WC", b07_wc),
                      ("B03 / POND", b03)]
    revision_board = Image.new("RGB", (2060, 340), BG)
    rd = ImageDraw.Draw(revision_board)
    rd.text((26, 20), "B16 / LOWER-TEXTURE REVISIONS VS APPROVED / TRUE NATIVE 1X", font=title, fill=INK)
    for i, (caption, art) in enumerate(revision_cards):
        x = 26 + 340*i
        rd.text((x, 77), caption, font=small, fill=MINT)
        revision_board.paste(art, (x, 108))
    save_new(revision_board, HERE / "b16_v04_vs_approved_ch5_true_native.png")

    # V05/V03: actually remove speckled checkerboard remnants introduced
    # by near-duplicate palette colors on superficially flat source areas.
    clean_palette, clean_swatches = economical_palette(b03, b07, b09)
    clean_scenes = []
    for stem, label, src_version, version in (
        ("foam_rear_restroom", "FOAM RESTROOM", "v03", "v05"),
        ("dispatch_yard", "DISPATCH YARD", "v02", "v03"),
    ):
        src = Image.open(HERE / f"{stem}_source_{src_version}.png").convert("RGB")
        art = src.resize(SIZE, Image.Resampling.NEAREST)
        art = art.quantize(palette=clean_palette, dither=Image.Dither.NONE).convert("RGB")
        colors = set(rgb for _n, rgb in art.getcolors(1000000) or [])
        assert len(colors) <= 24 and colors <= clean_swatches
        save_new(art, HERE / f"{stem}_design_{version}_314x206.png")
        zoom = art.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(zoom, HERE / f"{stem}_design_{version}_4x.png")
        sheet = Image.new("RGB", (1712, 994), BG)
        sd = ImageDraw.Draw(sheet)
        sd.text((30, 20), f"B16 / {label} {version.upper()} / CALM CLUSTERS / 1X + EXACT 4X", font=title, fill=INK)
        sd.text((30, 94), "TRUE 314x206 / <=24 CH5 REFERENCE COLORS", font=small, fill=MINT)
        sd.text((405, 94), "1256x824 / NEAREST-NEIGHBOR", font=small, fill=MINT)
        sheet.paste(art, (30, 134))
        sheet.paste(zoom, (405, 134))
        save_new(sheet, HERE / f"{stem}_{version}_native_and_4x_review.png")
        clean_scenes.append((f"B16 / {label} {version.upper()}", art))
        print(f"PASS B16 {stem} {version}: {len(colors)} broad real Ch5 swatches, exact 4x")
    native_compare = Image.new("RGB", (2060, 340), BG)
    nc = ImageDraw.Draw(native_compare)
    nc.text((26, 20), "B16 / CLEAN PIXEL-CLUSTER REVISION VS APPROVED / NATIVE 1X", font=title, fill=INK)
    for i, (label, art) in enumerate([*clean_scenes, ("B15 / FENCE", b15_fence),
                                     ("B15 / CONTROL", b15_control),
                                     ("B07 / WC", b07_wc), ("B03 / POND", b03)]):
        x = 26 + 340*i
        nc.text((x, 77), label, font=small, fill=MINT)
        native_compare.paste(art, (x, 108))
    save_new(native_compare, HERE / "b16_v05_vs_approved_ch5_true_native.png")

    # V06/V04: finish the native reduction by eliminating only disconnected
    # 1–18-pixel islands of *similar* palette colors. Object contours, blue
    # foam and thin dark features are protected by the color-distance gate.
    very_clean = []
    for stem, label, original_version, version in (
        ("foam_rear_restroom", "FOAM RESTROOM", "v05", "v06"),
        ("dispatch_yard", "DISPATCH YARD", "v03", "v04"),
    ):
        base = load_native(HERE / f"{stem}_design_{original_version}_314x206.png")
        clean, n1 = clean_small_clusters(base, max_area=10, max_delta=56)
        clean, n2 = clean_small_clusters(clean, max_area=18, max_delta=56)
        final_swatches = set(rgb for _n, rgb in clean.getcolors(1000000) or [])
        assert final_swatches <= clean_swatches and len(final_swatches) <= 24
        save_new(clean, HERE / f"{stem}_design_{version}_314x206.png")
        four_x = clean.resize(ZOOM, Image.Resampling.NEAREST)
        save_new(four_x, HERE / f"{stem}_design_{version}_4x.png")
        proof = Image.new("RGB", (1712, 994), BG)
        pd = ImageDraw.Draw(proof)
        pd.text((30, 20), f"B16 / {label} {version.upper()} / CLEAN CLUSTERS / 1X + EXACT 4X", font=title, fill=INK)
        pd.text((30, 94), "TRUE 314x206 / <=24 ACTUAL CH5 RGB COLORS", font=small, fill=MINT)
        pd.text((405, 94), "1256x824 / NO DITHER / NEAREST", font=small, fill=MINT)
        proof.paste(clean, (30, 134))
        proof.paste(four_x, (405, 134))
        save_new(proof, HERE / f"{stem}_{version}_native_and_4x_review.png")
        very_clean.append((f"B16 / {label} {version.upper()}", clean))
        print(f"PASS B16 {stem} {version}: {len(final_swatches)} approved colors, cleaned {n1+n2} near-tone island pixels, crisp exact 4x")

    final_compare = Image.new("RGB", (2060, 340), BG)
    fc = ImageDraw.Draw(final_compare)
    fc.text((26, 20), "B16 / CLEAN CLUSTERS VS APPROVED CH5 / TRUE NATIVE 1X", font=title, fill=INK)
    for i, (label, art) in enumerate([*very_clean, ("B15 / FENCE", b15_fence),
                                     ("B15 / CONTROL", b15_control),
                                     ("B07 / WC", b07_wc), ("B03 / POND", b03)]):
        x = 26 + 340*i
        fc.text((x, 77), label, font=small, fill=MINT)
        final_compare.paste(art, (x, 108))
    save_new(final_compare, HERE / "b16_v06_vs_approved_ch5_true_native.png")

    swatch_sheet = Image.new("RGB", (760, 154), BG)
    d = ImageDraw.Draw(swatch_sheet)
    d.text((24, 13), "B16 / EXACT 40 RGB SWATCHES FROM CH5 B03+B07+B09", font=title, fill=INK)
    for i, rgb in enumerate(sorted(swatches)):
        d.rectangle((24+i%20*36, 58+i//20*38, 55+i%20*36, 88+i//20*38), fill=rgb)
    save_new(swatch_sheet, HERE / "b16_exact_approved_ch5_palette.png")


if __name__ == "__main__":
    main()
