# Chapter 4 Restroom — four-state review gate (2026-11-30)

**READ-ONLY QA. Do not select or integrate Pilot 10 v08 or Pilot 61 v09 by inference.**
Following Nate's explicit final visual-art approval for the separate Boiler
pair, the Restroom is the highest-risk unresolved Chapter 4 main-scene family.
Nate previously rejected an oversaturated Restroom treatment and explicitly
instructed the PMO to work only with accepted design directions. The safe
architectural base is **Pilot 06 v04 muted, 40 colors**. Its acceptance was
for composition and palette direction, **not final production artwork**.

## Existing visual candidates

| State | Review file | Current decision | Narrative role / uncertainty |
| --- | --- | --- | --- |
| Empty | `pilot06/restroom_empty_approved_layout_muted_v04_1x.png` (40c) | **Accepted working layout and muted color direction** | Three sinks, mirror, duct, two closed stalls and one visible toilet; keep this geometry byte-locked. |
| Contained | `pilot10/restroom_contained_v08_1x.png` (57c) | **Working direction retained; UNSELECTED** | Kneeling older plumber plus standing young Eddie, no water jet. Native-grid actor finish still pending. |
| Active | `pilot10/restroom_active_v08_1x.png` (57c) | **Working direction retained; UNSELECTED** | Same distinct workers with jet toward sinks. Beat-level transition needs a contract. |
| Flood | `pilot10/restroom_flood_v08_1x.png` (57c) | **Working direction retained; UNSELECTED** | Older plumber by sinks, **only one Eddie**, riding towel basket; hand-clean contact and waterline. |
| Crane v08 | `pilot10/restroom_crane_v08_1x.png` (57c) | **Superseded review option; UNSELECTED** | Upper-right lifting concept had cables, stall silhouette and cropped edge ambiguities at 1×. |
| **Crane v09** | `pilot61/restroom_crane_four_cable_v09_1x.png` (57c) | **Approved working direction; UNSELECTED** | Four separated cables, distinct hatch, single suspended enclosure, fixed toilet below, only upper-right pixels modified. No final signoff. |

[Four-state v08 overview with approved Ch2 and Ch5 references](https://raw.githubusercontent.com/InterstellarHarvest/CYOA-storyboard/be0385189ec1e47fd6e772c5574057b8f15e2263/docs/chapter-04/art-regeneration/pilot10/restroom_v08_four_state_1x_overview.png)

Nate's "Ok" retained the contained / active / single-Eddie flood directions
**for working review only**, and authorized revising the crane. His subsequent
**"All good. Keep going"** approved Pilot 61 v09 as a working review direction,
not final native-grid production artwork.
Pilot 61 authors the crane/hatch/stall overlay at actual 1× coordinates,
preserving the established P10 contained scene outside the upper-right
action box. [Pilot 61 overview with Ch2 / Ch5 references](pilot61/restroom_crane_four_cable_v09_ch2_1x_comparison.png)
and [full exact-4× review](pilot61/restroom_crane_four_cable_v09_1x_exact4x_review.png)
show the new unselected option.

**Later batch disposition:** Nate's next **“Ok”** accepted the six-image
[Pilot 62 native-touch packet](pilot62/README.md) as *working review
directions* in one approval. Its refined Restroom **active** jet and
single-Eddie **flood** variants supersede P10 v08 for those particular
finishing discussions, while leaving P10 v08 byte-identical as the
reproducible baseline. This is **not** final artwork signoff or permission
to integrate any Restroom state.

**Later state-continuity diagnostic:** [Pilot 65](pilot65/README.md) is a new
**unselected** six-image packet (four Restroom conditional candidates plus
Service Passage porter and Public Corridor flood). It applies the exact
same worker-pixel touch to contained, active and crane, preserves the active
jet delta, adds tiny four-cable hook contact marks and retains single-Eddie
flood staging. This does not override or complete the conditional mapping,
actor anatomy approval, native-master authorship or final-art signoff gates.

**2026-12-01 owner scale feedback:** Nate judged the person riding the
floating towel basket in Pilot 65's flood comparison to be too small and
the basket too much like a wooden sign. The new [Pilot 66 v02](pilot66/README.md)
enlarges only the removable Eddie/basket pair by 22% and restores a curved
wicker hull/water contact, with unchanged pixels outside the flood action
ROI. This is an **unselected correction awaiting eyes**, not a final flood
master, and it leaves contained/active/crane and all 12 node mappings alone.

The story calls out **four steel cables** tightening around the partitions,
an occupied stall being lifted, and an opening through the ceiling. Pilot 61
addresses the four-cable *read* with a separate native-pixel overlay. Whether
the reduced enclosure reads as the correct one of the three stalls at
314×206 remains a **creative owner review question**, not presumed acceptance
or permission for wholesale room redesign.

## Story reuse audit

`story/chapters/chapter-04.wip.json` contains **120 nodes**, **12** of which
reference `grand_bellevue/restroom`. Two of the 12 are *Focus A* inspection
screens (`hotel_lot_receipt_study`, `hotel_key_master_cabinet`), and
`fatal_stall_final_occupancy` uses a separate fatal illustration. Other
restroom beats include entrance, plumber, valve bracing and flood, a stall
claim and crane lift, wheel-buyer lead and wheel return, and a porter
protest. The current storyboard scene ID does **not** by itself define a
state-switching background asset contract; that must be specified at later
integration with scene-node state conditions.

No new person, duplicated assistant, water state or hoisted stall should be
permanently baked into the **reusable empty master**. Each conditional image
must be a removable registered overlay or a byte-compatible full-frame
composite with an explicit node-state mapping.

## Machine-checked image contracts

`verify_restroom_conditional_contract.py` passed against existing v08 review PNGs:

- Empty v04: **314×206 opaque RGB, 40 colors**; original selected Restroom
  SHA-256 remains `83cf1f0df4d130f24c53c931cae83fd92abef8fdc7e8f80359c5657ce051ce06`.
- All four v08 conditional states: **314×206 opaque RGB, 57 colors**. Their
  respective 1256×824 companions are **exact nearest 4×**.
- Empty → Contained: changes only within bbox **(55,115)-(142,177)**,
  **1,907** pixels (actors).
- Contained → Active: changes only within bbox **(86,125)-(132,159)**,
  **118** pixels (water jet).
- Contained → Crane: changes only within bbox **(260,0)-(314,94)**,
  **2,872** pixels (upper-right lift/hatch).
- Active → Flood: differences span bbox **(0,115)-(314,206)**,
  **13,752** pixels (water, actor relocation, basket/wake).

Those difference bounds demonstrate a structurally useful action-layer
contract. They do **not** constitute visual approval of Eddie anatomy,
plumber identity, float physics, submerged depth, or crane/stall geometry.

Separately, Pilot 61's reproducible native-grid builder asserts source input
SHA-256s, an **opaque 314×206 RGB** v09 candidate with the same 57-color
source palette and exact nearest 4× output, and a binary-alpha action layer.
It changes **2,357 pixels** vs contained, half-open bbox
`(265,5,311,90)`, with every other pixel byte-identical. The existing
v08 candidates and selected master are unchanged.

## Remaining production and integration gates

1. **Working-direction gate:** Pilot 61 v09 crane is accepted for review.
   Other P10 conditional directions remain provisional; a new
   [six-image native-touch Pilot 62 batch](pilot62/README.md) is being
   presented in one consolidated review. None is final-art signed off.
2. **Actual native-grid finish:** reduce isolated actor outlines/dither,
   hand-finish water jet/basket contact and hoist rig at exact native pixels,
   and preserve architecture byte-identically outside conditional masks.
3. **Conditional mapping:** [a 12-node state/beat proposal](RESTROOM_12_NODE_STATE_PROPOSAL_20261130.md)
   is drafted. Still decide the engine's per-beat changes, leak persistence,
   two Focus A screens, and unrelated-scene isolation before integrating.
4. **Final production signoff:** require explicit approval separately for the
   empty base **and each conditional state**. No such approval is currently
   recorded for Pilot 10 or Pilot 61.
5. **Integration:** separately authorized after artwork signoff. No selected
   art, story JSON, registry, private game, PR merge or publication change.

The Boiler pair's final visual approval remains intact (**2/16 environments
signed off; 0/16 new environments integrated**). This Restroom audit adds no
other final production-art selections.
