# Chapter 7 — retrospective approved material-palette audit

**Snapshot:** `20492bf1c59e395a24df925535a7ebc13cd2ba92`. Review branch only. No previous PNG, approval, register selection, narrative, gameplay artwork binding or deployment has been changed.

**Subsequent owner authorization (2026-12-19):** the eight curtain corrections have been accepted into the review register, and the corrected fabric has been propagated to twelve dependent pending wide cabin states without promoting their approval status. See [implementation and acceptance](IMPLEMENTATION.md). The findings and original candidate status below describe the audit snapshot.

Owner requested a retrospective check after the baggage material calibration exposed an important failure mode: one globally capped palette can sacrifice independent material hue ramps, converting gold, brown and red objects toward the neutral structural palette. The review criterion is **recognizable, coherent source-colored materials and preserved highlights/shadows at the native game resolution**, not a raw color-count target.

## Results

- **54 unique selected approved or approved-to-proceed native PNGs** checked (48 approved, six approved-to-proceed): 39 main scenes, five portrait layers/composite proofs, ten inventory views. This includes the two approved B07 state files (economy and equalized) not listed in the earlier typography inventory.
- **55 visual reviews** including separately registered P01 composite proof; all 54 selected-file hashes, blob IDs, dimensions and all 44 registered exact 4× previews checked.
- **42 of 54** selected files compared to a recovered original generated source, directly or through their approved shared camera/base. 31 original generated files recovered from saved project files and one source already committed for E04. The A family, P01 layers and I01 views (12 selected files plus P01 proof) had no recoverable raw generated sources; reviewed actual approved native art, state continuity and earlier native revisions where available. This is a visual/material audit, not a pixel-perfect certification of unrecovered originals.
- **46 selected files:** no confirmed palette-material defect. No changes proposed.
- **Eight selected cabin/reveal frames:** one shared curtain-material fault. Prepared eight linked review candidates, **not selected or approved**.

| Area | Selected files | Verdict |
| --- | ---: | --- |
| A01–A05 | 8 | Distinct cream plaster, teal structural paint, charcoal displays, chrome and wooden/red handle; no visible loss. Raw source caveat above. |
| B01–B10 | 18 | Previous B1 source restoration and approved car-color paint intact; separate apparel/skin, indicators, brown felt, red/brown shoes, brass/steel props. All state variants assessed. |
| C01 | 2 | Coral body, cream roof, chrome/black tires, interior and salesman retain material separation. |
| C02/C03 | 8 | All non-curtain materials pass. The previously shared palette compressed sage cloth toward aqua/gray-green, with mottled gray folds. Closed curtain is most noticeable; tied-open fabric shares the issue. |
| E04 | 3 | Checked actual raw native sample: cream enamel, teal cladding, dark hoses, metal trim retained; distinct pointer/gauge state; no coherent lost-material region. |
| P01/P02 | 5 | Skin, hair, collar, uniform/suit/tie and background car paint visually distinct. P01 raw source caveat above. |
| I01–I05 | 10 | Cyan/cream paper, red-orange tool grip, steel shaft, chestnut felt, charcoal band and olive-brass/steel optics preserve material identity. I01 raw source caveat above. |

## Proposed C02/C03 correction

[Two-camera whole-scene comparison at native 1×](CH7_C02_C03_CURTAIN_COMPARISON_1x.png) · [Drawn curtain source / approved / proposed at exact 4×](CH7_CLOSED_CURTAIN_DETAIL_4x.png) · [Tied-open curtain same comparison at exact 4×](CH7_OPEN_CURTAIN_DETAIL_4x.png) · [All eight candidate scenes at native 1×](CH7_CURTAIN_CANDIDATES_1x.png).

The shared earlier 96-color palette unintentionally collapsed warm sage cloth folds into teal and neutral structural swatches. The correction uses a **shared 12-color fabric ramp** sampled from the original closed and tied-open cloth sources, retaining existing silhouette and authorized overlay. Neutral rail, window, upholstery, control panel, road, coffee, flowers, lettering and all other pixels stay exact. Only fabric interiors and identifiable fabric color clusters inside the existing mask change, with shared tied-open repair restricted to pixels identical across every affected state. The same mask/overlay applies to the seven tied-open views. Every pairwise difference mask between tied-open states is identical to the original pairwise difference.

| Candidate (pending) | Native | Exact game 4× |
| --- | --- | --- |
| C02 — Closed bench | [314×206](revisions/C02_car_interior_v05_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C02_car_interior_v05_end_panel_sage_candidate_4x.png) |
| C02a — Curtain drawn | [314×206](revisions/C02a_curtain_closed_v03_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C02a_curtain_closed_v03_end_panel_sage_candidate_4x.png) |
| C02b — Smooth road | [314×206](revisions/C02b_ideal_road_v03_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C02b_ideal_road_v03_end_panel_sage_candidate_4x.png) |
| C02c — Cobbled road | [314×206](revisions/C02c_cobbled_road_v03_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C02c_cobbled_road_v03_end_panel_sage_candidate_4x.png) |
| C02d — Cup present | [314×206](revisions/C02d_cup_present_v03_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C02d_cup_present_v03_end_panel_sage_candidate_4x.png) |
| C02e — Cup covered | [314×206](revisions/C02e_cup_covered_v03_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C02e_cup_covered_v03_end_panel_sage_candidate_4x.png) |
| C02f — Coffee spilled | [314×206](revisions/C02f_coffee_spilled_v03_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C02f_coffee_spilled_v03_end_panel_sage_candidate_4x.png) |
| C03 — Toilet revealed | [314×206](revisions/C03_toilet_reveal_v02_end_panel_sage_candidate_314x206.png) | [1256×824](revisions/C03_toilet_reveal_v02_end_panel_sage_candidate_4x.png) |

Source-masked RGB MAE for drawn curtain: **12.099 → 1.488**; tied-open curtain: **8.775 → 3.060**. These are confined to the repair masks, not whole-image quality scores. The new ramp is local; architecture and all existing pixels outside it remain bit-identical. No added dithering. Eight main images are opaque 314×206; eight previews are exact nearest-neighbor 1256×824.

Original raw source identities are in the [audit receipt](CH7_APPROVED_MATERIAL_AUDIT_RECEIPT.json); normalized source samples are in `source-samples/`. The [repair receipt](CH7_CURTAIN_MATERIAL_REVISION_RECEIPT.json) records all native file hashes, masks, overlays, preview hashes and state continuity tests. [Rebuild script](build_curtain_revision.py) reproduces the candidates from the native source samples and historical approved frames. [Inventory verification script](build_audit_inventory.py) checks the full selected set without changing it.

## Production gate going forward

1. Inspect independent materials, not only global palette count. Retain each important prop's source hue identity and usable highlight/midtone/shadow ramp; reserve local ramps only where the source comparison shows a material defect.
2. Use exact 314×206 and 4× game review (and native portrait/Focus view as applicable); look for flattened colors, false gray/teal shadows, posterized material boundaries and lost distinct hue.
3. Verify changed pixels against explicit prop/material masks and shared state variants. Do not recolor a scene globally to rescue one prop. Preserve all existing approved lettering, silhouette, location and lighting unless independently corrected.
4. Do not reopen approvals for a merely low unique-color count, intentional neutral materials, or a stylistic change without evidence. Keep historical approved versions and hashes intact.
5. If the owner accepts the sage correction, propagate the exact shared curtain overlay to the dependent C03/C04 calibrated candidate family (verify each local mask against its camera) before selecting any replacement or further binding. Do not apply it to old pending variants with different geometry. Historical selections are unchanged until the owner accepts the proposed correction.
