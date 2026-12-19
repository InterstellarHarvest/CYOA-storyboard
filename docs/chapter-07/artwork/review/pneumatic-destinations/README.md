# Chapter 7 — Pneumatic destination artwork and final locations

**Eight new native main-scene candidates, pending owner review.** F07 is a reuse decision, not a ninth image. The F08 neighborhood-map inquiry and parcel clerk conversation are compacted narrative results; no redundant new map shot or layered portrait proposed.

- [Residential collection point and Central Parcel Office — four-frame 2× review](CH7_F08_F09_I03_REVIEW_2x.png)
- [Transportation Exchange and final residential street — four-frame 2× review](CH7_I01_I02_I04_REVIEW_2x.png)
- [Production and verification receipt](CH7_F07_F09_I01_I04_RECEIPT.json)

| Candidate | Native | Exact 4× preview |
|---|---|---|
| F08a Residential Collection Point | [314×206](F08a_residential_collection_v01_314x206.png) | [1256×824](F08a_residential_collection_v01_4x.png) |
| F08b Step outside | [314×206](F08b_residential_collection_outside_v01_314x206.png) | [1256×824](F08b_residential_collection_outside_v01_4x.png) |
| F09 Central Parcel Office | [314×206](F09_central_parcel_office_v01_314x206.png) | [1256×824](F09_central_parcel_office_v01_4x.png) |
| I03 Distribution building / yard | [314×206](I03_central_parcel_street_v01_314x206.png) | [1256×824](I03_central_parcel_street_v01_4x.png) |
| I01b Exchange pneumatic receiving | [314×206](I01b_exchange_pneumatic_receiving_v01_314x206.png) | [1256×824](I01b_exchange_pneumatic_receiving_v01_4x.png) |
| I01a Exchange exterior | [314×206](I01a_transportation_exchange_v01_314x206.png) | [1256×824](I01a_transportation_exchange_v01_4x.png) |
| I02 Closed conveniences | [314×206](I02_exchange_restroom_closed_v01_314x206.png) | [1256×824](I02_exchange_restroom_closed_v01_4x.png) |
| I04 Final residential street | [314×206](I04_residential_street_v01_314x206.png) | [1256×824](I04_residential_street_v01_4x.png) |

## Continuity and typography

F08 interior shows the parcel lockers, street map with red marker, real houses and blue sedan through glass doors, and the emptied passenger capsule. Exterior matches the small building and echoes the visible houses/vehicle. F09 is a real working industrial sorting hall with a single small clipboard-holding clerk, not an exhibition hall. I01b has the familiar capsule, clear public entrance, and ceiling tubes; I01a is a real civic building shared by all other approach routes. Separate I02 convenience doors remain visibly shut. I04 is a familiar later street, not the player's own home or the next chapter.

The same silver/teal capsule, cream seat and padded restraint appear in the three actual receiving rooms. Its small acknowledgement indicator is green after successful collection, maintained in bounded native material masks. F09's factory architecture and I01b's correctly equipped capsule are revised generated sources; the I03 roadside sign was enlarged so the destination is readable. Earlier source drafts retained as source provenance only.

All new physical signage is bitmap-lettered at native scale with single-pixel regular I/T stems (uniform intentional bold or 2× stems only for large type) and stepped baselines following angled plaques. Long narrative taglines not fitting the physical signs remain in narrative, not faux lettering. Native main frames use 96 base colors plus small semantic ink/material ramps. Exact 4× nearest-neighbor exports verified.

## Review-only reuse/timing proposals

- F07's surviving `ch7_pneumatic_destination_dispatch` routes to the actual F08a or I01b using the residential flag. No generic receiving scene or additional terminal.
- `ch7_residential_collection` uses F08a; the folded map inquiry returns to that same room, where the neighborhood map is visible. `ch7_residential_exit` uses F08b.
- `ch7_central_parcel` stays F09 for compacted dialogue; the clerk is narrative-mode, not a separate portrait or different expression frame.
- `ch7_pneumatic_exchange` aliases the Exchange scene, but this particular node requires I01b; `ch7_exchange_arrival` uses I01a regardless of approach. `ch7_exchange_depart` can retain the exterior for the brief conditional deferred-fare narration; no separate fare desk or fee item proposed unless owner later requests one.
- I03 and I04 remain distinct real streets, with I04 shared across surviving routes. No Chapter 8 or home-entry art.
- Selectors above remain proposals pending actual runtime/result-timing QA in later integration.

No approved art modified, no narrative changes, no runtime or canonical selections, no deployment or merge.
