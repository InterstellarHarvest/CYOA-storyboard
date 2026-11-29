# Chapter 05 / B02 — pavilion lawn + original restroom exterior

**Status:** newly prepared design references for Nate's next compact review,
**not final native art, not approved or selected**, no artwork registration or
gameplay integration. Branch/PR remains a draft.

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
