# Pilot 64 — six-source hotel native-grid contact review

**OWNER-ACCEPTED WORKING REVIEW DIRECTIONS (2026-11-30), NOT FINAL ART.** Nate
answered the six-image packet **“All good. Continue.”** All six touches may
be carried forward on the draft review branch, not promoted to final native
masters or canonical selections. These are six targeted native-grid
finishing tests on **existing owner-approved review compositions**. No new
scene concepts, character states, signage, palettes, or canonical replacement.
This builds on the separately owner-accepted working touches in Pilots 62–63.

## One combined review

- [Six scenes side-by-side, true 314×206 1×](pilot64_six_image_1x_source_vs_native_review.png)
- [Exact nearest 4× local prop details, source vs Pilot 64](pilot64_six_image_exact4x_prop_detail_review.png)
- Each new 1× scene has a separate `*_exact4x.png` companion at **1256×824**.

| Scene / source-approved baseline | New 1× candidate | Small exact native touch (changed pixels / bbox) |
| --- | --- | --- |
| Lobby / P25 v02, 64c | `lobby_podium_contact_v01_1x.png` | **80 px**, `(31,133,71,169)` — old podium side seam, cabinet bottom joinery and toe trim, with podium symbol unchanged. |
| Ballroom / P38 v05, **64c review variant only** | `ballroom_piano_contact_v01_1x.png` | **83 px**, `(74,145,120,152)` — piano platform front lip and grounded underside; doors, drapery and rear sightline untouched. **48c vs 64c production palette remains undecided.** |
| Service Alley / P44 v05, 40c | `service_alley_tube_contact_v01_1x.png` | **38 px**, `(128,34,161,45)` — overhead pneumatic-pipe clamp/coupling cluster; approved `VISITORS` plaque and all wall lettering untouched. Sofa procession vs reversing truck/flowers remains separate future conditional art. |
| Upper Salvage / P47 v03, 40c | `upper_salvage_stall_contact_v01_1x.png` | **20 px**, `(144,53,184,63)` — two existing suspension eye/chain joins. Exactly **one empty stall** suspended by **two** cables; no clerk or toilet baked into base. |
| Bridal Dressing Room / P48 v02, 40c | `bridal_dressing_rack_contact_v01_1x.png` | **55 px**, `(81,164,165,180)` — gown hem shadow and rolling-rack caster accents; door/actor staging unchanged. |
| Service Stairs / P53 v04, **approved 48c**, not 40c | `service_stairs_trolley_contact_v01_1x.png` | **36 px**, `(195,125,230,136)` — existing piano dolly lip, wheel hubs/contact at native height; foreman, cake trolley, freight lifts and signage remain unchanged. |

These are **very limited source-derived finishing probes**, not six completed
independent full-scene hand-authored native masters. Compare at both 1× and
exact 4× against the Chapter 2 primary density benchmark and approved Chapter
5 B10 reference in the respective earlier pilot reviews. Preserve those
references' restrained connected clusters, not their colors copied literally.

## Reproducible QA and protected scope

Run from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot64/build_six_scene_native_contacts.py
```

The builder SHA-256-locks all six exact input image bytes; verifies each
314×206 opaque RGB input, retains its original **40/48/64-color palette**
(no new colors), restricts the count of true 1× changed pixels to 15–160,
reports each actual bbox, writes a matching 1256×824 nearest-neighbor
companion, and round-trips the 4× pixels to the candidate exactly. All
source files remain byte-identical. These localized patches are small
enough to inspect directly; they do **not** satisfy the independent native
grid authorship, nuanced material control or all-story-state integration
requirements.

Outstanding work before any production promotion:

1. Complete larger hand-painted source-to-true-native finishing, material
   clusters and perspective/proportion QA for these six rooms, especially
   Ballroom's palette decision and Service Stairs' foreman/prop contact.
2. Verify reusable empty masters and **conditional states** separately:
   Ballroom guests, Upper Salvage clerk, Alley sofa-vs-truck procession,
   Bridal Dressing actor, etc. Current six frames do **not** prove those.
3. Obtain **specific final native-grid production-art signoff**, per master
   and conditional state; working-direction “good/continue” is insufficient.
4. Only with **separate integration permission** reconcile node mappings,
   registries and selected art. The review branch has not touched them.

The previously signed-off **Boiler Room + Boiler Access Pilot 59 pair** remains
**2/16 final visual-art signoffs** but **0/16 replacement environments
integrated**. Pilot 64 does not change either count. PR #60 stays draft;
selected canonical art, story, registry, private game and merge are excluded.
