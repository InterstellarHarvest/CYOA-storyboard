# Chapter 6 — At Your Service: storyboard artwork integration checklist

This is the persistent checklist for draft PR #91 (`art/ch06-at-your-service-review-20261206`).
- **Integration record:** `docs/chapter-06/artwork/CH6_STORYBOARD_INTEGRATION_20261209.md`.
- **QA report:** `docs/chapter-06/CH6_STORYBOARD_INTEGRATION_QA_20261209.md`.

Tick an item only with evidence.

## 1. Preflight

- [x] Fetched remote refs; PR #91 open and draft, head `9debe94830364152efce84cfeccb6c7c1399553f` as briefed.
- [x] Branch already contains main `df701d2` (merge base = main): no reconciliation needed.
- [x] Dedicated worktree `_worktrees/CYOA-ch06-art-integration-20261209`. No foreign worktree or concurrent agent on this branch.
- [x] Baseline green: check-canon, qa-smoke, qa-sync (23), qa-ch6-narrative (170 nodes, 0 missing).
- [x] Required reading done:
  - register;
  - Batch A recovery;
  - reconciliation audit;
  - A06 / P01 checkpoint;
  - full narrative (all 170 nodes);
  - pipeline (docs/105) and the Chapter 4 / 5 precedents (docs/152, the Chapter 5 records);
  - the game importer and rules, read-only.

## 2. Canonical installation

- [x] Binding plan `CH6_CANONICAL_BINDINGS_20261209.json`: every file is a register-selected path with the recorded blob / SHA-256.
- [x] 76 approved records registered with `register-art.mjs`: 18 scenes, 26 states, 6 backgrounds, 6 portraits, 13 Focus, 7 deaths. `assetPath` null.
- [x] 10 conditional Focus alternates preserved byte-exact (7 bound, 3 unbound).
- [x] Nothing installed from previews, enlargements, composites, sources or superseded candidates.
- [x] Installation manifest: source → destination SHA-256 + git blob for all 86.
- [x] Idempotent: a second `--apply` changes nothing; `--check` passes, also in a depth-1 clone.
- [x] No existing record or preview changed; story narrative, items and layout untouched.

## 3. Contracts

- [x] Scenes and states: 314×206 opaque. 4× zoom pixel-exact in Chromium and Firefox.
- [x] Portraits: binary alpha 564×278, no hidden RGB, independent of the background; background + foreground = approved composite (0 px differ). 1× pixel-exact.
- [x] Backgrounds: 564×278 opaque, separate files.
- [x] Focus: 564×278 opaque; 1× pixel-exact.
- [x] Fatalities: 314×206 opaque; 2× pixel-exact; death-popup export unchanged (Chapter 6 stays notForGameplay).
- [x] Six-slot inventory: no new inventory art; art-lab six-slot suite green.
- [x] Viewer preview / zoom 2 px shrink fixed (`58c6f41`); existing assertions now measure the drawn pixels.

## 4. Mappings and states

- [x] All 170 nodes resolve scene, portrait + background, Focus and fatality art (node map TSV).
- [x] Every state family has a documented priority and fallback (record §5): tray, trolley, restroom, dish return, dispenser, diner, six-second dinner, pudding, dishwasher / selector, banquet, labels, doors.
- [x] Exclusivity proved per family (sound over-approximation); restored-system precedence proved.
- [x] Every state and bound alternate witnessed in exact seeded playthroughs; all 170 nodes reached.
- [x] Five owner-resolved reuse decisions honoured; three identical or merged selections documented.
- [x] Four departures and seven fatalities bound.
- [ ] **Owner review:** the 11 integration decisions beyond the register triggers (record §6).
- [ ] **Owner review:** open items O-1 (attendant background after the repair), O-2 (C06b–d unbound), O-3 (exhibition-side frame).

## 5. QA

- [x] `qa-ch6-artwork.mjs` (static; mutation-tested).
- [x] `qa-ch6-artwork-browser.mjs` (170 inspectors, 76 records, pixel-exact zoom; Chromium + Firefox).
- [x] Full PR workflow locally (see the QA report).
- [x] CI green on code-final head `6f10635` (run 48420428557); workflow_dispatch on the final docs head.
- [x] Review captures pushed to an orphan screenshot branch and linked from PR #91.

## 6. Not done, by brief

- [ ] Merge or publication: awaits owner authorization.
- [ ] Game repository: untouched. Gameplay PMO handoff is listed as O-7.
- [ ] PR marked ready for review: only after the final CI run is green.
