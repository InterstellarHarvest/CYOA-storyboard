# Chapter 6 inventory continuity enhancement (game docs/115)

**Branch:** `integration/ch06-inventory-continuity-20261211`, from `main` `a89eb9b` (the PR #93 merge). Draft only.

**Game:** `InterstellarHarvest/out-of-order`, branch `agent/ch06-inventory-continuity-20261211` (game docs/115). It pins this branch's `story/` head while in review, and the merge commit afterwards.

**Authorization:** owner, 2026-12-11. Add four approved carry-forward collectibles to the completed Chapter 6, preserving all integrated narrative, artwork, mechanics and save compatibility.

**Owner acceptance, 2026-12-12:** the enhancement is accepted (the four collectibles, the nine images, the three added lines), with **option B** for the possession gates (section 6). Authorized: merge this PR normally, re-pin and merge the game PR, then the post-merge artwork reconciliation and the final re-pin. Not authorized: deploying the public game; Chapter 7 work.

**Not authorized (before that acceptance):**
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

**Pickup nodes.** Each pickup node gives its item and sets its flag on entry. Every card into it is gated `notFlag <flag>`, so each item is acquired once: the node sets the flag in the same entry effect that gives the item, nothing clears the flag, and nothing else gives the item, so holding the item always implies its flag. (The first version also gated each card `lacks <item>`; the owner chose option B on 2026-12-12 and those eleven redundant gates were removed, section 6.) No Chapter 6 effect takes any of them. Their exits return the player where they were:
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

**All nine images are owner-approved (2026-12-12) and registered.** The v02 voucher slot was selected; v01 for every other image. Commits on this branch: `cc02a53` (cabinet), `0bf3a41` (voucher slot), `ce0d2dd` (the other seven). Registration: `0d98b91`.

| Image | Selection | SHA-256 | Registered as |
|---|---|---|---|
| Wooden ball slot / inspect | v01 / v01 | `fa9eb6a2e0d4…` / `028b2bd40ec1…` | `items:ch6_educational_wooden_ball#slot` / `#inspect` |
| Emergency dinner slot / inspect | v01 / v01 | `ed1bc651284b…` / `4da0ad839859…` | `items:ch6_concentrated_emergency_dinner#…` |
| Selector handle slot / inspect | v01 / v01 | `4181fac11bcf…` / `c91591a8b149…` | `items:ch6_detachable_selector_handle#…` |
| Dinner voucher slot / inspect | **v02** / v01 | `7ccd9fb864b8…` / `b945c29050eb…` | `items:ch6_complimentary_dinner_voucher#…` |
| Cabinet, handle removed | E06 v01 | `efd0b9272820…` | conditional reference `pressure_cabinet_handle_removed` |

- **Items:** `tools/sync/register-art.mjs` registered the eight images `approved` from their review commits, byte-for-byte into `assets/selected/pending-integration/items/<id>/{slot,inspect}.png`. Each record's notes name its approved SHA-256 first. `assetPath` stays null until the post-merge reconciliation (docs/105); the game binds them pending integration (game docs/115).
- **Cabinet:** E06 v01 (handle removed) is an edit of the approved handwasher-priority frame. 533 pixels changed, all inside x303–338, y141–178 (the requested box was x285–375, y115–195): only the handle is gone, everything else is the approved frame. It went into the Ch6 register and binding plan and was installed by `ch6-art-integration.mjs --apply` as the eleventh conditional reference. Binding:
  - `pressure_cabinet_handle_removed` at `ch6_pressure_cabinet` if `flag ch6_selector_handle_taken`;
  - `pressure_cabinet_handwasher_priority` narrowed to `flag ch6_handwasher_restored` + `notFlag ch6_selector_handle_taken`.

  The four reachable cabinet states now show: nothing done → handle missing; handle back in place → installed; restored → handwasher priority; handle kept → handle removed. The earlier contradiction (the kept handle drawn in its socket) is resolved.
- **Nothing else changed:** no other record, reference, hash or status. The regenerator rewrote only the cabinet record's notes (its alternates list), the proposal and the manifest. The node map changed in that one row.
- **Request and register:**
  - [`docs/chapter-06/artwork/CH6_INVENTORY_ARTWORK_REQUEST_157.md`](chapter-06/artwork/CH6_INVENTORY_ARTWORK_REQUEST_157.md): specifications, reference crops;
  - [`CH6_INVENTORY_ARTWORK_REGISTER_157.json`](chapter-06/artwork/CH6_INVENTORY_ARTWORK_REGISTER_157.json): the nine demands, each with selection, SHA-256, registration and game installation commits.
- **Binding plan (from the enhancement):** each new node joins the scene-state `at` lists of its sibling nodes:
  - the voucher node joins the four banquet states;
  - the emergency-dinner conversation joins `dinner_slumped` / `dinner_deflated`, as the presenter does;
  - the handle node joins `standby`, as `ch6_pressure_restore` does.

## 5. QA (local)

Every storyboard-review step was run locally on this branch at `0d98b91` (after the art registration): 13 static gates, the 7 browser suites (Chromium + Firefox) and the new inventory suite. After option B (section 6) the 13 static gates, `qa-ch6-inventory` (186/186) and `qa-ch6-artwork` (1658/1658) were rerun and pass; the browser suites were rerun too (section 6).

| Suite | Result |
|---|---|
| check-canon, Chapter 5 (3 suites), Chapter 6 art installation `--check`, qa-sync, Chapter 3 (2), smoke, death export, Prologue lab static | pass |
| `qa-ch6-narrative` (independent authored-graph audit) | pass: 174 nodes, 538 cards (+26), 7 fatal, 4 survivors, 18 check ids / 10 families, 0 unwitnessed |
| `qa-ch6-artwork` | **1658/1658**: 174 nodes resolve their art, 87 installed images (76 + 11 references), exclusivity over 1,741,409 abstract states, 6,000 seeded playthroughs reach all 174 nodes and show every bound alternate, including the handle-removed cabinet |
| **`qa-ch6-inventory` (new)** | **186/186** (A–I below) |
| Browser: navigation 28/28, timeline 136/136, Chapter 5 28/28, Chapter 6 artwork 22/22 (174 cards), previews 64/64, Prologue lab site 70/70, lab 106/106 | pass |

**`qa-ch6-inventory`** (exact rules, independent of the game):
- A: the record and schema; the eight item images approved, each equal byte-for-byte to its register selection, its record's approved SHA-256 and its registered preview.
- A2: the handle-removed cabinet installed byte-for-byte; the four reachable cabinet states pick the right frame and never overlap; the pixels differ from handwasher priority only inside the requested box.
- B: once-only, proved statically over every card: each card into a pickup node is gated by its flag only (no possession gate).
- C: each item acquired with no carried inventory from each of the five arrivals (20).
- D: one playthrough per arrival and departure collects all four and leaves holding them (20).
- E: no second pickup on a revisit.
- F: the handle is never offered before restoration; the cabinet text is consistent in all four reachable combinations; nothing returns the selector to dishwasher priority.
- G: all five registrations offer the voucher, and the registered machine offers it again.
- H: pre-enhancement saves at each pickup location are offered the pickup.
- I: 7 fatalities, 18 check ids, 4 departures.

**QA changes (each restates its old meaning; none is loosened):**
- `ch6-art-model` and `qa-ch6-narrative` start the full kit with the *earlier* items Chapter 6 reads. Chapter 6's own items start absent and are tracked exactly. `lacks` on any other item is refused, because the superset argument behind the exclusivity proof needs it.
- `qa-ch6-artwork` and the two browser suites expect 170 bound nodes plus the recorded enhancement nodes. `qa-ch6-artwork` also counts the enhancement's one conditional reference (from the inventory register), and accepts item previews registered from the inventory register.
- The node map gains 4 rows.

## 6. Owner decisions

1. The three text additions in section 2.
2. **Possession gates: option B (owner decision 2026-12-12).** The eleven `lacks <item>` gates kept the four items in the game's Chapter 6 witness-walk key and doubled each Chapter 6 import (~73 s → ~151 s). They were redundant: section B proves the flags alone make each pickup once-only. All eleven were removed from the cards and from the recorded delta (its `narrativeAfter` blob moves `0377392…` → `b6cb36a…`; undoing the delta still rebuilds the activated narrative byte for byte, so the art pin holds). Every other acquisition requirement is unchanged (the restored pressure for the handle; the registrations and the registered machine for the voucher). `qa-ch6-inventory` B now asserts flag-only gating.
3. ~~The owner's review of both PRs, including the art as it appears in the game.~~ Accepted 2026-12-12.

## 7. Merge order (after the owner's approval)

1. ~~Register the approved selections and install the cabinet reference with its binding.~~ Done (`0d98b91`).
2. ~~The game installs the files, pins `0d98b91` and leaves the fixture profile; QA reruns.~~ Done (game `4cf374e`, docs/115).
3. ~~Merge this PR normally. Then re-pin the game to the merge commit (mechanical) and merge the game PR normally.~~ Done, see below.
4. Reconciliation as for Chapters 4–6: production paths for the eight item records, `sync.js publish`, `integrated`; the game drops its pending binding. In progress, see below.

### Merge and integration-status reconciliation (2026-12-13)

**Authorization:** owner acceptance (section 6): merge this PR, re-pin and merge the game PR, the post-merge artwork reconciliation and the final re-pin. No public game deployment; no Chapter 7 work.

- **This branch** was merged as PR #94: storyboard `main` **`8c1546b3d155afd7ec0f228bc0d9950ea815db58`** (parents `a89eb9b` + `8f46803`; same tree as `8f46803`). Pages publish succeeded.
- **Game #47** was re-pinned to `8c1546b` (`664449f`: lock revision and revision stamps only; content `9dfa3ff17ede` unchanged; local content job 24/24 in 37 min) and merged as game `main` **`df7a73485606a4fe248f75853e7904575ac0256b`** (normal merge, same tree as `664449f`).

Reconciliation branch `integration/ch06-inventory-reconciliation-20261213` (from `8c1546b`; Chapter 6 precedent, docs/156 section 7):

| Commit | What |
|---|---|
| `8d51c4c` | Step A: `assetPath` = `suggestedFilename` for exactly the eight `items:ch6_*` records, each verified byte for byte against merged game `main` `df7a734` (its SHA-256 = the record notes' first, the register's and the preview's). Previews move out of `pending-integration/items/` through `register-art` (8 R100 renames, same approved source and bytes). |
| `a1c9d90` | The eight notes: "Approved, not integrated: assetPath stays null…" replaced by wording true in both states; each still names its approved SHA-256 first. |
| `6ed5f42` | Written by the game's `sync.js publish` **from merged game `main` `df7a734`**: the eight records `integrated`, no other status changes; `story/game-integration.json` names that commit (408 images + 31 conditional references, among them the handle-removed cabinet). Every preview re-cites that build; no PNG byte changes. check-canon OK. |
| this commit | The inventory register stamps `integratedByGame` `df7a734` on all nine demands (each found in the game report at its SHA-256). `qa-ch6-inventory` A accepts exactly two states: approved with no path and its pending-integration preview cited to the review commit, or integrated at exactly `suggestedFilename` with the game report listing the key once at that path and SHA-256, the preview at the production path cited to that build, no pending copy left, and the register stamp = the report's build (194/194). Negative controls (a wrong SHA-256 in the report; a pending copy left; a path without integration) each fail. |

After this PR merges, the game re-pins to its merge commit and drops `art/catering.inventory.provenance.json` from `pendingArtBindings` (game docs/115).
