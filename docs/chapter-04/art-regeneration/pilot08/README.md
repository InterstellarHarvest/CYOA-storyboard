# Chapter 4 Restroom v06 — flood onset and third-stall crane lift

**DRAFT CONDITIONAL-STAGING PROXIES — UNSELECTED, NOT NATIVE-GRID PRODUCTION ART.**

This pass completes a **four-state Restroom design family**, following the two aligned B2-18 leak states in [pilot07](../pilot07/README.md), while keeping the accepted 314×206 v04 muted empty room invariant. The plumber/helper remain consistent with pilot07. No selected B2-18 reference or canonical image changes.

## Review order

1. [True 1× family: accepted empty room / active leak / new flood / new lifted stall, beside original B2-18 and approved Chapter 5 references](restroom_v06_flood_lift_1x_overview.png)
2. [Flood onset with Eddie and basket at 1× and exact full 4×](restroom_flood_eddie_v06_1x_4x_review.png)
3. [Third stall rising on a crane at 1× and exact full 4×](restroom_crane_stall_v06_1x_4x_review.png)

The standalone **314×206 RGB preview images** are [flood](restroom_flood_eddie_v06_1x.png) and [stall lift](restroom_crane_stall_v06_1x.png). The source-derived binary-alpha temporary overlays are [shallow flood field](restroom_flood_floor_registered_overlay_v06_1x.png), [Eddie on an overturned towel basket](restroom_eddie_basket_registered_overlay_v06_1x.png) and [crane-suspended third stall](restroom_crane_stall_registered_overlay_v06_1x.png). Full-resolution transparent ImageGen source images and the reproducible builder are also included.

## Narrative registration

| Story beat | Temporary action | Fixed art |
| --- | --- | --- |
| `hotel_valve_flood` | Active-leak actors and thin stream remain; gray-teal floor water surges forward; Eddie drifts by on a loaded overturned towel basket | Reusable bathroom from v04 and inherited v05 actors |
| `hotel_stall_crane_success` / preceding stall-crane action | An *additional third stall enclosure* dangles from an overhead hook at the right edge; it is not one of the two visible fixed stall doors | Two central doors, exposed right toilet, all other architecture, and the same worker pair |

The current hanging pod is a narrative **staging proxy**, not a definitive depiction of the player gripping its frame. If the successful escape or fatal fall needs a closer shot, that should be a separately authored action/fatality illustration rather than trying to make the 314×206 reusable bathroom carry the entire close-up action.

## Verified constraints

- Exact baseline images: [pilot07 active](../pilot07/restroom_active_leak_v05_1x.png) for flood; [pilot07 contained](../pilot07/restroom_contained_workers_v05_1x.png) for lifting. These themselves share the byte-locked muted empty v04 room.
- Flood layer x=0–313, y=158–205; Eddie on basket x=187–235, y=142–195. Lift layer begins at x=260, y=11 and extends through the **right edge**, similar to the existing selected B2-18 staging. The two fixed stall doors remain unchanged except where a temporary foreground object might overlap their screen space.
- 314×206 opaque RGB outputs, **57 colors flood** and **55 colors lift**. New cutout colors remap only to the existing 57-color active palette. No previous background pixels are globally recolored. All temporary overlays are registered with strictly binary alpha.
- Tests prove every pixel **outside each new temporary-layer mask** equals its pilot07 state image. All 1256×824 exact-4× review images are nearest-neighbor integer expansions; no blur or interpolation.
- Water/basket/third-stall cutouts were ImageGen-created, alpha-masked, nearest-sampled and mechanically palette-registered. These are **pixel-scale visual diagnostics**, not evidence of independently authored native-grid pixel craftsmanship. Particularly at 4×, the water contour, Eddie's stance and stall hook corners need intentional hand cleanup.
- Build with `python3 build_restroom_flood_lift_review.py` after pilot05–07 and the original selected B2-18 refs are available.

## Reference and approval boundary

Continue using selected Chapter 2 craft references and owner-approved Chapter 5 designs as **equal-quality references**. [Pilot07's native style board](../pilot07/restroom_v05_ch2_ch5_b10_b11_native_style_board.png) now includes approved Chapter 5 B10's main-scene design and B11's subsequently approved low-saturation death-vignette designs. New Ch5 B12/B13 portrait drafts are distinct in purpose and not assumed approved. Refresh the latest actually owner-approved Ch5 examples before another Chapter 4 art batch.

The whole Restroom's **architectural layout is accepted** and its saturation has been mechanically toned down. The **conditional scenes are unselected proxies** with technical registration checks, not artistic/narrative final approval. Before any canonical art replacement: owner should inspect the four-state 1×/4× family at once, confirm the leak direction/strength and Eddie/crane staging, then a native pixel artist should rebuild/tidy the individual clusters on the 314×206 grid. Preserve approved B2-18 originals until replacement states are jointly selected and regression tested. No story/registry/private-game changes, merges or publication.
