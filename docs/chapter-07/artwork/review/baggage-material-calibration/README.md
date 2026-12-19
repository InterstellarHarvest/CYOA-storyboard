# Chapter 7 — Baggage material palette calibration

Owner noted that some prop colors were too flat because the global scene palette was limited. Corrected the current pending G01–G04/P08 family by re-sampling the original generated prop material colors, not redrawing or regenerating the art.

- [Before / after prop comparison at 2×](CH7_BAGGAGE_MATERIAL_COMPARISON_2x.png)
- [Exhibit and intake state sheet — revised](CH7_G01_G02_MATERIAL_REVIEW_2x.png)
- [Carousel and sorting state sheet — revised](CH7_G03_G04_MATERIAL_REVIEW_2x.png)
- [P08 unchanged figure, rebalanced luggage colors — native composite](P08_baggage_attendant_composite_v02_material_ramps_564x278.png)
- [Verification receipt](CH7_BAGGAGE_MATERIAL_CALIBRATION_RECEIPT.json)

## What changed

Scene-wide median-cut budgets had combined distinct warm leather, gold, red and other material values. The vivid yellow carousel case was incorrectly near beige, the chestnut demo case had an excessively flat panel, and its tan straps and brass fittings lost separation. Several red/brown cases and the fedora lost their color character. Original source pixels still contained these colors.

Allocate small independent **source-derived, shared material ramps** for visible luggage types (9–14 colors per group), using tight physical prop polygons and source hue-selective pixel masks. Keep already well-represented regions byte-identical, including several teal and cream cases. No new details, dithering, regenerated shapes or broad palette increase. Main frame palette totals now 92–119 colors depending on actual present props; portrait BG 136 because of its larger native canvas and richer material ramps. Color fidelity to source improves on the specifically sampled prop material regions (weighted RGB mean absolute error 11.72 → 7.09). This metric is only a production check, not a substitute for visual review.

Every background, sign, character and non-targeted pixel remains unchanged; existing state-mask boundaries and exact nearest-neighbor previews preserved. Original G02b sent state retains identical native bytes, and the two fedora transient frames share the same exact calibrated cue patch. P08 foreground is unchanged, composite re-built from the original hard-alpha FG and calibrated BG. Approved fedora inventory artwork unchanged.

### Individual exact 4× previews

- [G01 exhibit](G01_baggage_exhibit_v02_material_ramps_4x.png)
- [G02a demo ready](G02a_intake_demo_ready_v02_material_ramps_4x.png) · [G02b sent (unchanged)](G02b_intake_demo_sent_v02_reuse_4x.png) · [G02c hat before sending](G02c_fedora_test_demo_present_v02_material_ramps_4x.png) · [G02d hat after sending](G02d_fedora_test_demo_sent_v02_material_ramps_4x.png)
- [G03a carousel](G03a_collection_carousel_v02_material_ramps_4x.png) · [G03b demo returned](G03b_carousel_demo_returned_v02_material_ramps_4x.png)
- [G04 sorting floor](G04_industrial_baggage_sorting_v02_material_ramps_4x.png)
- [P08 composite](P08_baggage_attendant_composite_v02_material_ramps_4x.png) · [P08 background](P08a_baggage_attendant_bg_v02_material_ramps_4x.png) · [P08 unchanged foreground](../baggage-public-sorting/P08b_baggage_attendant_fg_v01_564x278.png)

**Standing palette rule:** retain deliberate cluster density and modest scene/background ramps. Do not use a rigid whole-scene cap that destroys individual material hues or shading; reserve an adequate coherent ramp per important object, preserve source color fidelity, and verify native and exact 4× before review. No prior approved art, narrative, selected values, runtime, activation, merge or deploy changes. All candidates pending owner review.
