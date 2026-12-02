#!/usr/bin/env python3
"""Localized 1x pixel refinements to the approved Lobby/Service Passage layouts.

Pilot24's source-derived native-grid paintovers are the *only* starting art.
No camera/layout regeneration, unapproved concept variants, or selected
artwork is touched. These are still hybrid paintovers, not final masters.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
ART = HERE.parent
PREV = ART / "pilot24"
SIZE, ZOOM = (314, 206), (1256, 824)
BG = (16, 34, 42)
WHITE, GOLD, MINT = (238, 231, 219), (218, 179, 122), (155, 202, 190)
CH2 = HERE.parents[3] / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"
CH5 = ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png"


def im_rgb(path):
    with Image.open(path) as im:
        return im.convert("RGB")


def label(d, position, message, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(position, message, font=font, fill=color)


def pal_pick(palette, target):
    return min(palette, key=lambda c: sum((c[i] - target[i]) ** 2 for i in range(3)))


def diff_pixels(a, b):
    return sum(x != y for x, y in zip(a.get_flattened_data(), b.get_flattened_data()))


def exact4x(image, path):
    image.resize(ZOOM, Image.Resampling.NEAREST).save(path)
    with Image.open(path) as test:
        assert test.size == ZOOM
        assert test.convert("RGB").resize(SIZE, Image.Resampling.NEAREST).tobytes() == image.convert("RGB").tobytes()


def lobby():
    v01 = im_rgb(PREV / "lobby_native_grid_paintover_v01_1x.png")
    palette = set(v01.get_flattened_data())
    assert len(palette) <= 64 and v01.size == SIZE
    finished = v01.copy()
    d = ImageDraw.Draw(finished)
    dark = pal_pick(palette, (66, 37, 35))
    wood = pal_pick(palette, (103, 57, 43))
    mid = pal_pick(palette, (124, 78, 50))
    wood_hl = pal_pick(palette, (147, 96, 59))
    brass_shadow = pal_pick(palette, (99, 76, 48))
    brass = pal_pick(palette, (187, 145, 82))
    brass_light = pal_pick(palette, (221, 185, 120))

    # Resolve Pilot24's overly flat auction-podium face with deliberate
    # connected bevel, grain and perspective planes. It retains the exact
    # silhouette, size and location from the approved Lobby composition.
    d.polygon([(35, 125), (63, 125), (63, 148), (35, 151)], fill=dark)
    d.polygon([(37, 127), (60, 127), (60, 146), (37, 148)], fill=wood)
    d.polygon([(38, 128), (59, 128), (59, 145), (38, 147)], fill=mid)
    d.line((37, 127, 60, 127), fill=brass, width=1)
    d.line((38, 128, 58, 128), fill=wood_hl, width=1)
    d.line((36, 129, 36, 149), fill=brass_shadow, width=1)
    d.line((61, 128, 61, 147), fill=brass_shadow, width=1)
    d.line((38, 147, 59, 145), fill=brass_shadow, width=1)
    d.line((40, 130, 40, 145), fill=wood_hl, width=1)
    d.line((57, 132, 57, 144), fill=dark, width=1)
    d.line((42, 140, 46, 144), fill=wood, width=1)
    d.line((43, 145, 54, 145), fill=dark, width=1)

    # Solid blocky gavel and handle. No diagonally smoothed line or script.
    d.polygon([(46, 133), (49, 130), (53, 133), (50, 136)], fill=brass_light)
    d.polygon([(45, 134), (48, 137), (49, 135), (46, 132)], fill=brass)
    d.line((50, 136, 56, 142), fill=brass_shadow, width=3)
    d.line((50, 135, 56, 141), fill=brass, width=1)
    d.rectangle((55, 142, 58, 143), fill=brass_light)
    # The shallow lower shadow makes the podium emblem a carved inset.
    d.line((43, 146, 57, 146), fill=brass_shadow, width=1)

    assert finished.size == SIZE and len(finished.getcolors(65536)) <= 64
    changes = diff_pixels(v01, finished)
    assert 75 < changes < 800, changes
    finished.save(HERE / "lobby_approved_layout_native_detail_v02_1x.png")
    exact4x(finished, HERE / "lobby_approved_layout_native_detail_v02_exact4x.png")
    print("Lobby localized podium pixels:", changes)
    return v01, finished


def passage():
    empty = im_rgb(PREV / "service_passage_native_empty_v01_1x.png")
    with Image.open(PREV / "porter_chair_native_overlay_v01_rgba.png") as source:
        old = source.convert("RGBA")
    original_alpha = old.getchannel("A")
    assert original_alpha.getbbox() == (54, 84, 131, 160)
    assert set(original_alpha.get_flattened_data()) <= {0, 255}
    palette = set(empty.get_flattened_data())
    palette.update(p[:3] for p in old.get_flattened_data() if p[3] == 255)
    def choose(target):
        return (*pal_pick(palette, target), 255)

    ink = choose((28, 36, 35))
    jacket = choose((71, 70, 64))
    suit_mid = choose((113, 105, 95))
    suit_hl = choose((151, 134, 110))
    skin = choose((203, 165, 122))
    bronze = choose((181, 134, 72))
    brass_hl = choose((218, 174, 103))
    burgundy = choose((124, 48, 53))
    burgundy_dark = choose((84, 34, 43))

    actor = old.copy()
    d = ImageDraw.Draw(actor)
    # Separate cap brim, collar and the face's single solid plane.
    d.line((85, 89, 96, 89), fill=ink, width=1)
    d.line((86, 88, 93, 88), fill=suit_hl, width=1)
    d.line((95, 93, 96, 97), fill=skin, width=1)
    d.line((92, 101, 90, 104), fill=jacket, width=2)
    d.line((82, 101, 85, 104), fill=suit_hl, width=1)

    # Make pushing arm and fist continuous against the chair's near rail;
    # all edits are clipped to the pre-approved foreground silhouette.
    d.line((89, 110, 96, 121), fill=jacket, width=2)
    d.line((95, 119, 101, 123), fill=suit_mid, width=2)
    d.rectangle((100, 122, 104, 124), fill=skin)
    d.line((101, 125, 106, 127), fill=ink, width=1)
    d.line((104, 123, 108, 126), fill=bronze, width=1)
    # Split leg planes and two grounded soles using continuous clusters.
    d.line((74, 134, 68, 145), fill=jacket, width=2)
    d.line((80, 132, 85, 145), fill=suit_hl, width=2)
    d.line((88, 152, 96, 153), fill=ink, width=2)
    d.line((57, 151, 64, 152), fill=ink, width=1)

    # Restore cushioned chair volume with inset folds and continuous
    # mechanical frame highlights rather than one-pixel scatter.
    d.line((113, 119, 122, 119), fill=burgundy_dark, width=2)
    d.line((112, 122, 119, 124), fill=burgundy, width=2)
    d.line((117, 128, 124, 129), fill=burgundy_dark, width=2)
    d.line((111, 137, 126, 137), fill=bronze, width=1)
    d.line((109, 141, 127, 141), fill=brass_hl, width=1)
    d.line((107, 145, 128, 145), fill=ink, width=1)
    d.rectangle((102, 150, 105, 151), fill=ink)
    d.rectangle((124, 150, 127, 151), fill=ink)

    # Restore exact approved alpha, so no enlargement or repositioning
    # slips into 15 reused scene backgrounds.
    actor.putalpha(original_alpha)
    changes = diff_pixels(old, actor)
    assert 35 < changes < 500, changes
    assert actor.getchannel("A").tobytes() == original_alpha.tobytes()
    action = Image.alpha_composite(empty.convert("RGBA"), actor).convert("RGB")
    for prior, new, alpha in zip(empty.get_flattened_data(), action.get_flattened_data(), original_alpha.get_flattened_data()):
        if not alpha:
            assert prior == new, "unexpected empty/action background drift"
    assert len(action.getcolors(65536)) <= 64
    actor.save(HERE / "porter_chair_approved_scale_native_detail_v02_rgba.png")
    action.save(HERE / "service_passage_approved_layout_native_action_v02_1x.png")
    exact4x(action, HERE / "service_passage_approved_layout_native_action_v02_exact4x.png")
    print("Passage actor/prop localized pixels:", changes)
    return empty, im_rgb(PREV / "service_passage_native_action_v01_1x.png"), action


def review(lobby_old, lobby_new, passage_empty, passage_old, passage_new):
    ch2, ch5 = im_rgb(CH2), im_rgb(CH5)
    sheet = Image.new("RGB", (1746, 802), BG)
    d = ImageDraw.Draw(sheet)
    label(d, (24, 17), "CH4 / APPROVED LAYOUTS / NATIVE DETAIL PASS v02", 25)
    label(d, (24, 56), "No composition change: podium depth + porter/chair mechanics on the original 314x206 grid", 16, MINT)
    top = [("LOBBY / v01", lobby_old), ("LOBBY / v02", lobby_new),
           ("PASSAGE / EMPTY", passage_empty), ("PASSAGE / v01 ACTION", passage_old),
           ("PASSAGE / v02 ACTION", passage_new)]
    for i, (title, im) in enumerate(top):
        x = 24 + i * 347
        label(d, (x, 117), title, 13, GOLD)
        sheet.paste(im, (x, 151))
    bottom = [("CH2 / CRAFT REFERENCE", ch2), ("CH5 / APPROVED B10", ch5),
              ("LOBBY / v02", lobby_new), ("PASSAGE / EMPTY", passage_empty),
              ("PASSAGE / v02 ACTION", passage_new)]
    for i, (title, im) in enumerate(bottom):
        x = 24 + i * 347
        label(d, (x, 419), title, 13, GOLD)
        sheet.paste(im, (x, 453))
    label(d, (24, 707), "Review at 1x before exact nearest-4x; both compositions retained and no selected assets touched.", 16, MINT)
    label(d, (24, 743), "STILL HYBRID / UNSELECTED: approved design directions, source-derived underlying scene craft.", 16, GOLD)
    sheet.save(HERE / "approved_pair_v02_1x_ch2_ch5_comparison.png")

    for name, a, b in (("lobby", lobby_old, lobby_new), ("passage", passage_old, passage_new)):
        zoom = Image.new("RGB", (1650, 1030), BG)
        z = ImageDraw.Draw(zoom)
        label(z, (24, 16), f"CH4 / {name.upper()} / APPROVED LAYOUT / 1X + EXACT 4X", 24)
        label(z, (24, 54), "Native-grid v02 detail study on same approved composition; no interpolation", 16, MINT)
        zoom.paste(b.resize(ZOOM, Image.Resampling.NEAREST), (24, 103))
        label(z, (1301, 107), "v02 / 1x", 17, MINT)
        zoom.paste(b, (1301, 145))
        label(z, (1301, 412), "v01 / 1x", 17, GOLD)
        zoom.paste(a, (1301, 451))
        label(z, (24, 967), "UNSELECTED pixel-detail craft check; canonical art and game are unchanged.", 16, GOLD)
        zoom.save(HERE / f"{name}_approved_native_detail_v02_1x_exact4x_review.png")


if __name__ == "__main__":
    lobby_before, lobby_after = lobby()
    passage_bg, passage_before, passage_after = passage()
    review(lobby_before, lobby_after, passage_bg, passage_before, passage_after)
