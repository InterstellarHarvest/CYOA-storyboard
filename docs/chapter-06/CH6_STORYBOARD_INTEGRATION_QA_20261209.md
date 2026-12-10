# Chapter 6 — At Your Service: storyboard integration QA report

Date: 2026-12-09. PR #91, branch `art/ch06-at-your-service-review-20261206`. Integration record: `docs/chapter-06/artwork/CH6_STORYBOARD_INTEGRATION_20261209.md`.

## 1. Chapter 6 suites

| Suite | Result | What it proves |
|---|---|---|
| `node tools/sync/ch6-art-integration.mjs --check` | OK (76 records, 10 references) | Committed installation = fresh build from the register and the binding plan. Also passes in a depth-1 clone, as CI checks out. |
| `node tools/storyboard/qa-ch6-artwork.mjs` | **PASS 1635 / 1635** | See the checks below. |
| `NODE_PATH="$(npm root -g)" node tools/storyboard/qa-ch6-artwork-browser.mjs` | **22 / 22** (Chromium + Firefox) | See the checks below. |

**`qa-ch6-artwork.mjs` covers:**
- register coverage: 18 families, 34 demands (29 + 5), 6 portraits, 13 Focus groups with every state, 7 fatalities;
- only native selected PNGs installed;
- source → manifest → preview / reference hash chain for 86 images;
- pixel contracts: opaque, binary alpha, no hidden RGB, composite reconstruction 0 px;
- importer-safe record schema;
- all 170 nodes resolve; four departures;
- exclusivity for 13 scene families and 4 Focus groups (118,021 abstract states);
- restored precedence;
- every state and bound alternate witnessed in 6,000 seeded exact playthroughs (all 170 nodes reached);
- C06b–d proven unreachable at their Focus node;
- narrative blob pin; node-map drift.

**`qa-ch6-artwork-browser.mjs` covers, in both browsers:**
- Chapter 5 → Chapter 6 navigation;
- 170 / 170 inspectors list exactly the bound artwork, approved, with loaded thumbnails;
- 76 / 76 records open with their native PNG(s);
- 76 / 76 zooms at display scale equal the exact nearest-neighbour enlargement, pixel for pixel;
- no console errors.

**Mutation tests** of `qa-ch6-artwork.mjs` (each must fail, and did):
- the family state without its condition (overlap);
- the registration marker without `untried` (overlap with the tablecloth outcomes);
- the auxiliary state dropping a node (precedence);
- the queue condition inverted (overlap / unseen);
- reception alternates overlapping;
- a tampered preview byte;
- one changed word of narrative.

## 2. Full PR workflow, run locally on the final branch

All 20 suites passed:

| Suite | Result |
|---|---|
| check-canon | OK — 7 chapters, 669 nodes, 1407 routes; 496 art records (104 approved, 299 integrated, 67 not-started, 26 reused); 419 previewed |
| qa-ch5-later-section.py | OK |
| qa-ch5-chapter.mjs | OK (13,236 assertions) |
| qa-ch5-unreachable-removal.mjs | PASS (39) |
| qa-ch6-narrative.mjs | OK: 170 nodes, 0 missing / inactive |
| ch6-art-integration --check | OK |
| qa-ch6-artwork.mjs | PASS 1635 |
| qa-sync.mjs | PASS (23) |
| qa-ch3-reference-supersession.mjs | OK |
| qa-ch3-integration-state.mjs | OK |
| qa-smoke.mjs | PASS |
| export-death-presentations --check | OK: 22 entries, unchanged |
| prologue-art-lab qa-static | PASS |
| qa-browser.js | 28 / 28 |
| qa-timeline.js | 136 / 136 |
| qa-ch5-browser.js | 28 / 28 |
| qa-ch6-artwork-browser.mjs | 22 / 22 |
| qa-artwork-preview.js | 64 / 64 |
| prologue-art-lab qa-pages-site | 70 passed |
| prologue-art-lab qa-browser (six-slot) | 106 passed |

The earlier chapters are unaffected:
- **Prologue and Chapters 1–5:** their suites pass unchanged.
- **Ch3 / Ch5 narrative pins:** they hold.
- **Existing artwork:** 0 existing artwork records or previews changed (pure additions to `artwork.draft.json` and `artwork-preview.json`).

## 3. GitHub Actions (public repository; no billing)

- `9926b1f`, installation: run 48415737160 — **success**.
- `a81a9d6` and `edff89f`: runs 48419313058 and 48419507075. Both failed only at the known `qa-ch5-browser.js` 60 s ready-wait timeout, which then skipped the later browser steps. The root cause is a Firefox chapter-selection race; it was fixed test-only in `6f10635`.
- `6f10635` (code-final head): run [48420428557](https://github.com/InterstellarHarvest/CYOA-storyboard/actions/runs/48420428557) — **success**. Every step passed, including the three new Chapter 6 steps and the Chapter 5 browser step.
- Later commits on the branch change only `docs/`, which the review workflow's path filter does not cover. A `workflow_dispatch` run on the final head is recorded in the PR body.

## 4. Fixes made during QA

1. **Viewer** (`58c6f41`). Selected-art previews and zooms drew pixels 2 px short of native × integer scale, which resampled every chapter's art. Now pixel-exact; `qa-artwork-preview.js` measures the drawn image.
2. **`qa-ch5-browser.js`** (`6f10635`). Waits for the first chapter load before selecting, because Firefox drops an early selection. Test-only.

## 5. Review captures

The orphan screenshot-only branch `review/ch06-storyboard-integration-captures-20261209` holds the review captures, indexed by its README:
<https://github.com/InterstellarHarvest/CYOA-storyboard/tree/review/ch06-storyboard-integration-captures-20261209>

- **16 strips:**
  - the state transitions per family (entrance, trolley, restroom, dish return, beverage, diner, banquet, six-second dinner, pudding, scullery / landing, doors and labels);
  - single-state scenes;
  - all portraits at 1×, all Focus at 1×, all fatalities at 2×;
  - the Focus alternates.
- **Lossless crops:** at full display scale.
- **Inspector screenshots:** Chromium and Firefox.

All captures come from the real viewer's pixel-exact zooms.

## 6. Narrative and gameplay preservation

- **Narrative:** `story/chapters/chapter-06.draft.json` blob is `76728a7116b77e1b246dad71e15668abf350259b`, unchanged and pinned by the QA.
- **No content changes:** no node, choice, text, check, flag, item, route or layout changed; `notForGameplay` stays `true`.
- **Game:** the game repository was read only, for importer and rules semantics.
