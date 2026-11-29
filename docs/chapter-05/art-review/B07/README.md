# Out of Order / Chapter 5 / B07 — boathouse interiors

**Status:** unselected *design* candidates for Nate's review. Not independently authored native-grid final art and not production-registered. Based on Chapter 5 narrative draft `c8c4e0f4ecedec71eba3f49c3f60062411a69942` (PR #48), the owner-approved ~33-master static reuse direction (PR #49), and B06's approved far-bank boathouse exterior (draft PR #56). Nate explicitly requested **a separate restroom-collapse aftermath image** and less busy/dither-like detail after the first B07 review. **No narrative change, asset selection, merge, or private-game integration.**

## Review first

1. [**B06 exterior → B07 storage → intact restroom → collapsed restroom**](b07_four_stage_continuity.png)
2. [**40-color busy → 30-color too flat → 32-color balanced, beside Chapter 2**](b07_texture_revision_native_comparison.png)
3. [**Restroom intact vs. aftermath, matching 1× camera**](b07_restroom_before_aftermath_native.png)
4. [**Active B07 at true 1× beside B06 and selected Chapter 2**](b07_compact_native_b06_ch2_comparison.png) · [**exact 4× versus selected Chapter 2**](b07_exact_4x_vs_ch2.png)
5. Storage **v03 / 32 colors**: [native 1×](boathouse_storage_design_v03_314x206.png) · [exact 4×](boathouse_storage_design_v03_4x.png) · [1×/4× sheet](boathouse_storage_1x_4x_review.png)
6. Restroom intact **v03 / 32 colors**: [native 1×](boathouse_restroom_design_v03_314x206.png) · [exact 4×](boathouse_restroom_design_v03_4x.png) · [1×/4× sheet](boathouse_restroom_1x_4x_review.png)
7. Restroom aftermath **v02 / 32 colors**: [native 1×](boathouse_restroom_aftermath_design_v02_314x206.png) · [exact 4×](boathouse_restroom_aftermath_design_v02_4x.png) · [1×/4× sheet](boathouse_restroom_aftermath_1x_4x_review.png)

## Narrative and static-master QA

| Anchor | Approved source beats and visual decision |
| --- | --- |
| `security_park/boathouse_storage` | `ch5_boathouse_entry`, `ch5_boathouse_storage_active`, `ch5_boathouse_aisle_success`, `ch5_boathouse_strip_success`, `ch5_boathouse_fatal_under_cover`, `ch5_boathouse_cabinet`, `ch5_boathouse_cabinet_boathook`, `ch5_boathouse_manual_crossing`, `ch5_boathouse_aisle_fail`, `ch5_boathouse_cage_released`. Same unchanged environment is proposed for `boathouse_storage_cage` and `boathouse_collection_bay` via text-led confinement/dispatch. **Neutral entry viewpoint:** multiple ordinary green boats in steel cradle frames, retracted cage frames, low timber roof, central hinged boardwalk currently flat, continuous **yellow load-travel strip on the left**, closed manual-handling cabinet with crank pictogram, one small collection tag, restroom door visible at far end. No workers or protagonist; no giant crane. Later folding, descending cages, opened cabinet, boathook pickup and dispatch happen in narration rather than altered image states. A separate death image handles `UNDER COVER`. |
| `security_park/boathouse_restroom` | `ch5_boathouse_far_landing` uses the **intact pre-collapse view from the solid landing**: one old porcelain cistern toilet bolted onto a few thin weathered floorboards over visible blue water, adjacent thin partition at right shared with the final storage berth, little window to lake at left. Player never steps onto fragile boards; no face or body shown. |
| Proposed separate visual state, review-only `boathouse_restroom_aftermath` | For `ch5_boathouse_toilet_collapse`, a **second image now requested by Nate**: same doorway and camera, nearby stored boat's pointed bow has overshot through the **right-hand** partition, toilet and cistern are **gone into the lake**, mounting bolts remain on short torn planks, large opening shows water and a last bubble below. Solid foreground landing survives; no person, gore or second toilet. This is an **explicit exception** to the original 33-image plan: if selected it makes approximately **34 unique Chapter 5 static main-scene images**, while preserving the existing scene/node IDs. A future scene-state or node-specific art mapping must be designed and validated separately; nothing is registered here. |

`boathouse_far_bank`, `boathouse_storage`, and `boathouse_restroom` remain **three distinct viewpoints**. The small keeper pond is not this lake. The stored boats here are separate from the unattended powered security boat from B06; there is no bird in the storage frame.

## Production provenance and QA

Two **new ImageGen interior compositions** were first generated at 1548×1016 RGB using the B06 approved boathouse exterior only as a location/material reference and selected Chapter 2 images only as pixel-density/style references. After Nate flagged the busy, dither-like material finish, the files were **not overwritten**: initial `v01` sources/designs remain as the 40-color baseline; an intentionally simplified 30-color `v02` study was made, then a more balanced **32-color `v03`** finish restoring controlled timber, steel and porcelain shadow clusters. The aftermath source follows the exact pre-collapse doorway viewpoint: first a 30-color `v01` simplified draft, then a **32-color `v02`** medium-detail finish matched to the intact `v03` restroom. All ImageGen source variants are preserved.

`prepare_review.py` uses point/nearest sampling and **no dithering** for **314×206 opaque RGB** design previews. The active images have exactly **32 colors** and exact **1256×824 4× nearest-neighbor** previews; every preserved early candidate is checked against its 40/30-color cap. The script validates pixel equality and builds the updated context/revision sheets. `ref_b06_boathouse_far_bank_v03_314x206.png` is a byte-exact B06 reference copy, not a new selection or alteration.

This reduction is **source-derived**, not a claim of deliberate native-grid master painting; technical RGB/dimension/palette checks alone do not pass the final native-craft standard (docs/129). Nate should inspect at both 1× and exact 4× against Chapter 2 before accepting the composition, and native-level polish may be needed later.

| Candidate/reference | SHA-256 |
| --- | --- |
| `boathouse_storage_design_v03_314x206.png` | `f9949e08030ed0455d9f203ef13a7cf3f7931cc13e3e24937037e0b9cce608fa` |
| `boathouse_restroom_design_v03_314x206.png` | `eea023b05a612a5ae6aac468fcc62f255190b70efe4831e1cfa55655d1af4f6e` |
| `boathouse_restroom_aftermath_design_v02_314x206.png` | `745a52d583ef75208b21dd650501cb1661b9624cbe82d2bbffda53730bb66a06` |
| `ref_b06_boathouse_far_bank_v03_314x206.png` | `cd5c666ebf882c56b6513915f496844649cca69c1ff96a986ff4e784ac00e422` |

**Next action:** Nate reviews these **three active images** and either approves or requests localized revisions. Do not push or open the B07 review branch before visual approval; even after approval, the separate native-production/selection gate remains.
