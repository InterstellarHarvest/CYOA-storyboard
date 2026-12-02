#!/usr/bin/env python3
"""Native-grid finish test of the approved-scale porter/chair conditional action.

Source-origin pixels remain from pilot04. The new foreground has direct 1x
cluster painting and a registered contact shadow; no canonical assets touched.
"""

import importlib.util
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
P4 = HERE.parent / "pilot04"
BASE_SOURCE = P4 / "service_passage_empty_v04_1x.png"
ACTOR_SOURCE = P4 / "porter_chair_overlay_registered_v04_1x.png"
CH2 = ROOT / "assets/selected/art/scenes/biology_park/lower_irrigation.png"
CH5 = HERE.parent / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"
SIZE, ZOOM = (314, 206), (1256, 824)
BG, WHITE, GOLD, MINT = (16, 34, 42), (238, 231, 219), (218, 179, 122), (155, 202, 190)


def load_grading():
    spec = importlib.util.spec_from_file_location("lobby_grid", HERE / "paint_lobby_native.py")
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.muted_color


def rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(draw, xy, text, size=16, color=WHITE):
    f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    draw.text(xy, text, font=f, fill=color)


def compose():
    grade = load_grading()
    empty_old = rgb(BASE_SOURCE)
    with Image.open(ACTOR_SOURCE) as file:
        actor_old = file.convert("RGBA")
    assert empty_old.size == actor_old.size == SIZE
    original_alpha = actor_old.getchannel("A")
    assert set(original_alpha.get_flattened_data()) <= {0, 255}
    assert original_alpha.getbbox() == (54, 84, 131, 156)

    colors = set(empty_old.get_flattened_data())
    colors.update(rgb for (rgb, a) in ((p[:3], p[3]) for p in actor_old.get_flattened_data()) if a)
    mapping = {old: grade(old) for old in colors}
    # Same deterministic material palette is applied to both state views.
    empty = Image.new("RGB", SIZE)
    empty.putdata([mapping[x] for x in empty_old.get_flattened_data()])
    out_pixels = []
    for p in actor_old.get_flattened_data():
        if p[3] == 255:
            out_pixels.append((*mapping[p[:3]], 255))
        else:
            out_pixels.append((0, 0, 0, 0))
    actor = Image.new("RGBA", SIZE)
    actor.putdata(out_pixels)
    original_graded_actor = actor.copy()
    palette = set(mapping.values())

    def pick(target):
        return min(palette, key=lambda c: sum((c[i] - target[i])**2 for i in range(3)))

    black = pick((32, 38, 39))
    suit_dark = pick((63, 67, 63))
    suit_mid = pick((112, 107, 95))
    suit_hl = pick((146, 133, 109))
    skin_hl = pick((209, 172, 127))
    skin_mid = pick((160, 123, 89))
    maroon = pick((124, 44, 49))
    maroon_dark = pick((83, 33, 42))
    brass = pick((184, 135, 58))
    brass_hl = pick((218, 177, 99))

    # Work on full pixel grid, but restore exactly the original silhouette
    # after painting so anatomy/door size remain at the approved scale.
    d = ImageDraw.Draw(actor)
    # Cap brim, forehead and cheek. Stronger 1x separation of cap from face.
    d.line((86, 87, 95, 87), fill=(*black, 255), width=1)
    d.line((87, 85, 92, 85), fill=(*suit_hl, 255), width=1)
    d.rectangle((95, 92, 97, 96), fill=(*skin_mid, 255))
    d.point((96, 92), fill=(*skin_hl, 255))
    d.line((93, 98, 94, 100), fill=(*black, 255), width=1)
    # Collar, shoulder and sleeve: 2–5-pixel contiguous folds instead of
    # random tonally unrelated specks.
    d.line((81, 101, 89, 104), fill=(*suit_dark, 255), width=2)
    d.line((78, 104, 75, 113), fill=(*suit_hl, 255), width=2)
    d.line((83, 106, 86, 117), fill=(*suit_mid, 255), width=2)
    d.line((88, 111, 95, 121), fill=(*suit_dark, 255), width=2)
    d.line((95, 121, 102, 124), fill=(*suit_mid, 255), width=2)
    d.rectangle((102, 121, 105, 124), fill=(*skin_mid, 255))
    d.line((104, 121, 107, 121), fill=(*skin_hl, 255), width=1)
    # Trouser seams/heel read as two legs with feet on the shared floor.
    d.line((76, 125, 71, 142), fill=(*suit_dark, 255), width=2)
    d.line((71, 143, 61, 150), fill=(*suit_hl, 255), width=1)
    d.line((85, 126, 84, 145), fill=(*suit_hl, 255), width=1)
    d.line((85, 145, 92, 152), fill=(*suit_dark, 255), width=2)
    d.line((56, 152, 66, 152), fill=(*black, 255), width=2)
    d.line((88, 153, 96, 153), fill=(*black, 255), width=2)
    # Chair upholstery: broad nested clusters plus crisp gold frame and
    # a proper cast lip, not isolated bright palette noise.
    d.line((111, 117, 124, 119), fill=(*maroon_dark, 255), width=2)
    d.line((108, 122, 112, 126), fill=(*maroon, 255), width=2)
    d.line((116, 125, 125, 125), fill=(*maroon, 255), width=2)
    d.rectangle((116, 130, 124, 132), fill=(*maroon_dark, 255))
    d.line((107, 137, 127, 137), fill=(*brass, 255), width=1)
    d.line((108, 140, 128, 140), fill=(*brass_hl, 255), width=1)
    d.line((106, 144, 129, 144), fill=(*black, 255), width=1)
    # Dolly axle and wheel hubs are short connected mechanical clusters.
    for cx in (104, 125):
        d.rectangle((cx-2, 148, cx+2, 150), fill=(*black, 255))
        d.rectangle((cx-1, 148, cx, 149), fill=(*brass, 255))

    actor.putalpha(original_alpha)
    changed_actor_pixels = sum(
        x != y for x, y in zip(original_graded_actor.get_flattened_data(), actor.get_flattened_data())
    )
    assert changed_actor_pixels > 90
    # Native-pixel contact shadow is part of the conditional actor state,
    # never baked into the empty 15-node shared background.
    shadow = Image.new("RGBA", SIZE, (0, 0, 0, 0))
    s = ImageDraw.Draw(shadow)
    s.line((56, 157, 73, 157), fill=(*suit_dark, 255), width=1)
    s.line((69, 158, 99, 158), fill=(*suit_dark, 255), width=1)
    s.line((101, 157, 129, 157), fill=(*suit_dark, 255), width=2)
    s.line((107, 159, 128, 159), fill=(*suit_mid, 255), width=1)
    actor = Image.alpha_composite(shadow, actor)
    alpha = actor.getchannel("A")
    assert set(alpha.get_flattened_data()) <= {0, 255}
    assert alpha.getbbox() == (54, 84, 131, 160)

    action = Image.alpha_composite(empty.convert("RGBA"), actor).convert("RGB")
    for e, a, mask in zip(empty.get_flattened_data(), action.get_flattened_data(), alpha.get_flattened_data()):
        if not mask:
            assert e == a, "Action drifted outside its single binary mask"
    assert len(empty.getcolors(65536)) <= 80
    assert len(action.getcolors(65536)) <= 80
    empty.save(HERE / "service_passage_native_empty_v01_1x.png")
    actor.save(HERE / "porter_chair_native_overlay_v01_rgba.png")
    action.save(HERE / "service_passage_native_action_v01_1x.png")
    for stem in ("service_passage_native_empty_v01", "service_passage_native_action_v01"):
        rgb(HERE / f"{stem}_1x.png").resize(ZOOM, Image.Resampling.NEAREST).save(HERE / f"{stem}_exact4x.png")
    print(f"Passage: {changed_actor_pixels} actor pixels hand-painted; action mask {alpha.getbbox()}; colors {len(action.getcolors(65536))}")


def sheets():
    old_empty = rgb(BASE_SOURCE)
    old_action = rgb(P4 / "service_passage_action_registered_v04_1x.png")
    new_empty = rgb(HERE / "service_passage_native_empty_v01_1x.png")
    new_action = rgb(HERE / "service_passage_native_action_v01_1x.png")
    ch2 = rgb(CH2)
    ch5 = rgb(CH5)
    canvas = Image.new("RGB", (1430, 844), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 17), "CH4 / SERVICE PASSAGE / REGISTERED NATIVE-GRID ACTION TEST", 24)
    label(d, (26, 56), "15-node empty corridor + conditional actor / matched palette and native painted clusters", 16, MINT)
    rows = [
        [("v04 / EMPTY", old_empty), ("GRID v01 / EMPTY", new_empty),
         ("v04 / ACTOR", old_action), ("GRID v01 / ACTOR", new_action)],
        [("CH2 / PIPE CRAFT", ch2), ("CH5 B10 / APPROVED", ch5),
         ("GRID v01 / EMPTY", new_empty), ("GRID v01 / ACTOR", new_action)],
    ]
    for ri, row in enumerate(rows):
        y = 145 + 309 * ri
        for x, (head, im) in zip((27, 377, 727, 1077), row):
            label(d, (x, y - 28), head, 14, GOLD)
            canvas.paste(im, (x, y))
    label(d, (27, 749), "NATIVE WORK: porter edge/hand/folds, chair seams/dolly hubs, contact shadow at 1x", 16, MINT)
    label(d, (27, 784), "STILL HYBRID: architecture and actor source originated in generation; not final independent redraw", 16, GOLD)
    canvas.save(HERE / "service_passage_native_v01_1x_ch2_ch5_comparison.png")

    zoom = Image.new("RGB", (1660, 1110), BG)
    z = ImageDraw.Draw(zoom)
    label(z, (26, 17), "CH4 / SERVICE PASSAGE / NATIVE-GRID ACTION FINISH v01", 24)
    label(z, (26, 57), "Conditional porter and chair at approved scale; exact 4x nearest-neighbor", 16, GOLD)
    zoom.paste(new_action.resize(ZOOM, Image.Resampling.NEAREST), (26, 112))
    label(z, (1305, 115), "NEW / 1x", 18, MINT)
    zoom.paste(new_action, (1305, 151))
    label(z, (1305, 419), "v04 / 1x", 18, GOLD)
    zoom.paste(old_action, (1305, 455))
    label(z, (26, 989), "One shared 1x pixel palette, binary alpha, no background drift outside actor+shadow mask", 16, MINT)
    label(z, (26, 1027), "Not final selection: source-derived base and anatomy still require a full craft decision.", 16, GOLD)
    zoom.save(HERE / "service_passage_native_v01_1x_exact4x_review.png")


if __name__ == "__main__":
    compose()
    sheets()
