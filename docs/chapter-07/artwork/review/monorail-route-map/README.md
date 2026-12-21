# Chapter 7 — monorail route map

**Five candidates pending Nate's visual approval:** one shared main-scene map and four local destination previews.314×206 native, exact nearest-neighbor4×1256×824.

[All five at native1×](E03_map_states_review_1x.png) · [Base/residential at2×](E03_base_residential_review_2x.png) · [Receipt](CH7_E03_ROUTE_MAP_RECEIPT.json) · [Exact topology](route_topology.json)

| State | Native | Exact4× | Proposed review context |
|---|---|---|---|
| Base | [E03a](E03a_monorail_map_v01_314x206.png) | [4×](E03a_monorail_map_v01_4x.png) | ch7_mono_map / return |
| City blue | [E03b](E03b_city_preview_v01_314x206.png) | [4×](E03b_city_preview_v01_4x.png) | ch7_mono_map_city |
| Residential yellow | [E03c](E03c_residential_preview_v01_314x206.png) | [4×](E03c_residential_preview_v01_4x.png) | ch7_mono_map_residential |
| Exchange orange | [E03d](E03d_exchange_preview_v01_314x206.png) | [4×](E03d_exchange_preview_v01_4x.png) | ch7_mono_map_exchange |
| Riverside violet | [E03e](E03e_riverside_preview_v01_314x206.png) | [4×](E03e_riverside_preview_v01_4x.png) | ch7_mono_map_riverside |

One exhibition boarding platform serves all four independent direct routes. Four distinct ports belong to the same platform; no shared rail segment or junction is drawn. No transfers or intermediate stops. All four lines are illuminated in base; each preview brightens only its corresponding line, round button and fixed small illustration. Map labels and silhouettes stay consistent. Planned additional destinations are COMING SOON, with no extra invented route or date.

The physical cabinet follows the station's cream/teal/chrome materials and uses a newly generated independent main camera. Exact routing/labels/illustrations are authored in native pixel graphics, not generated guesses. The large PERSONALIZED MONORAIL header and complete destinations use native glyphs; controlled density and93–98 colors keep the board legible at4×.

## Continuity and binding

All four delta masks are pairwise disjoint. Cabinet, platform, title/footer, labels and all unrelated route/panel pixels remain exact. Preview deltas2778/2682/2579/2614 pixels. The proposed destination-preview nodes survive compaction, so this set can be reviewed for node-scoped selection without the folded-result mechanism blocked in D. Actual canonical binding/browser QA is deferred.

Back always returns to the exact E03a PNG. Do not persist a highlight from a seen, selected destination or started flag; these images represent a local preview, not an ongoing journey or active booth selector. There is no new Focus camera. No narrative, canonical artwork, runtime, activation, merge or deployment changes. Historical art and all selected values remain preserved.

[Build/assertions](build_review.py) · [Prompt and assembly notes](PROMPTS.md) · [Continuation checkpoint](CONTINUATION_CHECKPOINT.md). Next: E04 underplatform and pressure gauge, then E05 solo-carriage master in separate sensible batches.
