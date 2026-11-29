#!/usr/bin/env python3
"""Reproducible native-grid pixel-detail pass for Ch05 B01 review candidates.

Inputs are shared-palette, source-derived *working layers* created from the B01
v02 concept. This pass is material-aware native-grid editing, not evidence of
fully independent pixel-by-pixel scene reconstruction. Keep that distinction
in the review record and do not register these as production assets.
"""

from __future__ import annotations

import argparse
import random
from collections import Counter
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw


SIZE = (314, 206)


def is_leaf(rgb: tuple[int, int, int]) -> bool:
    r, g, b = rgb
    return 27 <= r <= 175 and 77 <= g <= 192 and 42 <= b <= 124 and g > r * 1.075 and g > b * 1.03


def is_paving(rgb: tuple[int, int, int]) -> bool:
    r, g, b = rgb
    return 76 <= r <= 216 and 66 <= g <= 178 and 70 <= b <= 181 and abs(r - g) < 62 and abs(g - b) < 49


def is_bark(rgb: tuple[int, int, int]) -> bool:
    r, g, b = rgb
    return 82 <= r <= 200 and 53 <= g <= 151 and 51 <= b <= 158 and r > g * 1.15 and r >= b


def same_material_neighborhood(pixels, x: int, y: int, predicate) -> bool:
    if x < 2 or y < 2 or x > SIZE[0] - 4 or y > SIZE[1] - 4:
        return False
    return sum(predicate(pixels[x + dx, y + dy]) for dx, dy in ((0, 0), (1, 0), (-1, 0), (0, 1), (0, -1))) >= 4


def detailed_leaf_clusters(im: Image.Image, *, seed: int, count: int, region) -> int:
    """Place coherent 2-5px leaf marks on true vegetation, not sky/props."""
    rng = random.Random(seed)
    px = im.load()
    pen = ImageDraw.Draw(im)
    left, top, right, bottom = region
    n = 0
    for _ in range(count * 28):
        if n >= count:
            break
        x = rng.randrange(left, right)
        y = rng.randrange(top, bottom)
        if not same_material_neighborhood(px, x, y, is_leaf):
            continue
        # Tiny cross-lit clusters rather than single-pixel salt/pepper noise.
        base = px[x, y]
        if rng.random() < 0.58:
            lit = (min(166, max(87, base[0] + 17)), min(190, base[1] + 16), max(58, base[2] - 1))
            pen.line([(x, y), (x + rng.choice((1, 2)), y)], fill=lit)
            if rng.random() < 0.5:
                pen.point((x, y - 1), fill=lit)
        else:
            dark = (max(15, base[0] - 20), max(58, base[1] - 20), max(45, base[2] - 7))
            pen.line([(x, y), (x + 1, y)], fill=dark)
            if rng.random() < 0.6:
                pen.point((x + 1, y + 1), fill=dark)
        n += 1
    return n


def bark_hatching(im: Image.Image, *, seed: int, count: int, region) -> int:
    rng = random.Random(seed)
    px = im.load()
    pen = ImageDraw.Draw(im)
    left, top, right, bottom = region
    n = 0
    for _ in range(count * 30):
        if n >= count:
            break
        x = rng.randrange(left, right)
        y = rng.randrange(top, bottom)
        if not same_material_neighborhood(px, x, y, is_bark):
            continue
        base = px[x, y]
        dark = (max(60, base[0] - 25), max(40, base[1] - 15), max(39, base[2] - 12))
        pen.line([(x, y), (x + rng.choice((0, 1)), y + rng.choice((2, 3)))], fill=dark)
        n += 1
    return n


def paving_grain(im: Image.Image, *, seed: int, count: int, region) -> int:
    rng = random.Random(seed)
    px = im.load()
    pen = ImageDraw.Draw(im)
    left, top, right, bottom = region
    n = 0
    for _ in range(count * 45):
        if n >= count:
            break
        x = rng.randrange(left, right)
        y = rng.randrange(top, bottom)
        if not same_material_neighborhood(px, x, y, is_paving):
            continue
        base = px[x, y]
        delta = rng.choice((-14, -10, 10))
        color = tuple(max(0, min(255, c + delta)) for c in base)
        pen.line([(x, y), (x + rng.choice((1, 2)), y)], fill=color)
        n += 1
    return n


def squirrel_silhouette_retouch(im: Image.Image) -> None:
    """Precisely placed 1px accents on the two *existing* animal silhouettes."""
    pen = ImageDraw.Draw(im)
    # On-back animal: preserve its posture; sharpen paw tips and eyes.
    pen.point((178, 172), fill=(55, 49, 52))
    pen.point((181, 168), fill=(239, 211, 177))
    pen.line([(193, 165), (193, 164)], fill=(82, 58, 61))
    pen.line([(211, 166), (211, 164)], fill=(82, 58, 61))
    pen.point((217, 179), fill=(52, 65, 63))
    # Curled animal below the hedge: face/ear and a lit tail arc.
    pen.point((226, 150), fill=(48, 50, 52))
    pen.point((225, 146), fill=(224, 146, 113))
    pen.line([(235, 145), (240, 148)], fill=(172, 105, 84))
    # A few char/grass flecks immediately behind the animals, no gore.
    for x, y, length in ((197, 187, 2), (213, 189, 3), (222, 188, 2)):
        pen.line([(x, y), (x + length, y)], fill=(39, 83, 67))


def make(scene: str, input_file: Path, output_dir: Path) -> dict[str, object]:
    working = Image.open(input_file)
    if working.mode != "P":
        raise ValueError("Shared palette working layer must remain palette-indexed")
    im = working.convert("RGB")
    if im.size != SIZE:
        raise ValueError(f"Bad native input size for {scene}: {im.size}")
    if scene == "park_edge":
        leaf_n = detailed_leaf_clusters(im, seed=5051, count=185, region=(28, 16, 312, 174))
        bark_n = bark_hatching(im, seed=5111, count=21, region=(40, 0, 313, 148))
        paving_n = paving_grain(im, seed=5253, count=95, region=(0, 101, 314, 206))
    elif scene == "secluded_shrubs":
        leaf_n = detailed_leaf_clusters(im, seed=6081, count=185, region=(15, 0, 314, 170))
        bark_n = bark_hatching(im, seed=6119, count=13, region=(30, 0, 306, 106))
        paving_n = paving_grain(im, seed=6157, count=38, region=(0, 88, 156, 149))
        squirrel_silhouette_retouch(im)
    else:
        raise ValueError(f"Unknown scene: {scene}")
    # Constrain refinements back into the shared two-scene color system.
    # Single-pixel form stays intact; no antialiasing, interpolation or blur.
    im = im.quantize(palette=working, dither=Image.Dither.NONE).convert("RGB")
    output_dir.mkdir(parents=True, exist_ok=True)
    native = output_dir / f"{scene}_native_grid_review_v03_314x206.png"
    preview = output_dir / f"{scene}_native_grid_review_v03_4x.png"
    im.save(native, optimize=True)
    im.resize((1256, 824), Image.Resampling.NEAREST).save(preview, optimize=True)
    verify = Image.open(preview).convert("RGB")
    assert verify.size == (1256, 824)
    assert ImageChops.difference(verify, im.resize((1256, 824), Image.Resampling.NEAREST)).getbbox() is None
    return {"scene": scene, "colors": len(Counter(im.get_flattened_data())), "leaf_clusters": leaf_n, "bark_hatches": bark_n, "paving_marks": paving_n}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--inputs", type=Path, default=Path(__file__).resolve().parent)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent)
    args = parser.parse_args()
    for scene in ("park_edge", "secluded_shrubs"):
        p = args.inputs / f"{scene}_shared_palette_working_v03_314x206.png"
        print(make(scene, p, args.output))


if __name__ == "__main__":
    main()
