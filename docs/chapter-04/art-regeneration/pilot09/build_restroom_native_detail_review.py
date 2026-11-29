#!/usr/bin/env python3
"""CH4 Restroom v07: surgical hand-pixel detail on inherited staging proxies.

This intentionally does not convert the ImageGen-derived figures, flood field,
or stall body into native-authored production art. All assets are unselected.
"""

from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ART = HERE.parent
ROOT = HERE.parents[3]
P6, P7, P8 = (ART / f"pilot{i:02d}" for i in (6, 7, 8))
SIZE = (314, 206)
BG = (14, 31, 37)
WHITE, GOLD, MINT = (233, 230, 219), (224, 187, 127), (164, 205, 194)


def load(path, mode="RGB"):
    with Image.open(path) as im:
        return im.convert(mode)


def label(d, xy, words, size=16, color=WHITE):
    font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size)
    d.text(xy, words, font=font, fill=color)


def opaque(c):
    return (*c, 255)


def make_jet():
    layer = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(layer)
    ink, steel, brass = map(opaque, [(18, 39, 37), (79, 113, 107), (159, 110, 38)])
    edge, mid, pale, foam = map(opaque, [(101, 140, 134), (145, 174, 170), (197, 207, 184), (230, 224, 204)])
    d.rectangle((127, 136, 130, 142), fill=steel, outline=ink)
    d.rectangle((125, 139, 131, 140), fill=brass)
    d.point((128, 138), fill=pale)
    d.line([(126, 137), (120, 134), (111, 131), (102, 130), (96, 132)], fill=edge, width=3)
    d.line([(125, 136), (118, 133), (110, 130), (103, 129), (97, 131)], fill=mid)
    d.line([(123, 135), (116, 132), (109, 130), (102, 130)], fill=foam)
    d.line([(95, 132), (91, 136), (88, 139)], fill=mid, width=2)
    d.line([(96, 133), (92, 137)], fill=pale)
    for x, y in [(88, 130), (91, 127), (95, 125), (100, 126), (86, 136),
                 (94, 141), (101, 139), (110, 135), (115, 137), (121, 140)]:
        d.point((x, y), fill=foam if (x + y) % 3 == 0 else mid)
    d.line([(92, 141), (91, 148), (88, 154)], fill=mid)
    d.line([(90, 155), (94, 155)], fill=pale)
    d.point((96, 158), fill=foam)
    layer.save(HERE / "restroom_native_wall_jet_overlay_v07_1x.png")
    return layer


def make_wake():
    layer = Image.new("RGBA", SIZE)
    d = ImageDraw.Draw(layer)
    pale, foam, mid = map(opaque, [(197, 207, 184), (230, 224, 204), (145, 174, 170)])
    for route, color in [
        ([(185, 195), (188, 194), (194, 194)], pale),
        ([(184, 198), (194, 197), (199, 197)], mid),
        ([(229, 197), (237, 198), (243, 197)], pale),
        ([(236, 200), (247, 201), (251, 199)], mid),
        ([(200, 202), (209, 201), (213, 202)], pale),
        ([(223, 203), (232, 202), (236, 203)], mid),
    ]:
        d.line(route, fill=color)
    for point in [(181, 195), (197, 196), (244, 195), (252, 201)]:
        d.point(point, fill=foam)
    layer.save(HERE / "restroom_native_basket_wake_overlay_v07_1x.png")
    return layer


def make_crane():
    layer = load(P8 / "restroom_crane_stall_registered_overlay_v06_1x.png", "RGBA")
    pixels = layer.load()
    for y in range(41):
        for x in range(282, 314):
            pixels[x, y] = (0, 0, 0, 0)
    d = ImageDraw.Draw(layer)
    ink, steel, light, brass = map(opaque, [(18, 39, 37), (79, 113, 107), (160, 165, 153), (159, 110, 38)])
    d.line([(295, 9), (295, 26)], fill=ink, width=2)
    d.line([(295, 10), (295, 24)], fill=light)
    d.rectangle((291, 26, 299, 30), fill=steel, outline=ink)
    d.line([(293, 27), (297, 27)], fill=light)
    d.point((295, 29), fill=brass)
    d.line([(295, 30), (295, 34), (297, 36), (297, 38)], fill=ink, width=2)
    d.point((296, 37), fill=light)
    d.line([(297, 38), (294, 40)], fill=light)
    d.line([(295, 38), (278, 42)], fill=ink, width=2)
    d.line([(297, 38), (311, 43)], fill=ink, width=2)
    d.line([(291, 39), (279, 42)], fill=light)
    d.line([(300, 39), (311, 42)], fill=light)
    d.rectangle((276, 41, 280, 43), fill=steel, outline=ink)
    d.rectangle((309, 41, 313, 43), fill=steel, outline=ink)
    layer.save(HERE / "restroom_crane_stall_hand_rigged_overlay_v07_1x.png")
    return layer


def assemble(background, layers, stem, permitted):
    image = background.convert("RGBA")
    coverage = Image.new("L", SIZE)
    for layer in layers:
        assert set(layer.getchannel("A").get_flattened_data()) <= {0, 255}
        image = Image.alpha_composite(image, layer)
        coverage = ImageChops.lighter(coverage, layer.getchannel("A"))
    output = image.convert("RGB")
    bp, op, mp = background.load(), output.load(), coverage.load()
    for y in range(206):
        for x in range(314):
            if not mp[x, y]:
                assert bp[x, y] == op[x, y]
    assert set(output.get_flattened_data()) <= permitted
    assert len(output.getcolors(65536)) <= 64
    output.save(HERE / f"{stem}_1x.png")
    zoom = output.resize((1256, 824), Image.Resampling.NEAREST)
    zoom.save(HERE / f"{stem}_exact4x.png")
    assert ImageChops.difference(zoom, output.resize(zoom.size, Image.Resampling.NEAREST)).getbbox() is None
    print(stem, len(output.getcolors(65536)), "colors")


def overview():
    canvas = Image.new("RGB", (1430, 812), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (26, 22), "CHAPTER 4 / RESTROOM / NATIVE-PIXEL DETAIL PASS v07", 25)
    label(d, (26, 61), "Only the wall jet, basket wake and hoist rigging are hand-drawn at true 1x", 16, MINT)
    rows = [
        [("EMPTY v04 / LOCKED", P6 / "restroom_empty_approved_layout_muted_v04_1x.png"),
         ("ACTIVE v05 / PREVIOUS", P7 / "restroom_active_leak_v05_1x.png"),
         ("ACTIVE v07 / NEW", HERE / "restroom_active_leak_native_jet_v07_1x.png"),
         ("FLOOD v07 / NEW", HERE / "restroom_flood_eddie_native_detail_v07_1x.png")],
        [("CRANE v06 / PREVIOUS", P8 / "restroom_crane_stall_v06_1x.png"),
         ("CRANE v07 / NEW", HERE / "restroom_crane_stall_native_rig_v07_1x.png"),
         ("CH2 / SELECTED", ROOT / "assets/selected/art/scenes/biology_park/conveniences_bureau.png"),
         ("CH5 B10 / APPROVED", ART / "pilot05/reference_ch5_b10_service_depot_approved_1x.png")],
    ]
    for ri, row in enumerate(rows):
        y = 142 + ri * 314
        for x, (name, path) in zip((28, 378, 728, 1078), row):
            label(d, (x, y - 28), name, 14, GOLD)
            canvas.paste(load(path), (x, y))
    label(d, (28, 730), "Original B2-18 selected scenes stay untouched. Proxies remain UNSELECTED.", 16, GOLD)
    label(d, (28, 761), "Review exact 4x sheets; inherited actor clusters still need native-pixel finishing.", 16)
    canvas.save(HERE / "restroom_v07_native_detail_1x_overview.png")


def detail(stem, description, previous):
    canvas = Image.new("RGB", (1650, 1070), BG)
    d = ImageDraw.Draw(canvas)
    label(d, (27, 20), f"CH4 RESTROOM / {description} / TRUE NEAREST 4x", 26)
    label(d, (27, 63), "Selective grid-authored detail; inherited source-derived sprites remain PROXIES", 16, GOLD)
    canvas.paste(load(HERE / f"{stem}_exact4x.png"), (28, 115))
    label(d, (1320, 116), "Refined 1x", 18, MINT)
    canvas.paste(load(HERE / f"{stem}_1x.png"), (1320, 151))
    label(d, (1320, 386), "Previous 1x", 18, MINT)
    canvas.paste(load(previous), (1320, 418))
    label(d, (28, 985), "314x206 RGB / integer enlargement / <=64 colors / accepted backdrop untouched", 16, GOLD)
    label(d, (28, 1021), "No canonical selection, story change, merge or publication.", 16)
    canvas.save(HERE / f"{stem}_1x_4x_review.png")


def main():
    base = load(P6 / "restroom_empty_approved_layout_muted_v04_1x.png")
    workers = load(P7 / "restroom_workers_registered_overlay_v05_1x.png", "RGBA")
    allowed = set(load(P7 / "restroom_active_leak_v05_1x.png").get_flattened_data())
    jet, wake, rig = make_jet(), make_wake(), make_crane()
    assemble(base, [jet, workers], "restroom_active_leak_native_jet_v07", allowed)
    flood = load(P8 / "restroom_flood_floor_registered_overlay_v06_1x.png", "RGBA")
    eddie = load(P8 / "restroom_eddie_basket_registered_overlay_v06_1x.png", "RGBA")
    assemble(base, [jet, workers, flood, eddie, wake], "restroom_flood_eddie_native_detail_v07", allowed)
    assemble(base, [workers, rig], "restroom_crane_stall_native_rig_v07", allowed)
    overview()
    for stem, title, old in [
        ("restroom_active_leak_native_jet_v07", "VISIBLE WALL JET", P7 / "restroom_active_leak_v05_1x.png"),
        ("restroom_flood_eddie_native_detail_v07", "FLOOD + BASKET WAKE", P8 / "restroom_flood_eddie_v06_1x.png"),
        ("restroom_crane_stall_native_rig_v07", "CLEAN HOIST RIG", P8 / "restroom_crane_stall_v06_1x.png"),
    ]:
        detail(stem, title, old)
    print("All non-action background pixels exactly match accepted v04 room.")


if __name__ == "__main__":
    main()
