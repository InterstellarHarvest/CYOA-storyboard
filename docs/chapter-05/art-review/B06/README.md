# Out of Order / Chapter 5 / B06 — onboard security boat and far-bank boathouse

**Status:** unselected design candidates for Nate's review, not independently painted native-grid final art. Prepared against the complete Chapter 5 draft source at `c8c4e0f4ecedec71eba3f49c3f60062411a69942` (storyboard PR #48), following the approved 33-master static-scene reuse strategy (PR #49) and B05 park map / near-bank landing composition (PR #55). **No selection, art registration, story change, merge or game integration.**

## Review files

1. [**B05 → B06 scene continuity, three native images in sequence**](b06_b05_lake_continuity_triptych.png)
2. [**B06 at native 1× beside B05 style and selected Chapter 2**](b06_compact_native_b05_ch2_comparison.png)
3. [**B06 at exact 4× beside selected Chapter 2 craft**](b06_exact_4x_vs_ch2.png)
4. Onboard boat **v03**: [native 1×](boat_onboard_design_v03_314x206.png) · [exact 4×](boat_onboard_design_v03_4x.png) · [1×+4× sheet](boat_onboard_1x_4x_review.png) · [bird before/after](boat_bird_v02_v03_comparison.png)
5. Far-bank exterior **v03**: [native 1×](boathouse_far_bank_design_v03_314x206.png) · [exact 4×](boathouse_far_bank_design_v03_4x.png) · [1×+4× sheet](boathouse_far_bank_1x_4x_review.png) · [all three sign versions](boathouse_signs_v01_v02_v03_comparison.png)

## Narrative and reuse QA

| Required main-scene key | Source nodes and visual decisions |
| --- | --- |
| `scenes:security_park/lake_security_boat` | `ch5_lake_boat_board`, `ch5_lake_boat_countermeasures`, `ch5_lake_cloth_crossing`, pre-popup failures. The boat has **left** the near-bank landing; viewpoint is **onboard** the same little green powered boat, with **one wheel**, cream padded seat, no pedals, no protagonist face or hands. A normal **small bird stands on the actual green bow deck**, not the windshield. The tiny camera rises from the hatch beside the seat and looks toward the bird. Weapon charges and capture net remain deliberately out of the static frame because they open later in narration. The bird stays aboard through the countermeasure decision. The later deaths get separate death art. |
| `scenes:security_park/boathouse_far_bank` | `ch5_lake_steer_success`, `ch5_lake_cloth_dock`, `ch5_lake_swim_success` all use the **same static exterior** for distinct arrival outcomes. The timber boathouse has one dark green front door, pitched roof, attic vent, side windows, large blue bathroom pictogram, dock and steps, continuous with B05's distant silhouette. No people, security boat, bird, damaged equipment, or wet-person pose; these differ by route and remain narrated. |

Do not merge these two images: the boat is a mid-lake passenger viewpoint, while the boathouse image is the far-bank standing perspective. The lake is not the small keeper pond. The bathroom interior and the boathouse storage machines need separate future artworks. The B05 near-shore `TRY ME` sign does **not** reappear on the far-bank dock.

## Honest production provenance

ImageGen was used to produce a new composition for each scene, with reference images playing **style and continuity** roles. The onboard scene used B05 near-bank boat, B04 clean landscape and approved Chapter 2 control tower. The far-bank exterior used B05 near-bank landing, the new onboard source and approved Chapter 2 Public Conveniences Bureau. The final sources are 1548×1016 RGB.

Correction history:

- Onboard source v01 placed the bird incorrectly on the windshield frame; the v02 correction placed it on the bow but still small. The v03 ImageGen edit gives the **bird a larger dark head, cream breast, orange beak and distinct legs**, still standing on the actual bow deck at a believable scene scale. Both earlier design candidates and the source edits are preserved.
- Initial boathouse source drew double doors. An ImageGen edit corrected to a **single hinged door**, consistent with the B05 long-distance view. The next v02 sign edit made both labels **too chunky** at native resolution and was rejected by Nate. An ImageGen v03 source explored slimmer text and restroom silhouettes, and `make_native_sign_v03.py` then repainted **only** the plaque lettering and the interior of the blue WC sign on the preserved v01 scene. The v03 label uses a condensed one-pixel-stroke 3×5 font spelling exactly `STAFF AMENITIES`; the blue plaque uses round heads, narrow separated limbs and a simple skirt. V01, rejected v02 and both generated source edits are retained for comparison.

`prepare_review.py` uses nearest/point sampling and **no dithering** to convert corrected source compositions into 314×206 opaque RGB, 40-color review candidates, then creates **1256×824 exact 4× nearest-neighbor** displays and compare sheets. `make_localized_revisions.py` restricts the v03 bird/v02 rejected sign edit to its local region. `make_native_sign_v03.py` rebuilds just the two tiny sign interiors on the original boathouse reduction and asserts **all outside pixels remain unchanged**. Both scripts use the established palette; the review pipeline validates dimensions, RGB, at most 40 colors and exact 4× pixel replication. B05 reference copies come from B05 PR #55 `lake_landing_clean_design_v02` and `park_map_clean_design_v01`, only for review comparisons; they are not altered or re-selected here.

This pipeline is **source-derived**, not independent native-grid authorship. It satisfies basic technical review checks but **does not yet satisfy the docs/129 native-craft requirement** for final selected art. More native-material reconstruction may be necessary. Color count alone is not acceptance evidence; inspect Chapter 2 comparisons at true 1× and 4×.

| Active B06 review candidate | SHA-256 |
| --- | --- |
| `boat_onboard_design_v03_314x206.png` | `b25bfe778eb27ee7096d5e3fd13bfe83de46b3448cb4bbcc2f4e21b627a6325e` |
| `boathouse_far_bank_design_v03_314x206.png` | `cd5c666ebf882c56b6513915f496844649cca69c1ff96a986ff4e784ac00e422` |

**Next action:** Nate reviews/approves or directs changes to these exact compositions. The native production/selection gate is distinct. Keep earlier approved artwork byte-exact, with no automatic canonical art registration or private-game integration.
