# Chapter 6 — Artwork production and pilot P01

**Status:** demand audit committed; artwork generation blocked in the current chat (no image-generation action exposed). No candidate PNGs exist; no selections or canonical bindings. Narrative locked to df701d28ecaf46b8135b595d0aedbc5731f57d24. The JSON register beside this file maps all 170 nodes to authored scenes, incidents, dialogue, focus and fatality keys. Its 33 variant demands include optional alternatives, not an asset quota. Base frames must remain stable; use small localized changes where possible.

## Production batches (proposed, adjust after pilot)

| Batch | Environments and proof |
| --- | --- |
| P01 | Restroom initial queue, closed, auxiliary washing — same camera, three review frames |
| A | Cafeteria exterior/entrance, tray machinery, trolley, supervisor, dish return |
| B | Potato restaurant and beverage promenade; two NPC portraits and machinery focuses |
| C | Food of Tomorrow, analyser, dinner apparatus and digestive display; presenters |
| D | Automatic cookery theatre, pudding, backstage passage |
| E | Delivery intake and scullery, active/standby, maintenance landing, pressure cabinet; confirm P01 continuity |
| F | Banquet hall/reception/table-setting and public exit |
| G | Distribution hall/labeller/packaging, loading yard, service exit |
| H | Seven fatal aftermaths using approved location geometry; consolidated final review |

Produce dialogue assets with associated batches. All six named speakers have default poses; recordings and voice-only staff do not receive new portraits by default. P01 can later supply the restroom attendant dialogue backdrop with restored-state variant if needed. No new permanent inventory items; preserve existing item art.

## Pilot — three images, not three redesigned rooms

Use actual selected Chapter 2 conveniences bureau and control tower, Chapter 5 boathouse restroom and service depot, and Chapter 4 regenerated public corridor as palette, architecture and edge-treatment references. Additional approved production examples: `assets/selected/art/scenes/biology_park/sorting_conveyor.png` (machinery), `assets/selected/art/scenes/biology_park/formal_entrance.png` (signage), `assets/selected/art/deaths/squeaky_clean.png` and `assets/selected/art/deaths/new_arrival.png` (aftermath). Do not copy their compositions wholesale.

**A — initial approach.** 314×206 native target. Mid-century institutional cafeteria corridor; cream glazed tiles, muted sea-green wainscot, warm brass door handle, gray terrazzo, restrained teal painted trim and small red accent. Ordinary public WC door with conventional symbol, open enough for a clean white porcelain toilet and separate automatic handwasher to be identifiable if perspective permits; two waiting people and one departing man (small simplified silhouettes, no protagonist). Doorway and wall geometry must remain readable. No invented commercial kitchen or private/staff restroom. No dystopian decay, no heavy outlines everywhere, no noisy photo texture. The actual toilet may be more clearly established in the doorway Focus later; don't distort architecture to cram it in.

**B — closure.** Edit A in-place, keep camera, tile grid, lighting, pipes, door position, all permanent fixtures. The two waiting people leave. Attendant with simple uniform puts a folding CLOSED sign across the entry. Dry handwasher; toilet still works. Prefer doorway slightly ajar while blocked, plus a local closed/locked edit only if needed by later scene. No broken toilet, flood, or blocked toilet plumbing. The eventual Focus must depict flush and dry hiss as separate events, not a broken bowl.

**C — restored.** Edit the same background again. Door wide open; same toilet and handwasher in the same positions. Handwasher operating; dish trolleys entering and returning, clean bowl held by attendant. Auxiliary washing sign replaces CLOSED. No public access. It is still recognizably the identical restroom. No new sink bank, commercial kitchen, or altered architecture. Use restrained localized movement, not an entire new view.

Native artwork requirements: intentional large pixel clusters, controlled shade ramps, restrained but sufficiently colorful palette, clean perspectives, simple figures. Generate with actual image-generation tool, then refine native pixels as needed according to docs/129; avoid merely shrinking detailed paintings. Native RGB PNG 314×206, review 1256×824 exact nearest neighbor. Compare all three side by side at both scales; include selected Chapter 2 and 5 references. Review changes outside intended action regions; preserve stable pixels. Include candidate IDs, revision, source provenance, dimensions, palette count, SHA-256, selection status. Keep unselected until Nate approves. No fake/drawn placeholders.

## State selection and integration constraints

Restored restroom and standby scullery take precedence whenever ch6_handwasher_restored is true, including repair before first WC visit. The public toilet has its own supply. Cutaway educational toilet is unrelated. Banquet pudding, registration and cloth/crockery states are independent local changes; test reachable combinations without a full background Cartesian product. Four clothing flags remain text on remote callbacks; only use cropped action images or reusable local overlays if worthwhile. Six-second dinner display outcomes use one geometry; the spent cartridge is not a new item. Departures show immediate gates/walkways only; no Chapter 7 destination. All four are nonfatal, no relief.

**Focus contract discrepancy:** owner's Chapter 6 brief requests 565×451 Focus A, while the selected canonical preview manifest and docs/108 identify existing Focus A as 564×278, with 565×451 reserved for inventory inspectors/Scene Pickup. Preserve the requested 565×451 design master if generating Focus later, but before canonical registration verify the current runtime/storyboard contract and prepare a deliberate 564×278 derivative if required; do not alter the engine or silently stretch/crop the master. P01 uses main frames only, so no need to block the pilot on this question.

Fatal artwork native 314×206, opaque, popup displayed at existing 2×; 4× is a review scale. Separate titles/UI. Follow exact seven node descriptions in JSON register, no protagonist face/body/gore.

## Resume checkpoint

Branch: `art/ch06-at-your-service-review-20261206`. Register: `docs/chapter-06/artwork/CH6_ARTWORK_REGISTER.json`. No generated files to recover. Begin with P01 actual image generation in a chat with image-generation and GitHub capabilities. Read the above briefs and selected reference PNGs. Generate A, then edit A into B and C; inspect before presenting a single review sheet. Save candidates and evidence to branch, not main. No narrative edits, graph/layout changes, game engine work or gameplay activation.

Before every batch check context budget. If a trustworthy percent is not exposed, explicitly state that limitation; use conservative batch boundaries and persist review status. If a batch might consume most remaining context, stop before it, commit checkpoint and provide exact new-chat handoff. Never start a batch solely to fill remaining context.
