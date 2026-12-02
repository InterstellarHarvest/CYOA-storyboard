# Pilot 45 — Staff Lavatory quiet three-state study (v06)

**OWNER APPROVED 2026-11-30.** The selected review direction is the shared 40-color set. This folder stores the source images, deterministic state-lock rebuild, native 1× exports, exact 4× previews, and alternatives for later integration. Canonical selected artwork, story JSON, registry, and the private game remain unchanged.

This revision replaces the excessively detailed and sometimes pasted-looking earlier storage studies with quieter Chapter 5-style architecture: large cream and teal planes, warm brass fixtures, clear room perspective, cartons grounded to side walls, and readable toilet/door scale. No assistant character is painted into the reusable background.

| State | Narrative beat | Distinct visible element |
| --- | --- | --- |
| `storage` | `hotel_staff_lavatory_storage` | Center FAVORS carton hides the toilet seat, leaving cistern visible |
| `sold` | `hotel_staff_lavatory_move_boxes` | Carton removed, red ribbon on toilet and paper LOT 58 tag |
| `permit` | `hotel_staff_lavatory_temporary_use_permit` | Ribbon removed, toilet lid raised, buff clipboard resting diagonally across seat rim |

All scenes are 314×206 opaque RGB. The 40-color build uses 37 shared room colors, reserving three vivid reds for the tiny SOLD ribbon so that the overhead copper pipe does not acquire inappropriate red highlights. Colors are reduced without dithering, and 4× previews are nearest-neighbor 1256×824.

The SOLD room acts as the pixel-identical architectural master. Story-state masks limit differences to the center storage carton or toilet/clipboard. Outside the changing center region (`y<75` or `x<118` or `x>202`), the three 40-color exports have **0% pixel differences**. The central box FAVORS stamp and hanging lot number 58 are native-grid 3×5 lettering.

## Key files

- `staff_lavatory_quiet_v06_1x_ch2_ch5_comparison.png` — selected old image and three revised states at native 1×, plus Chapter 2 and approved Chapter 5 references.
- `staff_lavatory_quiet_v06_{storage,sold,permit}_40c_1x.png` — approved review exports.
- `staff_lavatory_quiet_v06_{storage,sold,permit}_40c_exact4x.png` — exact nearest 4× exports.
- `staff_lavatory_quiet_v06_{storage,sold,permit}_40c_1x_exact4x_review.png` — annotated previews.
- `staff_lavatory_{storage,sold}_quiet_source_v06.png`, `staff_lavatory_permit_quiet_source_v06b.png` — current high-resolution sources. The older `...permit...v06.png` is retained as a superseded first clipboard edit.
- Matching 48-color review alternatives are archived but not separately selected.

Run from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot45/build_staff_lavatory_quiet_v06_review.py
```

These remain generated-source-derived studies with deterministic native pixel cleanup, rather than a claim of fully hand-authored native production art. Approval authorizes preservation on the review branch; integration into game/storyboard remains a separate gate.
