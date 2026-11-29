# Chapter 5 — B14 keeper hut and runoff channel path (review only)

**Status: B14 V04 APPROVED by Nate on 2026-11-29** (reply: “good. continue”).
Approval applies to both palette-matched native scenes and their exact-4×
review enlargements; V01–V03 remain superseded calibration pilots.
This folder stages artwork proofs only. It makes no changes to the production art,
scene registry, or Chapter 5 narrative, and does not select any asset for the game.

## Scenes to review

| Story scene key | Proposed native artwork | True 1× + exact 4× proof |
| --- | --- | --- |
| `security_park/keeper_hut` | [`keeper_hut_design_v04_314x206.png`](keeper_hut_design_v04_314x206.png) | [`keeper_hut_v04_native_and_4x_review.png`](keeper_hut_v04_native_and_4x_review.png) |
| `security_park/runoff_channel_path` | [`runoff_channel_path_design_v04_314x206.png`](runoff_channel_path_design_v04_314x206.png) | [`runoff_channel_path_v04_native_and_4x_review.png`](runoff_channel_path_v04_native_and_4x_review.png) |

Compare both proposed scenes **at true native 314×206** against the approved
B03/B07/B09 Chapter 5 scenes in
[`b14_v04_vs_ch5_ch2_true_native.png`](b14_v04_vs_ch5_ch2_true_native.png).
The before/after comparison is
[`b14_v01_vs_v04_approved_palette_native.png`](b14_v01_vs_v04_approved_palette_native.png).

## Palette correction

Nate's latest note was to **match the approved Chapter 5 color palette** after
the first B14 pass looked too saturated. V04 is derived from a newly calibrated
render of the *same scene compositions*, with its pixel colors mapped, without
spatial dithering, to a set of exactly 40 RGB swatches sourced from actual pixels
in these previously approved native scene assets:

- B03 — `keeper_pond_clean_v02_314x206.png`
- B07 — `boathouse_storage_design_v03_314x206.png`
- B09 — `property_return_design_v02_314x206.png`

[`b14_exact_approved_ch5_palette.png`](b14_exact_approved_ch5_palette.png)
shows the 40 swatches. Both V04 output files are opaque RGB, **314×206**, use
no more than these exact 40 approved-reference colors, and each 1256×824 proof
is an **exact 4× nearest-neighbor enlargement** (no smoothing or invented
intermediate colors). The original 1× native image is the art asset; the 4×
version is a review zoom only.

Archived V01–V03 iterations are retained for color-calibration provenance, not
current approval choices; their small proof sheets are named
`*_v01_v02_v03_palette_pilot.png` and
`*_v02_v03_v04_palette_calibration.png`. The calibrated ImageGen inputs are
`*_source_v03.png`. `prepare_review.py` rebuilds and validates proofs from the
three approved sources.

## Scene/narrative and asset boundaries

- **Keeper hut:** Maintenance hut and yellow cloth on hook; restroom behind;
  near the keeper conversation and runoff route. The previously approved
  564×278 park-keeper *portrait background* is a distinct closer framing. No
  NPC is painted into this reusable 314×206 main scene.
- **Runoff channel path:** Narrow paved path behind exhibition plots, a defined
  drainage channel and metal grille, proceeding toward the property-return
  route. No gameplay branch, new footbridge, or new destination is introduced.
- Death/fatality art remains vignette work and is not included in this batch.
  Portrait backgrounds retain their different wider dimension and higher detail.

This visual approval does **not** authorize merging, registering, or exporting
the images to the production repository. Keep this PR draft and the review
assets isolated until separately instructed.
