# Out of Order / Chapter 5 / B10 — three routes beyond the park junction

**Status: Nate approved the original three B10 visual designs on 2026-11-29** ("all good, continue"). Subsequently Nate observed the **service depot was a little too detailed**. Nate approved the **simplified depot V02** on 2026-11-29 ("ok, these are good to go"). The old depot V01 remains preserved as a historical approval, but V02 is now the active approved design. The rising fence and foam lawn are unchanged. These are source-derived design approvals, not native-grid hand-authorship or canonical selection sign-off.
Prepared against Chapter 5 narrative branch
`story/ch5-later-section-assembly-20261127` (`c8c4e0f`). The earlier B09 three-way junction was approved on 2026-11-29 as well. Nothing here is selected, registered, merged, published
or integrated into the private game.

## Review first

1. [All three active designs at native 1×, alongside approved B09 junction and B05 Park Map, plus selected Chapter 2](b10_v02_native_vs_b09_b05_ch2.png).
2. [Self-establishing fence / native 1× and exact 4×](rising_fence_v01_1x_4x_review.png).
3. [Foam dispersal lawn / native 1× and exact 4×](foam_lawn_v02_1x_4x_review.png).
4. [Service depot V02 reduced texture / native 1× and exact 4×](service_depot_v02_1x_4x_review.png) — now approved.
5. [Old versus revised depot plus approved B07/B09/B03 / all true native 1×](b10_depot_v02_vs_approved_ch5_native.png).

## Scene-to-narrative mapping

| Active native image | Art key | Narrative/camera gate |
| --- | --- | --- |
| `rising_fence_design_v01_314x206.png` | `scenes:security_park/rising_fence` | `fence_arrival`, then mechanism choices. A new view nearer the B09 **left** two-door brick restroom/fountain: self-raising pointed steel fence panels, one unfinished center gap with disturbed turf, one jammed panel with accessible open cover over sprinkler pipe. No person or death foreshadowing. |
| `foam_lawn_design_v02_314x206.png` | `scenes:security_park/foam_lawn` | `foam_arrival` and `foam_valve`. New view nearer the B09 **center** kiosk/secondary small restroom: a speaker/nozzle post, waist-height white expanding foam, path drain, clearly **red** shutoff valve, elevated grated gardener's stand, nearby wall almost overtopped. White foam must not turn into a featureless white blob at native 1×. |
| `service_depot_design_v02_314x206.png` — **approved correction** | `scenes:security_park/service_depot` | `depot_early`, `depot_late`, offer and departure. View through the B09 **right** cream-and-green service depot's open double doors: visible thick supply cable, small mechanic in overalls resting her boot on the detached mower head, bench/cupboard, two plug-root spare shrub modules, onward yellow floor line to the service lane/dispatch yard. The optional cartridge has not yet been taken and is not foregrounded. The superseded V01 is preserved unmodified. |

## Design controls and continuity

The approved B09 v02 junction and B05 Park Map are the immediate visual
references. These designs keep B05's readable concrete slab joints, broad
shadows, dark tree structure, grouped leaf clusters, optimistic sky and clean
industrial green/cream. They are **three distinct scene viewpoints**, not
cropped or enlarged parts of B09. They show three incidents rather than
spontaneous extra routes, trucks or background crowds.

The first foam v01 reduction lost the safety valve's red hue in a global
median-cut palette. The active v02 native preview reserves two deliberate red
colors for the small valve while the rest stays on a clean undithered palette.
The original foam v01 reduction remains as a record of the correction.

## Depot V02 texture correction — **Nate approved**

`service_depot_source_v02.png` is a targeted lower-density redraw. It keeps
the mechanic, detached mower head, tools, two spare shrub modules, heavy
electrical feed and yellow outgoing route, but simplifies the pavement,
roof masonry, foliage and wall markings into wider, connected areas with
few isolated bright/dark pixels. `prepare_depot_revision.py` converts this
to **314×206 opaque RGB**, using **40 or fewer exact swatches** taken from
approved B03/B07/B09 scene art, with **no spatial dither**. The 4× review
is strict nearest-neighbor. Both native scenes are compared side by side in
`b10_depot_v02_vs_approved_ch5_native.png`.

The approval record of V01 is retained for traceability. V02 has now received
Nate's separate visual design approval; any canonical promotion remains a
separate workflow.

## Technical/provenance gate

- Each active native design is **314×206 opaque RGB, no more than 40 colors**.
- Every preview is **1256×824 exactly 4× nearest-neighbor** with byte-for-byte
  source-pixel replication; `prepare_review.py` verifies both formats.
- Built-in ImageGen produced the three larger source compositions using B09/B05
  as **style/geography references**. The script makes source-derived native
  reductions without added dithering. These are design candidates, **not**
  independently hand-authored game-grid masters under docs/129.
- Selected Chapters 0–4, approved B05/B09 and story files remain unchanged.

## Do not collapse artwork types

All three B10 assets are **main scenes**. Later fatality art for the rising
fence/foam failures must be **314×206 aftermath vignettes**, distinct from these
wide scenes and compared with approved death precedents. Conversation portrait
backgrounds remain **564×278 opaque RGB**, more detailed with tighter camera
viewpoints; separate foreground figures use **564×278 RGBA binary alpha**.
Focus A is **565×451**. Do not use B10's scene pixel density as a portrait
template.

**Next:** Preserve exact original approved B10 V01 pixels and all other prior scenes, and carry the approved V02 forward only at the appropriate separate selection gate. No canonical selection, merge or game integration.
