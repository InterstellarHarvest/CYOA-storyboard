# Pilot 72 — Chapter 4 NPC physical integration pass

**Status:** review-only. Six revised conditional action overlays. Not selected,
approved, registered as in-game masters, or merged. Draft PR #60 remains the
review destination. Pilot 71's **character design/detail level is retained**.

## What changed after the review

Pilot 71 came much closer to the reference-guided NPC density, but some figures
looked cut out and pasted over the room: shadows were offset from shoe soles,
people stood *in front of* furniture they should pass behind, and the salvage
clerk's feet crossed the staircase rail without a believable stair tread.

This is a staging correction, not a repeat of the too-detailed Pilot 69 or the
too-flat Pilot 70. It rebuilds each frame from the same six Pilot 71 actor
sources, same native figure sizes, identical room plates, and retained large
props, while changing depth and contact geometry:

1. **Service Alley / sofa procession:** shoe-level paving contact; sofa casts a
   directional floor shadow; the sofa's **lower** cushion front masks the
   lifters' hands, and the supplies trolley front passes ahead of its porter.
   The lifters' faces stay clear of the sofa—no headless/hidden workers.
2. **Service Alley / reversing delivery:** the driver is restricted to the
   glass cab window instead of appearing in front of the truck body; florist
   shoes and freight crate have contact marks on the alley pavement.
3. **Loading Lane / staircase crew:** contacts are registered to the separate
   sidewalk and street positions of the workers; very short metal handholds
   join the moving crew to the stair cart already in the unchanged plate.
4. **Loading Dock / wedding cake trolley:** foreground cake/trolley visually
   crosses in front of the push worker; a hand meets the trolley bar, with
   wheel, shoe and tile contacts at their actual positions.
5. **Ballroom / organizer and florist:** the pair is grouped a little closer
   for a coherent interaction, with feet planted directly into the carpet's
   perspective and restrained rug-colored contacts.
6. **Upper Salvage / clipboard clerk:** the clerk is moved off the stairs to
   the actual mezzanine floor by the rear storage door, **behind** the original
   foreground handrail; each shoe now meets the mezzanine, not empty air.

These small contact shadows are native 1px shapes in the original room palette,
not blurred halos or generic floating bars. No extra figure detail or extra
dither pixels have been generated.

## Deliverables

- `pilot72_six_grounded_1x_comparison.png` — all six complete scene
  side-by-sides (Pilot 71 at left, Pilot 72 at right).
- `pilot72_six_grounded_exact4x_comparison.png` — six subject crop comparisons,
  exactly nearest-neighbor 4×, no smooth resizing.
- `*_rgba.png` — six hard-alpha conditional action layers.
- `*_1x.png` and `*_exact4x.png` — six complete native and exact 4× scene PNGs.
- `build_grounded_npcs.py` — deterministic rebuild with tracked source crops,
  changed occlusion order, footprint registry, and SHA/palette/alpha tests.

The preapproved five quiet room backplates have been verified against their
existing SHA-256 values and left byte-unchanged. Native art is **314×206**,
exact 4× is **1256×824**; action alpha is strictly `0/255`; color sets are
subsets of each approved room's palette (40 colors, except Ballroom 64).
Any pixel outside a conditional action's alpha is exactly the quiet plate.

Rebuild from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot72/build_grounded_npcs.py
```

Review and approval of the physical staging are required before selecting any
of these scenes for the game. Do not automatically promote the Pilot 72 assets.
