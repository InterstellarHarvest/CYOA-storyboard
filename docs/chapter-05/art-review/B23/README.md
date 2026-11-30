# Out of Order / Chapter 5 / B23 — OFF TARGET fatality aftermath

**Status: V01 candidate for Nate's visual review; not yet approved.**
This is one distinct fatality vignette, not another normal location scene.
The preceding B22 Evacuation Apron V07 and Service-Road Landing V02 remain
on their separate draft review PR; their files are unchanged.

## Review in the actual presentation sizes

1. [OFF TARGET at its **actual in-game 2× (628×412)**](off_target_v01_actual_gameplay_2x_review.png).
2. [True native 1× (314×206) plus exact 4× pixel inspection](off_target_v01_native_and_4x_review.png).
3. [B23 vignette beside B22 landing and approved B11/B08 Chapter 5 fatalities at true 1×](b23_off_target_vs_approved_ch5_native.png).

## Story and art contract

| Candidate | Usage | Readable aftermath cues |
| --- | --- | --- |
| [`off_target_vignette_design_v01_314x206.png`](off_target_vignette_design_v01_314x206.png) | `deathScreens:security_park/off_target`, shared by `ch5_grounds_fatal_off_target` for both direct and PASSENGER-adjusted failed launches | **Undisturbed red/cream striped landing mat**, intact **single burlap sandbag**, and **one empty chestnut leather shoe** on the adjoining concrete just beyond the mat's curb. Victim is entirely concealed behind the landing edge/outside this frame. No face, limbs, blood, gore, broken sandbag, damaged mat, flying bench, or added character. |

The approved death popup supplies the title **OFF TARGET** and description
“The evacuation succeeds. The landing is outside the equipment's remit.”
Neither the title nor UI is baked into this image. The ordinary reusable B22
landing scene remains clean and supports safe arrival and walk-out paths.

## Native-grid and palette checks

- Native **314×206 opaque RGB** design V01, **39 colors**, no spatial dither.
- Actual fatality presentation: **628×412 exact nearest-neighbor 2×** inside
  the larger death popup. The **1256×824 4×** asset is only for close inspection,
  never the in-game fatality display scale.
- Source-derived ImageGen still-life is downsampled once using nearest and
  an economical nondithered palette. B22/B10-approved mat red and B11-approved
  chestnut shoe tones are geographically protected to avoid desaturation.
- Story key, labels and detail level were cross-checked against B22 normal
  landing V02, B11 Perimeter Complete V03 and Please Remain Dispersed V01,
  and B08 Nothing to Hide V03. The last three are tight aftermath precedents,
  not full-room establishing shots.
- Source, native design, exact 2× and exact 4× exports, 1×/4× sheet,
  2× gameplay proof and the true-native comparison are included. Run
  `prepare_review.py` with `--b22-dir`, `--b11-dir`, and `--b08-dir` pointing
  to these reference batches to verify and reproduce the proofs.
- These are **source-derived design candidates**, not independently
  hand-authored native-pixel production masters.

## Integration boundary

**Review-only.** Keep B23 draft, unapproved, and unmerged until Nate approves.
Do not touch `story/artwork.draft.json`, game artwork selection, the private
game, published storyboard, prior approved review pixels, portraits, or main
scene files. The B22 normal scene and this B23 fatality serve different
story/artwork slots.
