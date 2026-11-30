# Out of Order / Chapter 5 / B24 — five inventory item pairs

**Status: all five V01 pairs prepared together for Nate's single review pass;
none approved yet.** This batch follows Nate's instruction to generate every
Chapter 5 inventory item before asking for feedback. The B23 OFF TARGET
fatality is separately approved and remains on its own unmerged draft PR.

## Review all five together

1. [All five slot icons plus paired inspection images — actual native sizes](b24_all_five_slots_and_inspections_native_review.png).
2. [Every 96×96 transparent slot at true 1× and exact nearest 4× inspection](b24_all_five_slots_native_and_exact4x_review.png).

## Story-to-asset mapping

| Inventory ID | Slot V01 | Inspect V01 | Story identity |
| --- | --- | --- | --- |
| `park_maintenance_cloth` | [`96×96`](park_maintenance_cloth_slot_design_v01_96x96.png) | [`565×451`](park_maintenance_cloth_inspect_design_v01_565x451.png) | Folded yellow maintenance cloth, plain hem, minor grime; not a sponge. |
| `park_teaspoon` | [`96×96`](park_teaspoon_slot_design_v01_96x96.png) | [`565×451`](park_teaspoon_inspect_design_v01_565x451.png) | Ordinary stainless steel teaspoon; no unusual equipment. |
| `park_boathook` | [`96×96`](park_boathook_slot_design_v01_96x96.png) | [`565×451`](park_boathook_inspect_design_v01_565x451.png) | Long brown wooden boathook with utilitarian hooked steel head and pointed tip. |
| `broken_property_bits` | [`96×96`](broken_property_bits_slot_design_v01_96x96.png) | [`565×451`](broken_property_bits_inspect_design_v01_565x451.png) | Mixed broken metal, spring, gear, plastic and ceramic scraps, no intact item, plant, seeds or rubber-band-ball core. |
| `ch5_foam_release_cartridge` | [`96×96`](ch5_foam_release_cartridge_slot_design_v01_96x96.png) | [`565×451`](ch5_foam_release_cartridge_inspect_design_v01_565x451.png) | One sealed olive-green foam-release applicator with a simple foam-to-puddle pictogram. Single charge, no empty-cartridge inventory form. |

## Native image types and design controls

- All **five inventory slot icons** are exactly **96×96 RGBA**, genuine
  transparent backgrounds with only **0/255 alpha**. Their exact 4× enlarged
  review files are 384×384, not additional game assets. Uncluttered,
  readable silhouettes at the true 96-pixel size.
- All **five inspection images** are exactly **565×451 opaque RGB**,
  intentionally more detailed than slot thumbnails. Each displays the same
  object as its corresponding slot on a neutral beige-gray background.
- Selected Chapter 2 rubber-band-ball slot and inspection art were used as
  pixel-density, palette and presentation references. The ten candidates were
  individually generated with ImageGen, then converted to their respective
  native formats using fixed nondithered reductions. Slots use no more than
  28 RGB colors; inspections use no more than 48 RGB colors.
- `prepare_review.py` reproduces every native design, exact 4× icon and
  combined proof from the ten preserved source images. It refuses to overwrite
  existing files with different content. These are **source-derived image
  studies**, not a claim of hand-authored pixel-level masters.
- This batch is deliberately presented all at once, so Nate can give one
  consolidated set of corrections. Do not ask for individual approvals.

## Integration boundary

**Draft review only, unapproved, unmerged.** No scene, fatality or portrait art
was changed. Do not alter `story/artwork.draft.json`, any selected-asset
registry, the published storyboard, or the private game until owner review
and a separate integration instruction.
