# Chapter 5 — B15 fence-side restroom + control hut (review only)

**Status: B15 APPROVED by Nate on 2026-11-29** (reply: “good keep going”).
Approval covers fence-side restroom V02 and control hut V03, including their
native PNGs and exact nearest-neighbor 4× review proofs. Earlier pilots stay
archived and are not approved alternatives.
The earlier B14 V04 park backgrounds are approved separately. These B15
images are unselected art-review candidates only: no scene registry, narrative,
production assets, private game repository, or previous approved artwork is
changed here. Do not merge this draft PR without separate authorization.

## Proposed native scene images

| Story scene key | Native PNG (314×206) | True 1× and exact 4× proof |
| --- | --- | --- |
| `security_park/fence_side_building` | [`fence_side_building_design_v02_314x206.png`](fence_side_building_design_v02_314x206.png) | [`fence_side_building_v02_native_and_4x_review.png`](fence_side_building_v02_native_and_4x_review.png) |
| `security_park/control_hut` | [`control_hut_design_v03_314x206.png`](control_hut_design_v03_314x206.png) | [`control_hut_v03_native_and_4x_review.png`](control_hut_v03_native_and_4x_review.png) |

**Review first:**
[`b15_v02_final_vs_approved_ch5_true_native.png`](b15_v02_final_vs_approved_ch5_true_native.png)
compares both proposed B15 assets beside the approved B14 keeper hut,
B03 pond, B07 boathouse storage, and B09 property return at **true 1× size**.
Each larger 1256×824 preview is an exact nearest-neighbor enlargement of the
314×206 native art, not a separately rendered or softened picture.

## Palette and pixel QA

- The native art is opaque RGB, exact **314×206**, with no more than **40
  discrete RGB colors** and no spatial dithering.
- The shared color selection draws exact RGB pixel values from previously
  approved B03 `keeper_pond_clean_v02`, B07 `boathouse_storage_design_v03`,
  and B09 `property_return_design_v02` scenes. Their sampled set is shown in
  [`b15_exact_approved_ch5_palette.png`](b15_exact_approved_ch5_palette.png).
- The control hut's story-critical **red emergency switch** uses one restrained
  real RGB accent `(150, 78, 48)` from the approved B11
  `perimeter_complete_design_v03` death vignette. Only 188 native switch pixels
  receive this extra color; every other pixel retains its already matched
  B03/B07/B09 result. The final control-hut PNG still uses exactly 40 approved
  Ch5 source colors. The broad red-mapping V02 pilot is **rejected** because
  it introduced rusty red on furniture; proposed V03 fixes that drift.
- The fence-side restroom **V02** uses a focused source edit to enlarge and
  crisply spell **VACANT** on its green status panel. The v01 pilot remains
  only for provenance. No other signage is claimed as readable.
- `prepare_review.py` regenerates and validates native artwork, color limits,
  4× byte-identical proofs, and side-by-side comparison using the named
  approved reference folders. ImageGen source renders are included as
  `*_source_v01.png` and, for the sign edit, `fence_side_building_source_v02.png`.

## Narrative and reuse checks

**Fence-side building** (`fence_building_approach`,
`fence_building_staff_reader`, `fence_building_cable`,
`fence_building_trapped_occupant`, `rescue_brace`,
`other_toilet_directions`): show the closed toilet door with a green VACANT
indicator, staff reader, nearby service access, and partial perimeter fence.
Do **not** prematurely reveal the trapped worker, snapped toilet, or interior
brace. Text-led service-room and drainage-route actions may retain this same
unchanged exterior image under the approved reuse principle.

**Control hut** (`control_hut`, `shutdown_help`, `shutdown_director`,
`shutdown_staff`): reusable unoccupied exterior-facing room with desk fan,
demonstration leaflets, portable tree exhibit case, telephone, site plan,
window to the path, and emergency shutdown panel. The demonstrator speaks in
narration; no NPC foreground is baked into this main scene. A removable gate
key and later switch changes remain text-led, preserving a stable reusable
background.

Fatalities remain separate vignettes, and portrait/conversation backgrounds
remain **564×278** independently authored higher-detail assets with separate
transparent figures. This batch contains **two main scenes only**.

## Authorization

Nate previously granted blanket permission to **upload** artwork review
branches and draft pull requests. This is not permission to **merge**, select
canonical assets, edit the `story/artwork.draft.json` statuses, integrate in the
private game, or deploy. B15's V02/V03 visual approval is now recorded, while
merge and integration remain separately gated.
