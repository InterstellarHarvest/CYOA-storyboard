# Chapter 5 gameplay integration branch (game docs/109)

**Branch:** `integration/ch05-gameplay-20261204`, from `main` `8beb057` (the Chapter 4 redesign reconciliation, PR #86). Draft only; do not merge until Nate approves the game review. Precedent: the Chapter 4 integration branch (docs/154, PR #46). The game (`InterstellarHarvest/out-of-order`, branch `agent/ch05-gameplay-integration-20261204`, game docs/109) pins this branch's head.

**Authorization:** Nate, 2026-12-04: integrate the approved Chapter 5 (PR #84, merge `0f9fe0e`) on dedicated review branches. Not authorized: merge or deploy.

## 1. Hand-off and consumption (`2f1627a`)

- **Chapter 4 → 5.** Each of the three park-bound surviving endings' BEGIN AGAIN becomes one card `continue_to_chapter_05_<ending>`: kind continue, `chapter: chapter-05`. The nodes' own `ch4_exit_route` effects and their narration are unchanged (`hotel_service_park_exit` → `service_loading_dock`, `hotel_bridal_corridor_park_exit` → `bridal_corridor_departure`, `hotel_bridal_lavatory_park_exit` → `bridal_lavatory_departure`). The four fatal Chapter 4 endings keep BEGIN AGAIN.
- **Chapter 5:** `development.notForGameplay` false (Chapter 4 precedent). The development notes that described the absent hand-off and the death-export exclusion now state the integrated facts. The provisional title is unchanged.
- **Artwork registry.** The 83 approved Chapter 5 records still carried their pre-selection demand notes ("not generated, not selected"). Each now opens with its approved selection: the source commit, path and SHA-256 registered in `story/artwork-preview.json` (each of the 17 reuses names its anchor); the demand note is kept after it. The game binds approved, not yet integrated art by that SHA-256. The 12 death screens' `suggestedFilename` moves from `art/ui/death/` to `art/deaths/`, the folder of every integrated death screen. No status, `assetPath`, image or preview changes.
- **Death export** regenerated: the ten earlier entries are byte-identical; the twelve Chapter 5 popups are added (owner-approved; art approved, pending game integration).

## 2. Schema correction (`f1665fa`)

`ch5_bin_inspect` authored its four conditional paragraphs as `{if, text}` variants. As variants only the first matching entry shows and the list must end unconditionally, so the game refused it and the two tray lines could never show. The intent is runs: the plaque on the first visit; on every return (which always sets `ch5_bin_returned`) "You turn back to the bin." plus one tray line. Each entry becomes `{desc, if}` with the identical words and condition (Chapter 5's own convention, 89 times elsewhere).

## 3. Nate's rulings (2026-12-04)

**Six cards and two runs removed (`e36ab5e`).** The game's validator found content no route can show:

| Element | Why it can never show |
|---|---|
| `inspect_squirrels` @ `ch5_open_squirrels` | Both ways in are `inspect_squirrels` cards, which set its `notFlag` guard. |
| `fold_hat` @ `ch5_pav_hat_fail` | The only way in, `remember_fold`, rolls `ch5_hat_memory`, which the card needs untried. |
| `empty_hand` @ `ch5_pav_hat_empty_hand` | Every way in is an `empty_hand` card, which sets its guard. |
| `switch_off` @ `ch5_pav_rep_refusal` | Every way in is a `switch_off` card, which sets its guard. |
| `collect_intact_waiting`, `collect_broken_waiting` @ `ch5_property_station` | `ch5_parcel_result` is set only by `redeem_claim`, which leads on to collection and the later park, never back to the station. |
| `ch5_property_station` runs 8 and 9 (parcel waiting / hatch empty) | Their flags are set only where the station can never be reached again. |

Nate ruled: remove exactly these on this branch, preserve the proof, no other editorial change. `docs/chapter-05/integration/CH5_UNREACHABLE_REMOVAL_155.json` records each removed element and its position; `tools/storyboard/qa-ch5-unreachable-removal.mjs` (storyboard-review CI) rebuilds the pre-removal chapter byte for byte (SHA-256 `512a06f9…`, at `f1665fa`), proves each element structurally unreachable there with every other condition ignored, and proves nothing else changed. A negative control (a reachable card claimed unreachable) is refused. Player choice cards: 300 → 294; nodes, checks, items, deaths and endings unchanged.

**`ch5_rest_lens` (`c8654d0`).** It set `ch5_sensor_service_failover_known` in its own arrival effects; the game applies arrival effects before choosing the text variant, so the approved first-look description could never show. Nate approved moving that flag-set onto each of the node's nine outgoing choices. No words, conditions, destinations or other effects change; the same check records the correction and proves its scope. A scan of every Chapter 5 node found no other node whose arrival sets a flag its own text reads.

The other two rulings are game-side presentation (game docs/109): `>` and `/` draw as `-`; `SHOUT "SIT!".` is drawn as authored.

## 4. QA pins (intended changes only)

| Suite | Change |
|---|---|
| `qa-ch5-chapter.mjs` | notForGameplay stated false; the death export holds exactly the twelve Chapter 5 popups, verbatim. |
| `qa-smoke.mjs` | notForGameplay false; the Chapter 4 → 5 hand-off (three CONTINUEs, `ch4_exit_route` kept, only these leave Chapter 4). |
| `qa-sync.mjs` | Message only. |
| B31 `qa-boathouse-timing.mjs` | Card count 294 (reason in the test). |
| `qa-fixtures/ch5-acceptance.json` | Three "closed" expectations named the removed station cards; dropped (those cards no longer exist). |
| `qa-ch5-unreachable-removal.mjs` | New, in CI. |

## 5. Verification (local)

Every storyboard-review CI step, run locally on the branch head:

| Suite | Result |
|---|---|
| check-canon | OK (6 chapters) |
| qa-ch5-later-section, qa-ch5-chapter | pass; 13,236 assertions |
| qa-ch5-unreachable-removal (new) | pass, 37 checks |
| qa-sync, qa-ch3-reference-supersession, qa-ch3-integration-state, qa-smoke | pass |
| export-death-presentations --check | 22 entries |
| B31 qa-boathouse-timing, art-lab qa-static | pass |
| qa-browser / qa-timeline / qa-ch5-browser / qa-artwork-preview | 26/26, 136/136, 28/28, 64/64 |
| art-lab Pages site / art-lab browser | 70/70, 106/106 |

## Not changed

Narration (but the removals above), every other choice, condition, check, item, approved image and preview, Chapters 1–4 (but the three hand-off cards), the provisional title.

## 6. Merge and integration-status reconciliation (2026-12-05)

**Authorization (Nate's Gameplay PMO, 2026-12-05):** merge, re-pin, reconcile, verify; no public game deployment. Normal merges only.

- **This branch** was merged as PR #87: storyboard `main` `65649e11f9a2384ca9caed7ac3c31fc4cf2f5ee8`, a normal merge locked to `ed029eb`, with the same tree. Pages run 47565267238: success; the live site matches `main`.
- **Game #35** was re-pinned to `65649e1` (revision stamps only; content `a1b6b0d1e3cf` unchanged; content QA 20/20) and merged as game `main` `1e6d5d207ce74c43c2e8e8fb4bf24dd0d12fb78d` (normal merge, same tree as `4b60b2f`).

Reconciliation branch `integration/ch05-art-reconciliation-20261205` (from `65649e1`; Chapter 4 precedent docs/154 + game docs/107 section 11):

| Commit | What |
|---|---|
| `c6ac7ed` | Step A: `assetPath` = `suggestedFilename` (the game's verified installed path) for exactly the 83 Chapter 5 records; previews move out of `pending-integration/` through `register-art` (83 R100 renames, same source and bytes). |
| `1f7e4f6` | Death export: the twelve Chapter 5 popup paths. |
| `a1fa840` | The twelve fatal popups gain `selectedSource` (game `main` file, git blob, SHA-256 = the first one their notes name). |
| `c1a4874` | Written by the game's `sync.js publish` **from merged game `main` `1e6d5d2`**: 66 records `integrated`, the 17 intentional reuses stay `reused`; `story/game-integration.json` names that commit (324 images + 23 conditional references). Every one of the 83 is shown in play (56 node-selected scenes, the B31 state, 2 poses + conversation backgrounds, 5 slots + 5 views, 12 popups). |
| `9a587d6` | Death export: the twelve statuses `integrated`. |
| this commit | QA: the Chapter 5 death records (`qa-smoke`, `qa-ch5-chapter`) and the B31 records each pass in exactly one of two states: approved/reused with no path, or integrated/reused at exactly `suggestedFilename` with `game-integration.json` listing the key once at that path with the SHA-256 the notes name first (precedent `643a941`). Negative controls (a path without integration; a wrong SHA in the report) fail all three. |

check-canon: OK (299 integrated, 26 reused, 28 approved).
