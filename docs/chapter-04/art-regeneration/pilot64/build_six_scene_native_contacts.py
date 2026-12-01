#!/usr/bin/env python3
"""Source-locked 1× prop/contact touch studies for Chapter 4 Pilot 64.

This is an intentionally tiny native-grid finishing probe, not a claim to have
re-authored the generated source images or to have completed production art.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


ROOT = Path(__file__).resolve().parents[4]
OUT = Path(__file__).resolve().parent

SCENES = [
    (
        "Lobby / podium joinery",
        "pilot25/lobby_approved_layout_native_detail_v02_1x.png",
        "ad57dd2964e896731447a11665c4b6dce740f9e9b4db0e7b29542951959d5b72",
        "lobby_podium_contact_v01_1x.png",
        (0, 87, 100, 96),
    ),
    (
        "Ballroom / piano platform",
        "pilot38/ballroom_depth_v05_64c_1x.png",
        "d51d79df8befb68a0a1a4827f961debeb265239c7a6a6596d3ce0ddbba82702e",
        "ballroom_piano_contact_v01_1x.png",
        (53, 78, 120, 90),
    ),
    (
        "Service Alley / pneumatic coupling",
        "pilot44/service_alley_pneumatic_v05_40c_sign_1x.png",
        "4cd66c4aae198d836998e8df49b4def5135675d2e53991226abf4b820a45bfb3",
        "service_alley_tube_contact_v01_1x.png",
        (94, 18, 115, 77),
    ),
    (
        "Upper Salvage / stall suspension",
        "pilot47/upper_salvage_quiet_v03_40c_1x.png",
        "f68a1dbdd4d47d7cd456abfd19d40153256e0880ddbfac0666e2fc4494f5d9fa",
        "upper_salvage_stall_contact_v01_1x.png",
        (114, 0, 105, 128),
    ),
    (
        "Bridal Dressing / rolling rack",
        "pilot48/bridal_dressing_quiet_v02_40c_1x.png",
        "e07922d28940ac385bd0bc4db6ece905f3540bb2bfdea77da2d222a66d50c1cd",
        "bridal_dressing_rack_contact_v01_1x.png",
        (61, 55, 130, 125),
    ),
    (
        "Service Stairs / piano trolley",
        "pilot53/service_stairs_material_v04_48c_1x.png",
        "b4418747e5fb5ab1a67fb0cac334aa04958114e4b347a9cdbb37a4496d94b513",
        "service_stairs_trolley_contact_v01_1x.png",
        (147, 75, 144, 105),
    ),
]


def shade(image: Image.Image, sample: tuple[int, int, int]) -> tuple[int, int, int]:
    colors = image.getcolors(314 * 206)
    assert colors is not None
    palette = [rgb for _, rgb in colors]
    return min(palette, key=lambda rgb: sum((rgb[i] - sample[i]) ** 2 for i in range(3)))


def line(draw: ImageDraw.ImageDraw, pts: list[tuple[int, int]], ink: tuple[int, int, int]) -> None:
    draw.line(pts, fill=ink, width=1, joint="curve")


def touch(name: str, image: Image.Image) -> None:
    d = ImageDraw.Draw(image)
    dark = shade(image, (45, 46, 41))
    gold = shade(image, (183, 139, 78))
    light = shade(image, (226, 194, 134))
    mid = shade(image, (94, 96, 82))

    if name.startswith("Lobby"):
        # Tighten the existing front-to-side cabinet junction and low brass toe.
        line(d, [(32, 133), (32, 141), (31, 145)], dark)
        line(d, [(32, 151), (32, 158), (34, 162)], dark)
        line(d, [(36, 164), (48, 164)], gold)
        line(d, [(50, 164), (65, 164)], light)
        line(d, [(40, 168), (59, 168)], dark)
        d.point([(39, 165), (61, 165), (70, 160), (70, 161)], fill=gold)
        d.point([(35, 140), (35, 152), (37, 162)], fill=light)

    elif name.startswith("Ballroom"):
        # Platform front lip, footfall shadow and a readable caster/contact cue.
        line(d, [(74, 147), (83, 147)], dark)
        line(d, [(90, 147), (108, 147)], gold)
        line(d, [(109, 148), (119, 148)], light)
        line(d, [(74, 151), (89, 151)], dark)
        line(d, [(95, 151), (117, 151)], dark)
        d.point([(83, 145), (84, 145), (109, 145), (110, 145)], fill=light)

    elif name.startswith("Service Alley"):
        # Existing overhead pneumatic pipe: muted clamp seats and end coupling.
        line(d, [(129, 36), (129, 42)], gold)
        line(d, [(131, 34), (131, 38)], dark)
        line(d, [(157, 36), (157, 42)], dark)
        line(d, [(159, 36), (159, 41)], gold)
        line(d, [(144, 44), (154, 44)], dark)
        d.point([(128, 38), (130, 39), (158, 38), (160, 40)], fill=light)

    elif name.startswith("Upper Salvage"):
        # Respect exactly TWO suspension cables and the EMPTY stall interior.
        # Only improve established chain-hook eyes; door/ground stay unchanged.
        d.point([(147, 56), (148, 56), (180, 56), (181, 56)], fill=dark)
        d.point([(147, 57), (180, 57)], fill=light)
        d.point([(146, 58), (148, 58), (179, 58), (181, 58)], fill=gold)
        d.point([(146, 60), (148, 60), (179, 60), (181, 60)], fill=dark)
        d.point([(149, 55), (178, 55), (144, 62), (183, 62)], fill=light)
        d.point([(145, 62), (182, 62), (150, 53), (177, 53)], fill=dark)

    elif name.startswith("Bridal Dressing"):
        # The same gown: a few hem-shadow pixels and rack caster/axle accents.
        line(d, [(87, 170), (100, 171)], mid)
        line(d, [(145, 164), (155, 169)], mid)
        line(d, [(81, 175), (85, 175)], dark)
        d.point([(82, 174), (83, 174), (83, 176)], fill=light)
        line(d, [(159, 171), (163, 171)], dark)
        d.point([(160, 170), (161, 170), (161, 172)], fill=light)
        line(d, [(82, 179), (88, 179)], dark)
        line(d, [(158, 176), (164, 176)], dark)

    elif name.startswith("Service Stairs"):
        # Existing piano dolly wheel hubs and axle; actor and floor static.
        line(d, [(195, 125), (201, 125)], gold)
        line(d, [(216, 126), (229, 126)], gold)
        d.point([(198, 130), (199, 130), (222, 132), (223, 132)], fill=light)
        line(d, [(196, 132), (200, 132)], dark)
        line(d, [(220, 135), (227, 135)], dark)
    else:
        raise AssertionError(name)


def font(px: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", px)


def contact_sheet(rows: list[tuple[str, Image.Image, Image.Image]], *, crop: bool) -> Image.Image:
    if not crop:
        tile_w, tile_h = 648, 242
        sheet = Image.new("RGB", (tile_w * 3 + 24, tile_h * 2 + 18), (24, 29, 32))
        d = ImageDraw.Draw(sheet)
        for ix, (name, old, new) in enumerate(rows):
            x, y = (ix % 3) * tile_w + 12, (ix // 3) * tile_h + 8
            d.text((x, y), f"{ix+1}. {name}", fill=(235, 239, 225), font=font(13))
            sheet.paste(old, (x, y + 22))
            sheet.paste(new, (x + 320, y + 22))
            d.text((x, y + 229), "SOURCE 1x", fill=(197, 200, 185), font=font(10))
            d.text((x + 320, y + 229), "P64 TOUCH 1x", fill=(209, 217, 177), font=font(10))
        return sheet

    tile_w, tile_h = 1162, 582
    sheet = Image.new("RGB", (tile_w * 2 + 18, tile_h * 3 + 12), (24, 29, 32))
    d = ImageDraw.Draw(sheet)
    for ix, (name, old, new) in enumerate(rows):
        x, y = (ix % 2) * tile_w + 10, (ix // 2) * tile_h + 6
        d.text((x, y), f"{ix+1}. {name} | exact nearest x4", fill=(236, 239, 224), font=font(18))
        left, top, w, h = SCENES[ix][4]
        region = (left, top, left + w, top + h)
        old_crop = old.crop(region).resize((4 * w, 4 * h), Image.Resampling.NEAREST)
        new_crop = new.crop(region).resize((4 * w, 4 * h), Image.Resampling.NEAREST)
        sheet.paste(old_crop, (x, y + 32))
        sheet.paste(new_crop, (x + 575, y + 32))
        d.text((x, y + 554), "SOURCE DETAIL x4", fill=(197, 200, 185), font=font(15))
        d.text((x + 575, y + 554), "P64 NATIVE TOUCH x4", fill=(209, 217, 177), font=font(15))
    return sheet


def main() -> None:
    rows = []
    for name, src_rel, sha256, out_name, _ in SCENES:
        src = ROOT / "docs/chapter-04/art-regeneration" / src_rel
        assert hashlib.sha256(src.read_bytes()).hexdigest() == sha256, src
        with Image.open(src) as raw:
            assert raw.size == (314, 206) and raw.mode == "RGB", src
            old = raw.copy()
        edited = old.copy()
        touch(name, edited)
        before, after = set(old.get_flattened_data()), set(edited.get_flattened_data())
        assert after <= before, f"Added new palette colors in {name}: {after - before}"
        diff = ImageChops.difference(old, edited)
        changed = sum(1 for x in diff.get_flattened_data() if x != (0, 0, 0))
        assert 15 <= changed <= 160, (name, changed)
        print(f"{name}: {changed} changed pixels; bbox={diff.getbbox()}; palette={len(before)}")
        edited.save(OUT / out_name, optimize=True)
        scaled = edited.resize((1256, 824), Image.Resampling.NEAREST)
        scaled.save(OUT / out_name.replace("_1x", "_exact4x"), optimize=True)
        assert scaled.resize((314, 206), Image.Resampling.NEAREST).tobytes() == edited.tobytes()
        rows.append((name, old, edited))

    contact_sheet(rows, crop=False).save(OUT / "pilot64_six_image_1x_source_vs_native_review.png")
    contact_sheet(rows, crop=True).save(OUT / "pilot64_six_image_exact4x_prop_detail_review.png")


if __name__ == "__main__":
    main()
