#!/usr/bin/env python3
"""Chapter 4 staff lavatory: one source-derived base, three native-grid prop states.

The lavatory architecture remains an ImageGen-derived nearest-sampled proxy;
only temporary boxes, ribbon, tag, lid and clipboard are painted at 314x206.
No person sprites are composited; these files are unselected review studies.
"""

from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SOURCE = HERE / "staff_lavatory_imagegen_source_v01.png"
OLD = ROOT / "assets/selected/art/scenes/grand_bellevue/staff_lavatory.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
ALLEY = HERE.parent / "pilot14/service_alley_v02_staff_visitors_native_64c_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (14, 31, 37), (233, 230, 219), (164, 205, 194), (224, 187, 127)

# Four box/ink tints, one pale label, one ribbon red and one porcelain accent:
# <= 63 colors on top of the shared 56-color architectural base.
CARD, TOP, SIDE, INK = (157, 117, 75), (196, 158, 111), (103, 75, 53), (65, 54, 45)
PAPER, RED, BONE = (241, 225, 190), (172, 49, 59), (228, 217, 198)

FONT = {
    "A": ("010", "101", "111", "101", "101"),
    "D": ("110", "101", "101", "101", "110"),
    "E": ("111", "100", "110", "100", "111"),
    "F": ("111", "100", "110", "100", "100"),
    "L": ("100", "100", "100", "100", "111"),
    "O": ("010", "101", "101", "101", "010"),
    "R": ("110", "101", "110", "101", "101"),
    "S": ("011", "100", "010", "001", "110"),
    "T": ("111", "010", "010", "010", "010"),
    "V": ("101", "101", "101", "101", "010"),
    "5": ("111", "100", "110", "001", "110"),
    "8": ("111", "101", "111", "101", "111"),
    " ": ("000", "000", "000", "000", "000"),
}


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, words, font=font, fill=color)


def lettering(draw, text, x, y, color=INK):
    for i, letter in enumerate(text):
        for yy, pixels in enumerate(FONT[letter]):
            for xx, bit in enumerate(pixels):
                if bit == "1":
                    draw.point((x + i * 4 + xx, y + yy), fill=color)


def save_pair(im, stem):
    assert im.size == SIZE and im.mode == "RGB"
    actual = len(im.getcolors(65536))
    assert actual <= 64, (stem, actual)
    im.save(HERE / f"{stem}_1x.png")
    zoom = im.resize(ZOOM, Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    assert ImageChops.difference(zoom, im.resize(ZOOM, Image.Resampling.NEAREST)).getbbox() is None
    print(f"{stem}: {actual} colors, 314x206 RGB, exact 4x")


def source_base():
    original = rgb(SOURCE)
    assert original.width > 1000 and original.height > 700
    im = original.resize(SIZE, Image.Resampling.NEAREST)
    im = im.quantize(colors=56, method=Image.Quantize.MEDIANCUT,
                     dither=Image.Dither.NONE).convert("RGB")
    save_pair(im, "staff_lavatory_v01_empty_56c")


def box(draw, x, y, w, h, label_text=None):
    """One coherent little carton, with four-pixel top/side and stamped seam."""
    d = 4
    draw.rectangle((x, y, x + w - 1, y + h - 1), fill=CARD, outline=INK, width=1)
    draw.polygon(((x, y), (x + d, y - d), (x + w + d - 1, y - d),
                  (x + w - 1, y)), fill=TOP)
    draw.line([(x, y), (x + d, y - d), (x + w + d - 1, y - d)], fill=INK)
    draw.polygon(((x + w, y), (x + w + d - 1, y - d),
                  (x + w + d - 1, y + h - d - 1), (x + w, y + h - 1)), fill=SIDE)
    draw.line([(x + w, y), (x + w, y + h - 1)], fill=INK)
    draw.line([(x + w // 2, y), (x + w // 2, y + 3)], fill=INK)
    if label_text:
        lettering(draw, label_text, x + max(2, (w - (len(label_text) * 4 - 1)) // 2),
                  y + 8, INK)


def side_boxes(draw):
    # The assistant has cleared boxes out of the main toilet's path.
    box(draw, 91, 152, 35, 27, "FAVORS")
    box(draw, 95, 129, 31, 23)
    box(draw, 209, 155, 35, 26, "FAVORS")
    box(draw, 204, 131, 34, 24)


def storage_state():
    im = rgb(HERE / "staff_lavatory_v01_empty_56c_1x.png")
    d = ImageDraw.Draw(im)
    # Place cards resting on the cistern. Assistant herself belongs to a sprite.
    d.rectangle((151, 79, 156, 83), fill=PAPER, outline=INK)
    d.rectangle((160, 80, 165, 83), fill=PAPER, outline=INK)
    box(d, 204, 155, 38, 26, "FAVORS")
    box(d, 199, 132, 39, 24)
    box(d, 205, 107, 34, 25, "FAVORS")
    box(d, 91, 151, 37, 27, "FAVORS")
    box(d, 95, 127, 32, 24)
    # Front wedding crates visually block the seat but preserve tank identity.
    box(d, 133, 152, 40, 27, "FAVORS")
    box(d, 138, 131, 36, 22)
    save_pair(im, "staff_lavatory_v02_storage_boxes_63c")


def sold_ribbon_state():
    im = rgb(HERE / "staff_lavatory_v01_empty_56c_1x.png")
    d = ImageDraw.Draw(im)
    side_boxes(d)
    # Native-pixel ribbon over CLOSED toilet lid; small tied tag to the right.
    d.line([(139, 118), (182, 118)], fill=RED, width=2)
    d.polygon(((164, 116), (168, 119), (164, 123), (160, 119)), fill=RED)
    d.line([(180, 119), (187, 122)], fill=RED, width=1)
    d.rectangle((181, 123, 208, 138), fill=PAPER, outline=INK, width=1)
    lettering(d, "LOT 58", 183, 125, INK)
    lettering(d, "SOLD", 185, 132, RED)
    save_pair(im, "staff_lavatory_v03_sold_tag_63c")


def permit_state():
    im = rgb(HERE / "staff_lavatory_v01_empty_56c_1x.png")
    d = ImageDraw.Draw(im)
    side_boxes(d)
    # Auction ribbon removed. Raised porcelain lid and seat with clipboard.
    d.ellipse((145, 98, 177, 120), fill=BONE, outline=INK, width=1)
    d.ellipse((141, 116, 181, 128), fill=INK, outline=BONE, width=2)
    d.rectangle((150, 116, 168, 132), fill=SIDE, outline=INK, width=1)
    d.rectangle((152, 119, 166, 130), fill=PAPER)
    d.rectangle((156, 115, 162, 118), fill=TOP, outline=INK)
    d.line([(155, 124), (163, 124)], fill=INK)
    d.line([(155, 127), (162, 127)], fill=INK)
    save_pair(im, "staff_lavatory_v04_permit_clipboard_63c")


def comparison():
    canvas = Image.new("RGB", (1430, 832), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 18), "CHAPTER 4 / STAFF LAVATORY / THREE STORY STATES", 25)
    label(d, (27, 59), "One fixed base; hand-painted native-grid temporary boxes, SOLD tag and clipboard", 16, MINT)
    rows = [
        [("SELECTED OLD / STORAGE", OLD),
         ("STORAGE / BOXES", HERE / "staff_lavatory_v02_storage_boxes_63c_1x.png"),
         ("MOVE BOXES / SOLD", HERE / "staff_lavatory_v03_sold_tag_63c_1x.png"),
         ("PERMIT / CLIPBOARD", HERE / "staff_lavatory_v04_permit_clipboard_63c_1x.png")],
        [("CH2 / SELECTED", CH2),
         ("CH5 B10 / APPROVED", CH5),
         ("ALLEY v02 / REVIEW", ALLEY),
         ("EMPTY / SOURCE BASE", HERE / "staff_lavatory_v01_empty_56c_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 150 + ri * 312
        for x, (title, path) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 30), title, 13, GOLD)
            im = rgb(path)
            assert im.size == SIZE
            canvas.paste(im, (x, y))
    label(d, (27, 748), "Story progression: toilet obscured -> boxes shifted / LOT 58 SOLD -> ribbon off / permit required", 16, MINT)
    label(d, (27, 783), "Assistant not baked into scene. All NEW versions are UNSELECTED design proxies.", 16, GOLD)
    canvas.save(HERE / "staff_lavatory_v04_three_state_1x_ch2_ch5_comparison.png")


def zoom_review(stem, story):
    canvas = Image.new("RGB", (1650, 1090), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 18), f"CH4 STAFF LAVATORY / {story} / EXACT 4x", 25)
    label(d, (26, 58), "Source-derived 56c room, plus local hand-pixel prop states; NOT finished native background art", 15, GOLD)
    canvas.paste(rgb(HERE / f"{stem}_exact4x.png"), (28, 111))
    label(d, (1320, 110), "New / 1x", 18, MINT)
    canvas.paste(rgb(HERE / f"{stem}_1x.png"), (1320, 150))
    label(d, (1320, 395), "Old / 1x", 18, MINT)
    canvas.paste(rgb(OLD), (1320, 433))
    label(d, (1320, 684), "Fixed geometry", 15)
    label(d, (1320, 714), "No baked assistant", 15)
    label(d, (1320, 744), "Native 1x props", 15)
    label(d, (1320, 774), "Three story nodes", 15)
    label(d, (28, 986), "Opaque RGB 314x206; exact nearest 1256x824; no antialias or dithering", 16, GOLD)
    label(d, (28, 1022), "No selected art, narrative, registry, runtime, merge or publication changes.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    source_base()
    storage_state()
    sold_ribbon_state()
    permit_state()
    comparison()
    zoom_review("staff_lavatory_v02_storage_boxes_63c", "STORAGE")
    zoom_review("staff_lavatory_v03_sold_tag_63c", "SOLD TAG")
    zoom_review("staff_lavatory_v04_permit_clipboard_63c", "PERMIT")


if __name__ == "__main__":
    main()
