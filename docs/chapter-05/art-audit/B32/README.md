# B32 — Chapter 5 approved-art final visual audit and production-method exception

**Review outcome (2026-11-30): retain the approved images unchanged.** Following Nate's direction to favor a selective visual/pixel audit over wholesale reconstruction, we examined all **66 unique selected native PNGs representing 83 canonical art records** against the Chapter 2 benchmark. No image presented a defect serious enough to justify altering previously approved pixels. The two earliest outdoor backgrounds are noted as watch items, not silently replaced.

This document is a Chapter 5 **exception to the source-method requirement**, not a revision of the global standard `docs/129_PERMANENT_PIXEL_ART_PRODUCTION_STANDARD_20261122.md`, and not a claim of manually reconstructed native-grid authorship. These exact files passed owner visual review through B00–B30. They remain source-derived where their review provenance says so. The B32 review explicitly accepts that disclosed provenance *for these exact selected SHA-256 bytes*, subject to Nate's final inspection of the comparison gallery. Any newly created replacement image must follow standard 129 and receive its own visual approval.

## Compare before considering changes

The sheets use the **actual selected native pixels**, not regenerated approximations. Labels sit outside the artwork. Native scene panels are truly 314×206; zoom pairs are exact 1256×824 nearest-neighbor with no smoothing. The main benchmarks are Chapter 2's **Public Conveniences Bureau**, **Control Tower**, **Spore Garden**, and **Moving Forest**. Chapter 4 was intentionally excluded as the style benchmark because Nate flagged several of its treatments as divergent.

| Group | Comparison sheets |
| --- | --- |
| Main-scene opening and early park | [Native page 1](scenes-native-01.png) · [page 2](scenes-native-02.png) |
| Lake, boathouse, incinerator, return | [Native page 3](scenes-native-03.png) · [page 4](scenes-native-04.png) |
| Depot, walkways, cordon, final exits | [Native page 5](scenes-native-05.png) · [page 6](scenes-native-06.png) · [page 7](scenes-native-07.png) |
| Selected exact-4× checks | [Park Edge](park-edge-4x.png) · [Secluded Shrubs](secluded-shrubs-4x.png) · [Boathouse intact](boathouse-intact-4x.png) · [Boathouse aftermath](boathouse-aftermath-4x.png) · [Cordon lawn](cordon-lawn-4x.png) · [Dispatch gate](dispatch-gate-4x.png) · [Canal towpath](canal-towpath-4x.png) · [Fence mechanism](fence-mechanism-4x.png) |
| Two NPC pairs (564×278) | [Native Chapter 2/5 portrait-plus-independent-background comparisons](portraits-composite-native.png) |
| Five inventory pairs | [Inspection art 565×451](inventory-inspections-native.png) · [Slot icons 96×96 plus exact-4× diagnostic](inventory-slots-native-and-4x.png) |
| Twelve fatality vignettes | [Native 314×206 against Chapter 2](fatalities-native.png) · exact gameplay 2× [01](fatality-gameplay-2x-01.png) / [02](fatality-gameplay-2x-02.png) / [03](fatality-gameplay-2x-03.png) / [04](fatality-gameplay-2x-04.png) |

![Early Chapter 5 scene comparisons against Chapter 2](scenes-native-01.png)

![Representative and keeper portrait compositions against Chapter 2](portraits-composite-native.png)

## Findings and action

| Art class | Coverage | Audit judgment | Action |
| --- | ---: | --- | --- |
| Main scenes and over-water after-state | 56 static story IDs + one scene state; **40 distinct PNGs** | **PASS** overall. Clear paths and object silhouettes, scene-specific perspective, restrained later palettes, and no obvious repeated NPC staging. Restroom and damage use matching camera. | Preserve exact owner-approved PNG bytes. |
| Early `park_edge` and `secluded_shrubs` | 2 of the 40 | **WATCH, not blocking.** 64-tone leaf/grass texture has more isolated color pixels than later 24–40-tone scenes; at 4× it can appear somewhat busier. However the central wire, squirrel, path and foreground foliage remain distinct; Chapter 2's lush environments also use fine foliage texture. | No repaint without a demonstrated improvement and owner eyes. These are the only two recommended spot-checks if visual concerns recur. |
| Scene signage, paths, plants and tiles | Included above | **PASS.** Previously requested readable signage, paths, parcel station surroundings, and restraint against too much dithering remain in the actual approved selections. Deliberately tiny unreadable text is left to inspection/narration. | No change. |
| NPC portraits and conversation backgrounds | 2 transparent 564×278 foregrounds + 2 separate opaque 564×278 backgrounds | **PASS.** Representative and keeper differ substantially in age, clothing, stance, facial expression, and setting. Richer background detail is appropriate for the larger portrait format. | No change. |
| Inventory | 5 × 96×96 transparent slot + 5 × 565×451 opaque inspect | **PASS.** Five distinct objects, aligned item/inspect identity, hard alpha on slots; not confused with the six-visible-slot UI capacity. | No change. |
| Death/fatality vignettes | 12 × 314×206 opaque | **PASS.** Close, event-specific aftermaths at exact **2× gameplay scale**, separate from normal 4× scene display. The electric-fence board-game-cover treatment remains a deliberate owner-approved stylistic exception. | No change, no thirteenth fatality. |
| Intentional scene aliases | 17 source-identical reuses | **PASS.** Same approved image appears behind related narrative beats; no unapproved redundant redraw. | Keep alias registrations and exact SHA provenance. |

## Diagnostics, not a style formula

The [full asset audit metrics](metrics.json) lists each of the 66 SHA-256-unique selected images with path, source, dimensions, aliases, number of colors, isolated-pixel fraction, and average saturation. Isolated-pixel fraction is a **triage indicator**, not a style score: for example a leafy canopy or detailed portrait background naturally contains more isolated pixels than a painted wall. Likewise the 64 colors in early outdoor art and 24–40 tones later in the park reflect Nate's iterative palette direction; they are not grounds for automatic recoloring.

We visually inspected all seven scene-native pages, the selected exact-4× pairs, the two 564×278 portrait composites, all five inventory pairs, and all twelve fatality native images. The comparison confirms the visual quality of existing accepted artwork without falsely certifying its source method. Regenerating or rebuilding all 66 files would introduce more composition/color drift risk than the current visible concerns justify.

## Authoritative coverage and unchanged downstream behavior

- **83 selected Chapter 5 art records / 66 unique PNG SHA-256 values**: 59 scene/portrait-background records, two character portraits, ten inventory surfaces, twelve death screens. Of the scenes, 56 static IDs resolve to 39 distinct backgrounds and 17 reuses, plus one separate approved B07 aftermath state. The unique 66 comprise 40 scene/state images + two conversation BGs + two portraits + ten inventory surfaces + twelve deaths.
- `make-review.py` verifies all selected SHA-256 values before assembling sheets. It does not modify the selected files.
- B31's timed boathouse narrative split remains the only narrative presentation change: 181 nodes, 300 player cards, 12 deaths, 4 nonfatal endings, 24 hidden-check IDs in 21 families; source prose and flagged outcomes remain intact.
- The storyboard's Chapter 5 preview `assetPath` entries remain `null`, and `notForGameplay` remains `true`. **No private game import, gameplay release, merger, or public Pages deployment** is implied by this art review.

## Reproduce

```sh
python3 docs/chapter-05/art-audit/B32/make-review.py
node docs/chapter-05/art-selection/B31/qa-boathouse-timing.mjs
node tools/sync/check-canon.mjs
node tools/storyboard/qa-ch5-chapter.mjs
```

The publication decision can now depend on the normal **storyboard PR stack review and CI**, not an unbounded reconstruction project. The private game's renderer/importer acceptance, disabled-item-message behavior (game issue #29), final Chapter 5 title, and actual gameplay integration remain separately controlled.
