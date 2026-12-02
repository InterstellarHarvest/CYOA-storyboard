# Chapter 4 Restroom v08 — Eddie identity and flood-story staging

**DRAFT DESIGN PROXY. Not selected, not approved production pixel art.**

This pass corrects a narrative/identity defect in the otherwise accepted muted Restroom: the inherited v05 plumber/helper cutout made both workers look similar, and v06–v07's flood version accidentally contained **two Eddies** (one by the sinks and a second floating by on a towel basket). The new family honors the existing Chapter 4 story and selected Eddie portrait while keeping the accepted room untouched.

## Review first

1. [Complete four-state 1× family, crane/hatch and selected Ch2/approved Ch5 style references](restroom_v08_four_state_1x_overview.png)
2. [Young Eddie with older plumber: active water-jet state at full 1× and exact 4× beside prior v07](restroom_active_v08_1x_4x_review.png)
3. [One Eddie only: basket flood state at full 1× and exact 4× beside prior v07](restroom_flood_v08_1x_4x_review.png)
4. [Crane-stall with temporary ceiling access hatch at full 1× and exact 4×](restroom_crane_v08_1x_4x_review.png)

The opaque 314×206 RGB scenes and their standalone 1256×824 exact-nearest 4× outputs are separately saved. `restroom_contained_v08` shares the same two actors but has **no active water**.

## Changes and narrative staging

| State | Actors/effects | Continuity |
| --- | --- | --- |
| Empty/restroom base | None | Accepted v04 architecture and 85%-saturation palette, byte-identical |
| Contained / `hotel_valve_braced` | Older kneeling plumber + young standing Eddie | Distinct silhouettes and outfits; no leak spray |
| Active leak | Same two workers, v07 pipe fitting and spray | Jet emerging below third sink toward other basin |
| `hotel_valve_flood` | **Plumber only at sinks**, water field, **one Eddie riding the towel basket** | Removes the physically impossible duplicate Eddie |
| Stall-crane action / `hotel_stall_crane_success` staging proxy | Older plumber + young Eddie; suspended additional stall | Temporary small ceiling hatch above hook; fixed two middle doors unchanged |

Eddie's identity derives from the **selected** `hotel_plumber_assistant/pleased.png`: young, slim, clean-shaven, dark curly hair, peaked work cap and blue-gray work shirt. The plumber retains the established kneeling beige-shirt/brown-overall, older mustached impression. They have deliberately different proportions, posture, clothing, gestures and head shapes. The standing Eddie is a new transparent ImageGen **source-derived** design registered to native scale; he is not hand-authored final pixel art.

The alternative purely hand-pixel `restroom_eddie_young_native_sprite_v08_1x.png` was tested but **rejected as too chunky and flat** compared with Ch2. It is retained solely as an honest trial record, not shown as an active sprite. The source-derived full-resolution transparent Eddie concept is preserved as `restroom_eddie_action_transparent_imagegen_source_v08.png`; the accepted pilot06 backdrop and approved refs are untouched.

## Exact-pixel checks

- Reproduce with `python3 build_restroom_identity_and_staging_review.py` using the preserved generated source and pilot06–09 assets.
- Every resulting scene is **314×206 opaque RGB**, with exactly **57 unique colors** (limit 64); all overlays have strictly binary alpha.
- RGB colors are chosen only from v05's original 57-color palette plus four restrained blue/slate shades to distinguish Eddie without saturation drift.
- Outside each unioned temporary-action mask, background pixels are **identical to accepted v04**. All 4× reviews use exact integer nearest-neighbor pixels with no blur or dithering.
- The flood uses the v06 water/Eddie-basket concepts and v07 native-grid wake, but omits the standing Eddie entirely.

## Still not a production selection

The art should be judged at 1× and full exact 4× for Eddie's identity and human scale against the approved portrait, leak staging, flood speed/basket, hoist hatch, and Chapter 2/approved Chapter 5 craft level. The kneeling plumber, new standing Eddie, basket rider, wave field and suspended stall are not **independently native-grid authored** throughout. Pixel-cluster refinement or redrawing and whole-state approval are required before selected B2-18 files could ever be replaced.

This is a draft review branch only. There are **no changes** to the selected art, original B2-18 assets, story JSON, registry, private game, merge or publication.
