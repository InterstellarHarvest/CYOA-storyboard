# Chapter 7 — C02 cabin family calibrated candidates

Owner-approved balanced style pilot recorded in commit `e3702bc604089f335647111cfc6dd87e777c7525`. These **seven new candidates** are for coordinated visual review, not integrated assets. All earlier approved selections and art bytes remain unchanged.

| State | Native | 4× nearest-neighbor |
|---|---|---|
| Closed ordinary bench (96 colors) | [314×206](C02_car_interior_v04_calibrated_314x206.png) | [4×](C02_car_interior_v04_calibrated_4x.png) |
| Curtain fully drawn (96 colors) | [314×206](C02a_curtain_closed_v02_calibrated_314x206.png) | [4×](C02a_curtain_closed_v02_calibrated_4x.png) |
| Smooth demonstration road (103 colors) | [314×206](C02b_ideal_road_v02_calibrated_314x206.png) | [4×](C02b_ideal_road_v02_calibrated_4x.png) |
| Cobblestone demonstration road (103 colors) | [314×206](C02c_cobbled_road_v02_calibrated_314x206.png) | [4×](C02c_cobbled_road_v02_calibrated_4x.png) |
| Cup present (96 colors) | [314×206](C02d_cup_present_v02_calibrated_314x206.png) | [4×](C02d_cup_present_v02_calibrated_4x.png) |
| Cup covered (96 colors) | [314×206](C02e_cup_covered_v02_calibrated_314x206.png) | [4×](C02e_cup_covered_v02_calibrated_4x.png) |
| Coffee spilled (96 colors) | [314×206](C02f_coffee_spilled_v02_calibrated_314x206.png) | [4×](C02f_coffee_spilled_v02_calibrated_4x.png) |

[Native overview](C02_calibrated_review_1x.png) • [Combined state QA](qa/C02_combined_states_review_1x.png) • [Receipt](CH7_C02_CALIBRATED_REVIEW.json)

The closed upholstered bench is a localized revision of the **approved balanced C03 wide pilot**, so transitions from the cabin to the fixture retain the exact background outside the seat delta. Stationary, curtain and refreshment states share 96 colors; moving views add seven distinct garden accents (103 colors). The road/cobble source is localized inside the new window apertures; the cobble state preserves scene and landscape pixels outside the pavement strip. Coffee props reuse the earlier approved forms, aligned to the new holder and mapped to shared ramps. The curtain is opaque and conceals the bench. There are no people or humanoid drivers in the cabin. Native images are opaque RGB, 314×206, and all previews are exact 4× nearest-neighbor. No gradients or antialiasing were added to the native assets.

State assembly order: stationary/reveal backplate → localized moving window layer → closed curtain overlay (if closed, conceals fixture entirely) → refreshment state. These are production QA rules, not final runtime predicates. Preserve camera and cabin geometry. The selector and water/sanitation states are the next coordinated revision batch; do not activate old v01 C03/C04 candidates.

C02 candidates are not approved until Nate reviews this group. The register's previous approved selections remain intact for history.
