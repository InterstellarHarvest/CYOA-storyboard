# Pilot 67 — six conditional Chapter 4 action concepts, registered v02

**UNSELECTED BATCH FOR ONE OWNER REVIEW.** Nate accepted the targeted
[Pilot 66](../pilot66/README.md) flood rider/basket v02 with **“it's ok,
lets continue”** (2026-12-01). That remains acceptance of a *working review
direction*, not a final native-art production approval.

This packet addresses narrative-specific figures and large moving props
missing from the approved **reusable empty scene masters**. The first
ImageGen edit source studies are deliberately preserved but **not** suitable
as registered state artwork: their backgrounds redraw across the entire
frame. The second, recommended **registered v02 review composites** use
coarse source-derived action masks over **byte-identical approved empty
backgrounds outside the mask**. These are not finished production overlays.

## Review all six together

- [All six registered 314×206 1× composites vs approved empty backgrounds](pilot67_six_registered_1x_approved_vs_action_review.png)
- [Six registered exact-nearest 4× action details vs approved backgrounds](pilot67_six_registered_exact4x_action_detail_review.png)
- [Unregistered full-frame generated v01 alternative sheet — diagnostic, **not** recommended for integration](pilot67_six_action_1x_empty_vs_conditional_review.png)

| Scene, story beat | Registered candidate | New action content, existing palette / changed native pixels inside coarse mask |
| --- | --- | --- |
| Service Alley: Pavilion service entrance | `service_alley_sofa_action_v01_registered_v02_1x.png` | Two distinct men carrying one oversized sofa plus third worker pushing wedding decorations trolley. **40c; 11,443 px.** |
| Service Alley: later delivery entrance | `service_alley_truck_action_v01_registered_v02_1x.png` | Delivery truck reversing, arguing driver and florist with huge flowers, wedding-cake crate on its **side**. **40c; 17,178 px.** |
| Loading Lane: hotel entry | `loading_lane_stair_crew_v01_registered_v02_1x.png` | Two workers guiding the **existing** enormous staircase off the truck; `GRAND BELLEVUE` and `RESTROOMS` remain protected. **40c; 3,928 px.** |
| Loading Dock: moving equipment | `loading_dock_cake_trolley_v01_registered_v02_1x.png` | Distinct foreman pointing while a worker wheels the wedding cake trolley toward the freight lift. Piano, chandelier crate and both lift doors retained. **40c; 4,862 px.** |
| Ballroom: `hotel_bridal_organizer` | `ballroom_organizer_florist_v01_registered_v02_1x.png` | Organizer with **three clipboards** and gesturing florist; no permanent wedding guests. **64c provisional baseline; 9,176 px.** |
| Upper Salvage: `hotel_upper_salvage_arrival` | `upper_salvage_clerk_action_v01_registered_v02_1x.png` | Single practical clipboard clerk near stairs; one **empty** stall still suspended from **two** cables; no player figure. **40c; 4,370 px.** |

These six conditionals reuse the existing room staging. They do **not** add
NPCs to the default reusable backgrounds. The truck scene's first generated
crate stood upright despite the story's joke; a corrective source v02 places
it sideways. The discarded source v01 was not committed.

## Source retention and pixel QA

From the repository root:

```bash
python docs/chapter-04/art-regeneration/pilot67/build_six_conditional_action_concepts.py
python docs/chapter-04/art-regeneration/pilot67/build_six_registered_action_composites.py
```

The first script SHA-256-locks each approved 314×206 source and the six
ImageGen-generated source PNGs (native ratio about 1548×1016). It reduces
them via **nearest-neighbor** to 314×206 and undithered median-cut
40/48/64c concept studies, with separate exact 1256×824 nearest 4× files.
These raw full-frame v01 studies **change the whole background**, so **do
not integrate them**.

The second script paints coarse binary action-area masks, remaps each new
pixel to the **pre-existing approved base palette**, then composites over
the approved base. It verifies **every single pixel outside its action
mask is byte-identical to the approved scene**, no new palette colors,
314×206 opaque RGB, exact 1256×824 nearest 4× round-trip, and writes
separate `*_coarse_action_mask_v02_rgba.png` diagnostic layers with 0/255
alpha. A mask may still cover small patches of source-derived background
between characters. They are deliberately **not final cutout sprites**.

Concept prompts were exact scene-preservation edits with these six story
briefs: two sofa movers plus decorations trolley; reversing delivery van,
florist and sideways cake crate; two staircase-unloading workers; moving
cake trolley and pointing foreman; clipboard organizer with florist; one
practical salvage clerk. All prompts required the approved camera, signs,
NPC scale and restrained Chapter 2–density pixel style. The source PNGs
are retained for design provenance and later manual extraction.

## Remaining gates

1. Owner eye on **all six visual staging directions together**, especially
   NPC scale against doorways and the humor/action readability at native 1×.
2. Replace coarse registered polygons with **hand-isolated character and
   prop silhouettes**; independently finish faces, hands, feet, load-bearing
   contacts, local shadows and 1× material clusters.
3. Finalize per-node conditional mapping (do not attach either Alley action
   to every Alley node), state inheritance, signs and scene-layer ordering.
4. Compare actual finished native masters to Chapter 2 primary and approved
   Chapter 5 B10 pixel density. Obtain **separate final production-art
   signoff** for each action image/state before any selected-art promotion.

The Boiler Room and Boiler Access Pilot 59 pair remain **2/16 final visual
signoffs, 0/16 newly integrated replacement environments**. No selected
canonical artwork, story, registry, private game, publication or PR merge
is changed. Draft PR #60 remains review-only.
