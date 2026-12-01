# Chapter 4 Restroom — four-state review gate (2026-11-30)

**READ-ONLY QA. Do not select or integrate Pilot 10 v08 by inference.**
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
| Contained | `pilot10/restroom_contained_v08_1x.png` (57c) | **UNSELECTED** | Kneeling older plumber plus standing young Eddie, no water jet. Plausible for temporarily braced valve. |
| Active | `pilot10/restroom_active_v08_1x.png` (57c) | **UNSELECTED** | Two distinct workers with pipe jet directed toward sinks. Confirm whether intended for first plumber encounter versus a later leak escalation. |
| Flood | `pilot10/restroom_flood_v08_1x.png` (57c) | **UNSELECTED** | Older plumber by sinks, **only one Eddie**, now riding the towel basket. Distinct from rejected v06/v07 double-Eddie composition. |
| Crane | `pilot10/restroom_crane_v08_1x.png` (57c) | **UNSELECTED** | Suspended stall at upper-right and temporary ceiling hatch; at 1× the **four cables** in the story and the stall's exact lifting geometry need the owner's eyes. |

[Four-state v08 overview with approved Ch2 and Ch5 references](https://raw.githubusercontent.com/InterstellarHarvest/CYOA-storyboard/be0385189ec1e47fd6e772c5574057b8f15e2263/docs/chapter-04/art-regeneration/pilot10/restroom_v08_four_state_1x_overview.png)

The story text calls out **four steel cables** tightening around the stall
partitions, an occupied stall being lifted, and an opening through the
ceiling. The current crane study conveys a hoisted cubicle, but a precise
four-cable count and which of the three visible stalls is moving are not
obvious at actual 314×206. This is a **review question**, not a claim that
the generated-source image is false or permission to redraw its composition.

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

`verify_restroom_conditional_contract.py` passed against existing review PNGs:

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

## Remaining production and integration gates

1. **Owner visual direction decision:** inspect Pilot 10 v08 at 1× and exact
   4×. Specifically confirm the older plumber vs youthful Eddie, the single
   flood Eddie/basket, and the right-edge crane stall/ceiling hatch/cables.
   The v04 muted empty base is already accepted as a review direction.
2. **Actual native-grid finish:** reduce isolated actor outlines/dither,
   hand-finish water jet/basket contact and hoist rig at exact native pixels,
   and preserve architecture byte-identically outside conditional masks.
3. **Conditional mapping:** write a proposed 12-node background-state matrix
   for separate review, distinguish the two Focus A screens, and ensure
   waterfall/flood/stall lifting do not appear in unrelated scenes.
4. **Final production signoff:** require explicit approval separately for the
   empty base **and each conditional state**. No such approval is currently
   recorded for Pilot 10.
5. **Integration:** separately authorized after artwork signoff. No selected
   art, story JSON, registry, private game, PR merge or publication change.

The Boiler pair's final visual approval remains intact (**2/16 environments
signed off; 0/16 new environments integrated**). This Restroom audit adds no
other final production-art selections.
