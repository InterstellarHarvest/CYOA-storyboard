# Chapter 4 Ballroom — reception-threshold regeneration study (pilot11)

**UNSELECTED, draft review only.** Selected Ballroom, other Chapter 4 art, story JSON, registry and private game remain unchanged.

## Why Ballroom comes next

The November 29 Chapter 4 main-scene audit classifies **Ballroom as REBUILD** after the Lobby, Service Passage and Restroom pilot family. The selected 314×206 scene uses **3,669 colors**, shows small, visibly smeared human action, and leaves an oversized empty floor. It is used by only two Chapter 4 story nodes:

- `hotel_wedding_arrival` — organizer releases the protagonist in a decorated reception hall; musicians argue by the piano, workers move furniture, the protagonist indicates the nearest restroom symbol.
- `hotel_bridal_organizer` — the organizer outside the ballroom consults clipboards as a florist reports a missing centerpiece; bridal lavatory route begins.

Both are organizer-dialogue scenes, so the new **reusable background has no permanent people**. Musicians, workmen, organizer, florist and furniture movement stay in the narrative/portrait layer. No new story or gameplay changes are proposed.

## Visual review

1. [All true 1× comparisons: selected old, rich v01, cleaner v02, icon-cleaned v03, selected Ch2, approved Ch5 B10 and Chapter 4 Lobby](ballroom_v02_1x_ch2_ch5_comparison.png)
2. [v03 cleaner background with native-grid toilet+arrow pictogram: full 1× and exact 4×](ballroom_threshold_v03_sign_native_64c_1x_4x_review.png)
3. [v01 richer but noisier background: full 1× and exact 4×](ballroom_threshold_v01_64c_1x_4x_review.png)
4. [v02 cleaner 48-color alternative: full 1× and exact 4×](ballroom_threshold_v02_48c_1x_4x_review.png)

The images test a reception-threshold framing with an open pair of tall doors, piano to the left, wedding fabric and flowers, a service/dressing-room door to the right, readable brass fixtures and a restroom-direction pictogram. The architecture is recognizably Grand Bellevue, with teal exposed ventilation, burgundy drapery and modest wear instead of pristine surfaces. The floor occupies less compositional attention than the old selected image.

| Variant | 314×206 RGB colors | Purpose | Status |
| --- | ---: | --- | --- |
| v01 nearest / median-cut | 64 | Richer material detail; too much 4× small texture | Retained as comparison |
| v01 alternates | 48, 96 | Palette diagnostics only | Retained, unselected |
| v02 cleaner source | 48, 64 | Broad quieter pixel clusters, bigger tile shapes | Cleaner baseline |
| **v03** (v02 64 + hand-drawn sign) | **64** | Restroom/toilet icon and arrow are legible native-grid shapes | **Current review candidate, unselected** |

The full-resolution v01 and v02 images are **built-in ImageGen source files**, kept for provenance. Their reduced 314×206 versions were nearest-sampled and palette-quantized without dithering; they are **source-derived proxies, not independently native-authored pixel art**. Only v03's small sign-symbol cleanup was explicitly drawn at native resolution. Native pixel-cluster artwork requires further craft before final selection.

## QA and remaining gate

- Rebuild with `python3 build_ballroom_review.py` (Pillow). Every scene output is 314×206 opaque RGB and every inspection rendering is exact 1256×824 nearest-neighbor. The v03 candidate has 64 distinct RGB colors.
- Pictogram uses no letters or tiny text. No characters are baked into any new background.
- The two Chapter 4 narrative references still point at the existing selected `grand_bellevue/ballroom` art; there is no registration or game update.
- The visual decision still open: **v01's richer wedding material detail versus v02/v03's much cleaner Chapter 2-like pixel surfaces**. Current recommendation is v03 as the better staging base, followed by true native-grid cluster polish and final-art review.
- Before replacing the canonical image, inspect at 1× and 4×, verify consistency with Lobby/Service Passage and Chapter 2/approved Chapter 5 work, then obtain full-scene owner selection. The approved Ch5 B10 is a main-scene style reference; B11 fatality vignettes are a separate art type.

No selected art overwrite, story/registry modification, merge, publication or private-game action is authorized by this study. Draft PR #60 remains the review home.
