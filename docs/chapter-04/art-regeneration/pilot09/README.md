# Chapter 4 Restroom v07 — native-grid detail review

**UNSELECTED, draft-review artwork.** This is a selective cleanup of the v05/v06 conditional-state proxies, not a complete native-pixel redraw or an approved canonical replacement.

## Review images

- [All states at actual 1× with selected Chapter 2 and approved Chapter 5 B10](restroom_v07_native_detail_1x_overview.png)
- [Active leak with native-grid wall jet at 1× and exact 4×](restroom_active_leak_native_jet_v07_1x_4x_review.png)
- [Flood and Eddie/basket wake at 1× and exact 4×](restroom_flood_eddie_native_detail_v07_1x_4x_review.png)
- [Crane-suspended stall with cleaner hook at 1× and exact 4×](restroom_crane_stall_native_rig_v07_1x_4x_review.png)

## Changes

1. Added a hand-drawn wall fitting, water jet toward the opposite basin, and sparse splash clusters. The water layer sits **behind** the inherited worker sprites; the contained/braced state stays dry.
2. Added a restrained foam wake around Eddie's overturned towel basket without changing his inherited pose or the v06 flood footprint.
3. Replaced the muddled source-generated hook/cable area with crisp native-grid cable, drum, shackle and short slings. The suspended stall body itself remains unchanged.

The three source-derived foreground elements—the two plumbers, Eddie/basket and stall body—and the flood field **still require native-pixel craftsmanship** before production selection. The accepted empty Restroom v04 geometry and mechanically reduced saturation are unchanged.

## Technical QA

`python3 build_restroom_native_detail_review.py` reconstructs all detail overlays and review images. Tests assert:

- Native scene size **314×206**, opaque RGB; true **1256×824 nearest-neighbor** reviews.
- Active 55, flood 57, crane 55 RGB colors (maximum 64), using only the existing v05 57-color palette.
- Binary alpha for every temporary layer; exact pixel equality with v04 outside the combined action mask.
- No selected B2-18 assets, art registry, story JSON, private game or selected Chapter 2/5 reference modified.

**Review gate:** Judge leak origin/strength, whether the flood feels swift enough for the basket, and the hoist readability on the full 1× and exact 4× sheets. Native actor cluster cleanup and whole-state selection come later. This draft PR must not be merged or published as canonical artwork by this review step.
