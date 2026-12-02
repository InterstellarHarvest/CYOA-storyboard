# Chapter 4 / Pilot 14: Service Alley reusable background

Status: **draft unselected source-derived composition**, not native-grid
production art. Follows Loading Dock v01 and Loading Lane v02.

## Two uses with different temporary action

1. `entry_presenter_help_end`: player exits the Pavilion's maintenance
   passage. **Two workers carry an enormous upholstered sofa** toward the hotel
   while a third wheels **wedding decorations**. A sign by the service
   entrance directs **STAFF AND VISITORS** toward the restroom.
2. `entry_attendant_honest_end`: same alley but **delivery truck reversing**;
   driver arguing with a man carrying **a large flower arrangement**. Hotel
   doorway held open by a crate marked WEDDING CAKE - THIS SIDE UP, which is
   tipped sideways; beyond is a restroom icon.

These branch-specific props and figures must **not** appear in the same
neutral background; they require separate temporary layers. Old selected art
permanently bakes in one sofa-carrying action and tiny unstable human
proportions. This v01 source leaves an open walking alley between the
Pavilion's exit on the left and hotel's service door to the right. The latter
shows an interior restroom arrow and a blank wall plaque.

## Review asset ledger

- `service_alley_imagegen_source_v01.png` generated original source image.
- `build_service_alley_review.py` deterministic native-size 314×206 nearest
  reduction, 48/64-color median-cut with **no dithering**, exact 4× zoom, and
  comparative review with selected old, selected Ch2, approved Ch5, Lane v02.
- `service_alley_v01_64c_1x.png` simple empty base proxy.
- `service_alley_v02_staff_visitors_native_64c_1x.png` same proxy with a
  clearer manually pixel-painted restroom pictogram and **STAFF / AND /
  VISITORS** plaque, reusing existing palette colors.
- `service_alley_v02_staff_visitors_native_64c_1x_4x_review.png` 1× and exact
  nearest 4× quality review.
- `service_alley_v02_1x_ch2_ch5_comparison.png` 1× comparison sheet.

Rebuild from repo root with
`python docs/chapter-04/art-regeneration/pilot14/build_service_alley_review.py`
(Pillow).

## QA / remaining decisions

- Base and sign are ≤64 colors, RGB opaque 314×206, exact 1256×824 4×.
- **No action overlays built yet.** Before any full narrative-production
  selection, separately stage the sofa + decoration trolley and the reversing
  delivery + flowers + sideways cake crate; confirm scale and no blocked exit.
- Native-grid sign work is a localized pixel intervention only. All other
  pixels come from nearest-sampled generated source; not hand-authored final
  native-grid art. Note that facade brand lettering is source-derived.
- No selected/canonical assets, story, registry, runtime, merge or publishing
  changed. Draft review only.
