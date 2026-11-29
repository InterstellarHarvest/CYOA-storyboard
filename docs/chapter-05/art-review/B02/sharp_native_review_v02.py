#!/usr/bin/env python3
"""Compare crisp native-size reductions of separately edited B02 pixel-art sources.

The v02 images preserve the approved B02 geography while studying methods of
sampling the reauthored pixel-like high-res art. This is still a source-guided
candidate, not independently drawn on the native grid.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


HERE = Path(__file__).resolve().parent
SIZE = (314, 206)
FOUR = (1256, 824)
SOURCES = {
    "pavilion_lawn": HERE / "pavilion_lawn_pixel_style_source_v02.webp",
    "brick_restroom_front": HERE / "brick_restroom_front_pixel_style_source_v02.webp",
}
METHODS = {
    "point": Image.Resampling.NEAREST,
    "box": Image.Resampling.BOX,
    "lanczos": Image.Resampling.LANCZOS,
}


def font(n, bold=False):
    fn = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{fn}", n)


def sharpness(im: Image.Image) -> float:
    # Mean neighboring RGB-channel difference; higher edge variation is a
    # diagnostic of local contrast, not a proof of better pixel authorship.
    from numpy import asarray
    a = asarray(im.convert("RGB"), dtype="float32")
    h = abs(a[:, 1:] - a[:, :-1]).mean()
    v = abs(a[1:, :] - a[:-1, :]).mean()
    return round(float((h + v) / 2), 2)


def generate():
    for scene, path in SOURCES.items():
        original = Image.open(path).convert("RGB")
        # Use the bundled high-res pixel-style reference so the experiment
        # reproduces without any ephemeral generator output.
        for name, resample in METHODS.items():
            native = original.resize(SIZE, resample).quantize(
                colors=64, method=Image.Quantize.MEDIANCUT,
                dither=Image.Dither.NONE,
            ).convert("RGB")
            out = HERE / f"{scene}_sharp_{name}_review_v02_314x206.png"
            native.save(out, optimize=True)
            assert native.size == SIZE and native.mode == "RGB"
            print(scene, name, sharpness(native), hashlib.sha256(out.read_bytes()).hexdigest())


def compare():
    W, H = 2710, 1845
    canvas = Image.new("RGB", (W, H), "#101a24")
    d = ImageDraw.Draw(canvas)
    d.text((42, 26), "B02 / NATIVE SHARPNESS TEST", font=font(42, True), fill="#f4e6cb")
    d.text((42, 90), "V01 reference versus three v02 reduction methods; all images displayed at exact 2× nearest-neighbor", font=font(23), fill="#a6bec2")
    cols = [49, 719, 1389, 2059]
    names = ["V01 LANCZOS (soft)", "V02 POINT (crisp)", "V02 BOX", "V02 LANCZOS"]
    for scene_idx, scene in enumerate(SOURCES):
        top = 150 + scene_idx * 840
        d.rounded_rectangle((31, top, W - 31, top + 803), radius=12, fill="#20303b")
        d.text((52, top + 17), scene.upper().replace("_", " "), font=font(30, True), fill="#9bdabc")
        files = [HERE / f"{scene}_design_v01_314x206.png"] + [HERE / f"{scene}_sharp_{m}_review_v02_314x206.png" for m in METHODS]
        for x, name, path in zip(cols, names, files):
            n = Image.open(path).convert("RGB")
            assert n.size == SIZE
            d.text((x, top + 67), name, font=font(21, True), fill="#e7c4a2")
            d.text((x, top + 103), f"RGB  •  64 colors  •  edge score {sharpness(n)}", font=font(18), fill="#a6bec2")
            twice = n.resize((628, 412), Image.Resampling.NEAREST)
            canvas.paste(twice, (x, top + 143))
            d.rectangle((x - 1, top + 142, x + 628, top + 555), outline="#b4c8bd")
    d.text((53, 1810), "Inspection only. Method selection must also pass Chapter 2 material-craft comparison at exact 4×.", font=font(20), fill="#d7aa83")
    out = HERE / "b02_v02_sampling_sharpness_review.png"
    canvas.save(out, optimize=True)
    print(out)


if __name__ == "__main__":
    generate()
    compare()
