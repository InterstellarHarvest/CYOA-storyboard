# Pilot 62 — six-image native-grid finishing batch (unselected)

**OWNER APPROVED SIX REVIEW DIRECTIONS:** following the consolidated
2026-11-30 packet, Nate replied **“Ok”**. This accepts all six limited native
touch directions **for continued review only**, not final production artwork
or integration. Nate requested batches of images and *one* round of feedback,
rather than approval after each scene. The packet contains six source-derived
and deliberately pixel-authored candidates across three established families.

**[Native 1× six-image old/new contact sheet](pilot62_six_image_native_1x_batch_contact_sheet.png)**
and **[exact nearest-4× detail sheet](pilot62_six_image_exact4x_detail_sheet.png)**
are the review entry points. No selected image, story, registry, private
game, PR merge or publication was changed.

## Scope and locked source decisions

| Candidate native 314×206 file | Approved source direction retained | Pixel-authored scope vs source |
| --- | --- | --- |
| `restroom_active_native_touch_v01_1x.png` | P10 v08, 57c | **54** changed pixels, bbox `(89,129,112,154)`; single silver/green pipe jet and small sink splash. Same plumber/Eddie. |
| `restroom_flood_native_touch_v01_1x.png` | P10 v08, 57c | **263** changed pixels, bbox `(179,182,239,194)`; connected wicker bands and basket-water contact. Same **one** Eddie and waterline. |
| `corridor_dry_native_touch_v01_1x.png` | P51 v04 dry, 40c | **236** changed pixels, bbox `(25,60,55,82)`; existing perspective plaque with deliberate native `STAFF` glyphs. No person. |
| `corridor_flood_native_touch_v01_1x.png` | P51 v04 flooded, 40c | **250** changed pixels in `(25,60,246,193)`, comprising the same sign plane and two restrained ripples beside the floating sign. Attendant and flood depth stay. |
| `passage_empty_native_touch_v01_1x.png` | P54 v02 48c, empty base | **235** changed pixels, bbox `(147,87,170,103)`; small `STAFF` plaque rebuilt as 3×5 native glyphs, rest unchanged. |
| `passage_action_native_touch_v01_1x.png` | P54 v02 48c + original approved porter/chair | **235** changed pixels at **identical background coordinates**. All existing porter/chair pixels unchanged; zero-alpha actor pixels still equal the new empty master. |

Each candidate has a corresponding `<state>_native_touch_v01_exact4x.png`
at 1256×824, generated with exact nearest-neighbor sampling. All six are
opaque RGB. Counts are **57, 57, 40, 40, 48 and 98** respectively (the last
98 includes the conditional porter/chair palette), with **no new RGB colors**
relative to each source. The builder enforces source SHA-256 locks and
pixel-isolation contracts.

`build_six_state_native_touch_batch.py` draws at 1× and reconstructs the
Service Passage actor from its existing locked binary-alpha RGBA. Rebuild:

```bash
python docs/chapter-04/art-regeneration/pilot62/build_six_state_native_touch_batch.py
```

## Owner batch decision

Nate's subsequent **“Ok”** accepted all six at once as working review
directions: the Restroom water jet and wicker basket, the two Public Corridor
STAFF states, and the Service Passage empty/action sign. These are not
final production-art selections.

These limited touches do **not** establish end-to-end manual native-grid
authorship for source-derived architecture, people, water or materials.
Prior P10/P51/P54 files remain byte-for-byte unchanged. Boiler Pair
still stands at **2/16 final-art signed off, 0/16 integrated**.
