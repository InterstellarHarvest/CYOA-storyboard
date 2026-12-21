# E05a — Solo monorail carriage, clean destination media

Review-only, pending visual approval. This is a deliberately limited first E05 sub-batch; no display malfunction, floor damage, or arrival states are claimed complete.

| Destination | Native PNG | Exact game-scale preview |
|---|---|---|
| City Center | [314×206](E05a_city_clean_v01_314x206.png) | [4×](E05a_city_clean_v01_4x.png) |
| Residential District | [314×206](E05b_residential_clean_v01_314x206.png) | [4×](E05b_residential_clean_v01_4x.png) |
| Municipal Transportation Exchange | [314×206](E05c_exchange_clean_v01_314x206.png) | [4×](E05c_exchange_clean_v01_4x.png) |
| Riverside Recreation District | [314×206](E05d_riverside_clean_v01_314x206.png) | [4×](E05d_riverside_clean_v01_4x.png) |

[Four-state comparison at 2×](E05_clean_destinations_review_2x.png) · [QA receipt](CH7_E05_CLEAN_MEDIA_RECEIPT.json) · [Source prompts](PROMPTS.md)

One fixed empty cabin with two facing teal benches, chrome rack over left bench, two panoramic window apertures, fixed sole passenger door toward the right of the curved far end, covered red release beside it, speaker, closed access plate near floor on left bench base, and two armrest button groups. These are the only physical features needed for later derivatives. No passengers, player, driver, other door or visible CRT structure. The supplied source contains temporary magenta matte only; NO magenta in finished artwork. The two windows are from distinct, non-overlapping portions of each matching location plate; no repeated identical landmarks. The simulated scenery is intentionally representative, not stock footage; source vistas are stylized rather than a precise elevated camera reconstruction.

Native conversion uses area prefilter at 2× native grid then nearest sampling, no dithering. 56-color shell plus 7-color fixed emergency-release patch plus shared 34-color media palette, resulting in 97 colors per candidate. Each native is RGB 314×206; exact NN4× 1256×824. Masks (4,652 left, 4,499 right; disjoint) cover only two glass interiors; 55,533 pixels outside them are byte-identical. Delta counts vs city: 0/8,673/8,583/8,854. No visible source key color. Fixed shell QA export and eight media inserts are **source-only**, not selectable gameplay images.

City is the representative master for review; destination selection during clean journey is explicitly city/residential/exchange/riverside, not an invented default. Actual departure node begins at the original platform and later describes destination-specific scenery. Do not bind scenic art to earliest pre-departure sentence without validated node-text timing. Other E05 nodes still require variant matrices by scene, display state, and pressure aftermath. Later produce normal platform/start and arrival family with E01/E02 continuity; no claim of board/return or folded-result timing support. No canonical binding or gameplay activation.

Future exact composition: retain the two window masks, media inserts, shell pixels, speaker, benches, sole door/release, rack and access plate location. Simulated faint scanlines/birds then one primary rolling/inverted image while opposite is relatively better; dark/washed/stable/disabled, separate physical panel deltas, platform arrival. No early hazard or reveal.
