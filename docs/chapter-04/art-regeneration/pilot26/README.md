# Chapter 4 / Pilot 26: retention-first polish of selected Boiler pair

**Status: UNSELECTED micro-polish candidates; original selected masters are
unchanged and remain authoritative.** The sole sources are the two exact
owner-approved images audited in Pilot23. No source generation or design
redirection, no color remapping and no new object or scene state.

## Boiler Access — 2 nodes

Input: `assets/selected/art/scenes/grand_bellevue/boiler_access.png`,
314×206 RGB, 95 colors, SHA-256
`c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f`.

- **197 localized 1× pixel changes**, drawn only in existing palette colors.
- Adjusts connected cuff, elbow, foot, and chair-support clusters for the
  two existing porters who push the chair through the auction doorway.
- Keeps the actor silhouettes, Lot 31 tag, staging, machinery, doorway,
  floor perspective, boiler scale and background unchanged outside those
  small hand-polish strokes. No actor is added or removed.

## Boiler Room — 5 nodes

Input: `assets/selected/art/scenes/grand_bellevue/boiler_room.png`,
314×206 RGB, 137 colors, SHA-256
`c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c`.

- **137 localized 1× pixel changes**, using only colors already in the
  source image.
- Sharper engineer cuff, extended hand, leg seams and grounded footwear;
  a few native-grid connected highlights on the existing wheel hardware.
- The pressure gauge, wording on both plaques, chained lavatory door,
  machinery, engineer placement and floor remain otherwise exactly the
  selected composition. No new readable text was invented.

The existing selected images still have **95 and 137 colors** respectively;
their higher counts are not treated as a problem by themselves. The goal of
this pass is conservatism, not retrospective palette replacement.

## Review / verification

1. `boiler_pair_selected_v01_polish_ch2_ch5_1x.png`: selected vs micro-polish
   at true 1× beside Chapter 2 and approved Chapter 5 references.
2. `boiler_access_selected_native_polish_v01_1x_exact4x_review.png`.
3. `boiler_room_selected_native_polish_v01_1x_exact4x_review.png`.

Both exact 4× PNGs are nearest-neighbor 1256×824 images, with a read-back
downsample assertion. The script verifies the SHA-256 of the original selected
inputs before drawing and asserts that every new pixel's RGB color is taken
from that input's palette:

```bash
python docs/chapter-04/art-regeneration/pilot26/polish_retained_boilers.py
```

These are deliberately small options for final visual inspection, **not**
approved replacements. The original selected Boiler Access and Boiler Room
could both be retained unchanged if the polish reads no better at 1×. No
canonical selected image, narrative, registry, game, merge or publication is
changed. The rejected experimental Restroom image and the newer unapproved
Restroom empty-room concept are not used.
