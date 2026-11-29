# Chapter 4 paired pilot v04 — localized sign and registered action study

**UNSELECTED 314×206 SOURCE-DERIVED REVIEW PROXIES. NOT FINAL NATIVE-PIXEL ART.**

Nate accepted the [v03 porter scale](../pilot03/README.md) against the nearby
`STAFF` doorway. This stage addresses two remaining paired-pilot issues while
keeping the empty Lobby/Passage scene logic intact:

1. **Lobby:** replace the blank left-wall plaque with one large, readable,
   gold hotel-service bell symbol; no small lettering.
2. **Service Passage:** extract the approved-scale porter, red Lot 31 chair and
   wheeled dolly into a separate transparent foreground state. Composite that
   layer over a stable reusable empty background with exact 1× pixel alignment.

## Visual review

- [One-page paired 1× comparison — v02/v03 → v04 → Chapter 2 → Chapter 5](pilot04_paired_1x_overview.png)
- [Lobby bell: 1× and exact 4×](lobby_bell_v04_1x_4x_review.png)
- [Service Passage conditional action: 1× and exact 4×](passage_action_v04_1x_4x_review.png)
- [Reusable Passage base at 314×206](service_passage_empty_v04_1x.png)
- [Conditionally occupied Passage at 314×206](service_passage_action_registered_v04_1x.png)
- [Separate binary-alpha porter/chair/dolly layer at 314×206](porter_chair_overlay_registered_v04_1x.png)

## Verified mechanical properties

| Gate | Result |
| --- | --- |
| Main scene canvas | All v04 main scene previews exactly **314×206 opaque RGB** |
| Display review | Exact **1256×824** nearest-neighbor; no interpolation during 4× enlargement |
| Palette | Each v04 background and conditional action limited to **at most 64 colors** without dithering |
| Lobby localization | **203** pixels modified in the interior of the existing plaque; every pixel outside the bell mask matches the v02 Lobby preview exactly |
| Porter action mask | **314×206 RGBA**, only alpha 0 or 255; foreground bounds at 1× are **(54, 84)–(131, 156)**; **2,565** occupied pixels |
| Passage registration | Empty and action images share a single 64-color palette. Every RGB pixel outside the action mask is **exactly identical** between the empty and occupied states. |
| Narrative/game changes | None; all work lives in this new review folder |

The v04 Passage empty base is a **re-paletted version of the v02 concept** to
accommodate the porter and chair in one shared 64-color set. It is *not* an
alteration to the already selected Chapter 4 Passage. The porter is never baked
into the base; the separate occupied image and the RGBA overlay illustrate a
temporary conditional state. The generated extraction changes some edge and
pose pixels compared with v03; v03's approved human-to-door height is the
reference and must be preserved in any production redraw.

## Important distinction: registration versus native craftsmanship

These are controlled **source-derived proxy edits**, not independently drawn
314×206 pixel assets. A generated 1550×1014 Lobby edit supplied the bell
symbol, and a 1548×1016 image-generation edit extracted the porter/chair foreground.
The script `build_paired_review.py` nearest-samples, transfers only gold symbol
pixels, thresholds the foreground alpha, creates a common 64-color palette,
composites and proves identical outside-mask pixels. This establishes a valid
*mechanical registration prototype* but not genuine per-pixel creative authorship.

Before a production master can be selected:

- Redraw/clean both the bell and action cutout deliberately on the native grid:
  connected color clusters, no stray matte edges, no self-intersecting contours,
  consistent lighting, deliberate three-to-five-tone material ramps.
- Preserve approved porter height and chair scale relative to `STAFF` door.
- Use the reusable empty Passage for all non-action nodes; carry the porter only
  on its intended conditional narrative beats. Verify scene registry IDs.
- Compare again with Chapter 2 selected craft and the **latest approved** Chapter
  5 work. Chapter 5 artwork continues concurrently, so its design reference
  must be refreshed before native selection.
- Obtain an explicit final-art selection decision. No selected masters, story,
  state registry, game files, merges or publication changes were made here.

## Provenance

| Generated source | SHA-256 |
| --- | --- |
| `lobby_bell_plaque_source_v04.png` | `5bd0cad84ea1f251086fe711e5d3a39f5746c3c0c01a1c41bb538c5efdb0f541` |
| `porter_chair_extracted_foreground_source_v04.png` | `6e7143e08d63d918e5099104ae554a70024ad0ec545c705c201c88e192c4db49` |

Rebuild with `python3 build_paired_review.py` (Pillow installed) in a full
checkout containing the Chapter 2 selected and pinned Chapter 5 reference PNGs.
