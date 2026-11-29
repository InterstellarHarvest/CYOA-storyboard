# B04 — Public Protector and mechanical-dog yard design review

**Status:** unselected composition candidates for Chapter 5 art review. Do not copy into `assets/selected/` or bind to story nodes without a later production-art and owner-selection pass.

**Revision response to owner feedback (v02/v03):** the owner found the recent scene treatment excessively dithered and too colorful, and the original demonstration dog far too large relative to the detachable heads. Two *additional*, unselected source-guided design candidates address those points without retiring v01:

- `behind_stands_clean_v02_314x206.png` / `_4x.png`: cleaner, broad hard clusters, a reduced 40-color preview palette.
- `demonstration_yard_clean_scaled_v03_314x206.png` / `_4x.png`: matching cleaner palette plus an approximately retriever-sized machine; its head now reads at a similar scale to each detachable head on the workbench.
- `b04_clean_style_compact_1x_compare.png`: old vs. cleaned vs. selected Chapter 2 at the same native scale, in a smaller image for reliable viewing.
- `prepare_clean_style_review.py` regenerates those PNGs from the *lossless* image-generated WebP sources and verifies the exact 4× resize. Both sources preserve their independent provenance.

The clean revisions intentionally sacrifice some fine texture. Owner still needs to decide whether they now feel **too simplified** beside Chapter 2; B02 and B03 should receive consistent refinement only after that style decision. All candidates remain pending native-grid pixel craftsmanship and selection.

| One static anchor | Reuses the same unaltered background for | Permanent visual elements |
| --- | --- | --- |
| `security_park/behind_the_stands` | `security_park/protector_assembly`, `security_park/stands_path`, original behind-stands walk | Expo stand backs, crates, access path, stationary adult-height Public Protector with **two arms and tank treads, no legs** |
| `security_park/demonstration_yard` | Dog introduction, leash/lead consequences, three head choices, actor stunt, ball throw, departure | Roped outdoor demonstration area, big friendly retriever-headed mechanical dog with four mechanical paws, three alternate dog heads on a padded bench, tents and crates |

For the Protector, technicians and later carrying/interaction are described by text; no technicians or player are permanently drawn into the background. For the dog, the handler, actor, ball and motion are narrative-only. **The stationary machine is still visible in the reuse background even when narration describes it moving.** If that discontinuity becomes distracting in playtesting, use a separate overlay or a more neutral static backdrop, rather than quietly multiplying anchors now.

## Preview and style check

- `b04_v01_1x_4x_continuity_review.png`: both scenes at true 314 × 206 (1×) and exact 1256 × 824 (4×), plus a B02 park continuity cue and two approved Chapter 2 native-size examples.
- `b04_v01_equal_4x_ch2_craft_compare.png`: each B04 scene beside selected Chapter 2 `moving_forest` or `spore_garden`, at the **same nearest-neighbor 4×** scale.
- `behind_stands_crisp_design_v01_314x206.png` and `demonstration_yard_crisp_design_v01_314x206.png`: RGB 314 × 206, 64 distinct colors, opaque, with no smoothing/dither. Corresponding `_4x.png` files are exact 4× nearest-neighbor output.
- `behind_stands_source_v01.webp` and `demonstration_yard_source_v01.webp`: retained 1547 × 1016 image-generation composition sources.

Run `python3 docs/chapter-05/art-review/B04/prepare_b04_review.py` to regenerate pixel-size candidates and sheets. The generator uses nearest-neighbor sampling from the high-resolution source, median-cut to 64 colors, with dithering disabled. This tests composition and legibility at the game's native resolution; **it is not independently hand-authored 314 × 206 pixel craft**. Final asset construction will need material-aware, native-grid pixel editing and separate approval.

SHA-256 of native design-preview PNGs:

- `behind_stands`: `0644fad2b54e9a5cbe0f0229a25eec2404ee8c62992223532759bbe673fe28c8`
- `demonstration_yard`: `0b43c28c75e11ea2d09326f99d5c2befd38ef2fb6e84704185cc4b4a368c7d0f`

Prompt themes: locked Chapter 5 expo park architecture and paths; Chapter 2 detailed retro adventure-game pixel visual language; Protector tread geometry/no legs; dog with interchangeable heads; no transient actors or lettering in the main scenes. Compositions made with built-in image generation; resolution/color reviews made with Pillow. Owner design approval and eventual game selection remain pending.
