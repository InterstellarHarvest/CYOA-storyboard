# Chapter 4 / Pilot 18: Upper Salvage mezzanine

Status: **UNSELECTED source-derived main-scene concept**. Follows Bridal
Lavatory v02 review. One reusable background supports **two dialogue nodes**.

## Narrative staging

- `hotel_upper_salvage_arrival`: a crane carries a bathroom stall upward into
  the hotel's storage mezzanine; the player climbs off onto a metal walkway.
  The **entire stall enclosure is hanging from cables** several feet above the
  lower floor. It has **NO TOILET inside**: porcelain fixture stayed attached
  to the restroom floor below. Dismantled sinks, mirrors and partitions stand
  in salvage storage. An open maintenance hatch leads toward the pipes; service
  stairs lead toward the loading dock.
- `hotel_upper_salvage_clerk_directions`: clerk gives directions to the staff
  lavatory via second landing and blue door. The clerk and clipboard remain
  dialogue/conditional characters, not permanently baked into background.

Old selected scene has no visible suspended stall; it also has high-detail
industrial clutter and ambiguous route staging. New v01 establishes the full
two-cable crane-hoisted **empty green metal cubicle**, lower storage floor,
elevated guardrail/walkway, pipe hatch at left, and service stairs with a blue
door at the lower landing on right. Salvaged sinks and mirrors remain clear.

## Cleaner v02 after 1× readability concern

The initially generated v01 used dense little perforations over nearly all
of the foreground walkway, creating mottled noise at game scale. v02 is a
targeted ImageGen edit that **replaces this with large matte steel floor
plates** and simplified stair treads while preserving major scene geography.
This is consistent with Chapter 2's more deliberate large pixel clusters and
Nate's repeated direction to reduce over-dithering.

## Files / QA

- `upper_salvage_imagegen_source_v01_grated.png` — original generated source.
- `upper_salvage_imagegen_source_v02_clean_deck.png` — edited source, cleaner
  industrial floor with exact same narrative staging.
- `build_upper_salvage_review.py` — deterministic 314×206 nearest reduction,
  48/64-color median-cut, no dithering, and exact 4× preview generator.
- `upper_salvage_v02_64c_1x.png` — preferred clean-floor proxy.
- `upper_salvage_v02_64c_1x_4x_review.png` — 1×/4× versus selected old.
- `upper_salvage_v02_1x_ch2_ch5_comparison.png` — 1× old/new, selected Ch2,
  approved Ch5 B10, and approved-composition Staff v05.

Rebuild from repository root with
`python docs/chapter-04/art-regeneration/pilot18/build_upper_salvage_review.py`
(Pillow required).

## Remaining gates

- Output: 314×206 opaque RGB, 48/64 colors, exact integer-nearest 4×.
- It is still a **source-derived composition proxy**, not independently
  handcrafted native-grid artwork; final pixels, character placement and
  gameplay hit regions need separate QA before selection.
- No selected art, story JSON, registry, game, merge or publication changes.
