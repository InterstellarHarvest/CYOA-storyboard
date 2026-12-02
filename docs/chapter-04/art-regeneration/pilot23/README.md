# Chapter 4 / Pilot 23: Boiler Access and Boiler Room retention proof

**Decision: RETAIN-FIRST for both selected main-scene masters.** This is a
review recommendation, not new artwork selection or integration.

The original 16-scene workmanship audit marked these as the only two scenes
close enough to the selected Chapter 2 craft standard to test for retention.
This checkpoint uses the exact selected images; no image generation, palette
conversion, repainting, or replacement was performed.

## Boiler Access — retain with small figure cleanup

- **2 nodes:** `hotel_collection_slip_unnoticed` and
  `hotel_collection_slip_spotted` show Lot 31 and porters shoving the chair as
  the player squeezes toward the boiler-room handle.
- The huge chair in the auction/service doorway, Lot 31 tag, left porter,
  boiler-room access, right foreground pressure vessel and deep pipework read
  coherently at 314×206; the crowded scene is narratively appropriate for
  both node uses. No reusable empty variant is needed for these two nodes.
- Localized improvements only: carefully resolve both porters' limbs and
  their grip/pushing posture, tighten the chair silhouette, and simplify a
  few dense upholstery clusters and boiler shell sparkles. Preserve the
  original spatial hierarchy and door/boiler framing.
- Selected bytes: 314×206 RGB, **95** distinct colors; SHA256
  `c7e5eb215898ee1f6128cf321d1f295f3c6896e4764131bd0995c5ce36c2c93f`.

## Boiler Room — retain with micro-highlight and sign cleanup

- **5 nodes:** pressure test introduction, relieved state, fatal pressure
  outcome, dispute hold, and temporary staff access share the engineer and
  pressure-wheel/gauge environment.
- The large foreground valve, gauge, chained engineer's lavatory door,
  corridor depth, boiler machinery and right-side engineer are already
  well staged. The figure belongs to this part of the narrative; there is
  no strong reason to remove it from the reusable master.
- Small native-pixel polishing: fix the illegible tiny gauge/pressure label,
  refine the engineer's hand and feet, trim isolated highlights and fine
  noisy floor glints, and clarify the chained toilet door without inventing
  new warning signage. Retain perspective and machine placement.
- Selected bytes: 314×206 RGB, **137** distinct colors; SHA256
  `c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c`.

The larger color counts here are diagnostic observations, **not** evidence
of failure. More important is that these images already show controlled,
interlocking shapes and coherent mechanical detail rather than the blurred
figures or flattened floors in other Chapter 4 masters.

## Read the visual proof

- `boiler_pair_selected_1x_ch2_and_exact4x_diagnostics.png`: both originals
  at real 1× beside selected Chapter 2 environments; exact-4× crops reveal
  porter, machinery, valve label and engineer details.
- `boiler_access_retain_1x_exact4x_review.png`: source original 314×206
  and exact nearest 4× with narrow polish checklist.
- `boiler_room_retain_1x_exact4x_review.png`: same for Boiler Room.
- `build_boiler_retain_review.py`: verifies selected input SHA256 checksums,
  RGB/mode/dimensions, and builds all sheets without changing input bytes.

Run from the repository root:

```bash
python docs/chapter-04/art-regeneration/pilot23/build_boiler_retain_review.py
```

## Chapter 4 all-16 composition triage checkpoint

| Original audit decision | Scenes | Current draft-review status |
| --- | --- | --- |
| Full regeneration (10) | Lobby, Restroom, Service Passage, Ballroom, Loading Dock, Loading Lane, Service Alley, Staff Lavatory, Bridal Lavatory, Upper Salvage | All ten now have source-derived concept studies, pilots 01–18; selections/production still open |
| Test/native redraw (4) | Bridal Dressing Room, Maintenance, Public Corridor, Service Stairs | Pilots 19–22 generated and reviewed at 1×/exact 4×; all UNSELECTED |
| Retention-first (2) | Boiler Access, Boiler Room | Pilot 23 compares original selected bytes and recommends localized native polish, no replacement generated |

**16/16 environments assessed for composition direction, but 0/16 final
native-grid replacements selected or integrated from this redo.** Next phase
is to consolidate each scene's accepted design, author true native-pixel
production masters, fill any conditional action/flood variants, perform
scene-pair continuity checks, seek Nate's explicit final image approvals,
then update registries and game only under the existing integration rules.

No canonical art assets, narrative, Focus A, portrait, items, death art,
registry, public storyboard publication or private game were changed.
