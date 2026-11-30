#!/usr/bin/env python3
"""Byte-exact boiler retention inspection; original selected PNGs are immutable."""

import hashlib
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
SCENES = ROOT / "assets/selected/art/scenes/grand_bellevue"
CH2_A = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH2_B = ROOT / "assets/selected/art/scenes/biology_park/authorization_archive.png"
INPUTS = {
    "boiler_access": (
        SCENES / "boiler_access.png",
        "c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f",
    ),
    "boiler_room": (
        SCENES / "boiler_room.png",
        "c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c",
    ),
}
SIZE, EXACT4 = (314, 206), (1256, 824)
BG, WHITE, MINT, GOLD = (17, 32, 39), (236, 231, 219), (159, 206, 192), (221, 182, 123)


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(d, xy, value, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(xy, value, font=font, fill=color)


def check_selected():
    for name, (path, checksum) in INPUTS.items():
        assert hashlib.sha256(path.read_bytes()).hexdigest() == checksum, name
        im = rgb(path)
        assert im.size == SIZE and im.mode == "RGB"
        count = len(im.getcolors(65536))
        print(name, count, "original colors; unchanged SHA256", checksum)


def full_retain_review(name, notes):
    path, _ = INPUTS[name]
    im = rgb(path)
    sheet = Image.new("RGB", (1660, 1110), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (25, 16), f"CH4 / {name.replace('_', ' ').upper()} / ORIGINAL SELECTED", 25)
    label(d, (25, 57), "EXACT 4x nearest-neighbor from unmodified selected 314x206 pixels", 16, GOLD)
    sheet.paste(im.resize(EXACT4, Image.Resampling.NEAREST), (26, 113))
    label(d, (1305, 115), "ORIGINAL / 1x", 18, MINT)
    sheet.paste(im, (1305, 151))
    label(d, (1305, 421), "RETAIN-FIRST", 18, GOLD)
    y = 462
    for line in notes:
        label(d, (1305, y), line, 14)
        y += 31
    label(d, (26, 996), "No generated replacement. Preserve this selected master until explicitly approved polishing exists.", 16, MINT)
    label(d, (26, 1033), "Targeted actor/label/highlight cleanup is a new art candidate, never a silent rewrite.", 16, GOLD)
    sheet.save(HERE / f"{name}_retain_1x_exact4x_review.png")


def diagnostic_crop(im, bounds):
    section = im.crop(bounds)
    assert section.size == (78, 51)
    return section.resize((312, 204), Image.Resampling.NEAREST)


def overview():
    access = rgb(INPUTS["boiler_access"][0])
    room = rgb(INPUTS["boiler_room"][0])
    ch2_a, ch2_b = rgb(CH2_A), rgb(CH2_B)
    sheet = Image.new("RGB", (1430, 841), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (26, 18), "CHAPTER 4 / BOILER ACCESS + BOILER ROOM / RETENTION PROOF", 25)
    label(d, (26, 57), "Selected bytes only / no regeneration / color counts are diagnostic, not quality gates", 16, MINT)
    images = [("BOILER ACCESS / 95C", access), ("BOILER ROOM / 137C", room),
              ("CH2 / IRRIGATION", ch2_a), ("CH2 / AUTHORIZATION", ch2_b)]
    for x, (title, im) in zip((27, 377, 727, 1077), images):
        label(d, (x, 116), title, 14, GOLD)
        sheet.paste(im, (x, 144))
    crops = [
        ("ACCESS / PORTER 4x", access, (5, 62, 83, 113)),
        ("ACCESS / MACHINERY 4x", access, (205, 77, 283, 128)),
        ("ROOM / VALVE 4x", room, (4, 56, 82, 107)),
        ("ROOM / ENGINEER 4x", room, (235, 82, 313, 133)),
    ]
    for x, (title, im, box) in zip((27, 377, 727, 1077), crops):
        label(d, (x, 430), title, 14, GOLD)
        sheet.paste(diagnostic_crop(im, box), (x, 457))
    label(d, (27, 749), "RETAIN: structural pipe/boiler shapes are already readable and mostly Chapter 2-compatible", 16, MINT)
    label(d, (27, 783), "POLISH LATER: porter silhouette; gauge/door edges; engineer pose; excess micro-highlights", 16, GOLD)
    sheet.save(HERE / "boiler_pair_selected_1x_ch2_and_exact4x_diagnostics.png")


if __name__ == "__main__":
    check_selected()
    full_retain_review("boiler_access", ["2 story-node uses", "Chair/porter in both", "Polish person + Lot 31", "Preserve boiler geometry"])
    full_retain_review("boiler_room", ["5 story-node uses", "Engineer throughout", "Keep valve and gauge", "Reduce noisy glints"])
    overview()
