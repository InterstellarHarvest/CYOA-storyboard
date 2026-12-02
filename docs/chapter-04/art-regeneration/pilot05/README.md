# Chapter 4 Restroom — empty-master regeneration pilot v01–v03

**DESIGN REVIEW ONLY — NO CANONICAL IMAGE REPLACEMENT OR NATIVE-GRID SIGNOFF.**

The Lobby and Service Passage paired pilot established a sharper, lower-noise
review method. Restroom is the next Chapter 4 main scene to test that method.
The selected Restroom currently contains two worker figures inside its 314×206
main scene, despite also being reused during plumbing, flooding and crane/stall
incidents. This pilot separates the **reusable empty room** from those temporary
narrative states.

## Review in order

1. [All 1× comparisons: selected → v01 → active v03 → selected Ch2 → approved Ch5 B10, plus original leak/flood/lift states](restroom_v01_v03_ch2_ch5_and_states_1x.png)
2. [Active v03 Restroom: 1× and full exact 4×](restroom_v03_40_1x_4x_review.png)
3. [Active 314×206 base preview, 40 colors](restroom_empty_cluster_v03_40_1x.png)
4. [Previous v02 40-color material trial](restroom_empty_material_v02_40_1x.png)
5. [Previous v02 64-color comparison](restroom_empty_material_v02_64_1x.png)

## Image responsibilities and content locks

| Asset or state | Responsibility | Treatment in this pilot |
| --- | --- | --- |
| Restroom reusable main scene | Broad viewpoint with three left-side sinks/mirror, two center stall doors, visible right-hand toilet, pipes, lights, floor, service icon | Rebuilt as an **empty, dry base**. Stalls and exposed toilet remain recognizable; main circulation stays clear. |
| Plumber / worker presence | Occurs in dialogue and specific plumbing action beats | Not permanently baked into the empty base. Later conditional actors or dialogue portraits preserve them where narratively required. |
| B2-18 active leak | Water spray/wet fixtures | Existing approved conditional-reference design preserved; requires later native-grid reauthoring and alignment to any new master. |
| B2-18 contained state | Temporary containment | Existing approved reference preserved, not flattened into dry base. |
| B2-18 flood onset | Growing water/flow | Existing approved reference preserved. |
| B2-18 stall lifting | Crane removes a stall during bathroom attempt | Existing approved reference preserved; geometry must be adapted to the new base rather than silently carried over. |

Chapter 4's working narrative uses `grand_bellevue/restroom` for twelve nodes,
including entry, plumber conversation, valve events, Lot 14/wheel recovery,
stall lift, and a fatal ending. **No story or state mapping was changed.**

## Visual iterations

- **v01:** empty-room layout concept. Strong sightlines and sink/door/toilet
  readability, but too pristine and flat. 64-color nondithered 1× proxy.
- **v02:** aged materials, staining and floor variation. Compared at 40 and
  64 colors; both variants include mottling that reads as too many small flecks
  when enlarged to exact 4×.
- **v03 active:** broad solid wear clusters instead of most fine mottling;
  retains contrast under sinks, two deliberate floor cracks and worn brass.
  Active **40-color** nondithered 1× review follows the latest owner-approved
  Chapter 5 B10 palette guidance. Some fine generated material noise remains;
  this must be hand-cleaned on the native grid before selection.

All 1× images are **314×206 opaque RGB**, downsampled with nearest-point
sampling and palette-limited with *no dithering*. The corresponding exact 4×
images are **1256×824 nearest-neighbor**; their 4×4 pixel replication is
verified programmatically by `build_restroom_review.py`. These are
source-derived proxies from 1548×1016 generated compositions, **not**
independently authored 314×206 production pixels.

## References and provenance

- Chapter 2 selected `biology_park/conveniences_bureau.png` is the pixel-craft
  benchmark for sharp tile lines, silhouette readability and restrained detail.
- Chapter 5 B10 `service_depot_design_v01_314x206.png` is pinned here as
  `reference_ch5_b10_service_depot_approved_1x.png` (SHA-256
  `2737d21d660d0ebfa22610540e1e88b80513c6e0e219a61dc36314f9c444bed1`),
  sourced from approved design PR [#61](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/61)
  head `44fe568c2d9e7ae81a196a2ea0451ff2b62759f5`. This is a design
  approval reference, not a canonical selected Chapter 5 asset. Chapter 5
  development continues concurrently; update the approved baseline later.
- Existing selected Chapter 4 `assets/selected/art/scenes/grand_bellevue/restroom.png`
  and the four B2-18 conditional restroom references are unchanged.

| Generated source | SHA-256 |
| --- | --- |
| `restroom_empty_layout_source_v01.png` | `60d9233f338ceb6cb168fcacb0ba0a404dc28b962ae8137da988ac1f8d17d59c` |
| `restroom_empty_material_source_v02.png` | `70cb199ea5d5bd7e576e021b4d15661a6f5f22db7b86c7bcd735a783bd838a29` |
| `restroom_empty_cluster_cleanup_source_v03.png` | `35781c62fcc551fe26512696fada79836b034612500851e07f692c77c82caac5` |

Regenerate review proxies using `python3 build_restroom_review.py` from a full
checkout with Pillow and ImageMagick installed.

## Next gate requiring owner eyes

Decide whether the **new empty Restroom viewpoint and two-stall geometry**
preserve the intended bathroom joke and match the hotel architecture before
the much larger task of re-authoring leak/contained/flood/stall-lift states.
If accepted, lock the architecture, do native-grid craft, and construct all
conditional states on that exact new backdrop. Until then **no selections,
merges, game integration, or state registry changes**.
