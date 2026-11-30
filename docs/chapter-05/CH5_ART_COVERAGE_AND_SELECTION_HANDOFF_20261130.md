# Chapter 5 art coverage and selection handoff — 2026-11-30

**Scope:** read-only reconciliation of the approved B00–B25 *review* branches with the Chapter 5 artwork demand and the owner-approved static reuse plan. **No artwork is selected, registered, merged, published, or integrated by this document.** The private game is untouched. Nate has standing approval for review-branch uploads, not for integration.

## Finding

The 56 existing Chapter 5 scene IDs have **candidate background coverage** through the 33 anchors in [static-scene reuse plan 73 (draft PR #49)](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/49). The six master keys that looked unpainted in a filename-only audit are **intentional unchanged-image/text-led aliases**, listed below; no new image should be commissioned for them without a scene-level reason and Nate's decision.

All **12 required death IDs** now have a reviewed candidate, including all six B25 deaths approved 2026-11-30 (B25 V04 for the lake pair). Both portrait/background pairs (B12–B13) and all five inventory-item slot/inspection pairs (B24) have also been reviewed. The approved artwork is still deliberately **unselected** in `story/artwork.draft.json`; that field is *not* a measure of whether a review image exists.

### The six apparent gaps are covered by unchanged reuse

| Canonical Chapter 5 scene ID | Planned carried/unchanged image | Review source | Required behavior |
| --- | --- | --- | --- |
| `lake_shore_path` | `lake_landing` | B05 | Retain the shore/landing frame through the longer on-foot route. |
| `drainage_channel` | `fence_side_building` | B15 | Describe channel travel in text without inventing a new camera. |
| `planting_bed` | `rising_fence` | B10 | Describe climbing into planting in text, unchanged fence image. |
| `foam_walkway` | `foam_lawn` | B10 | Describe grating and route choice against the same foam-lawn view. |
| `exhibit_wall` | `foam_lawn` | B10 | Describe the climb and exhibit-wall crossing without a new scene. |
| `maintenance_walk` | `evacuation_apron` | B22 | Carry the bench/apron view along the maintenance bypass. |

These exact aliases are specified in plan 73. **Do not rename or remove their canonical scene IDs** in the narrative. At future selection, register byte-identical image references or explicit carry behavior according to the current storyboard schema and validators.

## 33 planned anchor images: review package inventory

Names in the second column are the canonical planned *scene IDs*; some review files have shorter aliases (e.g. `restroom_rear`, `boat_onboard`, `bin_recess`). A review batch is **not** a production asset SHA. Freeze exact active candidate paths/bytes only during the separate selection gate.

| # | Static image anchor (`security_park/…`) | Review batch | # | Static image anchor (`security_park/…`) | Review batch |
| ---: | --- | --- | ---: | --- | --- |
| 1 | `park_edge` | B01 | 18 | `rising_fence` | B10 |
| 2 | `secluded_shrubs` | B01 | 19 | `fence_side_building` | B15 |
| 3 | `pavilion_lawn` | B02 | 20 | `foam_lawn` | B10 |
| 4 | `brick_restroom_front` | B02 | 21 | `control_hut` | B15 |
| 5 | `brick_restroom_rear` (`restroom_rear`) | B03 | 22 | `service_depot` | B10 |
| 6 | `keeper_pond` | B03 | 23 | `dispatch_yard` | B16 |
| 7 | `behind_the_stands` (`behind_stands`) | B04 | 24 | `quiet_garden` | B20 |
| 8 | `demonstration_yard` | B04 | 25 | `intrusion_yard` | B18 |
| 9 | `park_map` | B05 | 26 | `cordon_lawn` | B19 |
| 10 | `lake_landing` | B05 | 27 | `incident_reception` | B20 |
| 11 | `lake_security_boat` (`boat_onboard`) | B06 | 28 | `anti_loitering_walkway` | B18 |
| 12 | `boathouse_far_bank` | B06 | 29 | `evacuation_apron` | B22 |
| 13 | `boathouse_storage` | B07 | 30 | `service_road_landing` | B22 |
| 14 | `incinerator_bin` (`bin_recess`) | B08 | 31 | `boundary_walk` | B21 |
| 15 | `internal_gate` | B08 | 32 | `boathouse_restroom` | B07 |
| 16 | `later_park_paths` | B09 | 33 | `foam_rear_restroom` | B16 |
| 17 | `property_return_station` (`property_return`) | B09 | | | |

### Seven additional reviewed scene compositions/states

Review production exceeded the 33-anchor *planning budget* by seven additional candidates. Preserve all approved review files; **do not silently discard or auto-select these exceptions.** Selection PMO must decide whether each is a permitted scene-state exception or an optional replacement for text-led reuse, with Nate's eyes on any changed display behavior.

| Review batch | Additional candidate | Original plan 73 behavior it might supersede |
| --- | --- | --- |
| B07 | `boathouse_restroom_aftermath` | Separate collapse aftermath explicitly requested by Nate; normal `boathouse_restroom` remains intact. |
| B14 | `keeper_hut` | Planned reuse of `brick_restroom_rear`; distinct keeper-hut image also reviewed. |
| B14 | `runoff_channel_path` | Planned reuse of `later_park_paths`; distinct path image also reviewed. |
| B17 | `service_gate` | Planned carried `service_depot` through terminal. |
| B17 | `dispatch_gate` | Planned carried `dispatch_yard` through terminal. |
| B19 | `intrusion_underside` | Planned text-led underside using `intrusion_yard`. |
| B21 | `canal_towpath` | Planned carried `boundary_walk` through canal exit. |

Thus the current reviewed background inventory has **33 anchors + 7 extras = 40 distinct normal/state design candidates**, before alternate revisions retained as history. A simple count of unique PNG filenames without their review statuses will overcount further; it must not be used for selection.

## Other Chapter 5 artwork coverage

| Demand | Review provenance | Approved candidate scope / display rule |
| --- | --- | --- |
| 2 portraits + 2 conversation background layers | B12 representative, B13 keeper | Portrait backgrounds 564×278; independent foreground layers and real binary alpha. Distinct NPCs and poses. |
| 5 inventory items × two views | B24 | Five 96×96 RGBA hard-alpha slots and five 565×451 RGB inspections; V01 pairs owner-approved. Six visible inventory **slots** in game, not seven. |
| `dont_whiz` | B00 | Approved board-game-box fatality, not a generic ash/shoe scene. |
| `nothing_to_hide` | B08 | Bin ash/shoes aftermath vignette. |
| `closed_to_the_public` | B09 | Closed-gate death vignette. |
| `perimeter_complete`, `please_remain_dispersed` | B11 | Fence/foam aftermath vignettes. |
| `off_target` | B23 | Shoe beyond curb, intact landing mat and sandbag. |
| `squeaky_clean`, `read_only`, `clear_the_deck`, `bycatch`, `under_cover`, `padded_for_your_protection` | B25, [draft PR #76](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/76) | All six owner-approved 2026-11-30; **V04 lake pair**, **V01 other four**. 314×206 RGB, gameplay nearest 2×; 4× only for inspection. |

**Death count:** 1 + 1 + 1 + 2 + 1 + 6 = **12**, one stable image per canonical death key. B07 toilet-collapse aftermath is a *normal scene state*, not a thirteenth death key.

## Safe next gate (NOT executed)

1. **Evidence freeze:** inspect each B00–B25 review README and PR approval record; identify the exact owner-approved *active* file/version and hash. Source-derived native previews are not automatically hand-authored production masters. Reject superseded color/perspective/dither variants.
2. **Resolve seven extra state/angle decisions:** do not assume all seven should appear in gameplay or that the 33-anchor budget overrides later owner-requested art. Build a per-node exact-source mapping and get Nate's decision on ambiguous exceptions.
3. **Create a selection-only PR** on the correct integration branch, adding the exact reviewed native bytes and provenance with `tools/sync/register-art.mjs` or the current canonical selection workflow. Explicitly preserve all 56 scene IDs and approved carry/alias rules. Keep all prior-chapter asset bytes unchanged.
4. **Validate before proposing gameplay:** check Chapter 5 scene coverage, 12 popup death refs, portrait alpha/size, five item pairs, exact nearest-neighbor previews and 6-slot inventory assumptions, cross-chapter story compatibility, and art registry/schema checks.
5. **Separate integration authority:** no merge to public storyboard, no Pages publication, no private game changes, and no `integrated` flags without specific approval and executable QA evidence.

**Conclusion:** More speculative Chapter 5 drawings are not currently justified by the documented story keys. The next productive task is exact-byte selection and runtime mapping **planning**, not generation. This handoff leaves all assets, story data, registry statuses and draft PRs untouched.
