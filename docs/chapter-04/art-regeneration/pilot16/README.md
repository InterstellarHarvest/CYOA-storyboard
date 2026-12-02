# Chapter 4 / Pilot 16: Staff Lavatory v05, perspective correction

Status: **draft, unselected**. Supersedes the flat-looking native-grid carton
overlays from [pilot15](../pilot15/README.md) after Nate's direct feedback:
boxes and other toilet-room props read as pasted over the image, with an
incorrect perspective.

## Revision

Instead of drawing independent cuboids over a finished 314×206 room, the new
review **edits the source scene with full knowledge of its geometry**:

1. `storage`: boxes sit flush against walls and grey floor; top planes recede
   consistently toward the original room's vanishing point, with stepped
   cardboard shading and cast shadows. One front-center FAVORS crate blocks
   the toilet lid while the cistern remains visible.
2. `sold`: that centre carton is removed, leaving the left/right stacks at the
   same scale and positions. An integrated red ribbon, bow and hanging auction
   tag mark the toilet as sold. A small **58** lot number is cleaned on the
   actual 314×206 grid; the full legal notice remains in narrative text.
3. `permit`: same stacks stay in place, ribbon removed, toilet lid upright;
   small paper clipboard lies *on the seat*, with plausible scale and shadows.

No assistant is baked into the base; her portrait or a conditional figure
remains independent. The storage / sold / permit sequence continues to serve
the same three Chapter 4 narrative nodes without changing story content.

## Source and review files

- `staff_lavatory_{storage,sold,permit}_integrated_source_v05.png`: separate
  high-resolution ImageGen **edits** anchored to the same original room.
- `build_integrated_staff_lavatory_review.py`: deterministic nearest sampling
  to 314×206, one shared 64-color median-cut palette across all sources,
  **no dithering**, exact 4× nearest-neighbor enlargement, plus native 3×5
  ink lettering on the existing small hanging tag.
- `staff_lavatory_v05_{storage,sold,permit}_integrated_64c_1x.png`: actual-size
  version for each narrative state.
- `staff_lavatory_v05_{storage,sold,permit}_integrated_64c_1x_4x_review.png`:
  exact 4× alongside the previous, visibly flatter pilot15 study.
- `staff_lavatory_v05_three_state_1x_ch2_ch5_comparison.png`: 1× combined
  board including selected Chapter 2 and approved Chapter 5 references.

Rebuild from repository root:
`python docs/chapter-04/art-regeneration/pilot16/build_integrated_staff_lavatory_review.py`
(Pillow required).

## Acceptance boundaries

- These are **composition studies, not independently authored native-grid final
  art**. The three full-res edits subtly change some architectural pixels;
  later production will need a locked shared room base and exact masks.
- The former `pilot15` overlays remain in review history solely as a visual
  explanation of the rejected flat-perspective approach; **v05 supersedes
  those recommendations**.
- All outputs 314×206 opaque RGB, at most 64 colors, exact 1256×824 4×.
- No `assets/selected`, story JSON, registries, game, merge or publication
  changed. PR remains draft.
