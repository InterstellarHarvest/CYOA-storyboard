# Chapter 6 inventory continuity enhancement (game docs/115)

**Branch:** `integration/ch06-inventory-continuity-20261211`, from `main` `a89eb9b` (the PR #93 merge). Draft only.

**Game:** `InterstellarHarvest/out-of-order`, branch `agent/ch06-inventory-continuity-20261211` (game docs/115). It pins this branch's `story/` head while in review, and the merge commit afterwards.

**Authorization:** owner, 2026-12-11. Add four approved carry-forward collectibles to the completed Chapter 6, preserving all integrated narrative, artwork, mechanics and save compatibility.

**Not authorized:**
- merging or publishing anything before the owner has reviewed the completed enhancement, *including its artwork*;
- reopening other Chapter 6 decisions;
- Chapter 7 uses of the items;
- consuming the items in Chapter 6.

## 1. The four collectibles (`story/items.draft.json`)

| Item | Name | Where | Pickup node | Flag | READ |
|---|---|---|---|---|---|
| `ch6_educational_wooden_ball` | EDUCATIONAL WOODEN BALL | the cutaway-toilet Focus, and after watching the demonstration | `ch6_digestive_ball` | `ch6_wooden_ball_taken` | no |
| `ch6_concentrated_emergency_dinner` | CONCENTRATED EMERGENCY DINNER | the six-second dinner's presenter, before or after the demonstration | `ch6_food_emergency_dinner` | `ch6_emergency_dinner_taken` | yes |
| `ch6_detachable_selector_handle` | DETACHABLE SELECTOR HANDLE | right after restoring the pressure, and at the restored cabinet | `ch6_pressure_handle_keep` | `ch6_selector_handle_taken` | no |
| `ch6_complimentary_dinner_voucher` | COMPLIMENTARY DINNER VOUCHER | each of the five registrations, and the registered machine on any later visit | `ch6_banquet_voucher` | `ch6_dinner_voucher_taken` | yes |

The names and descriptions are exactly as approved. The records use the existing item schema: `slotArt` and `inspectArt` are null (the artwork registry is the one authority). `read` follows the existing convention: the two printed items have it, like the Chapter 5 cartridge; the two plain objects do not, like the teaspoon and the boathook.

## 2. Narrative changes (`story/chapters/chapter-06.draft.json`, 170 → 174 nodes)

**Pickup nodes.** Each pickup node gives its item and sets its flag on entry. Every card into it is gated `notFlag <flag>` + `lacks <item>`, so each item is acquired once. No Chapter 6 effect takes any of them. Their exits return the player where they were:
- the ball: the toilet, the restroom question, the cooking exhibit, the food exhibit;
- the dinner: the presenter's own cards;
- the handle: exactly `ch6_pressure_restore`'s exits, because in every restored state the restroom is the repaired one;
- the voucher: the registration nodes' exits.

**Cards (11):**
- TAKE ONE OF THE WOODEN BALLS. (`ch6_digestive_toilet`, `ch6_digestive_watch`);
- ACCEPT A COMPLIMENTARY EMERGENCY DINNER. (`ch6_food_presenter`);
- REMOVE AND KEEP THE SELECTOR HANDLE. (`ch6_pressure_restore`; `ch6_pressure_cabinet` gated `flag ch6_handwasher_restored`);
- TAKE THE COMPLIMENTARY DINNER VOUCHER. (the five registration nodes; `ch6_banquet_reception` gated `flag ch6_banquet_registered`).

Each card sits ahead of the location's navigation cards.

**Text added beyond the suggested narrative (for the owner's review):**
1. `ch6_food_presenter` gains one last conditional line, shown until the dinner is accepted, so that ACCEPT has an offer to accept. It also separates the sample from the display simulant: *"Before you go: would you care for a complimentary emergency dinner? Not the display, of course. The edible kind. It doesn't expand."* It is consistent with the existing line that "the proper food version isn't quite ready": that line is about the expanding dinner.
2. `ch6_pressure_handle_keep` adds one sentence to the suggested narrative: *"The selector stays at HANDWASHER PRIORITY."*
3. `ch6_pressure_cabinet`: the restored description now shows only while the handle is installed. Once the handle is kept, it reads: *"The selector is set to HANDWASHER PRIORITY, but its socket is empty: the handle is in your pocket. The handwasher gauge reads NORMAL. The dishwasher gauge reads STANDBY."*

The other new text is the suggested narrative as given.

**Unchanged:**
- the SEAT OF LEARNING fatality and every other fatality (7);
- the ten check families (18 check ids);
- both handle-retrieval methods (the step; the boathook, by card and by USE);
- the auxiliary dishwashing consequence and the fully operational, independently supplied toilet;
- the four surviving departures;
- the Chapter 5 hand-off.

## 3. The recorded delta (the art pin stays exact)

`docs/chapter-06/integration/CH6_INVENTORY_ENHANCEMENT_157.json` records the change exactly:
- the 4 added nodes, each with its anchor;
- the 11 inserted cards, each with its index;
- the 2 inserted text runs and the 1 replaced run;
- the narrative before (`1c6cfe9`, the activated narrative at `a89eb9b`) and after (`0377392`).

`tools/sync/lib.mjs` `ch6NarrativeAsBound` undoes this record first (`ch6UndoInventoryEnhancement`), then the activation (docs/156). The result is still byte-for-byte the narrative the art was bound for (git blob `76728a7`). Any other change to the chapter makes `ch6-art-integration --check` and `qa-ch6-artwork` fail.

## 4. Artwork

- **Item demands:** 8 records `not-started` in `story/artwork.draft.json`, at `art/items/catering/<id>_{slot,inspect}.png` (96×96 hard-alpha slot, 565×451 opaque inspect). No placeholder file is produced. The game draws its labelled runtime DEV PLACEHOLDER until selections are registered.
- **One scene-state change.** The approved restored-cabinet Focus (E06 v02, handwasher priority) shows the handle in its socket, so a targeted variant with the handle removed is requested (an edit of that frame, not a regeneration). Until it is approved, the kept-handle state shows the existing frame. This is a known, documented contradiction that blocks merge.
- **Request and register:**
  - [`docs/chapter-06/artwork/CH6_INVENTORY_ARTWORK_REQUEST_157.md`](chapter-06/artwork/CH6_INVENTORY_ARTWORK_REQUEST_157.md): specifications, reference crops, and the places checked and not needed;
  - [`CH6_INVENTORY_ARTWORK_REGISTER_157.json`](chapter-06/artwork/CH6_INVENTORY_ARTWORK_REGISTER_157.json): the nine demands, from request to installation;
  - [`review/inventory-157/`](chapter-06/artwork/review/inventory-157/): exact-pixel crops of approved E06 v02 and C08 v02 frames.
- **Binding plan.** Each new node joins the scene-state `at` lists of its sibling nodes:
  - the voucher node joins the four banquet states;
  - the emergency-dinner conversation joins `dinner_slumped` / `dinner_deflated`, as the presenter does;
  - the handle node joins `standby`, as `ch6_pressure_restore` does.

  `ch6-art-integration --apply` regenerated the selections. Only those node names (and the node lists in the record notes) changed; no image, hash or status changed. Approved art: untouched.

## 5. QA (local)

Every storyboard-review step was run locally on this branch: 13 static gates, the 7 browser suites (Chromium + Firefox) and the new inventory suite.

| Suite | Result |
|---|---|
| check-canon, Chapter 5 (3 suites), Chapter 6 art installation `--check`, qa-sync, Chapter 3 (2), smoke, death export, Prologue lab static | pass |
| `qa-ch6-narrative` (independent authored-graph audit) | pass: 174 nodes, 538 cards (+26), 7 fatal, 4 survivors, 18 check ids / 10 families, 0 unwitnessed |
| `qa-ch6-artwork` | **1642/1642**: 174 nodes resolve their art, exclusivity over 1,741,409 abstract states, 6,000 seeded playthroughs reach all 174 nodes |
| **`qa-ch6-inventory` (new)** | **144/144** (A–I below) |
| Browser: navigation 28/28, timeline 136/136, Chapter 5 28/28, Chapter 6 artwork 22/22 (174 cards), previews 64/64, Prologue lab site 70/70, lab 106/106 | pass |

**`qa-ch6-inventory`** (exact rules, independent of the game):
- A: the record and schema.
- B: once-only, proved statically over every card.
- C: each item acquired with no carried inventory from each of the five arrivals (20).
- D: one playthrough per arrival and departure collects all four and leaves holding them (20).
- E: no second pickup on a revisit.
- F: the handle is never offered before restoration; the cabinet text is consistent in all four reachable combinations; nothing returns the selector to dishwasher priority.
- G: all five registrations offer the voucher, and the registered machine offers it again.
- H: pre-enhancement saves at each pickup location are offered the pickup.
- I: 7 fatalities, 18 check ids, 4 departures.

**QA changes (each restates its old meaning; none is loosened):**
- `ch6-art-model` and `qa-ch6-narrative` start the full kit with the *earlier* items Chapter 6 reads. Chapter 6's own items start absent and are tracked exactly. `lacks` on any other item is refused, because the superset argument behind the exclusivity proof needs it.
- `qa-ch6-artwork` and the two browser suites expect 170 bound nodes plus the recorded enhancement nodes.
- The node map gains 4 rows.

## 6. Open items for the owner

1. The three text additions in section 2.
2. Artwork: nine images (section 4). Merge waits for their approval, registration and installation.
3. When the cabinet variant is approved, its binding is applied: the variant `if flag ch6_selector_handle_taken`; handwasher priority narrowed with `notFlag ch6_selector_handle_taken`.
4. **Possession gates vs CI time** (game docs/115 section 6). The eleven `lacks` gates keep the four items in the game's Chapter 6 witness-walk key, which doubles each Chapter 6 import (~73 s → ~151 s); the game's content QA job goes from ~36 to ~71 min. Section B above proves that the flags alone already make each pickup once-only.
   - Kept as the brief asks, with the game's CI limit raised.
   - Dropping the gates is a mechanical change to this record and the eleven cards, if preferred.

## 7. Merge order (after the owner's approval, including the artwork)

1. Register the approved selections here (`register-art.mjs`) and install the cabinet variant reference with its binding.
2. The game installs the files, pins this branch's new head, and leaves the fixture profile; QA reruns.
3. Merge this PR normally, then re-pin the game to the merge commit (mechanical), then merge the game PR normally.
4. Reconciliation as for Chapters 4–6: production paths, `sync.js publish`, `integrated`.
