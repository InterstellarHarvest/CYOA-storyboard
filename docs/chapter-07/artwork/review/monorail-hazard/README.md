# E07 — Pressure hazard

Four representative main-scene candidates at exact game scale; two distinct hazard directions and separate failure lead-ins. No actual fatality card yet.

| Pose | Native | Game-scale PNG |
|---|---|---|
| Increased pressure: bank toward rack | [314×206](E07a_increased_city_rolling_v01_314x206.png) | [4×](E07a_increased_city_rolling_v01_4x.png) |
| Decreased pressure: opposite side sinks, lower view | [314×206](E07b_decreased_city_rolling_v01_314x206.png) | [4×](E07b_decreased_city_rolling_v01_4x.png) |
| Increased: rack failure lead-in | [314×206](E07c_increased_rack_leadin_city_rolling_v01_314x206.png) | [4×](E07c_increased_rack_leadin_city_rolling_v01_4x.png) |
| Decreased: support drop lead-in | [314×206](E07d_decreased_drop_leadin_city_rolling_v01_314x206.png) | [4×](E07d_decreased_drop_leadin_city_rolling_v01_4x.png) |

QA-only views: [Normal gentle bank](qa/E07n_normal_bank_PROOF_city_rolling_v01_4x.png) · [Increased / disabled CRT](qa/E07a_increased_riverside_disabled_PROOF_4x.png) · [Decreased / washed CRT](qa/E07b_decreased_residential_washed_or_stable_washed_PROOF_4x.png)

## Production continuity

The E05 original ImageGen cabin matte and destination atlas, not a new room or an enlarged native frame, are sampled through fixed affine camera poses at the native grid. No new ImageGen art. This retains the single passenger door, rack, speaker, upholstery, control groups, plate and chrome frame. More severe angles crop some cabin features; the rack lead-in crops the opposite window entirely. The two hazard poses are visual interpretations of tilt and drop, not measured equipment geometry. The fall itself and tumbling unspecified possessions remain in narrative; no invented inventory, protagonist or early machinery reveal.

The left display continues rolling, clean stable, washed/stable washed, dark or disabled, and the right display stays the corresponding destination. No OSD after the fleeting result. The apparent horizon and cabin roll together as a fake screen in a tilting cabin, not a genuine outside view. No panel opening, concrete room or linkage before E08. Successful checks return to the existing E05 level panel variants (hanging/detached), not this hazard pose. The F06 fatality is a separate later demand.

## Complete offline state matrix

Each sheet is four destinations (rows) × five physical display conditions (columns). These are individual 314×206 raster proofs assembled into sheets; the builder can reproduce all 100 native compositions, but only four representative candidates and three QA proofs are exported individually. Any final state-dependent export/selector implementation needs its own integration QA.

- [Normal bank proof](qa/E07_normal_bank_PROOF_state_matrix_1x.png)
- [Increased](qa/E07_increased_state_matrix_1x.png)
- [Decreased](qa/E07_decreased_state_matrix_1x.png)
- [Rack failure lead-in](qa/E07_increased_rack_leadin_state_matrix_1x.png)
- [Drop failure lead-in](qa/E07_decreased_drop_leadin_state_matrix_1x.png)

[Builder](build_review.py) · [QA receipt](CH7_E07_HAZARD_RECEIPT.json)

Opaque RGB native 314×206, exact NN4× 1256×824, 91–98 colors in representative candidates. No undefined corners, source chroma or blur. All 100 offline compositions checked for exact fixed pixels outside projected apertures; for each pose and destination, display changes preserve every pixel outside left aperture. No runtime camera effect, selection, activation, narrative change, merge or deployment.

## Owner reuse ruling — 2026-12-18 (supersedes four-pose delivery above)

Only E07a increased and E07b decreased are current artwork candidates. Rack failure reuses E07a; drop failure reuses E07b; normal bank reuses E05. E07c/E07d and normal bank are preserved as archived technical proofs, not independent scene or artwork demands. Destination and CRT states use interchangeable media layers. The owner approved consolidation, not visual approval of the candidate images. No narrative or runtime changes.
