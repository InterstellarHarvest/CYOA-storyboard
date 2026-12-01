#!/usr/bin/env python3
"""Pilot 66: registered single-Eddie flood scale/basket readability fix.

Source-derived review study. Preserve the P65 flood outside one limited ROI,
the shared approved room, the kneeling plumber and the existing waterline.
"""

from hashlib import sha256
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
SIZE = (314, 206)
FOUR = (1256, 824)
LOCKS = {
    "prior": ("pilot65/restroom_flood_basket_contact_v01_1x.png", "0196d24e5af8f24bc7537a8389a3537982976679f94eacc43b6252a864957ab7"),
    "sprite": ("pilot08/restroom_eddie_basket_registered_overlay_v06_1x.png", "84c00e0365d3d0949e37c0114a4f634fab1ac4d1f4fe6909c6b4f0bb6d99fe00"),
    "base": ("pilot06/restroom_empty_approved_layout_muted_v04_1x.png", "ed8508459669e3101fd1be0170a9acc875b3eb4a154a1825cf4acfc1fff6c66b"),
    "plumber": ("pilot10/restroom_plumber_isolated_v08_1x.png", "6ea4aa4547182bff30f9c0f56ad8e517e5e16762fc1e88c2184ec57e0dd27a83"),
    "jet": ("pilot09/restroom_native_wall_jet_overlay_v07_1x.png", "6347b466a4f6046f26cdb0ca0d7127a44760cdf605e380c630a81dc55c7ae0a8"),
    "flood": ("pilot08/restroom_flood_floor_registered_overlay_v06_1x.png", "b64b69335d4fe6977826eb16406179a458452900b8d8ec65c45ae0d7ced877cf"),
    "wake": ("pilot09/restroom_native_basket_wake_overlay_v07_1x.png", "3e44874515dd3d835c4d958106cb4154be9eb3b4bec8f11ac35b519fbe66e181"),
}
ROI = (177, 128, 249, 204)
SCALE = 1.22


def load(key: str) -> Image.Image:
    path, digest = LOCKS[key]
    source = ART / path
    assert sha256(source.read_bytes()).hexdigest() == digest, source
    with Image.open(source) as raw:
        assert raw.size == SIZE
        assert raw.mode == ("RGB" if key in ("prior", "base") else "RGBA")
        return raw.copy()


def nearest(available: set[tuple[int, int, int]], target: tuple[int, int, int]) -> tuple[int, int, int]:
    return min(available, key=lambda rgb: sum((rgb[i] - target[i])**2 for i in range(3)))


def build() -> None:
    src = {key: load(key) for key in LOCKS}
    old = src["prior"]
    colors = set(old.get_flattened_data())
    # Recover precisely the original flooded floor *underneath* the old
    # temporary character/basket, using the historical registered layers.
    clean = src["base"].convert("RGBA")
    for key in ("jet", "plumber", "flood", "wake"):
        layer = src[key]
        assert set(layer.getchannel("A").get_flattened_data()) <= {0, 255}
        clean = Image.alpha_composite(clean, layer)
    clean = clean.convert("RGB")
    prior = old.copy()
    prior.paste(clean.crop(ROI), ROI[:2])

    source_layer = src["sprite"]
    a = source_layer.getchannel("A")
    assert set(a.get_flattened_data()) == {0, 255}
    before_bbox = a.getbbox()
    assert before_bbox == (187, 142, 236, 196)
    cut = source_layer.crop(before_bbox)
    w, h = cut.size
    enlarged = cut.resize((round(w * SCALE), round(h * SCALE)), Image.Resampling.NEAREST)
    # Preserve the established bottom waterline; align the widened basket
    # center over the old float without shifting the plumber or exits.
    new_x, new_y = (212 - enlarged.width // 2), (196 - enlarged.height)
    expanded = Image.new("RGBA", SIZE)
    expanded.paste(enlarged, (new_x, new_y))
    expanded.putalpha(Image.new("L", SIZE))
    alpha = Image.new("L", SIZE)
    alpha.paste(enlarged.getchannel("A"), (new_x, new_y))
    expanded.putalpha(alpha)
    out = Image.alpha_composite(prior.convert("RGBA"), expanded).convert("RGB")

    # Source-locked muted material colors: assert no bright palette additions.
    dark = nearest(colors, (73, 65, 53))
    wicker = nearest(colors, (113, 108, 79))
    light = nearest(colors, (167, 148, 103))
    foam = nearest(colors, (197, 207, 184))
    d = ImageDraw.Draw(out)
    # Side wall of the existing basket: rounded prow/stern and curved low hull.
    # These are connected material clusters, not another wooden placard.
    d.line([(183, 181), (186, 190), (195, 198), (228, 199), (237, 195), (242, 188)], fill=dark, width=1)
    d.line([(188, 188), (194, 193), (204, 196), (226, 196), (234, 192)], fill=wicker, width=2)
    d.line([(196, 184), (207, 185), (222, 184), (232, 186)], fill=light, width=1)
    for x in (193, 200, 207, 214, 221, 228, 235):
        d.line([(x, 188), (x + 2, 193)], fill=dark, width=1)
    d.line([(182, 199), (192, 201), (199, 201)], fill=foam, width=1)
    d.line([(233, 201), (242, 200), (247, 199)], fill=foam, width=1)

    # All repairs remain inside the historical conditional actor/basket box.
    changes = [(x, y) for y in range(206) for x in range(314)
               if old.getpixel((x, y)) != out.getpixel((x, y))]
    assert changes and all(ROI[0] <= x < ROI[2] and ROI[1] <= y < ROI[3] for x, y in changes)
    assert len(set(out.get_flattened_data())) <= 64
    assert set(out.get_flattened_data()) <= colors, set(out.get_flattened_data()) - colors
    bbox = ImageChops.difference(old, out).getbbox()
    assert out.size == SIZE and out.mode == "RGB"
    print(f"Eddie+basket alpha {before_bbox} -> {alpha.getbbox()}, changed pixels {len(changes)}, bbox {bbox}, palette {len(colors)}")
    out.save(HERE / "restroom_flood_eddie_basket_scale_v02_1x.png", optimize=True)
    zoom = out.resize(FOUR, Image.Resampling.NEAREST)
    zoom.save(HERE / "restroom_flood_eddie_basket_scale_v02_exact4x.png", optimize=True)
    assert zoom.resize(SIZE, Image.Resampling.NEAREST).tobytes() == out.tobytes()

    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf", 17)
    overview = Image.new("RGB", (980, 253), (22, 30, 34))
    labels = [("P65 FLOOD — TOO SMALL", old), ("P66 22% SCALE + BASKET", out)]
    for i, (label, im) in enumerate(labels):
        x = 10 + i*325
        ImageDraw.Draw(overview).text((x, 9), label, font=font, fill=(230, 226, 203))
        overview.paste(im, (x, 36))
    # Source standing-worker reference guards against over-enlargement.
    standing = ART / "pilot10/restroom_contained_v08_1x.png"
    with Image.open(standing) as im:
        overview.paste(im.convert("RGB"), (660, 36))
    ImageDraw.Draw(overview).text((660, 9), "P10 STANDING EDDIE SCALE", font=font, fill=(230, 226, 203))
    overview.save(HERE / "restroom_flood_eddie_scale_v02_1x_comparison.png")

    region = (171, 121, 253, 204)
    detail = Image.new("RGB", (694, 394), (22, 30, 34))
    d = ImageDraw.Draw(detail)
    for i, (label, im) in enumerate(labels):
        x = 6+i*343
        d.text((x, 4), label, font=font, fill=(230, 226, 203))
        crop = im.crop(region).resize((328, 332), Image.Resampling.NEAREST)
        detail.paste(crop, (x, 31))
    d.text((9, 368), "SOURCE 1x / EXACT NEAREST x4 / UNSELECTED", font=font, fill=(207, 216, 189))
    detail.save(HERE / "restroom_flood_eddie_scale_v02_exact4x_detail_review.png")


if __name__ == "__main__":
    build()
