# Chapter 05 / B02 — pavilion lawn + original restroom exterior

## V03 cleaner style direction after B04 approval

Nate flagged the recent scenes as over-dithered and over-colored, then approved
the low-speckle, reduced-palette B04 treatment as **“way better.”** The
following new versions carry that approved *style direction* into the already
accepted B02 compositions. Neither exact image is yet owner-selected as final.

| Scene | Low-dither candidate | Key protected detail |
| --- | --- | --- |
| Pavilion lawn | `pavilion_lawn_clean_v03_314x206.png` / `_4x.png` | Expo canopy, fixed black cable, bench, distant same two-door restroom, park paths |
| Front of restroom | `brick_restroom_front_clean_v03_314x206.png` / `_4x.png` | Exactly **two** front doors with pictograms, continuous brick side wall (an accidental extra side door was removed), upper shutter housing and sensors |

`b02_clean_v03_compact_native_comparison.png` shows **v02 vs v03 vs selected
Chapter 2** at true 314×206. Both v03 previews are RGB, opaque, **40 colors**
without dithering; each `_4x.png` is exactly 1256×824 nearest-neighbor.
Lossless composition/edit sources are retained as
`pavilion_lawn_clean_v03_lossless_source.webp` and
`brick_restroom_front_clean_v03_lossless_source.webp`.

Generation method: built-in image edits using the selected B04 clean style as
reference; then an explicit `-filter point -resize 314x206! -dither None
-colors 40 -type TrueColor -depth 8` ImageMagick reduction. The large source
and exact game-sized PNG are **design previews only**, not independently
hand-painted native pixel masters. Do not select/register/merge yet.

**Status:** Nate approved both **v01 compositions** in chat after the first
contact-sheet review. He then flagged **softness** in the native-size images.
The v02 hard-edge treatment below responds to that observation. It remains a
**candidate, not final selected native-grid art**, with no artwork registration
or gameplay integration. Branch/PR remains a draft.

## V02 hard-edge review — 2026-11-28

- [New 1× and exact 4× sheet with v01 softness comparison](b02_v02_1x_4x_crisp_review_sheet.png)
- [Equal-scale 4× vs. selected Chapter 2 native scenes](b02_v02_equal_4x_ch2_craft_compare.png)
- [Point vs. box vs. Lanczos sampling evidence](b02_v02_sampling_sharpness_review.png)

The second-pass high-resolution pixel-style edit preserves both locked scene
layouts and reduces bright greens toward olive/teal ramps. All three sampling
methods were inspected at actual native resolution. **Point/nearest** keeps
brick mortar, hard paving edges, bench contours, pavilion structure and leaf
clusters visibly sharper than the other reductions; this is the method used
for the v02 review candidates. The v02 314×206 images contain 64 RGB colors,
without dither. Their 1256×824 sheets are exact 4× nearest-neighbor.

| V02 native candidate | SHA-256 | Mode / colors |
| --- | --- | --- |
| `pavilion_lawn_native_sharp_candidate_v02_314x206.png` | `499d534f666e90bc9113bea4d7a3829ff8d675c6275983d04046362e7edc93e1` | RGB, 64 |
| `brick_restroom_front_native_sharp_candidate_v02_314x206.png` | `b30aad4c8493d8715c372b4cecdb4fa2743e8201cf74d1ff67af89f342807a7f` | RGB, 64 |

V02 provenance: each v01 concept was edited into a fresh detailed high-res
pixel-style **source sketch**, then resampled by native-point sampling and
palette-reduced without dither. Source sketches bundled as WebP;
`sharp_native_review_v02.py` regenerates all three sampling candidates,
and `render_b02_v02_checkpoint.py` produces the official v02 images and QA.
This is a distinct pixel-style interpretation but still **source-guided**, not
proof of a fully hand-authored native grid. The owner has approved v01
**composition**, not v02 final-image bytes. Do not select/register/merge it
until owner review and the permanent art-production quality gate are complete.

## One unchanged scene for multiple narrative states

| Proposed 314×206 anchor | Other story scene keys / situations using those exact pixels | Stable composition |
| --- | --- | --- |
| `security_park/pavilion_lawn` | `security_park/pavilion_stand` (representative questions); `security_park/control_cabinet` (cabinet settings); numerous wire-follow, shrubs, timing, hat, demonstration and distraction descriptions | Wide lawn, neutral display pavilion, bench, fixed black power cable, distant public restroom; no staff or mechanisms posed in a temporary state |
| `security_park/brick_restroom_front` | `security_park/brick_restroom_interior` (text-led transition until separate death art); door, waiting, lens inspection and hygiene-cycle narration | Same little brick restroom glimpsed at right in pavilion view, now close enough to see the shutter housing and sensor enclosure, but no moving shutter, status light, or occupant |

This implements proposed anchors **#3 and #4** of
`CH5_STATIC_SCENE_REUSE_PLAN_73.md`, currently in draft PR #49. The full
Chapter 5 target remains **33 static scene masters**; no new scene key or
state-specific image has been introduced.

## Images and review

- [B02 side-by-side: true 1×, exact 4×, selected Chapter 2 references](b02_v01_native_1x_4x_ch2_review_sheet.png)
- [B02 and selected Chapter 2 at identical 4× scales](b02_v01_equal_4x_ch2_style_compare.png)
- Pavilion: [314×206](pavilion_lawn_design_v01_314x206.png) / [1256×824](pavilion_lawn_design_v01_4x.png) / [high-res concept](pavilion_lawn_source_sketch_v01.webp)
- Restroom: [314×206](brick_restroom_front_design_v01_314x206.png) / [1256×824](brick_restroom_front_design_v01_4x.png) / [high-res concept](brick_restroom_front_source_sketch_v01.webp)
- Reproducible derived-reference generation and sheet: `prepare_b02_review.py`.

## Provenance and precision

The original compositions were generated from Chapter 5 B01 approved design
and Chapter 2 selected style references, then bundled as high-resolution WebP
concept sketches. The script downscales those concepts with Lanczos to exact
314×206, quantizes to **64 colors with no dither**, and creates exactly 4×
nearest-neighbor review images. These are mechanically reduced **design
references**, not hand-authored/native-grid rebuilt game art. No claim of
production-standard pixel craft is made. Original Chapter 2 assets are only
pictured on the presentation sheet, not modified or added as new assets.

| Design reference | Dimensions/mode | SHA-256 |
| --- | --- | --- |
| `pavilion_lawn_design_v01_314x206.png` | 314×206 RGB, 64 colors | `4e1b07ecaf94ed1ab51e44cfcf27201c5f1a21cd91613b34f2b2744119691e13` |
| `brick_restroom_front_design_v01_314x206.png` | 314×206 RGB, 64 colors | `3725888a5bfc0418f5ae8555e838758ffb7388e5e9e81e64036c9c93ee0a8691` |

The script asserts both sizes and the 4× nearest-neighbor bytes. Visual QA:
both native-size designs preserve a coherent approach path, consistent
building proportions/doors, and legible pavilion versus toilet silhouettes.
At 1× the tiny banner's word **EXPO** and both restroom door pictograms are
recognizable. Both images remain source-derived and must undergo intentional
native pixel-cluster reconstruction, Chapter 2 equal-scale craft comparison,
and owner approval before final selection.
The equal-scale check shows a brighter yellow-green/blue balance in B02 than
Chapter 2's more restrained olive/teal ramps; this is a targeted correction
for the native artwork pass after composition approval.

**Possible later geometry check:** This design shows two restroom doors and a
shared overhead shutter housing. Review the exact door/shutter mechanism in
the approved narrative before treating its depiction as production-locked.
