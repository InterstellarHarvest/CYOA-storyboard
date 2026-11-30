# Out of Order / Chapter 5 / B17 — two distinct exit gates

**Status: Nate approved the B17 dispatch-gate V02 and pedestrian service-gate V02 designs on 2026-11-29** ("Good. Keep going"). Visual design approval only, not canonical selection or native-grid hand-authorship.
Nate approved the previous B16 restroom/dispatch and B10 service-depot
designs on 2026-11-29. These **two new B17 V02 scenes are now visually approved**.
The first B17 V01 pilot was specifically challenged because the leaves and
color did not look like previous approved Chapter 5 art. It remains as a
rejected comparison, not a selected candidate. V02 changes foliage and color
against approved **B03 pond and B09 property-return** references.

## Review first

1. [V01 versus revised V02 with approved B09 and B03 — all true native 314×206](b17_v02_foliage_palette_correction_true_native.png).
2. [V02 two scenes with B16 dispatch, B10 depot, B09 return and B03 pond — all true native](b17_v02_vs_approved_ch5_true_native.png).
3. [Dispatch loading exit V02 — native 1× and exact 4×](dispatch_gate_v02_native_and_4x_review.png).
4. [Pedestrian service exit V02 — native 1× and exact 4×](service_gate_v02_native_and_4x_review.png).

## Story and camera

| Active source-derived native review image | Story art key | Specific visible narrative content |
| --- | --- | --- |
| [`dispatch_gate_design_v02_314x206.png`](dispatch_gate_design_v02_314x206.png) | `security_park/dispatch_gate` | `dispatch_gate_exit`: at the far end of B16's covered dispatch yard, a **wide industrial roll-up loading gate is open**. One low trolley with a packed shrub crate moves across the threshold; the yellow path leads to an ordinary public footway and neighboring buildings. The call for another replacement shrub stays off-screen. Not a delivery truck or a second crowd scene. |
| [`service_gate_design_v02_314x206.png`](service_gate_design_v02_314x206.png) | `security_park/service_gate` | `service_gate_exit`: an **outdoor human-scale pedestrian gate** behind B10's depot. A quiet service lane passes stacked paving slabs and uprooted, unplugged tree modules with their black power cables neatly coiled around their trunks. The gate is ordinary and opens onto a public footway. No new security demonstration or new NPC. |

The two exits are intentionally different in scale, construction, camera and
silhouette. There is no new optional gate, truck, mechanic portrait, or
protagonist in either main-scene background. Each is a single background for
one terminal narrative node, and no Chapter 6 setting is invented.

## Palette and texture control

- **314×206 opaque RGB** native design; **exact 1256×824 nearest-neighbor 4×**.
- **23 distinct RGB colors** per current active V02 scene, all actual sampled
  swatches from previously approved B03/B07/B09 artwork. Zero applied spatial
  dithering. A conservative two-pass cleanup connects only tiny islands of
  near-tone colors at the native pixel grid, preserving strong outlines.
- ImageGen authored larger source compositions, then a deliberate V02 edit of
  the **leaf shapes and color distribution**. The original V01 has too-round,
  flat, bright green "lollipop" canopies. V02 uses B03/B09's irregular branch-
  supported silhouettes, mixed dark green/olive/teal leaf clusters and a
  calmer sky, with the same gate and prop geometry. See the direct before /
  after sheet; the 23-color limit alone does not explain the new foliage.
- These are **source-derived design candidates**, not independently
  hand-authored native-grid masters. `prepare_review.py` reconstructs every
  native image, proof and approved-reference comparison without overwriting
  differing files.

## Approval boundary

Nate has granted standing permission for art-review branch and draft-PR
uploads. Both V02 B17 images have Nate's visual design sign-off. Do not merge, select,
register in `story/artwork.draft.json`, publish, or integrate into the private
game. Earlier approved B03/B07/B09/B10/B16 files stay untouched. Fatality
screens are separate 314×206 *aftermath vignettes*, not 4× images; portrait
backgrounds are separate, more detailed 564×278 assets, not these main scenes.
