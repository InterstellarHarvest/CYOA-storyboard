# Batch E · There Goes the Neighborhood and Home, Sweet Home

30 December 2026. Nate approved ED023–030 in full at fff6b3f9 and d402355a. Review baseline storyboard cdc281f6, game 7996ae8d, content 32f44aeb1bb0. Release authority c8b4394e, REVIEW-06. See CHANGES-E.json (362615d8) for source paths, exact replacements and conditions, AUDIT-E.json (24da0c48) for the inventory, branches, checks and ending locks. Documentation only.

## Approved corrections

Manifest fields use zero-based text positions, inclusive ranges, all for a node body and @ for the named choice's result. Keep speakers, paragraph breaks, wrappers and predicates on individual replacements. Empty replacements remove only the specified text. Return variants replace only the destination's body after its incoming result. Never remove controls, effects, art, hazards or checks. The FR entries implement scope approved by Nate. Wording for previously unspecified returns is the editorial draft.

- FR27 removes END CHAPTER 8. only. Keep the last sentence, CONTINUE and the chapter printer.
- FR36 and FR11. At the first garden wall, a little cabinet welcomes you home. You can see your house farther down the street. The placement follows the existing street artwork and arrival_terminal opening. Leave bypass equally available. Check first-time readers without prompting them. No extra hint about correction, suspension or a preferred ending.
- FR37 removes the handle count. Check success with and without earlier automobile use. Failure leads to the fixed footway. Both retain the handle for home.
- FR38 keeps the delivery arc warning, retreat and hand check. The headline is free. Check direct and headline-first approaches.
- FR39 keeps the neighbor's answers, the collector's failed fold, the lamp's excellent “stay here until you get home” line and NO BATHER DETECTED. Keep the card and inventory versions aligned. Show the record itself after NOT YET, badge, portrait, forwarding status and correction. Retain CORRECTION REQUESTED below the three lines after a dispute, including when NOT YET is pressed later. Never infer a dispute from the record being viewed. ch8_arrival_record_seen is set during entry, so avoid using that alone to suppress first address entry. Keep the clock diagram on first approach and both labels on returns. Preserve the unspent token if declined.
- FR40 removes “again” on every route to the cylinder. Verify direct cupboard, bath, plug with or without hook and prior lid inspection.

## ED031–038 · approved in full by Nate on December 30

1. ED031. The neighbor can read the termination notice before the player tells them about the job. Change just that later reply after either version of the notice. Preserve the first disclosure and wireless language.
2. ED032. Keep the soaked shoes or dry garden exit on first arrival only. The grocer and both postal exits return to the shops.
3. ED033. The player turned the corner in ch8_next_block. On later returns retain the moving bridge and safe footway without discovering the trench again.
4. ED034. Taking the free paper can bypass both the headline board and inventory READ. Remove “rest of” at pickup and “again” in the kitchen. Keep both leisure jokes and the exact headline. No new flag.
5. ED035. Let the basket receive the newspaper and let the popup supply BREAKING NEWS. Retain the reaching hand, current fatality title, image, body and button.
6. ED036. The washer is the payoff to ORIGINAL ARTICLE: UNRECOGNIZABLE. The player is still outside. Lose the second stapler explanation after the successful stapling result. Both item routes can coincide.
7. ED037. Name the cylinder. The preceding noun is the pink slip, visible inside the window. The cylinder is the object wedged in the bowl. Keep the red band and danger beat.
8. ED038. The jug is visible in the cupboard in the kitchen art. Leave it there until the fill action. Returning from the plant or paper should not re-enter the room, take out a second jug or repeat the emergency dinner line. Test both orders, both inventory verbs, named and unnamed plant, earlier watering and retained Bulletin.

## Verification

| Chapter | Nodes | Cards excluding restart | SHOW | USE | Card checks | Extra USE checks | Direct fatal checks | Outcomes |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 8 | 60 | 136 | 6 | 13 | 7 | 3 | 4 | 165 |
| 9 | 40 | 63 | 2 | 7 | 3 | 1 | 1 | 76 |

Compared all 100 source bodies, objectives, effects, choices, USE, SHOW and holds with the compiled story, ignoring author notes. Checked five titles and messages in game/content/death-presentations.generated.js. Reviewed the four street risks and the cylinder, their commitment points and safe exits. Keep all rolls hidden. The tool failures at the bridge, paper and cistern and both parcel conditions remain nonfatal. All 241 local outcomes matched destinations using isolated seeded baseline rules fixtures. The 153 predicate occurrences in AUDIT-E include repeated predicates on separate controls and effects.

From a Chapter 8 fixture, crossed the garden and postal path to the footway, then followed eleven variants from the lane through Chapter 9. Street bypass, cabinet bypass, record alone, NOT YET, badge, photograph, forwarding and all inquiries combined each allowed only acceptance. Correction followed by immediate departure, correction before further inquiries and correction after inquiries each allowed both choices. Verified all fourteen resulting terminal states. Also exercised intact and damaged property, collecting or leaving the fragments, token spent at bridge or clock, washer repair, both kitchen orders, both handle outcomes and both notice statuses via card and inventory. These are baseline rules checks with supplied entry inventory, independent of browser testing.

Keep the ordinary floorboard, ironing board, duck, bath refusal, self-acknowledging receipt and kitchen escape. Keep the pending bus charge tied to ch7_bus_fare_recorded as authored. The deferred taxi bill is separate. No calendar dates, explicit relief or further rewards.

## Protected close and checkpoint

Only ch8_arrival_correction sets ch8_arrival_disputed. Retain both choice results and both surviving nodes verbatim. C closes the door, holds 6000 ms after “Six seconds pass.” and ends “Nobody applauds.” D always remains available, returns to the flooded bathroom and ends “You no longer have a place of employment.” No death overlay or extra ending copy. Confirm actual silent interval, restart timing, reload and fit in both browsers during integration. No browser timing claim here.

All 954 nodes source reviewed. After owner decisions proceed to F, reconciling the full inventory, fatalities, unresolved notes, route and wording dependencies, approved manifest, verification checklist and Claude handoff. No active game, artwork, engine, save, release or main changes.
