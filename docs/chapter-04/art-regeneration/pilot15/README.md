# Chapter 4 / Pilot 15: Staff Lavatory, three-state review

Status: **SUPERSEDED / unselected historical draft**. Nate rejected the
floating, flat-looking cartons and mismatched perspective in these overlays.
See [pilot16](../pilot16/README.md) for v05 with integrated carton depth,
ground contact and shadows. This earlier study is retained for comparison.

## State ledger

| Story node | New preview | Required visible beat |
| --- | --- | --- |
| `hotel_staff_lavatory_storage` | `staff_lavatory_v02_storage_boxes_63c_1x.png` | Actual toilet is at least identifiable behind an obvious but controlled pile of wedding-favor boxes, with place cards on cistern; assistant remains a separate character. |
| `hotel_staff_lavatory_move_boxes` | `staff_lavatory_v03_sold_tag_63c_1x.png` | Boxes moved to side; toilet becomes fully visible but red SOLD ribbon and LOT 58 auction tag bar use. |
| `hotel_staff_lavatory_temporary_use_permit` | `staff_lavatory_v04_permit_clipboard_63c_1x.png` | Ribbon removed, lid raised, paperwork/clipboard put on toilet seat; assistant still cannot grant use permit without testing. |

Old selected image makes the actual toilet unreadable under crates and a full
assistant sprite, then repeats oversized WEDDING FAVORS lettering. The new
empty ImageGen-derived architecture has an unambiguously placed toilet,
cistern and flush handle, washbasin, tile walls, lamp, and open sightline.
Action states are **deterministic native-grid pixel edits** over this *same*
314×206 base: boxes and their small labels, red ribbon, LOT 58 tag, open lid,
and clipboard. All assistant/character staging is still pending.

## Files and QA

- `staff_lavatory_imagegen_source_v01.png`: source reference, *not*
  native-grid production art.
- `build_staff_lavatory_review.py`: resize source nearest-neighbor to
  314×206, quantize to 56 colors without dithering, then draw a deliberately
  limited native-pixel prop palette (≤64 total) for the three states. Generates
  exact nearest 4× (1256×824) and comparisons against selected Ch2, approved
  Ch5 and selected older lavatory.
- `staff_lavatory_v01_empty_56c_1x.png`: untouched reusable source-derived
  empty base before conditional wedding props.
- `staff_lavatory_v04_three_state_1x_ch2_ch5_comparison.png`: all three states
  and benchmark images side by side at real 1× size.
- `staff_lavatory_v02_storage_boxes_63c_1x_4x_review.png`,
  `staff_lavatory_v03_sold_tag_63c_1x_4x_review.png`,
  `staff_lavatory_v04_permit_clipboard_63c_1x_4x_review.png`: exact 4× review
  with old art shown at native scale.

Regenerate with
`python docs/chapter-04/art-regeneration/pilot15/build_staff_lavatory_review.py`
from repository root (Pillow required).

## Production gates and limitations

- All exports 314×206 opaque RGB, ≤64 colors, integer-nearest exact 4×.
- Source-derived room is still **not hand-drawn native-grid background art**;
  the temporary prop additions *are* native-grid. No final art selection.
- Box proportions, tag legibility, and clipboard readability must survive
  later true pixel redraw and character layering. An assistant portrait or
  temporary sprite should be handled separately, not baked into the base.
- The exact full LOT 58 legal notice is narrated rather than engraved in
  unreadable miniature text; the two-line tag identifies LOT 58 and SOLD.
- Story, selected art, registries, runtime, merge and publication untouched.
