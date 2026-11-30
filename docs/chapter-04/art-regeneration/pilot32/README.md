# Chapter 4 / Pilot 32: Service Passage craft rebuild with exact actor isolation

**UNSELECTED source-derived review mockup.** The accepted Service Passage room
composition, two-state semantics, and previously approved-scale conditional
porter/chair image are not replaced in the game.

## Approved content / state locks

- Background content reference is the earlier accepted-direction empty scene
  from Pilot 28, `service_passage_empty_material_restraint_v03_1x.png`.
  Rebuild changes broad material rendering, not the staff-door, boiler-door,
  staircase, crate, piping, room axis, yellow line or ceiling positions.
- **Empty is the reusable backdrop for 15 nodes.** There is no human or Lot
  chair permanently baked into it.
- The conditional actor is exactly the unchanged Pilot 25
  `porter_chair_approved_scale_native_detail_v02_rgba.png`.
  SHA-256 `e2a79d1ed3c403a66b7521a66496f6fcb6880e7fdf548ea4f0c19a1376d284db`.
  It has binary 0/255 alpha and its exact 1× mask bounding box is
  `(54,84,131,160)`. Outside the mask, **every pixel** of each action image
  equals the matching empty image. The actor/chair pose, size and colors
  are preserved byte for byte.
- Style references are Chapter 2 selected Lower Irrigation, Chapter 5
  approved B10 depot and the newly liked Boiler Room *style direction*.

## Visual changes

- New muted slate/green/brass rendering uses wider calm wall, ceiling, floor
  and pipe clusters, fewer bright floor facets and simplified lamps,
  railings and door hardware. The existing `BOILER` and small `STAFF`
  labels remain visible.
- Nondithered native game-grid background studies use 48 or 64 colors;
  action composites naturally have more colors because their actor overlay
  is preserved. Both states are opaque 314×206 RGB; 4× files are exact
  nearest-neighbor 1256×824.
- The **48-color empty + conditional actor** is the first density candidate
  for review, with a 64-color comparison for nuance.

## Remaining craft gate

This is not yet an independently authored native-grid final master. The
generated architectural texture and existing actor's finer internal shapes
still need native pixel-cluster finish and a close perspective/scale check.
The latest room treatment and its integration with the old actor have not
yet been approved by Nate. This stage does not create any new furniture,
NPCs, gameplay state or permanent person in empty rooms.

Review:

1. `service_passage_rebuild_v01_ch2_ch5_1x_comparison.png`
2. `service_passage_rebuild_v01_bg48c_empty_1x_exact4x_review.png`
3. `service_passage_rebuild_v01_bg48c_action_1x_exact4x_review.png`
4. `service_passage_rebuild_v01_bg64c_action_1x_exact4x_review.png`

Rebuild and assert exact actor isolation:

```bash
python docs/chapter-04/art-regeneration/pilot32/build_service_passage_rebuild_review.py
```

No selected/canonical assets, story, actor registrations, game files, merge or
publication changed.
