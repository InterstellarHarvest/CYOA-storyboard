# Out of Order / Chapter 5 / B22 — evacuation demonstration and service-road landing

**Status: B22 scene candidates for Nate's visual review; not yet approved.**
B21 Boundary Walk V04 and Canal Towpath V01 were approved on 2026-11-29
and remain in their own unmerged draft PR. B22 does not change them.

## Current native-grid proofs

1. [B22 active scenes vs approved B21 boundary, B20 incident reception, B09 return and B03 pond — true 314×206](b22_v07_vs_approved_ch5_true_native.png).
2. [Evacuation spring bench V07 — true native 1× and exact 4×](evacuation_apron_v07_native_and_4x_review.png).
3. [Service-road landing V02 — true native 1× and exact 4×](service_road_landing_v02_native_and_4x_review.png).
4. [V06 vs V07 lever plate — failed microlettering replaced by simple selector markings, native crop at nearest-neighbor 8×](b22_lever_plate_v06_vs_v07_native_crop_8x.png).
5. [Red palette and spring simplification history, native 1×](b22_color_and_spring_corrections_native.png).
6. [Original dotted spring bands vs corrected solid leaf bands at exact 4× of the native crop](b22_leaf_spring_v02_vs_v03_native_crop_4x.png).
7. [Bench-back color correction history, native 1×](b22_upholstery_v03_to_v05_native.png).

## Story and interaction mapping

| Active design | Story uses | Required physical cues |
| --- | --- | --- |
| [`evacuation_apron_design_v07_314x206.png`](evacuation_apron_design_v07_314x206.png) | `security_park/evacuation_apron` / `ch5_grounds_evacuation_apron`, `ch5_grounds_spring_adjuster` | Ordinary full-size upholstered park bench permanently attached to a heavy grounded steel frame; **two visibly distinct curved leaf-spring stacks beneath**; single **red release lever**, an **unlettered two-position selector plate** and an **EMERGENCY EVACUATION / PLEASE BE SEATED** sign. A bypass maintenance path continues past the apparatus. The separated striped landing mat and sandbag are glimpsed **beyond the hedge**. The bench is not floating or detached. |
| [`service_road_landing_design_v02_314x206.png`](service_road_landing_design_v02_314x206.png) | `security_park/service_road_landing` / `ch5_grounds_launch_landing`, `ch5_grounds_service_road`; shared normal location for the failed-launch narration before fatal art is shown | Empty **red/cream striped mat with one ordinary burlap sandbag**, small embedded pressure plate, park fence and hedge behind, and an ordinary service road running toward buildings. The same background supports **successful launched arrival** and **safe on-foot departure**; it does **not** show either a person or aftermath. |

The fatal **OFF TARGET** has its own independent aftermath vignette (mat
undisturbed; sandbag intact; dropped shoe adjoining concrete, victim hidden
behind the landing edge). No death shoe, clothing or body is baked into this
normal reusable main background. No trucks, workers or invented NPCs.

## Native-grid palette and iteration history

- Both active candidates are **314×206 opaque RGB**. Review 4× proofs are
  exactly **1256×824 nearest-neighbor**, not softened or enhanced. No spatial
  dithering.
- The base is an economical **24-swatch approved B03/B07/B09 Chapter 5
  palette**. Two B10-approved red swatches are confined to the release lever
  and red mat stripes; a single previously approved B03/B07/B09 olive swatch
  protects the bench cushion from neutral-grey remapping. The final apron
  uses **27 approved swatches**; the landing uses **25**.
- The first apron and landing V01 conversions suppressed the intended red.
  V02 restored red using two approved B10 swatches. Apron V02's leaf springs
  retained overfine dotted bands, so **V03** simplified them to larger solid
  mechanical strips. V04 corrected accidental grey on the green upholstery;
  **V05** removed the last warm-colored flecks. **V06** attempted sharper
  microlettering on the adjustment plate, but it remained unreadable at the
  true game size. Active **V07** drops the miniature text entirely: two yellow
  indicator dots and two solid green position marks clearly suggest a
  two-position control. The meaning, **TEST LOAD** and **PASSENGER**, is already
  spelled out in the existing `ch5_grounds_spring_adjuster` inspection text and
  release/launch narration in `story/chapters/chapter-05.draft.json`.
  Do not add microlettering back to this main-scene asset. The V07 ImageGen
  plate region was isolated and composited over the V05 source (source-pixel
  window x908–1106, y634–772 at 1536×1024), preserving the bench, foliage,
  equipment, and background. The **landing V02**
  remains the active landing design. Earlier variants are archived solely
  for visual audit, not alternate approvals.
- Source-derived ImageGen candidates followed by nearest downsampling,
  fixed-palette quantization, geographically limited accent preservation and
  conservative near-tone cleanup; **not independently authored native-grid
  masters**. The original sources (including the full generated candidates
  and isolated-source composites for V06 and V07) and non-overwriting `prepare_review.py`
  proof builder are retained. Builder requires B03/B07/B09/B10/B20/B21
  reference directories supplied as arguments.

## Integration boundary

Nate has standing approval to upload review branches, not to integrate them.
Keep B22 **draft, unapproved and unmerged** until Nate sees the proof. Do not
select or register assets in `story/artwork.draft.json`, publish the storyboard,
change the private game, or modify earlier approved art. Fatality art remains
a distinct native presentation vignette; portrait dialogue backgrounds are
separately **564×278** and deliberately more detailed.
