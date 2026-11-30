# B27 — Chapter 5 owner-approved visual selection (DRAFT / HOLD)

**Scope:** proposed storyboard-only registration of the owner-approved B00–B25 native review images, at their exact source bytes. This is a **draft selection PR**, not a production-craft sign-off, release, merge, Pages publication, private-game import, or gameplay integration.

## Selection coverage

| Category | Canonical records | Unique selected sources |
| --- | ---: | ---: |
| Main scenes | 33 approved image anchors + 23 byte-identical planned reuses | 33 |
| Portraits | 2 separately authored transparent foregrounds | 2 |
| Conversation backgrounds | 2 opaque 564×278 images, distinct from scene framing | 2 |
| Inventory | 5 transparent 96×96 slots + 5 opaque 565×451 inspections | 10 |
| Fatalities | 12 native 314×206 aftermath vignettes | 12 |
| **Total** | **82 registrations** | **59 unique image sources** |

`selection-spec.json` is the exact BXX/filename map for the 33 scene anchors, 23 static-scene aliases, portrait pairs, inventory pairs and fatalities. `story/artwork-preview.json` records the **full 40-character source commit, branch, source path and SHA-256** for every selected record. The byte-identical preview copies belong under `assets/selected/pending-integration/` until the private game is separately authorized and synchronized. Runtime `assetPath` remains null; do not invent a path from the pending-integration preview path.

The 23 `reused` scene IDs remain separate story IDs while their previews have the exact same bytes and SHA-256 as their declared anchor. This preserves the approved static reuse plan 73 and the [B26 coverage handoff (draft PR #77)](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/77).

### Seven reviewed extras intentionally held

The B07 `boathouse_restroom_aftermath`, B14 `keeper_hut` and `runoff_channel_path`, B17 `service_gate` and `dispatch_gate`, B19 `intrusion_underside`, and B21 `canal_towpath` native images remain in their review branches. **They are not deleted or silently registered.** B07 aftermath is a scene/state candidate, not a thirteenth death-screen. Separately resolve their story display behavior and obtain Nate's decision before overriding any reuse mapping.

## Verification and presentation

- Scenes: native **314×206**, shown **exact 4× nearest-neighbor** in the main scene panel.
- Death vignettes: native **314×206**, shown **exact 2× nearest-neighbor** in the death popup, not at the scene-panel 4× size.
- NPC conversation: **564×278** independently composed opaque background and transparent foreground; do not upscale the 314×206 main scene as a portrait backdrop.
- Inventory: transparent **96×96** icon and independently composed **565×451** inspection, both at native display scale.
- Hash, dimensions, transparency and byte identity are necessary technical checks, not proof of intentional native-grid pixel authorship.

Rebuild the batch from the fetched review branches:

```bash
node docs/chapter-05/art-selection/B27/prepare-selection.mjs --out /tmp/ch5-b27-review
node tools/sync/register-art.mjs --batch /tmp/ch5-b27-review/batch.json --dry-run
# Only in the isolated B27 selection worktree after a clean dry run:
node tools/sync/register-art.mjs --batch /tmp/ch5-b27-review/batch.json
node tools/sync/check-canon.mjs
```

The script refuses a missing art record, an existing runtime `assetPath`, duplicate coverage or unexpected numbers of source images. Each source is extracted from its BXX Git tree at the exact native filename, with real Git SHA provenance; nearest-neighbor 4× review sheets are never registered as masters.

### Local selection QA (2026-11-30)

- `prepare-selection.mjs` — **PASS**, 82 canonical registrations / 59 exact Git blob sources / 7 extras held. Independently checks size, alpha contract and the absence of partially transparent pixels in RGBA sprites/slots.
- `register-art.mjs --dry-run` and the isolated draft-branch registration — **PASS**, 82 registered.
- `check-canon.mjs` — **PASS**, 6 chapters / 498 nodes / 870 routes / 302 total public previews (includes preexisting chapter assets).
- Chapter 5 whole-chapter QA — **PASS**, 180 nodes / 299 choices / 12 fatal presentations / 4 nonfatal terminals / 13,318 assertions on the current story base.
- Independent diff/hash audit — **PASS**, every planned reuse's SHA-256 matches its anchor; the catalog changed only in the 82 intended approval/reuse statuses; no new runtime `assetPath`, `integrated` flag or unrelated Chapter 1–4 record change.

These are **mechanical and narrative checks**, not the outstanding production-craft approval below.

## Outstanding production-craft gate — BLOCKS MERGE

The owner has approved the **visual designs and revision choices**. Nevertheless, multiple review batch provenance notes describe native candidates created by reducing higher-resolution concept art, rather than independently reconstructing intentional pixel clusters at native resolution. Under [permanent pixel-art production standard 129](../../../129_PERMANENT_PIXEL_ART_PRODUCTION_STANDARD_20261122.md), source-derived reduction alone is not sufficient for final production selection; dimensional/alpha checks cannot substitute for that craft assessment.

**This draft is therefore a reviewable byte/provenance freeze only. It must remain DRAFT and UNMERGED.** Before treating any asset as production-ready, verify or perform the native-grid reconstruction and direct approved Chapter 2 style comparison, with Nate reviewing any changed pixels. Preserve the exact approved visual candidate and its provenance; do not misrepresent source-derived files as hand-painted native masters. Nothing here authorizes a standards waiver.

No prior-chapter files or visuals are edited. No private game repo/branch, gameplay logic, runtime mapping, Pages publication, or `integrated` status is changed. The [B25 owner-approved fatality review (draft PR #76)](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/76) remains the source of the six newly completed death choices, including V04 for the two lake deaths.

### Later Chapter 5 owner disposition (B32, 2026-11-30)

The source-method caveat above remains historically accurate. Following the 83-record B27/B30 selections and timed B31 narrative reveal, Nate directed a **targeted final visual audit instead of blanket reconstruction**. [B32](../../art-audit/B32/README.md) compares all 66 selected unique PNGs against approved Chapter 2 and records an **explicit Chapter 5 exception for visually accepted, transparently source-derived files**, without claiming native hand-authorship. No approved PNG pixels change. The earlier B27 production-craft hold is therefore superseded *for these exact Chapter 5 selections only*, subject to normal CI/PR and separate game-integration authorization. This does not waive standard 129 for new or revised images.
