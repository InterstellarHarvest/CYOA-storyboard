# Chapter 4 / Pilot 29: restrained material density on selected Boiler pair

**Status: UNSELECTED material-cleanup review; canonical selected originals
remain authoritative.** Nate approved the direction of reducing excessive
fragmented highlights on Service Passage, then asked to continue. This pilot
applies that *same limited surface-material approach* to the **two exact
owner-selected Boiler scene sources**. It does not invent a new composition,
person, machine, sign, color scheme or narrative state.

## Input locks

Both images are the original **314×206 opaque RGB** selected masters, verified
by SHA-256 on every script run:

| Image | Original colors | Selected SHA-256 |
| --- | ---: | --- |
| Boiler Access | 95 | `c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f` |
| Boiler Room | 137 | `c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c` |

Neither image is globally recolored or palette-quantized. Every changed
logical pixel uses an RGB value already present in its **own original**.

## Local edits and rationale

- **Boiler Access — 965 pixels:** 320 connected near-tone plaster pixels,
  645 near-gray floor fragments. The original Lot 31 chair, porters, boiler,
  pipework, floor guide line, auction doorway and 2-node scene arrangement
  are untouched in their silhouettes and placement. Some chair fabric is
  still finer than the Chapter 2 benchmark, and no unsupported pattern
  redesign was attempted here.
- **Boiler Room — 861 pixels:** 65 small wall material clusters, 83
  isolated gold flecks inside the lower grille, 83 isolated floor glints
  and 634 overbright floor-reflection facets consolidated to a restrained
  existing warm-material color. This preserves lamp-reflection placement
  while reducing the bright checkerboard effect at 1×. The pressure gauge,
  both existing signs, chained lavatory door, large valve, engineer and
  mechanical geometry keep their exact established staging. The floor is
  less visually distracting, but fine grating/wall construction still needs
  a craft decision before this could be a final replacement.

These are material *texture* edits, not a replacement for independently
authored pixel-art finishing. The 95/137 source color counts remain intact;
the user concern here is **spatial visual noise**, not an arbitrary count.

## Inspection

1. `boiler_pair_material_restraint_ch2_ch5_1x_comparison.png`: original
   selected and lower-noise candidates side by side at true 1×, alongside
   selected Ch2 and approved Ch5 references.
2. `boiler_access_material_restraint_v01_1x_exact4x_review.png`: true 1×
   and exact 4× nearest-neighbor detail with original 1× inset.
3. `boiler_room_material_restraint_v01_1x_exact4x_review.png`: same.

Reproduce with Pillow from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot29/build_boiler_material_restraint.py
```

The script asserts the original selected input hashes and checks that output
pixels contain only source-palette colors. No source input is overwritten.
No unapproved Restroom concepts, global automatic smoothing, Chapter 4
registrations, narrative, game files or publication were changed. A final
selection would still need Nate's eyes before replacing either original.
