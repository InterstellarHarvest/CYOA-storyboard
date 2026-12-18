# Chapter 7 — taxi artwork coverage and timing audit

**Source coverage is sufficient for every required D demand. No D image has visual approval or gameplay binding.** Register snapshot [9508291](https://github.com/InterstellarHarvest/CYOA-storyboard/commit/950829154661ed47e8fa0b0f97bc3144c4667084). [Full audit](CH7_D_DEMAND_RECONCILIATION.json) · [Renderer probes](CH7_D_RENDERER_PROBE.json) · [Pinned source evidence](CH7_D_PINNED_RENDERER_EVIDENCE.json).

11 registered demands:10 required demands have candidates;1 conditional main variant remains deferred. There are14 unique production-candidate natives, plus the P05 composite proof. D03d is an additional composition-QA frame, never an extra narrative demand. 71 receipt-referenced files verify against both SHA256 and Git blob hashes. Native sizes, exactNN4×, hard foreground alpha/hiddenRGB0, exact portrait composite, disjoint D03 masks, constrained state deltas and byte-identical map reset pass.

| Demand | Current review family | Coverage / timing |
|---|---|---|
| D01 taxi stand | ../taxi-stand-pilot | Candidate present |
| D01 expanded main map | No generated main variant | Conditional cue-review; Deferred until validated result-cue support |
| D02 driver / head turn | ../taxi-driver-pilot | Both sources present; rear reveal timing blocked on folded-result support |
| D03 rear cabin / head / loop / stop | ../taxi-rear-cabin/v02 | Five candidates; node-text timing supported; do not mix with v01 |
| P05 layered driver | ../taxi-driver-portrait | BG/FG present; composite is proof only |
| F02 front / rear instructions | ../taxi-driver-focus | Small MODEL C badge is current; rear plate must stay gated |
| F03 authorized / momentary yellow | ../taxi-map-focus | Both sources present; yellow binding blocked on folded-result support |

## Binding findings

The current game main was pinned read-only at86870011cfd5a1f547cc30e49b53a5a81ff3f89f. Eleven rules-level probes pass against its exact rules.js blob, including expected failures of the two unsafe cue bindings. No game code was modified and no Chapter7 live integration was performed.

1. **Folded-result cue limitation.** `rules.js` validates `beat`/`until` against the node's own `text`. The taxi map's press/expansion/release and the cooperation/periscope instruction-plate reveal are in choice `result` fields. Their proposed cues are rejected by the current validator. The settled presenter also scans `src === 'text'`, while the engine writes these passages as `src:'result'`. Typing-time detection alone does not establish a validated, reset-safe binding. Integration needs result-scoped presentation support or another approved mechanism before F03b/F02b/D02b are bound. Cooperation turns the head, so D02b belongs only to that branch; periscope reveals F02b without an invented main-scene head turn, and give-up retains the front inspection. Knowledge flags are not physical pose or button state; the probe demonstrates that a flag-only map selector leaves yellow active after release.
2. **Main-scene text cues work.** The actual departure and arrival node text validates with head-turn/return and post-stop door selectors. Before the stop cue, the closed road frame remains appropriate; only after “The taxi stops.” may E/F show the open rear door. Never bind the open-door frame to the entire arrival node. Actual browser typing/skip/save/restore/replay checks remain integration work. Reuse the exact loop landmark frame on each pass; D03d stays QA-only.
3. **Portrait camera reuse is supported.** The renderer chooses a layered portrait background from `node.backdrop` or the cast default, independently of the main scene ID. P05 can therefore serve initial and feedback conversations without a duplicate camera merely because their main scenes differ. The future converter/catalog association must be checked explicitly. Keep BG/FG layers; do not substitute the opaque proof.
4. **Route context remains a later art check.** D03's stopped frontage is generic municipal architecture. Compare it against later Exchange/local pedestrian-stop surroundings when those are produced; a required correction must stay inside the exact window mask. No artwork claims arrival home. Minor directory/printer/maintenance-gate result details do not automatically create new registered production demands.
5. **Wide-map synchronization is conditional production.** The pinned flow draws the main scene alongside Focus. When validated result-scoped cues become available, verify the wide map and produce a matching local yellow D01 delta synchronized with F03b and release. That source is still unproduced; no Focus crop or knowledge-flag selector can substitute.
6. **Focus placeholder correction is pending binding.** F02/F03 are564×278, matching the pinned game's Focus class. The canonical Chapter7 placeholders remain565×451. Correct catalog dimensions/paths only during authorized integration; do not scale natives to item-inspection dimensions.

All pending owner approvals remain pending. The latest rulings are the small chest badge and calmer D03 v02 detail. Historic v01 and approved prior chapters are intact. Canonical artwork, narrative, runtime and deployment remain unchanged.

## Reproduction

Run `node docs/chapter-07/artwork/review/d-reconciliation/probe_renderer.cjs /path/to/pinned/game/js/rules.js` using the exact pinned Git blob6dc8db5c50ee187fc7aebe1bdf2d664423f41d2e. The script refuses a different engine. Then run `python docs/chapter-07/artwork/review/d-reconciliation/audit_assets.py` from repository root. The audit reads the pinned register snapshot, verifies current preserved source bytes and writes evidence only in this review directory.

Next production: E monorail artwork per register, with D visual approvals and binding gates left open. [Continuation checkpoint](CONTINUATION_CHECKPOINT.md).
