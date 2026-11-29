#!/usr/bin/env python3
"""B01 native-resolution material paintover from locked v05 design references.

Rebuilds local visual materials on the 314×206 pixel grid with separate
semantic masks and deliberately placed, connected mini-clusters. This is a
source-guided *native paintover*, not independent whole-scene authorship:
the source layout and many underlying base pixels come from v05. It is an
unselected production candidate pending the Chapter 2 craftsmanship gate.
"""

from __future__ import annotations

import hashlib
import random
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops


HERE = Path(__file__).resolve().parent
SIZE = (314, 206)


def masks(rgb: np.ndarray, scene: str) -> dict[str, np.ndarray]:
    a = rgb.astype(np.float32)
    r, g, b = a[:, :, 0], a[:, :, 1], a[:, :, 2]
    ys, xs = np.indices((SIZE[1], SIZE[0]))
    # Each mask represents a material, not a global image effect.
    vegetation = (g > r * 1.07) & (g > b * 1.055) & (g >= 68) & (r < 177) & (b < 145)
    tree_zones = ((xs > 237) & (ys < 143)) | ((xs < 102) & (ys < 130))
    bark = tree_zones & (r > g * 1.14) & (r > b * 1.095) & (r > 61) & (r < 207) & (g < 147)
    # Keep paving independent of foliage and pink blossoms.
    if scene == "park_edge":
        pavement_area = (ys > 99) & (xs > 5)
    else:
        pavement_area = (ys > 78) & (ys < 151) & (xs < 166)
    paving = pavement_area & (r > 83) & (g > 72) & (b > 71) & (np.abs(r - g) < 60) & (np.abs(g - b) < 45)
    blossom = (r > 160) & (r > g * 1.13) & (r > b * 1.09) & (ys > 57) & (ys < 171)
    if scene == "secluded_shrubs":
        # Never paint over the animals and ground cable through a broad mask.
        protect = ((xs > 165) & (ys > 140)) | ((xs > 55) & (xs < 232) & (ys > 108) & (ys < 206) & (r < 56) & (g < 89))
        vegetation &= ~protect
        blossom &= ~protect
    return {"vegetation": vegetation, "bark": bark, "paving": paving, "blossom": blossom}


def nearest_ramp(palette: list[tuple[int, int, int]], base: tuple[int, int, int], shift: int, material: str) -> tuple[int, int, int]:
    r, g, b = base
    desired = np.array((r + shift * .75, g + shift, b + shift * .58))
    colors = np.asarray(palette, dtype=float)
    # Hue/material discipline: do not choose a pink or teal pixel as a green highlight.
    if material == "vegetation":
        plausible = (colors[:, 1] > colors[:, 0] * 1.055) & (colors[:, 1] > colors[:, 2] * 1.02)
    elif material == "bark":
        plausible = (colors[:, 0] > colors[:, 1] * 1.08) & (colors[:, 0] > colors[:, 2] * 1.04)
    elif material == "paving":
        plausible = (np.abs(colors[:, 0] - colors[:, 1]) < 69) & (np.abs(colors[:, 1] - colors[:, 2]) < 52)
    else:
        plausible = colors[:, 0] > colors[:, 1] * 1.10
    if not plausible.any():
        return base
    candidates = colors[plausible]
    # Prefer shade differences within the current surface family.
    distances = np.sum((candidates - desired) ** 2, axis=1) + 1.9 * np.sum((candidates - np.array(base)) ** 2, axis=1)
    best = tuple(int(v) for v in candidates[int(np.argmin(distances))])
    return best


def clean_trapped_pixels(a: np.ndarray) -> int:
    snapshot = a.copy()
    changes = 0
    for y in range(1, SIZE[1] - 1):
        for x in range(1, SIZE[0] - 1):
            around = [tuple(snapshot[y + dy, x + dx]) for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1))]
            candidate = max(around, key=around.count)
            if around.count(candidate) >= 3 and tuple(snapshot[y, x]) != candidate:
                a[y, x] = candidate
                changes += 1
    return changes


def paint_cluster(a: np.ndarray, allowed: np.ndarray, x: int, y: int, points, color) -> int:
    touched = 0
    for dx, dy in points:
        xx, yy = x + dx, y + dy
        if 0 <= xx < SIZE[0] and 0 <= yy < SIZE[1] and allowed[yy, xx]:
            a[yy, xx] = color
            touched += 1
    return touched


def paint_vegetation(a: np.ndarray, allowed: np.ndarray, palette, seed: int, clusters: int) -> tuple[int, int]:
    rng = random.Random(seed)
    ys, xs = np.nonzero(allowed)
    coords = list(zip(xs.tolist(), ys.tolist()))
    rng.shuffle(coords)
    made = 0
    inked = 0
    for x, y in coords:
        if made >= clusters:
            break
        if x < 2 or y < 3 or x > SIZE[0] - 5 or y > SIZE[1] - 5:
            continue
        # A solid 5px botanical neighborhood keeps leaflets attached.
        if sum(int(allowed[yy, xx]) for yy, xx in ((y - 1, x), (y, x - 1), (y, x + 1), (y + 1, x))) < 3:
            continue
        if rng.random() < .67:
            continue
        base = tuple(int(v) for v in a[y, x])
        light = nearest_ramp(palette, base, rng.choice((18, 24, 29)), "vegetation")
        dark = nearest_ramp(palette, base, rng.choice((-19, -24, -30)), "vegetation")
        direction = rng.choice((-1, 1))
        # Each short leaf is a deliberate connected cluster, not a single speck.
        leaf = ((0, 0), (direction, 0), (direction * 2, -1), (direction, -1))
        shadow = ((0, 1), (direction, 1))
        inked += paint_cluster(a, allowed, x, y, leaf, light)
        inked += paint_cluster(a, allowed, x, y, shadow, dark)
        made += 1
    return made, inked


def paint_bark(a: np.ndarray, allowed: np.ndarray, palette, seed: int, count: int) -> tuple[int, int]:
    rng = random.Random(seed)
    ys, xs = np.nonzero(allowed)
    points = list(zip(xs.tolist(), ys.tolist()))
    rng.shuffle(points)
    made = 0
    inked = 0
    for x, y in points:
        if made >= count:
            break
        if not (2 <= x < SIZE[0] - 3 and 2 <= y < SIZE[1] - 5):
            continue
        if rng.random() < .71:
            continue
        base = tuple(int(v) for v in a[y, x])
        dark = nearest_ramp(palette, base, -28, "bark")
        light = nearest_ramp(palette, base, 19, "bark")
        inked += paint_cluster(a, allowed, x, y, ((0, 0), (0, 1), (rng.choice((-1, 0, 1)), 2)), dark)
        inked += paint_cluster(a, allowed, x, y, ((1, 0), (1, -1)), light)
        made += 1
    return made, inked


def paint_stone(a: np.ndarray, allowed: np.ndarray, palette, seed: int, count: int) -> tuple[int, int]:
    rng = random.Random(seed)
    ys, xs = np.nonzero(allowed)
    positions = list(zip(xs.tolist(), ys.tolist()))
    rng.shuffle(positions)
    made = 0
    inked = 0
    for x, y in positions:
        if made >= count:
            break
        if x < 3 or y < 2 or x > SIZE[0] - 5 or y > SIZE[1] - 3:
            continue
        if rng.random() < .80:
            continue
        base = tuple(int(v) for v in a[y, x])
        tone = nearest_ramp(palette, base, rng.choice((-17, -12, 14)), "paving")
        # Tiny horizontal stone mineral/groove clusters.
        inked += paint_cluster(a, allowed, x, y, ((0, 0), (1, 0), (2, 0)), tone)
        made += 1
    return made, inked


def paint_flower_centers(a: np.ndarray, allowed: np.ndarray, palette, seed: int, count: int) -> tuple[int, int]:
    rng = random.Random(seed)
    ys, xs = np.nonzero(allowed)
    positions = list(zip(xs.tolist(), ys.tolist()))
    rng.shuffle(positions)
    made = 0
    inked = 0
    for x, y in positions:
        if made >= count:
            break
        if rng.random() < .77:
            continue
        center = nearest_ramp(palette, tuple(int(v) for v in a[y, x]), -28, "blossom")
        inked += paint_cluster(a, allowed, x, y, ((0, 0), (1, 0)), center)
        made += 1
    return made, inked


def reinforce_squirrels(a: np.ndarray, palette) -> None:
    # Native-pixel retouch only at the known two motionless squirrels.
    # Draw directly on array; preserve animal colors from source palette.
    near_black = min(palette, key=lambda c: sum((v - t) ** 2 for v, t in zip(c, (45, 45, 49))))
    warm_light = min(palette, key=lambda c: sum((v - t) ** 2 for v, t in zip(c, (224, 177, 150))))
    warm_mid = min(palette, key=lambda c: sum((v - t) ** 2 for v, t in zip(c, (158, 105, 87))))
    for x, y, col in (
        (180, 170, near_black),
        (184, 169, warm_light),
        (176, 166, warm_mid),
        (194, 164, near_black),
        (209, 164, near_black),
        (193, 167, warm_light),
        (211, 167, warm_light),
        (231, 173, warm_mid),
        (222, 148, near_black),
        (225, 146, warm_light),
        (242, 149, warm_mid),
    ):
        a[y, x] = col


def render(scene: str) -> dict:
    source = HERE / f"{scene}_detail_concept_v05_314x206.png"
    reference = Image.open(source).convert("RGB")
    if reference.size != SIZE:
        raise ValueError(f"Unexpected size: {source}")
    a = np.asarray(reference, dtype=np.uint8).copy()
    original = a.copy()
    palette = [tuple(int(v) for v in c) for c in np.unique(a.reshape(-1, 3), axis=0)]
    assert len(palette) == 64
    masks_by_material = masks(a, scene)
    cleaned = clean_trapped_pixels(a)
    count_leaf, leaf_px = paint_vegetation(a, masks_by_material["vegetation"], palette, 7001 if scene == "park_edge" else 7101, 850 if scene == "park_edge" else 1130)
    count_bark, bark_px = paint_bark(a, masks_by_material["bark"], palette, 7007 if scene == "park_edge" else 7107, 230 if scene == "park_edge" else 190)
    count_stone, stone_px = paint_stone(a, masks_by_material["paving"], palette, 7013 if scene == "park_edge" else 7113, 170 if scene == "park_edge" else 65)
    count_flower, flower_px = paint_flower_centers(a, masks_by_material["blossom"], palette, 7019 if scene == "park_edge" else 7119, 80 if scene == "park_edge" else 100)
    if scene == "secluded_shrubs":
        reinforce_squirrels(a, palette)
    image = Image.fromarray(a, "RGB")
    native = HERE / f"{scene}_native_material_review_v06_314x206.png"
    preview = HERE / f"{scene}_native_material_review_v06_4x.png"
    image.save(native, optimize=True)
    image.resize((1256, 824), Image.Resampling.NEAREST).save(preview, optimize=True)
    check = Image.open(preview).convert("RGB")
    assert ImageChops.difference(check, image.resize((1256, 824), Image.Resampling.NEAREST)).getbbox() is None
    edited = int(np.any(a != original, axis=2).sum())
    return {
        "scene": scene,
        "dimensions": image.size,
        "mode": image.mode,
        "palette": len(image.getcolors(1_000_000)),
        "isolated_pixel_cleanup": cleaned,
        "painted_clusters": {"leaves": count_leaf, "bark": count_bark, "stone": count_stone, "flowers": count_flower},
        "painted_pixel_attempts": leaf_px + bark_px + stone_px + flower_px,
        "changed_pixels_vs_v05": edited,
        "change_percent": round(100 * edited / (SIZE[0] * SIZE[1]), 2),
        "native_sha256": hashlib.sha256(native.read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    for name in ("park_edge", "secluded_shrubs"):
        print(render(name))
