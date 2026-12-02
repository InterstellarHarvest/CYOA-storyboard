# Chapter 4 Loading Lane — calmer Chapter 5-style v04 (pilot41)

**OWNER-APPROVED REVIEW DIRECTION: v04 with centered native signage at 40 colors (November 30, 2026).** This corrects pilot40 v03's excessive detail and the sign above the entrance. It remains a review asset, not a canonical selected game scene.

## Changes

The outside street background uses broad graphic color planes inspired by approved Chapter 5 B10, greatly reducing fine individual masonry seams, pavement speckling, truck highlights and intricate staircase balusters. The detached ornamental staircase remains an obviously separate piece of freight on a small wheeled dolly halfway down the truck ramp. No permanent movers or other NPCs. The service bay leads to an interior restroom route.

The fascia above the service arch was regenerated as a **single wall-attached teal architectural signboard** with clean parallel borders, not a pasted diagonal lettering layer. One readable `GRAND BELLEVUE` line in exact 3×5 native-grid glyphs is **horizontally centered inside the fascia (x=213–268, center 240.5)** and follows its upward perspective; a second `HOTEL` line was deliberately omitted after checking the 4× fit because it touched the lower frame. A smaller interior `RESTROOMS` inscription uses the same bitmap font on an existing signboard. Text uses colors already present in the reduced source, so it adds no new palette entries.

## Review

- [v03 versus v04 (32 and 40 colors) with approved chapter references at true 1×](loading_lane_ch5_quiet_v04_ch2_ch5_1x_comparison.png)
- [Owner-approved 40-color sign-painted scene at 1× and exact 4×](loading_lane_ch5_quiet_v04_40c_1x_exact4x_review.png)
- [32-color 1× diagnostic alternative (not separately approved)](loading_lane_ch5_quiet_v04_32c_signs_1x.png)

Rebuild with `python3 build_loading_lane_ch5_quiet_v04_review.py` from the 1547×1016 generated source. The script nearest-samples to 314×206, quantizes to 32 and 40 colors without dithering, draws two signage locations at the actual native grid and creates exact 1256×824 nearest enlargements. This is still generated-source-derived study art, not final native hand-pixelled scene work. Canonical selected images, narrative data, registry and private game are not touched.
