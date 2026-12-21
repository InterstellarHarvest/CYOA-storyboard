# Chapter 7 — C03 availability, rising water and selector states

**Review-only candidates, pending Nate's visual approval.** C02 closed cushion and C03 reveal master with fixed end-face control are approved in commit `04665e79f66c01f9a25b9b976835434a4865b6ed`. All previous art bytes are retained.

[Native review](C03_availability_water_review_1x.png) · [Seat details](C03_availability_water_detail_2x.png) · [Three selector positions](C03_selector_modes_detail_10x.png) · [Combined state QA](qa/C03_composition_QA_1x.png) · [Exact byte receipt](CH7_C03_AVAILABILITY_WATER_RECEIPT.json)

| State | Native | Exact 4× | Changed pixels |
|---|---|---|---:|
| C03a — green available, toilet revealed | [314×206](C03a_available_v02_end_panel_314x206.png) | [4×](C03a_available_v02_end_panel_4x.png) | 19 |
| C02g — green available, cushion closed | [314×206](C02g_available_closed_v01_end_panel_314x206.png) | [4×](C02g_available_closed_v01_end_panel_4x.png) | 19 |
| C03b — manual flush rising water | [314×206](C03b_rising_water_v02_end_panel_314x206.png) | [4×](C03b_rising_water_v02_end_panel_4x.png) | 207 |
| C03c — MANUAL selector | [314×206](C03c_selector_manual_v02_end_panel_314x206.png) | [4×](C03c_selector_manual_v02_end_panel_4x.png) | 15 |
| C03d — PURGE selector | [314×206](C03d_selector_purge_v02_end_panel_314x206.png) | [4×](C03d_selector_purge_v02_end_panel_4x.png) | 16 |

All five candidates preserve the approved fixed panel housing and 96-color native base. Availability uses the same 19-pixel jewel change on closed and revealed seat. Red is unlit. Water rises almost to rim height during the manual-flush beat, not before. Wet upholstery folded result remains a separate possible overlay; successful bathroom use is never shown. AUTOMATIC horizontal, MANUAL rising diagonal, PURGE descending diagonal. No fake microtext: the full labels will be in the separate registered Focus.

The green lamp, water, selector and moving window changes are independent and use exact masks; the closed curtain conceals all fixture states. Individual states do not enforce final runtime predicates, flag timing or checks. Do not add to canonical artwork or deploy.

The prior [calibrated underseat pilot](../style-calibration-20261217/C03e_underseat_balanced_314x206.png) is stylistically approved, but has not been promoted as a final revised C03e selection. Check its fixed-end panel geometry, lamps and unnecessary extra slot before selecting or refining. C04 sanitation/purge artwork must use the revised master/physical control mounting rather than v01.
