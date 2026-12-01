#!/usr/bin/env python3
"""Register six *unselected* transparent action studies on approved CH4 plates.

The source foregrounds are ImageGen cutouts, not native-drawn final sprites.
An explicitly binary alpha layer and source-plate palette are enforced.  The
approved backgrounds are never edited outside that exact alpha mask.
"""

from hashlib import sha256
from pathlib import Path
import sys

from PIL import Image, ImageDraw, ImageFont

from importlib.machinery import SourceFileLoader


HERE = Path(__file__).resolve().parent
ART = HERE.parent
SIZE = (314, 206)
FOUR = (1256, 824)
sys.dont_write_bytecode = True

previous = SourceFileLoader(
    "pilot67_concepts", str(ART / "pilot67/build_six_conditional_action_concepts.py")
).load_module()

SOURCES = [
    ("service_alley_sofa_transparent_source_v01.png", "61912121e54ce47fe214caee94ba86606fb3cb42435ee5040836f2fa03639679", (69, 111, 217, 83)),
    ("service_alley_truck_transparent_source_v01.png", "a3fca17343231a198759c49ea3083fed757939580409248cf8cbf40468e110e8", (56, 84, 228, 107)),
    ("loading_lane_workers_transparent_source_v01.png", "c511ca10614a3ba7aad1a4dd0dbee60b782f0b7ba6b95928dfb092bc80ef4947", None),
    ("loading_dock_cake_transparent_source_v01.png", "7138c7ec6744f34e733f82e3163b60552008782dffb31aaeff01f514eb65c622", (95, 102, 99, 72)),
    ("ballroom_organizer_florist_transparent_source_v01.png", "ff07df0f1c377b192f9904b8c154f0c552b54c3958fc6cd7947374d9d427da20", (110, 120, 124, 78)),
    ("upper_salvage_clerk_transparent_source_v01.png", "edbe882606ca30314c2c9b016cdadb3f4ddccb92ebdd1fe78a86f5fbf6a0b4f3", (196, 108, 38, 77)),
]


def source_rgba(path, expected_hash):
    assert sha256(path.read_bytes()).hexdigest() == expected_hash, path
    with Image.open(path) as image:
        assert image.mode == "RGBA", path
        return image.copy()


def extract_part(image, bounding_x=None):
    """Clip only truly opaque actor pixels; generated faint halos are dropped."""
    if bounding_x is not None:
        image = image.crop((bounding_x[0], 0, bounding_x[1], image.height))
    alpha = image.getchannel("A").point(lambda a: 255 if a >= 192 else 0)
    bbox = alpha.getbbox()
    assert bbox
    cropped = image.crop(bbox)
    alpha = alpha.crop(bbox)
    cropped.putalpha(alpha)
    return cropped


def put_part(canvas, source, box):
    x, y, w, h = box
    assert 0 <= x < 314 and 0 <= y < 206 and x + w <= 314 and y + h <= 206
    scaled = source.resize((w, h), Image.Resampling.NEAREST)
    canvas.alpha_composite(scaled, (x, y))


def registration(source, pos, idx):
    # Placing the two workers independently avoids scaling their shared gap
    # into the original staircase and keeps the existing truck and steps.
    overlay = Image.new("RGBA", SIZE)
    if idx == 2:
        put_part(overlay, extract_part(source, (0, 720)), (78, 131, 37, 57))
        put_part(overlay, extract_part(source, (720, source.width)), (181, 134, 42, 55))
    else:
        put_part(overlay, extract_part(source), pos)
    return overlay


def map_to_base_palette(sprite, base):
    palette = sorted(rgb for count, rgb in base.getcolors(65536))
    assert len(palette) <= 64
    lut = {}
    rgb = sprite.convert("RGB")
    for pixel in set(rgb.get_flattened_data()):
        lut[pixel] = min(
            palette,
            key=lambda color: sum((color[k] - pixel[k]) ** 2 for k in range(3)),
        )
    out = Image.new("RGBA", SIZE)
    out.putdata([
        (*lut[pixel], opacity) if opacity else (0, 0, 0, 0)
        for pixel, opacity in zip(rgb.get_flattened_data(), sprite.getchannel("A").get_flattened_data())
    ])
    return out


def build():
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 12)
    overview = Image.new("RGB", (1966, 505), (13, 26, 32))
    draw = ImageDraw.Draw(overview)
    detail = Image.new("RGB", (2280, 1590), (13, 26, 32))
    dd = ImageDraw.Draw(detail)

    for i, ((title, plate, plate_hash, _, _, stem, _, crop), (filename, digest, pos)) in enumerate(zip(previous.STUDIES, SOURCES)):
        base = previous.load(ART / plate, plate_hash, SIZE)
        source = source_rgba(HERE / filename, digest)
        actor = map_to_base_palette(registration(source, pos, i), base)
        alpha = actor.getchannel("A")
        assert alpha.getextrema()[1] == 255
        assert set(alpha.get_flattened_data()) <= {0, 255}
        composed = Image.composite(actor.convert("RGB"), base, alpha)
        assert set(composed.get_flattened_data()) <= set(base.get_flattened_data())
        assert composed.mode == "RGB" and composed.size == SIZE
        assert any(composed.getpixel((x,y)) != base.getpixel((x,y)) for y in range(206) for x in range(314))
        for y in range(206):
            for x in range(314):
                if alpha.getpixel((x, y)) == 0:
                    assert composed.getpixel((x, y)) == base.getpixel((x, y))

        actor.save(HERE / f"{stem}_isolated_v03_rgba.png", optimize=True)
        composed.save(HERE / f"{stem}_isolated_v03_1x.png", optimize=True)
        exact4x = composed.resize(FOUR, Image.Resampling.NEAREST)
        exact4x.save(HERE / f"{stem}_isolated_v03_exact4x.png", optimize=True)
        assert exact4x.resize(SIZE, Image.Resampling.NEAREST).tobytes() == composed.tobytes()

        ox, oy = (8 + (i % 3) * 652, 8 + (i // 3) * 250)
        draw.text((ox, oy), f"{i+1}. {title}", font=font, fill=(235, 228, 206))
        overview.paste(base, (ox, oy + 21))
        overview.paste(composed, (ox + 326, oy + 21))
        draw.text((ox, oy + 231), "APPROVED EMPTY", font=font, fill=(211, 214, 205))
        draw.text((ox + 326, oy + 231), "ISOLATED TRANSPARENT V03", font=font, fill=(236, 218, 165))

        dx, dy = 8 + (i % 2) * 1138, 9 + (i // 2) * 526
        dd.text((dx, dy), title + " / exact native 4x", font=font, fill=(235, 228, 206))
        cx, cy, cw, ch = crop
        a = base.crop((cx, cy, cx+cw, cy+ch)).resize((cw*4, ch*4), Image.Resampling.NEAREST)
        b = composed.crop((cx, cy, cx+cw, cy+ch)).resize((cw*4, ch*4), Image.Resampling.NEAREST)
        detail.paste(a, (dx, dy+25))
        detail.paste(b, (dx+570, dy+25))
        dd.text((dx, dy+485), "APPROVED EMPTY", font=font, fill=(211, 214, 205))
        dd.text((dx+570, dy+485), "TRANSPARENT CUTOUT V03", font=font, fill=(236, 218, 165))
        print(f"{stem}: {len(composed.getcolors(65536))} base colors, {sum(1 for a in alpha.get_flattened_data() if a)} actor pixels, native & nearest 4x checked")

    overview.save(HERE / "pilot68_six_isolated_1x_review.png", optimize=True)
    detail.save(HERE / "pilot68_six_isolated_exact4x_review.png", optimize=True)


if __name__ == "__main__":
    build()
