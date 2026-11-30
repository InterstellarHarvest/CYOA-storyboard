# B28 — seven approved extra Chapter 5 scenes: display decision review

**Status: REVIEW ONLY.** This is a visual/narrative recommendation, not an asset selection, script change, merge, production-craft certification, or game integration. It follows the held-seven caveat in [B26 coverage handoff PR #77](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/77) and the exact-byte B00–B25 selection in [draft PR #78](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/78).

## Side-by-side proof

- [All seven pairs at native 1×](b28_seven_scenes_1x_overview.png)
- [Pairs 01–04 at **exact 4× nearest-neighbor**](b28_scenes_01_to_04_exact4x.png)
- [Pairs 05–07 at **exact 4× nearest-neighbor**](b28_scenes_05_to_07_exact4x.png)
- [Pinned source commits, paths and hashes](source-comparison-index.json)

The **left** image in each comparison is the currently registered B27 carried/reused frame. The **right** image is the later owner-approved distinct native image held on B07/B14/B17/B19/B21. The source PNGs are unchanged. Labels, page backgrounds and nearest-neighbor presentation are review-only.

## Recommendations, grounded in the assembled Chapter 5 story

| Approved distinct image | Currently carried from | Narrative scene ID / beat | Recommendation |
| --- | --- | --- | --- |
| B07 `boathouse_restroom_aftermath` | `boathouse_restroom` | `ch5_boathouse_toilet_collapse` (broken toilet, water visible through floor) | **Use as an after-event frame**, not the intact view at first arrival. Requires a timed scene/state or an explicit short continuation; cannot be swapped on the entire collapse node without prematurely showing the damage. Not a fatality. |
| B14 `keeper_hut` | `brick_restroom_rear` | `ch5_keep_conversation`, `ch5_keep_return`, `ch5_keep_hatch_answer`, `ch5_keep_way_out` | **Use distinct hut exterior.** The current image emphasizes the rear brick restroom, not the keeper's maintenance hut. Keep the separate approved 564×278 keeper conversation background; no main-scene scaling. |
| B14 `runoff_channel_path` | `later_park_paths` | `ch5_keep_runoff_path` | **Use distinct channel path.** The scene explicitly follows the channel and grate toward property return, which the separate image shows. |
| B17 `service_gate` | `service_depot` | `service_gate_exit` | **Use distinct gate.** The terminal action arrives at a pedestrian gate, not an indoor depot workspace. |
| B17 `dispatch_gate` | `dispatch_yard` | `dispatch_gate_exit` | **Use distinct gate.** The final threshold is not the staffed-looking dispatch floor. |
| B19 `intrusion_underside` | `intrusion_yard` | `ch5_grounds_underside`, `ch5_grounds_hatch_release`, `ch5_grounds_service_gap` | **Use distinct underneath view.** The source has the actual platform/hatch/low service gap described by all three nodes. |
| B21 `canal_towpath` | `boundary_walk` | `ch5_grounds_towpath_exit` | **Use distinct towpath.** The canal and walking exit are the literal endpoint instead of the earlier boundary sign. |

If all seven are approved for gameplay display, the 56 existing static scene IDs would use **39 distinct main background anchors + 17 planned reuses**, rather than 33 + 23. The over-water toilet aftermath is a **separate conditional/post-event view**, bringing the reviewed native scene/state image total to **40**. That would require one additional canonical art record or state entry and a separate presentation-timing choice. The six existing IDs need no route or choice rewrite, only exact image selection; the existing 56 IDs must not be removed or renamed.

## Technical/art boundaries

- Every compared PNG decodes to true **314×206**, opaque, with a constrained palette: B07 32 colors; B14 40; B17 23; B19/B21 24. This is a mechanical observation, not proof of hand-authored native-grid pixel clusters.
- B14 V04 specifically uses an approved Chapter 5-derived 40-color palette and no spatial dither; [B14 review README](https://github.com/InterstellarHarvest/CYOA-storyboard/tree/art/ch05-b14-next-main-scenes-review-20261129/docs/chapter-05/art-review/B14) records Nate's visual approval. Preserve the approved version.
- **Do not** replace source-approved PNGs with 4× review enlargements or rescale them into portraits. Fatal vignettes stay separate at native 314×206, rendered 2× in the death popup.
- The same unresolved native-authorship/Chapter 2 craft gate described in B27/standard 129 applies. Any future pixel changes require a new comparison and Nate's eyes.

**Proposed owner decision:** approve the six literal distinct scene mappings, and approve a post-impact B07 aftermath presentation (with no added death or changed outcome). The B28 branch itself makes none of those changes. No merge, release or private game edit is authorized by this review file.

## Reproduction

From a checkout containing B27 previews and fetched B07/B14/B17/B19/B21 remote review refs:

```bash
python docs/chapter-05/art-review/B28/render_exception_comparisons.py
```

The script pins full source Git commits and SHA-256 values in the generated comparison index, checks native dimensions, and renders 1× or exact 4× nearest-neighbor without writing to source assets.
