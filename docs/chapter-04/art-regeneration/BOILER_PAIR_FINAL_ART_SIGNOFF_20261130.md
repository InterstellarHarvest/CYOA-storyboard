# Chapter 4 Boiler pair — final production-art signoff (2026-11-30)

**OWNER APPROVED THE EXACT TWO PILOT 59 MAIN-SCENE IMAGES AS FINAL PRODUCTION
ARTWORK. INTEGRATION IS NOT AUTHORIZED.**

After reviewing the Pilot 60 native-scale acceptance board, Nate was asked:

> Are you satisfied with these two images as final production artwork, or
> would you prefer a comprehensive manual pixel-art redraw first?

Nate replied **“Yes.”** In the context of this either/or question, this is
recorded as **yes to the first option**: the current P59 files are visually
accepted as production artwork *without requiring another comprehensive
manual repaint*. This is the explicit final-art decision that prior “good,”
“continue,” and approval of working directions did **not** provide.

## Exactly selected review files

The approval binds to **these exact PNG bytes**, not any newer experiment or
future recompression. Each image is opaque 314×206 RGB, exactly 48 colors,
with a pixel-identical nearest-neighbor 1256×824 review companion.

| Scene / node reuse | Final approved 1× image in this review PR | SHA-256 (1×) | Exact 4× SHA-256 |
| --- | --- | --- | --- |
| **Boiler Access** — 2 Chapter 4 nodes | `pilot59/boiler_access_material_clusters_v04_48c_1x.png` | `01bc60ee2176cde40de964d4e1054e738c90d2a1f4de987a57e7b92fd2e2e0b7` | `a2ac7a59ed4d50a251e368abbdb63e2c1f8abb1c3e87b0eeed7843b2cf666b4d` |
| **Boiler Room** — 5 Chapter 4 nodes | `pilot59/boiler_room_material_clusters_v06_48c_1x.png` | `ba6faf8bb5b93fad0c24429a5d2730dd3483e3f427bc37baadef3bd22381796f` | `8c184053a55ac6c31689e2267038d51e1ce88cc8e9bedacb43b3ea13b01fd923` |

### Stable approved visual references

- [Both candidates at native 1× beside approved Ch2/Ch5](https://raw.githubusercontent.com/InterstellarHarvest/CYOA-storyboard/e917e7c49ec263150adb543f44ba96193b2f0135/docs/chapter-04/art-regeneration/pilot59/boiler_pair_material_clusters_1x_ch2_ch5_comparison.png)
- [Boiler Access final 1× + exact 4×](https://raw.githubusercontent.com/InterstellarHarvest/CYOA-storyboard/e917e7c49ec263150adb543f44ba96193b2f0135/docs/chapter-04/art-regeneration/pilot59/boiler_access_material_clusters_v04_48c_1x_exact4x_review.png)
- [Boiler Room final 1× + exact 4×](https://raw.githubusercontent.com/InterstellarHarvest/CYOA-storyboard/e917e7c49ec263150adb543f44ba96193b2f0135/docs/chapter-04/art-regeneration/pilot59/boiler_room_material_clusters_v06_48c_1x_exact4x_review.png)
- [Pilot 60 close-up story/state acceptance board](https://raw.githubusercontent.com/InterstellarHarvest/CYOA-storyboard/a4b8d09db570432a5bb58bc00d4402007cd15a8c/docs/chapter-04/art-regeneration/pilot60/boiler_pair_native_finish_readiness_1x_detail_board.png)

## Provenance and separation of approvals

The original P56/P57 frames were derived from image-generated sources with
nearest/undithered palette reduction. Pilots 58–59 then made small,
deterministic corrections **on the actual 1× pixel grid**. This provenance
does **not** change: the final approved P59 images should not be described as
independently hand-painted from a blank native-grid canvas. Nate has now
explicitly accepted their **visual quality** as production artwork anyway.

The Pilot 60 read-only gate verified that the two scenes serve precisely
**seven** Chapter 4 nodes: both Boiler Access beats include two porters/LOT 31;
all four Boiler Room dialogue beats have the engineer, while its fatal beat
references a separate ending illustration. No new conditional background is
needed for this pair. The engine-room plaque remains narratively identified;
do not cram illegible microlettering into the main scene.

## Operational gates, still locked

- **Art visual production selection:** **APPROVED (2 of 16 Chapter 4 scene
  environments)** — specific P59 paths and SHA-256 values above.
- **Selected-asset promotion/integration:** **NOT AUTHORIZED (0 of 16)**.
  Existing `assets/selected/art/scenes/grand_bellevue/boiler_access.png` and
  `boiler_room.png` remain byte-for-byte unchanged.
- **Story / artwork registry / private game:** NO CHANGE authorized.
- **PR #60:** remains a **draft** review/approval record. No merge, release,
  publication or branch deletion authorized.
- **Other Chapter 4 environments/states:** prior review-direction approvals
  stand, but none receive final native production-art approval from this
  Boiler-only answer.

When integration is *separately requested*, promote only these exact two P59
1× RGB files, preserve the seven-node scene references, run the storyboard
asset/route checks, and seek the distinct repository/game integration approval.
The matching machine-readable [selection manifest](BOILER_PAIR_FINAL_ART_SELECTION_20261130.json)
provides immutable checksums for that later work.
