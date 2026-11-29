# Chapter 4 / Pilot 12: Loading Dock staging review

Status: **draft source-derived design study, unselected**. Working on the
Chapter 4 main-scene audit after Ballroom v03 composition approval.

## Narrative and visual scope

Three nodes share `grand_bellevue/loading_dock`:

- `hotel_service_arrival`: wide receiving bay, two freight lifts, shipping
  crates, hoist lowering the ornamental chandelier into a protective crate,
  and a piano too wide for the service doorway.
- `hotel_service_foreman`: foreman dialogue remains character/portrait staging;
  the neutral background contains **no baked-in worker sprites**.
- `hotel_service_park_exit`: a small pedestrian side gate must be easy to find
  without confusing it with the staff-corridor doorway.

Old selected art is highly mottled, with small indistinct workers, crowded
furniture, and compressed prop scale. The new concept uses a broader aisle,
two stable elevator shapes, a readable chandelier crate in left foreground,
and a piano trolley on the right. Staff corridor is left of the lifts; the
outside pedestrian gate is past the crates. This is a **layout direction**,
not a canonical scene replacement.

## Generated concept and reproducible review

- `loading_dock_imagegen_source_v01.png` — high-resolution ImageGen source.
- `build_loading_dock_review.py` — deterministic nearest-neighbor reduction
  to 314×206 RGB, 48/64/96-color median-cut palettes without dithering;
  exact nearest-neighbor 4× enlargement and comparison boards.
- `loading_dock_v01_64c_1x.png` — primary small-size staging study.
- `loading_dock_v01_64c_1x_4x_review.png` — large pixel review with old 1×.
- `loading_dock_v01_1x_ch2_ch5_comparison.png` — old art versus all reductions,
  selected Chapter 2 craft, approved Chapter 5 B10, Ballroom v03 draft.

Rebuild with `python docs/chapter-04/art-regeneration/pilot12/build_loading_dock_review.py`
from repository root (Pillow required).

## Readout / remaining constraints

- The broad-scale silhouettes and clear route staging are improved over old
  selected art, and no figures are permanently baked into the background.
- At 1×, the piano should read as being obstructed by the right service door;
  the foreman and workers can be separate conditional characters.
- The open gate may suggest an inviting exterior. It does **not** expose or
  imply later park hazards.
- These proxy reductions are **not actual native-grid hand-authored pixel art**.
  Before production, redraw/select deliberate pixel clusters, check the
  chandelier's hanging geometry and piano/door clearance, and verify exit
  hit regions against the actual game stage.
- No `assets/selected`, story text, registry, or runtime files changed.
