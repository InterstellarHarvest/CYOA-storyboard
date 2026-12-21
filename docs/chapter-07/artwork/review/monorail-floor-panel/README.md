# E05c — Decorative access panel after pressure event

Three review-only main-scene candidates. The original floor-level plate on the LEFT seat base is the same cream plate across all conditions. No early linkage, hoses, external concrete floor, player, or whole-cabin movement.

| Condition | Native | Exact game-scale preview |
|---|---|---|
| Normal pressure, rattled loose | [314×206](E05m_panel_loose_v01_314x206.png) | [4×](E05m_panel_loose_v01_4x.png) |
| Increased pressure, hanging partially detached | [314×206](E05n_panel_hanging_v01_314x206.png) | [4×](E05n_panel_hanging_v01_4x.png) |
| Decreased pressure, detached on floor | [314×206](E05o_panel_detached_v01_314x206.png) | [4×](E05o_panel_detached_v01_4x.png) |

[Closed and all three states — detail at 4×](E05_panel_states_detail_4x.png) · [Hanging + disabled window combination proof](qa/E05_hanging_disabled_PROOF_4x.png) · [QA receipt](CH7_E05_PANEL_RECEIPT.json)

Native deterministic raster build on E05a city reference. Original plate cutout extracted within native polygon, shallow dark recess, loose plate displaced a few pixels, hanging plate rotated about fixed upper attachment, detached plate redrawn in floor perspective with existing material colors. The choice of attachment corner is a production convention, not specified by the narrative. 97 colors in all three, all existing master colors; delta 205/277/466 pixels. No other cabin changes.

For later integration we provide three full-canvas 314×206 binary-alpha overlays (0/255 only, zero hidden RGB). Each draws precisely its own delta mask; compositing on the corresponding normal master recreates the proof PNG exactly. Native allowed region 1,336 pixels; no overlap with either window mask. All 32 existing E05a/b frames were independently hash-checked and all 96 overlay compositions verified: exact window pixels, exact expected panel deltas, no effect outside panel region. Only three representative composites are production review proposals, not a full combinatorial export. Combination proof is QA-only. Runtime compositor/selector support and staged node timing not implemented.

Actual compact ch7_mono_panel describes normal rattling loose if not ch7_mono_pressure_survived; increased partially detached, decreased on floor. Surviving increased/decreased check outcomes lead to this node. Do not show a panel delta during initial departure, early rolling window, or pressure hazard unless prose explicitly requires it. The recess is dark, not the reveal of electrical cables/linkage and stationary concrete floor in E08. Separately audit arrival persistence of panel and display state; no spontaneous reset presumed.

Next: E05d arrival/departure platform continuity, including one same passenger door opened to original station. No canonical/runtime binding, gameplay activation, narrative edit, merge or deployment.
