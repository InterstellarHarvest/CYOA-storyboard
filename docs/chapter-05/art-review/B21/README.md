# Out of Order / Chapter 5 / B21 — boundary stair and canal towpath

**Status: B21 Boundary Walk V04 and Canal Towpath V01 designs visually approved
by Nate on 2026-11-29.** Approval is for the pictured designs, not merge or
integration. The
B20 incident-reception V01 and Quiet Garden V01 designs were approved on
2026-11-29 and remain in their own unmerged draft PR. B21 does not touch them.

## Current native-grid proofs

1. [B21 V04 boundary + V01 towpath beside approved B20 garden, B19 cordon, B09 return and B03 pond at true 1×](b21_v04_vs_approved_ch5_true_native.png).
2. [Boundary walk and iron stair — V04 native 1× and exact 4×](boundary_walk_v04_native_and_4x_review.png).
3. [Canal towpath exit — V01 native 1× and exact 4×](canal_towpath_v01_native_and_4x_review.png).
4. [Boundary cleanup history V01–V04 beside approved B19 foliage, at true native 1×](b21_boundary_texture_v01_to_v04_native.png).

## Story use

| Active background | Node(s) | Compositional purpose |
| --- | --- | --- |
| [`boundary_walk_design_v04_314x206.png`](boundary_walk_design_v04_314x206.png) | `ch5_grounds_boundary_stair` / `security_park/boundary_walk` | The upper park-wall walk continues around the left bend, while a **separate iron stair through the wall** descends at right toward the canal. The battered sign bears the story's two consecutive notices: **PARK SECURITY DEMONSTRATION ENDS HERE** and the later-painted **ORDINARY HAZARDS RESUME**. Neither the stair nor the continuing upper path is blocked. |
| [`canal_towpath_design_v01_314x206.png`](canal_towpath_design_v01_314x206.png) | `ch5_grounds_towpath_exit` / `security_park/canal_towpath` | Seen from **below the same iron stair**, an empty continuous stone towpath runs between canal and high park wall toward ordinary city buildings beyond. This is a nonfatal chapter exit; there is **no bridge, boat, NPC or restroom** in the scene. |

Both backgrounds show the same connected geography from distinct angles, so
the optional decision to descend the stair is unambiguous. The sign is an
environmental prop; the story node continues to print its exact text in the
narration, independent of what is readable at 314×206.

## Native-grid and style controls

- **314×206 opaque RGB native**, **1256×824 exact nearest-neighbor 4×**,
  no post-upscale interpolation or extra detail.
- **24 colors each** for active boundary V04 and towpath V01, all copied from
  approved B03/B07/B09 Chapter 5 RGB swatches. No computational spatial
  dithering. Both use the same palette selection and near-tone cleanup as B20.
- Natural branches and irregular foliage, discernible boundary-path edges,
  readable stairs and railings, controlled stone and gravel textures, no
  overly fine checker patterns or pseudo-photoreal shading.
- Boundary **V01** retained too many isolated tiny sky/ground specks; **V02**
  cleaned the texture but dulled the natural greens; **V03** restored greens
  but exposed pale-sky alias flecks between leaves; active **V04** keeps the
  corrected foliage and larger ground clusters while giving the sky a solid
  approved blue. Earlier versions are audit-only, not competing selections.
- These are **source-derived design candidates** made with built-in ImageGen,
  then nearest-downsampled, palette-matched, and conservatively cleaned; **not
  independently hand-authored 314×206 masters**. Original source images and
  prior candidates are retained for audit. The `prepare_review.py` script
  rebuilds native images, 4× proofs and comparisons without overwriting
  divergent existing files. Supply B03/B07/B09/B19/B20 review directories.

## Integration boundary

Nate's standing authorization covers **upload to public art-review branches**,
and Nate has now approved B21 V04/V01 designs, but not integration. Keep this
PR **draft and unmerged**; no selection or edits to
`story/artwork.draft.json`, publication or private-game changes. No existing
approved art has been modified. Fatalities remain separate native-size
aftermath vignettes, not enlarged main backgrounds; the more detailed
564×278 portrait backgrounds retain their different canvas and workflow.
