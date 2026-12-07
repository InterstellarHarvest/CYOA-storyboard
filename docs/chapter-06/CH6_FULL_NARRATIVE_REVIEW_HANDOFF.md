# Chapter 6 — Full narrative assembly and review handoff

Status: complete narrative draft, notForGameplay. Ten batches, no temporary review boundaries. Four nonfatal endings: public_walkway, exhibition_side, staff_passage, dispatch_road. All preserve earlier flags/inventory and write ch6_exit_route only. Chapter 7 destination unspecified. Seven fatalities (six checked and one deterministic cutaway toilet), ten check families, fourteen card check IDs, all earlier items optional. Foam cartridge consumed only on explicit use. No new permanent inventory objects. No successful relief or removed spaces restored. Independent toilet supply remains functional; repair restores handwasher and converts restroom temporarily into auxiliary dishwashing area.

Continuity fixes: actual game rules supports distinct-key conjunction but not all; Ch5 approach uniquely identifies service-road launched/walked variants. Explicit tray handback, potato moved before replacing plate, coherent lock/repair state, repaired diner/waiter callbacks, family redirect blocks institutional demo, completed display and transient label callbacks. No changes to Chapters 0–5 or game engine. Four exit approaches permit retreat.

## Authored graph QA
{
  "nodes": 170,
  "cards": 512,
  "fatal": 7,
  "survivors": 4,
  "checkIds": 14,
  "checkFamilies": 10,
  "items": 16,
  "routeTests": 24,
  "cardWitnesses": 501,
  "aliasWitnesses": 30,
  "dieTests": 84,
  "expanded": 54028,
  "missingNodes": [],
  "inactive": [],
  "individualMissing": [
    "ch6_wc_cloth/expo_examiner_badge",
    "ch6_wc_cloth/expo_examiner_badge"
  ]
}

Independent directed stateful witness search, bounded per goal, using conditions and effects on authored files. Synthetic all-item fixture is not a claim of reachable combined prior inventory. Individual-item witnesses and absent-item gates tested, four exits itemless from five arrivals and direct fallback. Contract fields and condition vocabulary checked against sync-contract.json and game/js/rules.js. Any nonempty missingNodes/inactive/individualMissing entries are unresolved witness-search gaps, not proof of unreachable content. Full repository smoke, browser and imported runtime QA pending. Run node tools/storyboard/qa-ch6-narrative.mjs. No gameplay integration, merge or deployment. Artwork PMO after owner review; gameplay PMO after artwork and narrative lock. Six visible inventory slots, scrolling allowed.
