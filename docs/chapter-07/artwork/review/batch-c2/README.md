# Chapter 7 — Batch C2: automobile cabin states

**Approved by Nate on 2026-12-17** — all six derivative cabin-state plates have been approved for the review branch. No gameplay binding yet. See [approval receipt](CH7_BATCH_C2_CABIN_STATE_APPROVAL.json). The three C1 master images remain approved and byte-identical.

Original master: [native 314×206](../batch-c1/C02_car_interior_v03_314x206.png) · [4×](../batch-c1/C02_car_interior_v03_4x.png).

| ID | State | Native | Exact 4× | Delta pixels |
|---|---|---|---|---:|
| C02a | Curtain fully drawn | [314×206](C02a_curtain_closed_v01_314x206.png) | [1256×824](C02a_curtain_closed_v01_4x.png) | 19,535 |
| C02b | Smooth demonstration road | [314×206](C02b_ideal_road_v01_314x206.png) | [1256×824](C02b_ideal_road_v01_4x.png) | 12,468 |
| C02c | Cobblestone demonstration road | [314×206](C02c_cobblestone_road_v01_314x206.png) | [1256×824](C02c_cobblestone_road_v01_4x.png) | 12,468 |
| C02d | Coffee delivered | [314×206](C02d_cup_present_v01_314x206.png) | [1256×824](C02d_cup_present_v01_4x.png) | 216 |
| C02e | Coffee covered | [314×206](C02e_cup_covered_v01_314x206.png) | [1256×824](C02e_cup_covered_v01_4x.png) | 276 |
| C02f | Coffee spilled | [314×206](C02f_coffee_spilled_v01_314x206.png) | [1256×824](C02f_coffee_spilled_v01_4x.png) | 281 |

## Contextual samples (not additional runtime art)
Coffee plates above isolate the prop on the approved stationary master; the actual moving scenes compose these with the road insert and curtain if closed. Open the combined examples:

- [Cup present on ideal road — 4×](qa/C02d_cup_present_v01_moving_sample_4x.png)
- [Cup covered on ideal road — 4×](qa/C02e_cup_covered_v01_moving_sample_4x.png)
- [Coffee spilled on ideal road — 4×](qa/C02f_coffee_spilled_v01_moving_sample_4x.png)
- [Road + curtain closed + cup present — 4×](qa/C02_mix_ideal_curtain_cup_4x.png)

## QA / handoff
- Exact localized native deltas and nearest-neighbor 4× previews, as verified in [receipt](CH7_BATCH_C2_CABIN_STATE_REVIEW.json); all Git blob IDs checked against local bytes.
- Composition: approved stationary master → road window mask → privacy curtain delta → coffee delta. No outside-mask drift. Stationary return uses the approved platform window view, not a new location.
- Smooth and cobblestone inserts intentionally share a landscape. The road surface changes, not the vehicle or surrounding scene.
- No separate under-table return camera proposed; narrative already places player back out from beneath the table. No change to story, flags or state.
- Future binding must confirm actual nodes, folded narrative and runtime selector/variant support; not activated.
- Continue with C03/C04 toilet mechanism and hazards now that C2 is approved. See [checkpoint](CONTINUATION_CHECKPOINT.md).
