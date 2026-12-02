#!/usr/bin/env python3
"""Draft Ballroom threshold composition from ImageGen source, exact 1x/4x QA.

These are resized source-derived design studies, NOT native-grid production art.
Existing selected Chapter 4 art remains untouched.
"""

from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageChops

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P4 = HERE.parent / "pilot04"
P5 = HERE.parent / "pilot05"
SOURCES = {
    "v01": HERE / "ballroom_threshold_imagegen_source_v01.png",
    "v02": HERE / "ballroom_threshold_imagegen_source_v02_clean.png",
}
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/ballroom.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = P5 / "reference_ch5_b10_service_depot_approved_1x.png"
LOBBY = P4 / "lobby_bell_v04_1x.png"
SIZE = (314, 206)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def source_study():
    for revision, path in SOURCES.items():
        source = rgb(path)
        assert source.width > 1000 and source.height > 700
        # Nearest sampling, no color dithering, no claim of native authorship.
        sampled = source.resize(SIZE, Image.Resampling.NEAREST)
        for n in ((48, 64, 96) if revision == "v01" else (48, 64)):
            out = sampled.quantize(colors=n, method=Image.Quantize.MEDIANCUT,
                                   dither=Image.Dither.NONE).convert("RGB")
            assert out.size == SIZE
            actual = len(out.getcolors(65536))
            assert actual <= n
            stem = f"ballroom_threshold_{revision}_{n}c"
            out.save(HERE / f"{stem}_1x.png")
            enlarged = out.resize((1256, 824), Image.Resampling.NEAREST)
            enlarged.save(HERE / f"{stem}_exact4x.png")
            assert ImageChops.difference(enlarged, out.resize(enlarged.size, Image.Resampling.NEAREST)).getbbox() is None
            print(f"{stem}: {actual} colors, 314x206 opaque RGB, exact 4x")


def native_sign_cleanup():
    """Hand-paint legible 1x toilet + right-arrow clusters onto v02 sign."""
    base = rgb(HERE / "ballroom_threshold_v02_64c_1x.png")
    palette = {color for _, color in base.getcolors(65536)}
    def nearest(target):
        return min(palette, key=lambda c: sum((c[i] - target[i]) ** 2 for i in range(3)))
    panel = nearest((36, 80, 79))
    cream = nearest((242, 229, 200))
    shade = nearest((172, 177, 148))
    d = ImageDraw.Draw(base)
    # The sign housing and its brass trim remain source-derived. Replace only
    # the muddled interior icon area on the native 314x206 pixel grid.
    d.rectangle((285, 59, 308, 69), fill=panel)
    d.rectangle((288, 60, 294, 62), fill=cream)
    d.line([(288, 63), (289, 65), (293, 65), (295, 63)], fill=cream, width=1)
    d.rectangle((290, 66, 293, 67), fill=cream)
    d.line([(289, 68), (294, 68)], fill=shade)
    d.line([(300, 64), (306, 64)], fill=cream, width=1)
    d.line([(304, 62), (307, 64), (304, 66)], fill=cream, width=1)
    # Distinct toilet icon and arrow stay legible at final 1x.
    assert set(base.get_flattened_data()) <= palette
    base.save(HERE / "ballroom_threshold_v03_sign_native_64c_1x.png")
    zoom = base.resize((1256, 824), Image.Resampling.NEAREST)
    zoom.save(HERE / "ballroom_threshold_v03_sign_native_64c_exact4x.png")
    assert len(base.getcolors(65536)) <= 64
    print(f"ballroom_threshold_v03_sign_native_64c: {len(base.getcolors(65536))} colors")


def overview():
    canvas = Image.new("RGB", (1430, 835), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 18), "CHAPTER 4 / BALLROOM THRESHOLD / CLEANER v02 COMPARISON", 25)
    label(d, (27, 60), "Native 1x comparisons, no people baked in; design study only", 17, MINT)
    rows = [
        [("SELECTED OLD / 3669 COLORS", OLD),
         ("v01 / NOISIER 64C", HERE / "ballroom_threshold_v01_64c_1x.png"),
         ("v02 / CLEANER 64C", HERE / "ballroom_threshold_v02_64c_1x.png"),
         ("v03 / ICON CLEANUP", HERE / "ballroom_threshold_v03_sign_native_64c_1x.png")],
        [("CH2 / SELECTED CRAFT", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("CH4 LOBBY / DRAFT", LOBBY),
         ("v02 / CLEANER 48C", HERE / "ballroom_threshold_v02_48c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 149 + ri * 312
        for x, (title, path) in zip((28, 378, 728, 1078), row):
            label(d, (x, y - 31), title, 14, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(d, (28, 751), "Reception threshold, piano, side door, flowers, lavatory pictogram; temporary action remains narrative.", 16, MINT)
    label(d, (28, 787), "SOURCE-DERIVED UNSELECTED PROXIES. No canonical artwork, registry, story or game change.", 16, GOLD)
    canvas.save(HERE / "ballroom_v02_1x_ch2_ch5_comparison.png")


def full_four_x(revision, n):
    stem = ("ballroom_threshold_v03_sign_native_64c" if revision == "v03"
            else f"ballroom_threshold_{revision}_{n}c")
    canvas = Image.new("RGB", (1650, 1090), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 18), f"CH4 BALLROOM / {revision} {n}-COLOR SOURCE-DERIVED PROXY / EXACT 4x", 25)
    label(d, (26, 60), "Not native-grid hand art: inspect cluster clarity and reuse before final pixel redraw", 16, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 112))
    label(d, (1320, 112), "New 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 150))
    label(d, (1320, 387), "Old selected 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1320, 420))
    label(d, (1320, 669), "Zero baked NPCs", 15)
    label(d, (1320, 699), "2 storyboard nodes", 15)
    label(d, (1320, 729), "Pictogram only", 15)
    label(d, (1320, 759), "No huge floor void", 15)
    label(d, (28, 977), "314x206 RGB / 1256x824 exact nearest 4x / no blur from display scaling", 16, GOLD)
    label(d, (28, 1013), "Palette/sample reduction is a composition aid, not evidence of hand-authored native pixels.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    source_study()
    native_sign_cleanup()
    overview()
    full_four_x("v01", 64)
    full_four_x("v02", 64)
    full_four_x("v02", 48)
    full_four_x("v03", 64)


if __name__ == "__main__":
    main()
