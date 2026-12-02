# Chapter 4 Service Passage — quiet matte-floor v02

**OWNER APPROVED 2026-11-30 — v02 48-color background and matching conditional action state.** Nate approved v02 after seeing both 40/48-color variants. The 40-color version is retained only as an alternative. This is a restrained material-density change to the recovered Pilot 32 room, not a new staging or narrative composition. Review on PR #60; do not change canonical art or the private game.

The empty 314×206 Service Passage remains the reusable background for 15 nodes. The porter and Lot 31 chair are **conditional**: both action variants composite the exact previously approved Pilot 25 binary-alpha RGBA actor (SHA-256 `e2a79d1e...`) on the corresponding new empty room. Alpha is strictly 0/255, bounding box (54,84,131,160), and every background pixel under a zero actor alpha remains bit-for-bit identical between empty/action.

Changes: matte blue-green slate floor instead of bright reflections, broader patches of aged wall plaster, slightly toned-down brass pipe accents, stronger receding-hall depth. Content stays locked: left stairs, far double doors, yellow drain route, right STAFF door, BOILER door, towel, valves, lights, crate and bin. No additional actors or furniture.

- High-resolution background source: `service_passage_mat_floors_source_v02.png`
- `service_passage_quiet_v02_bg40c_empty_1x.png` / `_action_1x.png`: 40-color undithered RGB background, exact actor composite
- `service_passage_quiet_v02_bg48c_empty_1x.png` / `_action_1x.png`: 48-color alternative, exact actor composite
- Corresponding `_exact4x.png` are exact 1256×824 nearest-neighbor enlargements
- `service_passage_quiet_v02_1x_ch2_ch5_comparison.png` shows the prior room and action, both new variants, selected Chapter 2, approved Chapter 5 and approved Service Stairs
- Three `_1x_exact4x_review.png` sheets inspect BG40 empty/action and BG48 action

Reproduce with `python3 build_service_passage_v02_review.py`. **This is an owner-approved review direction, not yet a hand-finished native-grid master.** Final asset registration/integration/merge remains separately gated.
