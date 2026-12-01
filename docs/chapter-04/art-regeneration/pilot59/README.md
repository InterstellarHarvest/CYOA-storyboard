# Chapter 4 / Pilot 59 — Boiler pair native material-cluster cleanup

**Working direction approved, final native-grid artwork NOT signed off.** Nate's
“Ok” to the 2026-11-30 review choice authorizes carrying **Pilot 57/58 Boiler
Room** (quiet barred grille) and **Pilot 56/58 Boiler Access** (chair/porter
grip) forward as the *working bases for detailed finishing*. It does not
promote either into the canonical selected assets or authorize integration.

This pilot is a deterministic, **native 314×206** 1-pixel cleanup of those
agreed working frames. It does **not** regenerate sources, repaint the overall
composition, change a story beat, or claim whole-scene hand-authored artwork.

## Deliberate material-cluster sweep

| Scene | Protected target | Pixels corrected |
| --- | --- | ---: |
| Boiler Access | Burgundy chair-back isolated tones | 20 |
| Boiler Access | Left porter coat isolated gray tones | 6 |
| Boiler Access | Right porter coat isolated gray tones | 2 |
| Boiler Room | Chained-door slate interior isolated close tones | 92 |
| **Both** | **Total**, outside-mask pixels unchanged | **120** |

The code only removes *isolated 1-pixel minority tones* with at least three of
four cardinal neighbors sharing an existing alternate color **of the same
material**. It reads the source once, checks narrow region and color-family
gates, forbids any new colors and never changes a character's or chair's
outline, plaque/signature lettering, chain, glass bars, lock, valve, wheel,
machine contour, floor-trench, or exterior scene content. This is restrained
pixel polish, not a flattening pass or global re-quantization.

An early local candidate also proposed cleaning 38 tone pixels in the
engineer's bounding rectangle; enlarged mask review showed that these pixels
belonged mostly to the **background wall/floor**, not the coat. That entire
zone was removed **before committing**. The engineer remains unchanged.

The first Pilot 58 pass's four grip-contact and fourteen chain corrections
remain in place. Both output images stay **opaque RGB, 48 colors, 314×206**,
with exact **1256×824** nearest 4× reviews and 1× Ch2/Ch5 B10 comparison.

## Files and reproducibility

- `boiler_pair_material_clusters_1x_ch2_ch5_comparison.png`: previous vs
  improved scenes at game-native 1× alongside approved Chapter 2 and Chapter 5
  B10 references.
- `boiler_access_material_clusters_v04_48c_1x_exact4x_review.png`: exact 4×,
  inset native 1× before/after of Access.
- `boiler_room_material_clusters_v06_48c_1x_exact4x_review.png`: exact 4×,
  inset native 1× before/after of Room.
- `*_1x.png`, `*_exact4x.png`: separated review-only image outputs.

```sh
python docs/chapter-04/art-regeneration/pilot59/build_boiler_pair_material_clusters.py
```

The build checks selected-image SHA-256 locks, source Pilot 58 SHA-256 locks,
image mode/size/palette and pure nearest-neighbor 4×, every changed pixel's
permitted material and 1× coordinate, and pixel identity everywhere else.

## Still open before any final native-master selection

1. Complete the larger **manual native-grid** production polish on both
   images: porter anatomy, chair hardware/feet and tag; engineer hand/ankle,
   padlock-link continuity, wheel/bar/pipe/vent joins and trench edges. This
   120-pixel small-tone sweep alone does **not** satisfy that gate.
2. Inspect finish consistency against selected Chapter 2 and approved Chapter
   5 B10 at 1× and exact 4×, and check all conditional states at the 16-scene
   art-family level. Do not add new narrative actions to the base scenes.
3. Obtain Nate's **explicit final production native-art approval** for each
   finished background and state family, separately from direction approval.
4. Request separate authorization before replacing selected artwork or
   changing the story/registry/game, merging, or publishing.

The entire commit belongs in `docs/chapter-04/art-regeneration/pilot59/` and
review notes. Canonical artwork and all production integrations remain intact.
