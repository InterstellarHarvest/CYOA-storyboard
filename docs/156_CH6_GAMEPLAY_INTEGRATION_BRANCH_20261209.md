# Chapter 6 gameplay integration branch (game docs/114)

**Branch:** `integration/ch06-gameplay-20261209`, from `main` `5e99640` (the PR #91 merge: Chapter 6 artwork). Draft only; do not merge until the owner approves the game review. Precedents: the Chapter 4 and Chapter 5 integration branches (docs/154, PR #46; docs/155, PR #87). The game (`InterstellarHarvest/out-of-order`, branch `agent/ch06-gameplay-integration-20261209`, game docs/114) pins this branch's head while in review, and the merged commit afterwards.

**Authorization:** owner, 2026-12-09: implement the Chapter 6 gameplay integration on dedicated review branches; stage the minimum canonical activation changes here. Not authorized: merge, Pages publication or public game deployment.

This branch changes no Chapter 6 narrative, choice, check, item or artwork record. It changes four Chapter 5 cards and chapter metadata.

## 1. Activation and the Chapter 5 → 6 hand-off (`ad9fcaa`)

- **Chapter 5 → 6.** Each of the four surviving Chapter 5 endings replaces its one BEGIN AGAIN card with one card `continue_to_chapter_06_<node>`: kind continue, text CONTINUE, `chapter: chapter-06`. Narration and each node's own effect are unchanged:

  | Ending | `ch5_exit_route` | Chapter 6 arrival variant |
  |---|---|---|
  | `service_gate_exit` | `service_pedestrian_gate` | the ordinary gate |
  | `dispatch_gate_exit` | `dispatch_gate` | the trolley turns into a delivery yard |
  | `ch5_grounds_towpath_exit` | `canal_towpath` | the stone steps between two buildings |
  | `ch5_grounds_service_road` | `service_road` (+ `ch5_exit_approach` `launched` / `walked`) | the two service-road variants |

  `ch6_arrival` already keys its five arrival paragraphs to `ch5_exit_route` / `ch5_exit_approach`; no introduction is written. The twelve fatal Chapter 5 endings keep BEGIN AGAIN.
- **Chapter 6:** `development.notForGameplay` true → false; the review checkpoint records the activation. Its four surviving departures keep BEGIN AGAIN: no Chapter 7 destination exists.
- **Chapter 5 metadata:** the `development.chapter6` note now states the hand-off.
- **Death export** regenerated: the 22 earlier entries are byte-identical; the seven Chapter 6 popups are added verbatim from their nodes.

## 2. Owner ruling: popup copy approved (`ca540c4`)

The seven Chapter 6 fatal popups were authored `draft-review`; the owner approved the copy as authored (2026-12-09). Each `deathPopup.status` becomes `owner-approved` (title, description and art unchanged), so the export marks them `readyForGameplay: true`, like Chapters 1–5.

The other three owner rulings of 2026-12-09 are game-side (game docs/114): the Chapter 6 validation policy, silent SHOW / USE gestures, and the middle dot drawn as `-`.

## 3. Recorded corrections (the earlier proofs keep holding)

| Record | What it proves |
|---|---|
| `docs/chapter-05/integration/CH5_UNREACHABLE_REMOVAL_155.json` `handoffCorrections` (4) + one `chapterCorrections` entry | `qa-ch5-unreachable-removal.mjs` undoes the four card swaps and the note, rebuilds the post-removal chapter byte for byte (SHA-256 `6299e291…`), and proves each swap was exactly one BEGIN AGAIN into exactly one CONTINUE on a surviving ending recording its `ch5_exit_route`. |
| `docs/chapter-06/integration/CH6_ACTIVATION_156.json` | Two chapter-metadata corrections and seven popup-status corrections. `tools/sync/lib.mjs` `ch6NarrativeAsBound` undoes them and rebuilds the narrative the artwork was bound for (git blob `76728a7`, pinned by the binding plan); the activated file must be exactly the blob the record names. Used by `ch6-art-integration.mjs --check` and `qa-ch6-artwork.mjs`. |

## 4. QA pins (intended changes only)

| Suite | Change |
|---|---|
| `qa-ch5-unreachable-removal.mjs` | Undoes and proves the hand-offs; player-card count excludes the hand-off CONTINUE (294 unchanged). |
| `qa-ch5-chapter.mjs` | Surviving endings hand off with exactly one CONTINUE into Chapter 6; fatal endings offer only BEGIN AGAIN; card count excludes the hand-off. |
| `qa-ch5-browser.js` | The surviving endings are drawn as CHAPTER EXITs (the Chapter 4 park exits' styling); their inspector shows CONTINUE → Chapter 6. |
| `qa-ch6-narrative.mjs`, `qa-ch6-artwork.mjs`, `ch6-art-integration.mjs` | notForGameplay stated false; the narrative pin via the activation record. |
| `qa-smoke.mjs` | Chapter 6 consumed; the Chapter 5 → 6 hand-off (four CONTINUEs, only these leave Chapter 5, the arrival variants exist, no Chapter 6 card leaves the chapter, every Chapter 6 ending offers BEGIN AGAIN); the seven popups owner-approved. |

## 5. Verification (local; Node 20.20.2, macOS, Chromium + Firefox)

Every step of `.github/workflows/storyboard-review.yml`, run locally on the branch:

| Suite | Result |
|---|---|
| check-canon | OK (7 chapters) |
| qa-ch5-later-section, qa-ch5-chapter | pass; 13,236 assertions |
| qa-ch5-unreachable-removal | pass, 57 checks (37 before) |
| qa-ch6-narrative, ch6-art-integration --check, qa-ch6-artwork | pass (76 records, 10 references; 118,021 abstract states, 6,000 witness runs) |
| qa-sync, qa-ch3-reference-supersession, qa-ch3-integration-state, qa-smoke | pass |
| export-death-presentations --check | 29 entries |
| art-lab qa-static | pass |
| qa-browser / qa-timeline / qa-ch5-browser / qa-ch6-artwork-browser / qa-artwork-preview | 28/28, 136/136, 28/28, 22/22, 64/64 |
| art-lab pages-site / browser | 70/70, 106/106 |

No storyboard CI was triggered (no pull request event before the draft PR); the draft PR's own CI run is linked from it.

## 6. Merge order (after the owner's approval; game docs/114 section 11)

1. Merge this PR (normal merge; never squash or rebase).
2. Re-pin the game to the merge commit (`sync.js pull --rev <merge>`; content hash unchanged), run the content QA.
3. Merge the game PR (normal merge).
4. Reconciliation, as for Chapters 4 and 5: step A (`assetPath` = `suggestedFilename` for the 76 records; previews out of `pending-integration/`), the death export, then `sync.js publish` from the merged game commit; re-pin the game and drop its pending binding.

## 7. Merge and integration-status reconciliation (2026-12-10)

**Authorization:** Gameplay PMO acceptance on game PR #44 (2026-12-10): merge #92, re-pin the game to its merge, merge #44 normally, then the mechanical artwork reconciliation in separate tracked PRs. No public game deployment.

- **This branch** was merged as PR #92: storyboard `main` `af6aeb92120f272a6984c52e69a2c964ff589cc1` (parents `5e99640` + `f9fb214`; same tree as `f9fb214`).
- **Game #44** was re-pinned to `af6aeb9` (`cc66934`: revision stamps only; content `f5fc47bc813f` unchanged; content job 23/23, Chapter 6 browser 340/340) and merged as game `main` **`679f889f26466ed5719f3f570d9c985e7550af66`** (normal merge, same tree as `6ab10bd`). Main push QA run 48696612256: content success; browsers skipped on a push by design.

Reconciliation branch `integration/ch06-art-reconciliation-20261210` (from `af6aeb9`; Chapter 5 precedent section 6):

| Commit | What |
|---|---|
| `0a3da14` | Step A: `assetPath` = `suggestedFilename` for exactly the 76 Chapter 6 records, each verified byte for byte against the merged game's installed file; previews move out of `pending-integration/` through `register-art` (76 R100 renames, same approved source and bytes). |
| `97fca06` | The seven fatal popups' `selectedSource` is the merged game file (`main`, git blob, SHA-256 = the first one their notes name); death export regenerated (only those seven entries change). |
| `63c5ca4` | Written by the game's `sync.js publish` **from merged game `main` `679f889`**: the 76 records `integrated`, no other status changes; `story/game-integration.json` names that commit (400 images + 30 conditional references, 7 of them Chapter 6's bound Focus alternates). |
| `ea93bc2` | Death export: the seven statuses `integrated`. |
| `4738cdc` | `ch6-art-integration.mjs` reproduces the reconciled records when the game report proves them (`--check` passes; `--apply` is idempotent and never re-registers a reconciled preview). The stale notes the PMO deferred (76 × "Approved, not integrated: assetPath stays null…", 7 × "Chapter 6 stays notForGameplay…") are replaced by wording true in both states; each note still names its approved SHA-256 first. The installation manifest's destinations follow the moved previews. |
| `2db39c8` | QA: `qa-ch6-artwork`, `qa-smoke` and `qa-ch6-artwork-browser` accept exactly two states: approved with no path, or integrated at exactly `suggestedFilename` with `game-integration.json` listing the key once at that path with the SHA-256 its notes name first (an integrated preview cites that build). Negative controls (a path without integration; a wrong SHA-256 in the report) fail `qa-ch6-artwork`, `qa-smoke` and check-canon. |

Verification (local, every `storyboard-review.yml` step, Chromium + Firefox): all pass. check-canon OK; `ch6-art-integration --check` OK; `qa-ch6-artwork` 0 failed; death export 29; qa-browser 28/28, qa-timeline 136/136, qa-ch5-browser 28/28, qa-ch6-artwork-browser 22/22, qa-artwork-preview 64/64, art-lab 70 / 106.

After this PR merges, the game re-pins to its merge commit and drops `art/catering.provenance.json` from `pendingArtBindings` (game docs/114 section 14).
