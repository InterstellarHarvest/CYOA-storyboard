# E06 — Panoramic visual system

Native main-scene close-up, first explicit television reveal after pulling back the left window trim. Fixed chrome surround, rubber liner, recessed cream panel and three controls; same overhead rack, warm cabin wall and teal upholstery. Labels are hand-set native raster glyphs, not ImageGen text.

[Native comparison of all nine candidates](E06_controls_review_1x.png)

| Physical display | City | Residential | Exchange | Riverside |
|---|---|---|---|---|
| Visible, rolling on entry | [4×](E06a_city_rolling_v01_4x.png) | [4×](E06a_residential_rolling_v01_4x.png) | [4×](E06a_exchange_rolling_v01_4x.png) | [4×](E06a_riverside_rolling_v01_4x.png) |
| Washed after contrast | [4×](E06b_city_washed_v01_4x.png) | [4×](E06b_residential_washed_v01_4x.png) | [4×](E06b_exchange_washed_v01_4x.png) | [4×](E06b_riverside_washed_v01_4x.png) |
| Dark after brightness, all destinations | [4×](E06c_all_dark_v01_4x.png) | Same | Same | Same |

Dark glass retains a faint interior reflection without depicting a protagonist. Knobs are non-indexed; this is not a claim about unspecified angular positions. The close camera and amount of trim withdrawn are production interpretations. No new in-world labels beyond the compact node's wording.

## Folded-result proofs only

[PLAY / PROGRAM 04 (city)](qa/E06d_city_stable_v01_PROOF_4x.png) · [Washed OSD (city)](qa/E06e_city_stable_washed_v01_PROOF_4x.png) · [Collapse line](qa/E06f_all_collapse_v01_PROOF_4x.png) · [Disabled glass](qa/E06g_all_disabled_v01_PROOF_4x.png)

Hold and hold_gray pass/fail go directly to the hazard node; OSD/collapse are folded results, not persistent E06 scenes. Ten control-close-up proofs are intentionally outside the candidate selections. Current validation of result-scoped timing is still missing. Brightness's brief sunny excursion is textual; dark is the persistent state. Stable without OSD and previous washed state continue in E05/E07. No new default or reset.

## Receipt

[Source prompt](PROMPTS.md) · [Native builder](build_review.py) · [QA receipt](CH7_E06_TRIM_RECEIPT.json)

314×206 opaque RGB, 1256×824 exact NN4×. All 47,172 pixels outside the 17,512-pixel screen aperture identical across every candidate/proof. All media overlays full-canvas binary alpha, zero hidden RGB, exact composite checks. Nine normal candidates use 59–92 colors; source matte and shell are not production candidates. All pending explicit visual approval; no gameplay artwork, narrative, merge or deploy.
