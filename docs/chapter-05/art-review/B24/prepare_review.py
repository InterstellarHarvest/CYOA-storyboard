#!/usr/bin/env python3
"""Build B24 five item-pair native candidates and all-at-once review proofs.

The 96x96 slot icons have genuinely binary transparency. The 565x451
inspection close-ups are opaque RGB and intentionally more detailed than slots.
Source-derived candidates only; no game registration or prior-art mutation.
"""

from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
SLOT = (96, 96)
INSPECT = (565, 451)
BG, INK, MINT, CARD = "#101d27", "#f4e7d2", "#a1ddc0", "#d3c8b8"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
ITEMS = (
    ("maintenance_cloth", "park_maintenance_cloth", "YELLOW MAINTENANCE CLOTH"),
    ("teaspoon", "park_teaspoon", "TEASPOON"),
    ("boathook", "park_boathook", "BOATHOOK"),
    ("broken_bits", "broken_property_bits", "PILE OF BROKEN BITS"),
    ("foam_cartridge", "ch5_foam_release_cartridge", "FOAM-RELEASE CARTRIDGE"),
)


def save_new(image: Image.Image, path: Path):
    if path.exists():
        previous = Image.open(path)
        assert previous.mode == image.mode and previous.size == image.size
        assert previous.tobytes() == image.tobytes(), path
    else:
        image.save(path, optimize=True)


def slot_native(source: Path):
    raw = Image.open(source).convert("RGBA")
    assert raw.getchannel("A").getextrema() == (0, 255), source
    small = raw.resize(SLOT, Image.Resampling.NEAREST)
    # The thumbnail color ramp is economical and undithered. Quantizing its
    # RGB channels separately from the alpha avoids half-transparent fringes.
    rgb = small.convert("RGB").quantize(colors=28,
               method=Image.Quantize.MEDIANCUT,
               dither=Image.Dither.NONE).convert("RGB")
    alpha = small.getchannel("A").point(lambda value: 255 if value >= 128 else 0)
    image = Image.merge("RGBA", (*rgb.split(), alpha))
    assert set(alpha.getdata()) == {0, 255}
    return image


def inspect_native(source: Path):
    raw = Image.open(source).convert("RGB")
    return raw.resize(INSPECT, Image.Resampling.NEAREST).quantize(
        colors=48, method=Image.Quantize.MEDIANCUT,
        dither=Image.Dither.NONE).convert("RGB")


def main():
    title = ImageFont.truetype(BOLD, 24)
    section = ImageFont.truetype(BOLD, 17)
    small = ImageFont.truetype(FONT, 14)
    made = []
    for source_stem, key, label in ITEMS:
        icon = slot_native(HERE / f"{source_stem}_slot_source_v01.png")
        detailed = inspect_native(HERE / f"{source_stem}_inspect_source_v01.png")
        assert icon.mode == "RGBA" and icon.size == SLOT
        assert detailed.mode == "RGB" and detailed.size == INSPECT
        swatches = len(detailed.getcolors(1000000) or [])
        assert swatches <= 48, (key, swatches)
        save_new(icon, HERE / f"{key}_slot_design_v01_96x96.png")
        save_new(detailed, HERE / f"{key}_inspect_design_v01_565x451.png")
        zoom = icon.resize((384, 384), Image.Resampling.NEAREST)
        save_new(zoom, HERE / f"{key}_slot_design_v01_4x.png")
        assert Image.open(HERE / f"{key}_slot_design_v01_4x.png").convert("RGBA").tobytes() == zoom.tobytes()
        made.append((key, label, icon, detailed))
        print(f"PASS {key}: slot 96x96 RGBA hard alpha; inspect 565x451 RGB/{swatches} colors; slot exact 4x")

    # All five pairings in one legible review board (3 above, 2 below).
    sheet = Image.new("RGB", (1950, 1300), BG)
    d = ImageDraw.Draw(sheet)
    d.text((30, 18), "B24 / FIVE CH5 INVENTORY ITEMS / SLOTS + INSPECTIONS / TRUE NATIVE", font=title, fill=INK)
    d.text((30, 53), "96x96 TRANSPARENT HARD-ALPHA SLOTS   /   565x451 RGB INSPECTIONS", font=small, fill=MINT)
    for i, (key, label, icon, detailed) in enumerate(made):
        x = 30 + (i%3)*640
        y = 100 + (i//3)*594
        d.text((x, y), f"{i+1:02} / {label}", font=section, fill=INK)
        d.text((x+6, y+40), "SLOT 1x", font=small, fill=MINT)
        d.rectangle((x+112, y+39, x+208, y+135), fill=CARD)
        sheet.paste(icon, (x+112, y+39), icon)
        d.text((x+243, y+40), "INSPECT 565x451", font=small, fill=MINT)
        sheet.paste(detailed, (x+18, y+140))
    save_new(sheet, HERE / "b24_all_five_slots_and_inspections_native_review.png")

    # Slots at true 1x and exact 4x, which is only detail inspection, not UI scale.
    icons = Image.new("RGB", (2070, 660), BG)
    d = ImageDraw.Draw(icons)
    d.text((26, 16), "B24 / ALL FIVE INVENTORY SLOT ICONS / TRUE 96x96 + EXACT 4X", font=title, fill=INK)
    for i, (key, label, icon, _detail) in enumerate(made):
        x = 26 + i*410
        d.text((x, 64), label, font=small, fill=MINT)
        d.rectangle((x, 98, x+96, 194), fill=CARD)
        icons.paste(icon, (x, 98), icon)
        d.rectangle((x, 218, x+384, 602), fill=CARD)
        enlarged = icon.resize((384, 384), Image.Resampling.NEAREST)
        icons.paste(enlarged, (x, 218), enlarged)
    save_new(icons, HERE / "b24_all_five_slots_native_and_exact4x_review.png")


if __name__ == "__main__":
    main()
