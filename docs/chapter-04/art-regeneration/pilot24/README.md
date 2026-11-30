# Chapter 4 / Pilot 24: first native-grid finishing pass

**Status: unselected production-method prototype, pending 1× visual judgment.**
This pilot takes the accepted composition directions for **Lobby** and
**Service Passage** into real 314×206 pixel editing. The source concepts are
still source-derived: these are **hybrid native-grid paintovers**, not
independently authored production masters. Do not label them selected/final.

The selected artwork, scene registry, narrative files, and game are unchanged.

## Lobby — 29-node reusable environment

Starting point: `../pilot04/lobby_bell_v04_1x.png`.

- Regraded the concept's 64-color material palette on the logical grid to
  calm the saturated crimson and gold relative to selected Chapter 2 and
  approved Chapter 5 reference scenes; no interpolation or smoothing.
- Directly repainted 1,904 logical pixels beyond the palette change. The
  left plaque now has a native-grid hotel service bell, the two doors have
  legible restroom silhouettes, and the auction podium has a compact gavel.
  Door hardware and thresholds received pixel-level cleanup.
- Output is **314×206 opaque RGB, 64 colors**, with an exact **1256×824
  nearest-neighbor 4×** counterpart. Preserve room axis, service desk,
  floral urns, restroom doors, pipes, and central red carpet.
- Still to resolve: podium emblem/wood dimensionality at native scale;
  possibly more consistent native-pixel architectural cluster decisions;
  obtain an explicit quality/selection decision before using it in 29 nodes.

Review `lobby_native_grid_v01_1x_ch2_ch5_comparison.png` and
`lobby_native_grid_v01_1x_exact4x_review.png` first. The latter shows both
the true 1× output and a non-interpolated 4× pixel inspection.

## Service Passage — 15-node background and conditional action

Starting points: `../pilot04/service_passage_empty_v04_1x.png` and the
approved-scale binary-alpha
`../pilot04/porter_chair_overlay_registered_v04_1x.png`.

- Apply the same controlled source-material palette operation to **both**
  states. The empty 15-node corridor is the stable, reusable environment.
- Paint **426 pixels** inside the approved actor/chair alpha: porter cap,
  face, collars, folds, hand, legs and feet; chair upholstery, gilt edges,
  mechanical dolly wheels. Keep the original full silhouette and scale.
- Add a 1× contact shadow only to the **conditional actor overlay**, not to
  the common empty background. Final action mask bounding box is
  `(54, 84, 131, 160)`; source actor before shadow was
  `(54, 84, 131, 156)`. Alpha is strictly 0/255.
- Every output pixel **outside that exact conditional alpha mask** is
  asserted byte-identical in the empty and action states. Action output is
  **314×206 RGB, 63 colors**; the same base palette is used in both.
- Still to resolve: stronger anatomical redraw judgment for the porter and
  chair before selection, plus the rest of the project's native redraw and
  scene-variant production. Do not embed a permanently present person in
  the shared background.

Review `service_passage_native_v01_1x_ch2_ch5_comparison.png` and
`service_passage_native_v01_1x_exact4x_review.png` first. The former includes
both empty/action states, the source pair, and chapter reference examples.

## Reproducibility / provenance

From repository root with Pillow installed:

```bash
python docs/chapter-04/art-regeneration/pilot24/paint_lobby_native.py
python docs/chapter-04/art-regeneration/pilot24/paint_passage_native.py
```

The scripts are the record of intentional **logical-pixel edits**, including
palette mappings, connected shapes, actor registration, binary-alpha and
background-isolation assertions. They write only the output images in this
pilot's folder. Comparison sheets are generated alongside native 1× and
exact-4× files. No generative inpainting or upscale occurs in this pass.
The architecture and most silhouette source pixels, however, remain from
prior image-generation concepts; do not mistake code-generated masks for
complete human-authored pixel redraws.

## Production gate after this pilot

1. Judge Lobby and both Service Passage states at **1× first**, then exact
   nearest-4×, using the Chapter 2/5 craft comparisons.
2. Accept, adjust, or reject native silhouette and material decisions;
   commission/perform genuinely independent native-pixel master redraws
   where source-derived clusters remain too weak.
3. Finish remaining main-scene masters and narrative-conditional variants
   (including the Public Corridor flooded state). Validate scene pairing,
   palette, alpha, scene coverage, and engine constraints.
4. Request Nate's explicit selection of final versions, then integrate via
   the project's separate canonical-art gates. This pilot does **not** make
   a final selection or alter the selected image set.

**Overall Chapter 4 gate remains: 16/16 composition directions assessed;
0/16 independently completed native-grid final masters selected/integrated.**
