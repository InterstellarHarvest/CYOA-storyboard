# Chapter 4 Restroom — conditional state mapping proposal (2026-11-30)

**Design audit only; no story, registry, game or selected art modifications.**
All twelve nodes below presently name `grand_bellevue/restroom`; this string
does not itself select an image or advance a background-state timeline.
The muted empty P06 v04 background is an accepted composition/palette
direction, while P10 contained, active, flood and Pilot 61 crane are
unselected conditional review candidates, not production assets.

| Story node | Proposed visible main scene / timing | Integration caveat |
| --- | --- | --- |
| `hotel_restroom_entry` | **Contained** (workman kneeling, Eddie present; no jet). | The prose opens on a pristine room *with* workers and ends on the kneeling plumber. Plain empty art would omit both. |
| `hotel_restroom_plumber` | **Contained → Active** at the described metallic snap and first water jet. | A single node background cannot reflect both beats without dialogue-step art events or a split node; leave unswitched pending engine review. |
| `hotel_valve_braced` | **Contained**, no spraying jet. | Braced drip can be conveyed in text; no isolated braced pose exists. Check plumber hand/wrench contact. |
| `hotel_valve_flood` | **Flood** (one Eddie floating on towel basket). | Verify Eddie/basket buoyancy, waterline and plumber sink grip at native 1×. |
| `hotel_stall_lot_claimed` | **Contained → Crane** after `CLANK` and four cables become taut. | Needs per-paragraph/beat switching, not a universal Restroom replacement; nearest fixed toilet must stay behind. |
| `hotel_wheel_buyer_lead` | **Active**, because the pipe has burst in the parent dialogue. | The scene can still show leak while Eddie retrieves receipt, but requires continuity review. |
| `hotel_lot_receipt_study` | **Active** underneath the receipt Focus A presentation. | Preserve distinct `grand_bellevue/restroom/lot_14_receipt` focus asset; do not bake its text into the background. |
| `hotel_wheel_return` | **Active → Contained** when brass wheel shuts water off. | The branch can have a prior flood; text says the roaring water dies, not that the room is instantly dry. Needs state persistence decision. |
| `hotel_key_master_cabinet` | **Active → Contained** when isolation lever is pulled. | Preserve distinct `grand_bellevue/restroom/master_isolator` Focus A asset; handle key-access timing and persistent leak state. |
| `hotel_stall_porter_protest` | **Crane**, stall partway through hatch. | Spoken dialogue is an ongoing lifting action; four cables need to remain visible. |
| `hotel_stall_crane_success` | **Crane**, stall continuing upward. | Source text says player hangs onto the frame: current candidate contains **no player figure**. Separate close-up/action beat may be needed. |
| `fatal_stall_final_occupancy` | **Separate ending illustration** (`grand_bellevue/final_occupancy`), **not** boiler or Restroom crane. | Its `endingArt` and `deathPopup.artRef` are distinct and remain untouched; the planned aftermath art is not yet produced. |

## Cross-node engineering questions

1. Define an engine contract for **beat-level state changes** within dialogue
   and narrative nodes. A 12-node static map is insufficient for
   `hotel_restroom_plumber`, `hotel_stall_lot_claimed`, `hotel_wheel_return`,
   and `hotel_key_master_cabinet`.
2. Define persistent leak state and scene selection upon **re-entry** through
   other Chapter 4 branches. Existing action effects include `uncontained`,
   `braced`, `flooding`, and `contained`, plus `ch4_restroom_water_off`.
3. Resolve whether the **empty** master is used only as a clean reusable
   architectural base, or ever shown in a story beat with no workers. Most
   current Restroom encounters require the plumber and/or Eddie.
4. Audit object/character occlusion for two **Focus A** modes and ensure no
   action actors, water, or crane are automatically applied to unrelated
   scenes that happen to share the scene ID.
5. Obtain final native-pixel art signoff separately on the empty master and
   each used conditional state before proposing any selection/integration.

This is a planning matrix inferred from the **unchanged** Chapter 4 WIP text,
not authorization to edit that text or the runtime. P10's current full-frame
state composites are convenient review proxies; final integration may use
registered binary-alpha overlays instead.
