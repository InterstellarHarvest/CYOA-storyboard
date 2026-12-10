# Chapter 6 — At Your Service: storyboard artwork integration

Date: 2026-12-09. Branch `art/ch06-at-your-service-review-20261206`, draft PR #91, started from verified head `9debe94` (already contains main `df701d2`; nothing to reconcile). Narrative blob `76728a7116b77e1b246dad71e15668abf350259b`, unchanged.

This is **storyboard** integration only. It follows the canonical pipeline (docs/105):
- each selected image becomes an `approved` record in `story/artwork.draft.json`;
- byte-exact previews go under `assets/selected/pending-integration/`;
- `assetPath` stays `null`.

The game repository is untouched. Chapter 6 stays `notForGameplay: true`, so the game import and the death-popup export do not consume it yet.

## 1. Result

| Category | Register | Installed |
|---|---:|---:|
| Main scene families | 18 | 18 scene records |
| Variant demands | 34 (29 selected + 5 reuse) | 26 scene states + 3 identical-to-base / merged + 5 reuse decisions (section 4) |
| Dialogue portraits | 6 | 6 binary-alpha foregrounds + 6 opaque backgrounds |
| Focus groups (with states) | 13 | 13 default Focus records + 10 conditional alternates (7 bound, 3 unbound) |
| Fatalities | 7 | 7 death-screen records |
| Narrative nodes | 170 | 170 resolve (node map) |

That is **76 registered records and 10 conditional references: 86 installed images**, all byte-identical to the register-selected native review PNGs.

Not installed:
- 4× / 2× review enlargements and 1128×556 / 628×412 detail previews;
- portrait review composites;
- superseded or rejected candidates (A08 v01, D01/D05/E01/E05/F01/F02/G05 v01, H01–H07 earlier versions and others);
- source images and contact sheets.

The review folder stays as approval evidence.

## 2. Files

| File | Role |
|---|---|
| `docs/chapter-06/artwork/CH6_CANONICAL_BINDINGS_20261209.json` | **The binding plan.** For every record: the register selection it installs, and when each conditional image shows (`at` nodes + `if` condition), with the reason. |
| `tools/sync/ch6-art-integration.mjs` | Installs the plan (`--apply`, idempotent); `--check` proves the committed installation equals a fresh build. It refuses a file that is not a register-selected path, or whose bytes differ from the git blob or SHA-256 the register recorded. |
| `docs/chapter-06/artwork/CH6_INSTALLATION_MANIFEST_20261209.json` | Source → destination proof: path, source commit, git blob, SHA-256 and native size for all 86 images. |
| `docs/chapter-06/artwork/CH6_CONDITIONAL_ART_PROPOSAL_20261209.json` | The Focus alternates as a `cyoa-conditional-art-v1` **proposal** for the Gameplay PMO (game-owned binding, docs/152 §4). Not consumed. |
| `tools/prologue-art-lab/assets/approved/conditional-production-references/chapter-06/` | The 10 Focus alternates, byte-exact, with no artwork key (the Chapter 4 precedent). |
| `docs/chapter-06/artwork/CH6_NODE_ART_MAP_20261209.tsv` | Per node: scene default, bound states, states actually witnessed in play, portrait, background, Focus (+ alternates), fatality art, popup, terminal. |
| `tools/storyboard/ch6-art-model.mjs` | Rule-faithful state walks: a sound over-approximation for exclusivity, plus seeded exact playthroughs. |
| `tools/storyboard/qa-ch6-artwork.mjs` | Static QA (section 8). |
| `tools/storyboard/qa-ch6-artwork-browser.mjs` | The real viewer in Chromium and Firefox (section 8). |
| `docs/chapter-06/CH6_STORYBOARD_INTEGRATION_QA_20261209.md` | QA report, CI runs and review captures. |
| `docs/chapter-06/CH6_INTEGRATION_CHECKLIST.md` | Persistent checklist. |

Record keys:
- `scenes:catering/<scene>`, `…#states:<state>`, `…#portraitBackground`;
- `portraits:<speaker>:default`;
- `focus:catering/<scene>/<target>`;
- `deathScreens:catering/<id>`.

Each record's `notes` begin with `SHA-256 <approved bytes>`, which is the game importer's `approvedSha` rule. `suggestedFilename` follows the Chapter 5 production layout (`art/scenes/catering/…`, `art/scenes/catering/states/…`, `art/scenes/catering/<scene>_portrait_background.png`, `art/portraits/catering/…`, `art/focus/catering/…`, `art/deaths/…`).

## 3. Locked artwork contracts

| Contract | How it is met and verified |
|---|---|
| Main scenes 314×206, exact 4× nearest neighbour | All 44 scene/state PNGs are 314×206 and fully opaque. In the viewer the 4× zoom equals the exact nearest-neighbour enlargement, pixel for pixel, in Chromium and Firefox. |
| Dialogue portraits 564×278 at 1× | Foreground + background are drawn in one box at native size; the 1× zoom is pixel-exact. |
| Dialogue backgrounds opaque, independently authored | Six 564×278 opaque RGB PNGs, installed as `portraitBackground` of the speaker's scene; separate files from the foreground. |
| NPC foregrounds binary alpha, independent palette, 564×278 | Six RGBA PNGs: alpha only 0/255, no hidden RGB under alpha 0, and fewer than 5% of opaque pixels coincide with the background. Background + foreground recompose the approved review composite with **0 differing pixels**. |
| Focus A 564×278 at 1× | 13 + 10 PNGs, 564×278 opaque; the 1× zoom is pixel-exact. |
| Fatality art 314×206 at exact 2× | 7 PNGs, 314×206 opaque; the 2× zoom is pixel-exact. The death-popup export is unchanged: Chapter 6 stays out of it while `notForGameplay`, so popup behaviour is preserved. |
| Six visible inventory slots | Chapter 6 adds no inventory art (register: 0 new items, slots or inspectors; clothing states are text). The Prologue Artwork Lab six-slot suite still passes. |
| No interpolation, stretching or unnecessary conversion | Bytes are copied, never re-encoded. Viewer previews were drawing 2 px short of the integer scale (section 7); that is fixed and pinned. |

## 4. Approved reuse and identical selections

| Register variant | Nodes | Binding |
|---|---|---|
| exterior/terrace (reuse) | `ch6_exterior` | A01 base |
| refill_restaurant/potato_recess (reuse) | `ch6_refill_lift` | B01 base; B03 table Focus from `ch6_refill_table` |
| digestive_demonstration/demonstration (reuse) | `ch6_digestive_watch` | C07 base; C08 cutaway Focus from `ch6_digestive_toilet` |
| backstage_passage/side_departure (reuse) | `ch6_exit_exhibition_side` | D05 v02 open (state `authorized_access`) |
| distribution_hall/packing_action (reuse) | `ch6_dispatch_self_commit`, `ch6_dispatch_unwrapped` | G01 base or label-printed state as the flag decides; G03 packing Focus |
| restroom_passage/closed | every restroom node until restored | installed as the scene **default** (P01-B): the register has no separate base, and CLOSED is the steady state |
| industrial_scullery/tray_shortcut + maintenance_landing | landing nodes | one state: both select the identical E05 v02 active PNG |
| public_exit/departure, dispatch_yard/departure | the two departures | the scene default: the register selects the identical F07 / G04 PNG |

## 5. State priorities and fallback

General rules:
- **Selection.** A scene state shows when the current node is in its `at` list **and** its `if` holds over the real state. Node entry effects apply first (the game's `Rules.view`).
- **Exclusivity.** At most one state per scene can hold in any reachable state. This is proved over a sound over-approximation of every reachable state, and the game's `validateStory` enforces the same property. The priorities below are therefore encoded as **mutually exclusive conditions**, not as list order.
- **Fallback.** When no state holds, the scene default shows.
- **Text carries the rest.** Anything no approved frame depicts is carried by the text: clothing stains, party size in the hall, the delivery-entrance standby, the dispenser dial.
- **Restored-system precedence.** Once `ch6_handwasher_restored` is set, the restored variant shows at every node of the restroom passage, dish return, scullery and landing (proved).
- **Node-entry flags.** A flag that a node sets on entry never reveals a later picture while that node's text still describes the earlier moment (the docs/152 rule).

| Family | Order and conditions | Fallback / notes |
|---|---|---|
| **Entrance tray** | `tray_extended` at `ch6_tray`, `ch6_tray_choice`, `ch6_tray_returned` | All three nodes end with a tray at the slot (first, reissued, fresh). The retracted base is the scene default and is not on screen at any current node. |
| **Lunch trolley** | `trolley` at follow / race / intercept and the supervisor conversation nodes it leads to, if `ch6_tray_status = following`; `trolley_blocked` at `ch6_tray_race_win`; `soup_spill` at `ch6_tray_race_fail`, `ch6_tray_race_supervisor` | Disjoint by node. `ch6_supervisor_final` sets the status to `returned` on entry, so it shows the plain hall. Accepted and returned paths show the plain hall. |
| **Restroom** | `auxiliary` if restored (every restroom node reachable after the repair) > `queue` at `ch6_wc_passage` if not restored > default CLOSED | Door-locked versus unlocked is one frame (P01-B). |
| **Dish return** | `diverted` if restored | default A05 |
| **Beverage dispenser** | `institutional_torrent` at the safe / win / fatal nodes > `family` if redirected > `institutional_off` if attempted and not redirected | Redirect-then-institutional is impossible (redirect sets `ch6_institutional_unavailable`). After institutional-then-family, the later redirect (family) shows and the full tank is narrated. |
| **Diner departure** | `diner_departed` at `ch6_refill_solved`, `_passage`, `_boundary` if helped | The three solving nodes keep the seated diner while their text completes. |
| **Six-second dinner** | `dinner_expanded` at watch / commit / win / fatal > `dinner_deflated` if foam released > `dinner_slumped` if finished | Focus: the cube only (C06a); see O-2. |
| **Pudding** | `saved` if saved; `spilled` if finished and not saved, nonfatal nodes only | `ch6_pudding_fatal` keeps D01 behind JUST DESSERTS. |
| **Dishwasher + pressure selector** | Scullery: `standby` if restored. Landing camera: `maintenance_landing` (active) at walkway / handle / tray nodes if not restored; `maintenance_landing_standby` at the walkway if restored. Washer Focus: `washer_standby` if restored. Cabinet Focus: `handwasher_priority` if restored > `handle_installed` if retrieved and not restored > default handle missing. | Exclusive by node and flag. |
| **Banquet** | `broken_crockery` if broken / `bare_wood` if cloth success (one roll) > `pudding` if saved and cloth untried > `registered` if registered, no pudding, cloth untried | The rescued pudding is shown until a tablecloth outcome replaces the frame. The marker is only 16×6 px, so party size stays with the reception Focus (registered 1 / 2 / 4 by `ch6_banquet_party`) and the text. |
| **Distribution** | `label_printed` if printed | Delivery-terminal Focus: `delivery_terminal_printed` if printed. |
| **Personnel / service doors** | backstage `authorized_access` at `ch6_backstage_staff_pass`, `ch6_backstage_examiner`, `ch6_exit_exhibition_side`; service exit `departure` at `ch6_exit_staff_passage` | The register trigger "staff OR examiner shown" cannot be one condition; the door is shown open where it is opened. The revisit text describes the attendant checking passes, so the closed default stays there. |
| **Departures** | public walkway: F07; exhibition side: D05 open; staff passage: G05 open; dispatch road: G04 | |

**Exact compositing (optional, game-owned).** The beverage B05 and B07 edits touch disjoint rectangles: (48,75)–(79,129) and (208,110)–(307,172). The banquet F02 pudding is disjoint from F04 / F05 / F06. The game's conditional art `region` mechanism could therefore show those combinations exactly, without new art. The storyboard keeps the whole-frame priorities above.

## 6. Integration decisions beyond the register's demand triggers (for owner review)

Each one uses approved art only and changes no words, choices, flags or routes.

1. **Trolley.** The trolley state is extended to the supervisor conversation nodes reached while it follows: the text "She looks at the trolley".
2. **Soup spill.** The spill is extended to `ch6_tray_race_supervisor`, the immediate reply.
3. **Beverage torrent.** The torrent is extended to `ch6_beverage_institutional_fatal`; its text is the torrent.
4. **Expanded dinner.** The expanded dinner is extended to `ch6_food_dinner_commit` and `ch6_food_dinner_fatal`; their text is the expansion.
5. **Diner departure.** The departure state is withheld at the three solving nodes, while the man is still at the table.
6. **Restroom default.** CLOSED is the restroom scene default (no separate register base).
7. **Landing frame.** One landing state serves `tray_shortcut` and `maintenance_landing` (identical bytes).
8. **Restored landing.** The restored landing (E05 v02 standby, from the selected E05 entry) is installed and bound.
9. **Backstage door.** The backstage open door is node-bound (OR not expressible; revisit text neutral).
10. **Beverage priority.** Family takes precedence over institutional-off.
11. **Banquet priority.** Tablecloth outcome > pudding > registration.

## 7. Storyboard viewer fix

Every selected-art preview and zoom drew its pixels 2 px short:
- `*{box-sizing:border-box}` plus the 1 px `.px-stack` frame meant a "native 1×" scene was drawn at 312×204;
- the 4× zoom was drawn at 1254×822 (3.994×), resampling the art in every chapter.

`.px-stack` now uses `box-sizing:content-box`, so the frame sits outside the pixels. `qa-artwork-preview.js` had been measuring the framed box, so it passed on the wrong geometry; its four size assertions now measure the drawn image. This is a viewer presentation change only (commit `58c6f41`).

## 8. Verification

- **Static: `node tools/storyboard/qa-ch6-artwork.mjs`.** About 1,635 checks:
  - register coverage and exclusions;
  - the hash chain;
  - pixel contracts, including composite reconstruction;
  - importer-safe record schema;
  - 170-node resolution;
  - exclusivity for 13 scene families and 4 Focus groups (118,000 abstract states);
  - restored precedence;
  - every state and bound alternate shown in seeded exact playthroughs (6,000 runs reach all 170 nodes);
  - narrative blob pin;
  - node map drift.

  It was mutation-tested: an overlap, a missing precedence, an unseen state, tampered bytes and a narrative edit all fail.
- **Installation: `node tools/sync/ch6-art-integration.mjs --check`.** Passes in a depth-1 clone, as in CI.
- **Browser: `NODE_PATH="$(npm root -g)" node tools/storyboard/qa-ch6-artwork-browser.mjs`.** In Chromium and Firefox:
  - Chapter 5 → Chapter 6 navigation;
  - all 170 inspectors list exactly the bound artwork, approved, with loaded thumbnails;
  - all 76 records open with their native PNGs;
  - the zoom at display scale is pixel-exact.
- **Regression.** The whole PR workflow ran locally and in CI; see the QA report.

## 9. Observations and open items (none blocks storyboard integration)

- **O-1 Attendant background after the repair.** The A08 background shows the closed door and the CLOSED sign. That is right for the 11 attendant conversations before the repair, but it also stands behind `ch6_wc_aux_argument` after it, when the restroom is an auxiliary dishwashing station. Only one background is approved. The register allows a "state-sensitive backdrop if needed". This is an owner decision: accept it, or commission a restored backdrop.
- **O-2 C06b–d are unbound.** `ch6_food_dinner_focus` is reachable only before the demonstration finishes, since every route into it is gated `notFlag ch6_food_dinner_finished`. The expanded, slumped and deflated Focus states therefore have no on-screen moment. They are installed and preserved, and intentionally unbound (the docs/92 precedent: never invent a node). The same states appear in the main scene through `dinner_expanded`, `dinner_slumped` and `dinner_deflated`.
- **O-3 Exhibition-side departure frame.** The owner-resolved reuse (D05 v02 open) shows the CATERING PERSONNEL service door open. The text's EXIT TO EXHIBITION GROUNDS is the separate corridor at the right of the same frame. The reuse is honoured as resolved.
- **O-4 No Chapter 5 → 6 transition.** Chapter 5 has no authored `chapter` hand-off or `storyboardNextChapter`. Chapter 6 is entered from the dropdown, and `ch6_arrival` keys its five arrival texts to Chapter 5's route flags. Wiring the hand-off is narrative and Gameplay work; it was not changed.
- **O-5 Text-carried states.** These are carried by the text, as the register's policy intends:
  - the delivery entrance after the repair;
  - the dispenser dial (one B08 image);
  - stained clothing;
  - party size in the hall.
- **O-6 Firefox chapter-selection race (fixed, test-only).** Firefox drops a chapter selection made before the first chapter finishes loading. This caused the recurring `qa-ch5-browser` 60-second timeout, which failed CI on this PR. Both the Chapter 6 suite and `qa-ch5-browser.js` now wait for the first load. The Chapter 5 content and its assertions are unchanged.
- **O-7 Gameplay PMO handoff** (not done here, by brief):
  - production `assetPath`s;
  - Focus conditional art (see the proposal JSON);
  - cast display names for the six speakers;
  - lifting `notForGameplay`;
  - the death-popup export.

## 10. Reproduce

```
node tools/sync/ch6-art-integration.mjs --check
node tools/storyboard/qa-ch6-artwork.mjs            # --write-map after an intended binding change
NODE_PATH="$(npm root -g)" node tools/storyboard/qa-ch6-artwork-browser.mjs --out <dir>
node tools/sync/check-canon.mjs
```
