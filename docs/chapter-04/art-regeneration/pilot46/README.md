# Pilot 46 — Bridal Lavatory quiet v03 and approved v04 depth refinement

**OWNER APPROVED 2026-11-30: v04 40-color review direction.** This folder
preserves both the generated source and deterministic 1×/4× reductions.
Approval authorizes preservation on the Chapter 4 draft review branch;
production integration and final native-grid selection remain separate gates.

## Scene invariants

One opaque 314×206 background serves seven `grand_bellevue/bridal_lavatory`
story nodes. A spotless, apparently functional hotel bathroom has **exactly
three distinct seashells** on a wall-mounted Art Deco counter—left round,
middle ridged conch, right scalloped—and **no toilet, sink, drain, bathtub,
shower, mirror or other plumbing fixture**. The ceiling AI speaker, wall
geometry, doorway and counter do not change between states. No NPC is baked in.

## Review sequence

- Pilot 17 v02: earlier more detailed and amber-tinted study, preserved.
- Pilot 46 v03: quieter cream/teal architecture, simplified ornament, matte
  floor planes and 40-/48-color native-size reductions.
- **Pilot 46 v04: owner-approved** stronger architectural corners, shelf
  shadow and shell contact shadows while retaining v03's restrained density.

Key review files:

- `bridal_lavatory_quiet_v04_1x_ch2_ch5_comparison.png` — old selected scene,
  earlier concepts, selected Chapter 2, approved Chapter 5 and Staff v06.
- `bridal_lavatory_quiet_v04_40c_1x_exact4x_review.png` — approved review
  direction at 1× and exact nearest-neighbor 4×.
- `bridal_lavatory_quiet_v04_48c_1x_exact4x_review.png` — optional 48-color
  comparison, not separately selected.
- `bridal_lavatory_quiet_depth_source_v04.png` — recovered exact ImageGen
  source from the saved generated artwork; its 1× reductions are derived.
- `build_bridal_quiet_v03_review.py` — reproducible source-to-review build.

Outputs have 314×206 opaque RGB, no quantization dithering, at most 40 or 48
colors, and exact 1256×824 nearest-neighbor inspections. They are source-derived
pixel reductions, **not entirely hand-authored native-grid game art**.

No selected artwork, story JSON, registry, private game, PR merge or public
storyboard changes are part of this review-only checkpoint.
