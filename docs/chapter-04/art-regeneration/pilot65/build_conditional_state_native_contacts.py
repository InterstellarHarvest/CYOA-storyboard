#!/usr/bin/env python3
"""Chapter 4 Pilot 65: six state-registered 1× contact/legibility studies.

No scene redesign: strictly object-local RGB pixels inside existing action
regions, retaining source palette and exact 4×. This does not create final art.
"""

from __future__ import annotations

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
SIZE = (314, 206)
FOUR = (1256, 824)
SOURCES = [
    ("Restroom / contained workers", "pilot10/restroom_contained_v08_1x.png", "f4b586d438b11c07f30dc4f7121a7c8a1285727f816fa81b6923aaf74d9662a8", "restroom_contained_actor_contact_v01_1x.png", (46, 110, 110, 75)),
    ("Restroom / active jet", "pilot62/restroom_active_native_touch_v01_1x.png", "a5e56ba3026f4c8d8758ab009f8c312e7c1adc5019bcf81136c146be7a68ad46", "restroom_active_actor_contact_v01_1x.png", (70, 114, 88, 64)),
    ("Restroom / flooded basket", "pilot62/restroom_flood_native_touch_v01_1x.png", "e4b1aa8830f906b9605b48cf2119aa83f40f8c92027089ea8a6c40896794a092", "restroom_flood_basket_contact_v01_1x.png", (168, 133, 88, 70)),
    ("Restroom / four-cable crane", "pilot61/restroom_crane_four_cable_v09_1x.png", "28292765913f2d3f8fbf7cf4a74e1ecffbc1bb55a74074819d579779286418e7", "restroom_crane_anchor_contact_v01_1x.png", (260, 0, 54, 99)),
    ("Service Passage / porter & chair", "pilot62/passage_action_native_touch_v01_1x.png", "67c77316984f366774c316010bbf89f87e2c8c2e950cfc8373ee26e65d1877c0", "passage_porter_contact_v01_1x.png", (47, 73, 99, 95)),
    ("Public Corridor / flood placard", "pilot62/corridor_flood_native_touch_v01_1x.png", "f114c280c50b794fc922c03178332693bf297dbd1b0b1789ed59f89a0f2a99e5", "corridor_flood_placard_contact_v01_1x.png", (157, 151, 93, 53)),
]
CONTAINED_EMPTY = ("pilot06/restroom_empty_approved_layout_muted_v04_1x.png", "ed8508459669e3101fd1be0170a9acc875b3eb4a154a1825cf4acfc1fff6c66b")
PASSAGE_EMPTY = ("pilot62/passage_empty_native_touch_v01_1x.png", "39691a57e5d12dc4b2e5980c06b55754e77bc25232280593d7a7706e72350b8b")
PORTER_SPRITE = ("pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png", "e2a79d1ed3c403a66b7521a66496f6fcb6880e7fdf548ea4f0c19a1376d284db")


def open_source(rel: str, digest: str, rgba: bool = False) -> Image.Image:
    source = ART / rel
    assert sha256(source.read_bytes()).hexdigest() == digest, source
    with Image.open(source) as image:
        assert image.size == SIZE and image.mode == ("RGBA" if rgba else "RGB"), source
        return image.copy()


def palette_ink(image: Image.Image, target: tuple[int, int, int]) -> tuple[int, int, int]:
    palette = [rgb for _, rgb in image.getcolors(65536)]
    return min(palette, key=lambda c: sum((c[i] - target[i]) ** 2 for i in range(3)))


def segment(x0: int, y0: int, x1: int, y1: int) -> list[tuple[int, int]]:
    count = max(abs(x1 - x0), abs(y1 - y0))
    if count == 0:
        return [(x0, y0)]
    return list(dict.fromkeys((round(x0 + (x1-x0)*i/count), round(y0 + (y1-y0)*i/count)) for i in range(count+1)))


def workers(contained: Image.Image, empty: Image.Image) -> list[tuple[int, int, tuple[int, int, int]]]:
    """Only pre-existing actor pixels; no contour, sink or floor expansion."""
    ink = {
        "boot": palette_ink(contained, (68, 53, 42)),
        "mid": palette_ink(contained, (127, 111, 91)),
        "skin": palette_ink(contained, (185, 157, 128)),
    }
    strokes = [
        ("skin", [(68, 145), (74, 148), (76, 150), (78, 152)]),
        ("mid", [(68, 155), (78, 159), (83, 163)]),
        ("boot", [(61, 171), (70, 173), (77, 173), (87, 174)]),
        ("boot", [(109, 165), (114, 167), (123, 169)]),
        ("mid", [(65, 132), (70, 131), (73, 133)]),
    ]
    marks = []
    for name, path in strokes:
        for a, b in zip(path, path[1:]):
            for x, y in segment(*a, *b):
                # Outside the source actor delta (or inside the later jet ROI),
                # even a would-be draw position is deliberately not touched.
                if (x < 86 or y >= 159) and contained.getpixel((x, y)) != empty.getpixel((x, y)):
                    marks.append((x, y, ink[name]))
    return list(dict(((x, y), (x, y, color)) for x, y, color in marks).values())


def apply_marks(image: Image.Image, marks: list[tuple[int, int, tuple[int, int, int]]]) -> None:
    for x, y, rgb in marks:
        image.putpixel((x, y), rgb)


def flood_basket(image: Image.Image) -> None:
    d = ImageDraw.Draw(image)
    black = palette_ink(image, (66, 59, 50))
    reed = palette_ink(image, (157, 143, 100))
    foam = palette_ink(image, (192, 203, 181))
    calm = palette_ink(image, (117, 151, 150))
    # Foot-to-wicker contact and restrained under-basket wakes, not extra Eddie.
    d.line([(202, 180), (208, 180)], fill=black, width=1)
    d.line([(213, 179), (222, 179)], fill=black, width=1)
    d.line([(199, 188), (208, 188)], fill=reed, width=1)
    d.line([(218, 188), (228, 188)], fill=reed, width=1)
    d.line([(185, 193), (193, 194), (200, 194)], fill=foam, width=1)
    d.line([(228, 196), (237, 197), (243, 196)], fill=foam, width=1)
    d.line([(195, 199), (206, 200), (215, 199)], fill=calm, width=1)


def crane_anchors(image: Image.Image) -> None:
    d = ImageDraw.Draw(image)
    dark = palette_ink(image, (33, 54, 51))
    steel = palette_ink(image, (116, 141, 135))
    # Four existing cable termination points, no fifth cable or new stall.
    for x in (266, 279, 294, 305):
        d.point([(x - 1, 44), (x, 44)], fill=dark)
        d.point([(x, 45), (x + 1, 45)], fill=steel)
        d.point((x, 46), fill=dark)


def porter_contact(image: Image.Image, alpha: Image.Image) -> None:
    """Edits only original opaque registered actor pixels, never background."""
    dark = palette_ink(image, (63, 55, 50))
    brass = palette_ink(image, (159, 118, 60))
    cloth = palette_ink(image, (137, 133, 126))
    marks = []
    for a, b in [((90, 128), (98, 135)), ((94, 133), (102, 133)), ((99, 143), (101, 150))]:
        marks += [(x, y, dark) for x, y in segment(*a, *b)]
    for a, b in [((100, 154), (105, 156)), ((121, 155), (128, 157)), ((56, 153), (64, 154))]:
        marks += [(x, y, brass) for x, y in segment(*a, *b)]
    for a, b in [((63, 137), (70, 142)), ((78, 146), (84, 150))]:
        marks += [(x, y, cloth) for x, y in segment(*a, *b)]
    for x, y, rgb in marks:
        if alpha.getpixel((x, y)) == 255:
            image.putpixel((x, y), rgb)


def corridor_placard(image: Image.Image) -> None:
    d = ImageDraw.Draw(image)
    water = palette_ink(image, (100, 141, 138))
    cream = palette_ink(image, (168, 195, 184))
    deep = palette_ink(image, (43, 81, 78))
    # Along the existing floating wooden sign and waterline, no extra text.
    d.line([(183, 190), (194, 193), (203, 194)], fill=deep, width=1)
    d.line([(208, 194), (219, 195), (226, 192)], fill=deep, width=1)
    d.line([(175, 194), (180, 193), (186, 194)], fill=cream, width=1)
    d.line([(228, 194), (234, 194), (242, 193)], fill=cream, width=1)
    d.line([(184, 198), (195, 198), (203, 197)], fill=water, width=1)
    d.line([(214, 199), (225, 198), (236, 199)], fill=water, width=1)


def ensure_diff(before: Image.Image, after: Image.Image, box: tuple[int, int, int, int], label: str) -> tuple[int, tuple[int, ...]]:
    x0, y0, x1, y1 = box
    changes = [(x, y) for y in range(206) for x in range(314)
               if before.getpixel((x, y)) != after.getpixel((x, y))]
    assert 12 <= len(changes) <= 170, (label, len(changes))
    assert all(x0 <= x < x1 and y0 <= y < y1 for x, y in changes), (label, changes[:10])
    assert set(after.get_flattened_data()) <= set(before.get_flattened_data()), label
    return len(changes), ImageChops.difference(before, after).getbbox()


def font(size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", size)


def make_sheet(rows: list[tuple[str, Image.Image, Image.Image]], detail=False) -> Image.Image:
    if not detail:
        tw, th = 650, 243
        sheet = Image.new("RGB", (tw*3+24, th*2+18), (23, 29, 32))
        d = ImageDraw.Draw(sheet)
        for i, (label, old, new) in enumerate(rows):
            x, y = 10+(i%3)*tw, 10+(i//3)*th
            d.text((x, y), f"{i+1}. {label}", fill=(236, 237, 223), font=font(13))
            sheet.paste(old, (x, y+22))
            sheet.paste(new, (x+322, y+22))
            d.text((x, y+230), "SOURCE 1x", fill=(194, 197, 183), font=font(10))
            d.text((x+322, y+230), "P65 TOUCH 1x", fill=(211, 215, 182), font=font(10))
        return sheet
    tw, th = 1008, 462
    sheet = Image.new("RGB", (tw*2+12, th*3+8), (23, 29, 32))
    d = ImageDraw.Draw(sheet)
    for i, (label, old, new) in enumerate(rows):
        x, y = 9+(i%2)*tw, 8+(i//2)*th
        d.text((x, y), f"{i+1}. {label} / exact x4", fill=(238, 237, 220), font=font(17))
        sx, sy, w, h = SOURCES[i][4]
        bounds = (sx, sy, sx+w, sy+h)
        a = old.crop(bounds).resize((w*4, h*4), Image.Resampling.NEAREST)
        b = new.crop(bounds).resize((w*4, h*4), Image.Resampling.NEAREST)
        sheet.paste(a, (x, y+28))
        sheet.paste(b, (x+501, y+28))
        d.text((x, y+438), "SOURCE DETAIL x4", fill=(194, 197, 183), font=font(14))
        d.text((x+501, y+438), "P65 TOUCH x4", fill=(211, 215, 182), font=font(14))
    return sheet


def main() -> None:
    source = [open_source(row[1], row[2]) for row in SOURCES]
    empty = open_source(*CONTAINED_EMPTY)
    passage_empty = open_source(*PASSAGE_EMPTY)
    actor = open_source(*PORTER_SPRITE, rgba=True)
    alpha = actor.getchannel("A")
    assert alpha.getbbox() == (54, 84, 131, 160)
    assert set(alpha.get_flattened_data()) == {0, 255}

    workers_delta = workers(source[0], empty)
    output = [frame.copy() for frame in source]
    for i in (0, 1, 3):
        for x, y, rgb in workers_delta:
            assert source[i].getpixel((x, y)) == source[0].getpixel((x, y)), (i, x, y)
            output[i].putpixel((x, y), rgb)
    flood_basket(output[2])
    crane_anchors(output[3])
    porter_contact(output[4], alpha)
    corridor_placard(output[5])

    # The active-vs-contained difference is exactly the prior jet mask.
    # Crane-vs-contained may change ONLY inside the already approved rig box.
    assert ImageChops.difference(output[0], output[1]).tobytes() == ImageChops.difference(source[0], source[1]).tobytes()
    for y in range(206):
        for x in range(314):
            if x < 265 or y >= 94:
                assert (output[0].getpixel((x, y)) == output[3].getpixel((x, y))) == (source[0].getpixel((x, y)) == source[3].getpixel((x, y)))
    assert all(output[4].getpixel((x, y)) == passage_empty.getpixel((x, y))
               for y in range(206) for x in range(314) if alpha.getpixel((x, y)) == 0)
    box = [(55, 115, 142, 177), (55, 115, 142, 177), (175, 175, 251, 203),
           (55, 0, 314, 177), (54, 84, 131, 160), (170, 185, 246, 203)]

    rows = []
    for i, (_, _, _, filename, _) in enumerate(SOURCES):
        n, bbox = ensure_diff(source[i], output[i], box[i], filename)
        print(f"{filename}: {n} px; bbox={bbox}; colors={len(output[i].getcolors(65536))}")
        output[i].save(HERE / filename, optimize=True)
        zoom = output[i].resize(FOUR, Image.Resampling.NEAREST)
        zoom.save(HERE / filename.replace("_1x", "_exact4x"), optimize=True)
        assert zoom.resize(SIZE, Image.Resampling.NEAREST).tobytes() == output[i].tobytes()
        rows.append((SOURCES[i][0], source[i], output[i]))
    make_sheet(rows).save(HERE / "pilot65_six_conditional_1x_source_vs_native_review.png")
    make_sheet(rows, detail=True).save(HERE / "pilot65_six_conditional_exact4x_contact_review.png")


if __name__ == "__main__":
    main()
