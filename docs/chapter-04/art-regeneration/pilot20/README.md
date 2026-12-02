# Chapter 4 / Pilot 20: Maintenance / pipe-isolation passage

**Status: UNSELECTED source-derived main-scene composition test.** The selected
`grand_bellevue/maintenance.png` and story references are untouched.

## Narrative and scene reuse

All **9** mapped Chapter 4 nodes reuse this backdrop across the pipe tunnel,
central-water-isolation lever choices, and the groom's hiding-place conversation.
Important story requirements:

- A narrow service walkway behind the hotel sinks, with large pipework along
  the left and hotel service doors along the right, ending at stairs.
- A central water-isolation panel with **two different functional lever choices**
  (RESTROOMS and ENTIRE HOTEL). Precise labels and inspection details belong
  to the existing Focus A view; a blank plaque is reserved here for native text.
- Industrial tank/boiler and coal scuttles that plausibly provide the hiding
  place for the groom. The groom is conditional dialogue/portrait art, not a
  permanently crouched figure in all nine nodes.
- Retain walkable floor and the service-stairs route; never depict the player.

The selected image permanently contained a crouched human at screen right,
which conflicts with reuse across water-shutoff scenes. The v01 layout removes
this person entirely. It also simplifies the former broad floor region into
coherent receding tile/drain lines, gives the control panel larger readable
levers, and re-establishes pipe clamps, tank and door depth. No new narrative
choices or locations are created.

## Art-direction comparison

Selected Chapter 2 `lower_irrigation` and `conveniences_bureau` are the craft
benchmarks; selected old Maintenance, approved Ch5 B10 depot and the current
Chapter 4 Upper Salvage v02 review are included side-by-side at native 1×.

- [All-scenes 1× comparison](maintenance_v01_1x_ch2_ch5_comparison.png)
- [Recommended 64-color 1×/exact-4× review](maintenance_v01_64c_1x_4x_review.png)
- `maintenance_v01_48c_1x.png` and `maintenance_v01_64c_1x.png` are
  alternative palette samples, each with a separately rendered exact-4× PNG.
- `maintenance_imagegen_source_v01.png` is the high-resolution generated
  composition edit, retained for provenance.
- `build_maintenance_review.py` reproduces downsampling, no-dither palette
  studies, reference sheets and exact 4× checks.

Run from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot20/build_maintenance_review.py
```

## Next production gates

The ImageGen source was nearest-resampled to 314×206 RGB and median-cut to
48/64 colors without dithering. **This is not independently native-authored
pixel art.** The 1×/4× sheets make that distinction visible; pixel count/color
count do not prove Chapter 2-standard craft.

Before any replacement selection: hand-paint the 314×206 pipe highlights,
lever geometry and plaque labels (avoiding illegible generated type); compare
repeated 1×/4× native clusters to Ch2; verify the nine-node route and the
existing isolation Focus A; plan any conditional groom overlay or rely on
dialogue/portrait; check the hotel service-door/stair scale against adjacent
scenes. Final file hashes and explicit approval remain required.

**Recommendation:** carry the clearer empty-corridor, two-lever and scuttle
composition into native finishing, subject to owner review. Do not register,
merge, publish, modify game code, or replace selected image bytes from this
candidate.
