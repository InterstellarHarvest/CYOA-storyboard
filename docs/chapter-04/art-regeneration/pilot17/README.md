# Chapter 4 / Pilot 17: Bridal Lavatory / three seashells

Status: **UNSELECTED review composition**. Follows Nate's approval of
Staff Lavatory v05 perspective on 2026-11-29.

## Scope / story mapping

One static `grand_bellevue/bridal_lavatory` image serves **seven nodes**:

1. `hotel_seashell_room` — spotless but inexplicably fixture-less room;
   exactly three shells on a narrow counter.
2. `hotel_seashell_inspect` — focus inspection of three shells; Focus A
   close-up is a separate future asset, not a reason to change this main scene.
3. `hotel_seashell_first_attempt` — player picks up and returns shells.
4. `hotel_seashell_instructions` — bathroom AI refuses useful instructions.
5. `hotel_seashell_complaint` — missing-toilet complaint logged, still no toilet.
6. `hotel_seashell_second_attempt` — shells rearranged, certification denied.
7. `hotel_seashell_assessment_appeal` — AI appeal extends paperwork.

No major background state changes are needed. Use one stable scene across
dialogue/narrative nodes, avoiding artificial camera or room drift. A separate
Focus A close-up and bathroom AI speech/voice presentation are outside this
main-scene-only pass.

## Visual correction

The old selected art is very sparse and geometrically flat, with three tiny
similar beige blobs and much empty floor. The new scene has clearer Art Deco
recesses and paneling, one ceiling speaker for the AI, a perspective-correct
counter on wall brackets, and **three distinct shell silhouettes**: smooth,
ridged spiral and asymmetric. Their scale is chosen for 314×206 visibility.
Critically, **there is no toilet, sink, drain, or other fixture** anywhere.
The room is clean because the actual story calls it *spotless*, though the
palette remains muted rather than brightly saturated.

## Files / QA

- `bridal_lavatory_imagegen_source_v01.png` — generated high-resolution source
  for this new composition.
- `build_bridal_lavatory_review.py` — deterministic nearest-neighbor source
  reduction to 314×206 opaque RGB, 48/64-color median-cut with no dithering,
  a separate lower-saturation 64c option, exact nearest-neighbor 4× and
  historical / benchmark comparison sheets.
- `bridal_lavatory_v02_muted_64c_1x.png` — suggested restrained-color layout.
- `bridal_lavatory_v02_muted_64c_1x_4x_review.png` — large 4× vs old selected.
- `bridal_lavatory_v02_1x_ch2_ch5_comparison.png` — 1× old/new variants,
  selected Chapter 2, approved Chapter 5 B10, and accepted Staff v05 study.

Rebuild from repo root with
`python docs/chapter-04/art-regeneration/pilot17/build_bridal_lavatory_review.py`
(Pillow required).

## Limits

- New outputs are **source-derived concept proxies, not independently authored
  native-grid pixel production art**. Explicit final native-grid review and
  selection remain necessary.
- This work changes no selected scenes, story JSON, registries, game build,
  merge or publication. Draft PR review only.
