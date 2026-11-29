#!/usr/bin/env python3
"""B01 art-director style experiment: muted ramps + finer native pixel detail.

This does *not* satisfy independent from-scratch pixel-art authorship: its
working layers were source-derived from v02 concepts. It makes a repeatable
v04 visual candidate for side-by-side evaluation against Chapters 2–4.
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops


HERE = Path(__file__).resolve().parent
SIZE = (314, 206)


def muted_color(rgb: tuple[int, int, int]) -> tuple[int, int, int]:
    r, g, b = rgb
    # Preserve luma: green canopies remain green but lose harsh saturation.
    if b > r * 1.18 and b > g * 1.12 and b >= 150:
        amount = 0.70  # Outdoor sky closer to approved Ch3 exterior skies.
    elif g > r * 1.07 and g > b * 1.04 and g > 74:
        amount = 0.86  # Botanical palette closer to Ch2 greenhouse greens.
    elif r > g * 1.2 and r > b * 1.16 and r > 150:
        amount = 0.92  # Keep small warm flowers/wood readable.
    else:
        return rgb
    luma = 0.213 * r + 0.715 * g + 0.072 * b
    return tuple(round(amount * c + (1 - amount) * luma) for c in rgb)


def scene(scene_id: str) -> dict:
    base = Image.open(HERE / f"{scene_id}_native_grid_review_v03_314x206.png").convert("RGB")
    dither = Image.open(HERE / f"{scene_id}_floyd_working_v04_314x206.png").convert("RGB")
    assert base.size == dither.size == SIZE

    a = np.asarray(base, dtype=np.uint8).copy()
    b = np.asarray(dither, dtype=np.uint8)
    # Reintroduce controlled fine steps *only* in botanical/bark material.
    # Dithering broad pavement creates stray pink pixels and clouds/sky
    # become grainy, both contrary to the established Chapter 2 language.
    af = a.astype(float)
    greens = (af[:, :, 1] > af[:, :, 0] * 1.075) & (af[:, :, 1] > af[:, :, 2] * 1.045) & (af[:, :, 1] >= 74)
    y = np.indices(greens.shape)[0]
    bark = (af[:, :, 0] > af[:, :, 1] * 1.18) & (af[:, :, 0] > af[:, :, 2] * 1.13) & (af[:, :, 0] < 195) & (af[:, :, 1] < 145) & (y < 145)
    detailed = greens | bark
    a[detailed] = b[detailed]

    # Shared 72-color source ramps stay indexed by *color*, so the same
    # remapping applies in both views. No blur/interpolation/resizing at 1×.
    pal = {tuple(rgb): muted_color(tuple(rgb)) for rgb in np.unique(a.reshape(-1, 3), axis=0)}
    out = np.empty_like(a)
    for source, target in pal.items():
        out[np.all(a == source, axis=2)] = target
    im = Image.fromarray(out, "RGB")
    native = HERE / f"{scene_id}_style_review_v04_314x206.png"
    large = HERE / f"{scene_id}_style_review_v04_4x.png"
    im.save(native, optimize=True)
    im.resize((1256, 824), Image.Resampling.NEAREST).save(large, optimize=True)
    rendered = Image.open(large).convert("RGB")
    assert ImageChops.difference(rendered, im.resize((1256, 824), Image.Resampling.NEAREST)).getbbox() is None
    fx = out[:, 1:, :] != out[:, :-1, :]
    fy = out[1:, :, :] != out[:-1, :, :]
    change = (np.any(fx, axis=2).mean() + np.any(fy, axis=2).mean()) / 2
    arr = out.astype(float) / 255
    sat = (arr.max(2) - arr.min(2)) / (arr.max(2) + 1e-8)
    return {"scene": scene_id, "colors": len(Counter(im.get_flattened_data())), "mean_saturation": round(float(sat.mean()), 3), "pixel_change": round(float(change), 3)}


if __name__ == "__main__":
    for key in ("park_edge", "secluded_shrubs"):
        print(scene(key))
