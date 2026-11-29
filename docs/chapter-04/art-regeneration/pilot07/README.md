# Chapter 4 Restroom v05 — contained and active-leak conditional preview

**DRAFT DESIGN PROXIES ONLY. NO CANONICAL ART REPLACEMENT.**

After the owner accepted the empty Restroom's geometry and requested less saturation, pilot06 locked the **314×206, 40-color muted v04 backdrop**. This pass tests two B2-18 incident states by registering a distinct two-worker action element and a distinct leak-water element against that *unchanged* background.

## Review

1. [Full 1× state comparison: accepted dry room, original B2-18 conditions and new aligned versions](restroom_v05_conditional_1x_comparison.png)
2. [Active leak at true 1× plus full exact 4× inspection](restroom_active_leak_v05_1x_4x_review.png)
3. [Temporarily contained leak at true 1× plus full exact 4× inspection](restroom_contained_workers_v05_1x_4x_review.png)
4. [The new conditional results at native 1× beside selected Chapter 2, owner-approved Chapter 5 B10 and newly owner-approved B11](restroom_v05_ch2_ch5_b10_b11_native_style_board.png)

Independent image assets are [active](restroom_active_leak_v05_1x.png), [contained](restroom_contained_workers_v05_1x.png), [worker RGBA layer](restroom_workers_registered_overlay_v05_1x.png) and [water RGBA layer](restroom_leak_registered_overlay_v05_1x.png); full exact-4× versions accompany each opaque result.

## State separation and technical checks

| Part | What changes | What stays fixed |
| --- | --- | --- |
| Reusable empty restroom | Nothing in v05 | Every pixel of muted v04 314×206 RGB scene; no workers, water or temporary story effects baked in |
| Contained/valve-braced | Same two registered workers, no active water spray | Empty room composition and 40-color room palette |
| Active leak | Same two workers plus a small distinct water-jet layer | Identical base and character coordinates |
| Flood onset and stall lift | **Not yet rebuilt** | Existing selected B2-18 references remain untouched |

- Both new scenes have at most **64 unique RGB colors** (contained 55, active 57), with no dithering in the registration step.
- Workers and leak come from independent transparent ImageGen source passes, cropped, scaled to the narrative doorway proportions, binary-alpha masked and placed in explicit scene coordinates. The water pass had its broad generated glow mechanically thresholded out for a hard-edged sprite.
- `restroom_leak_transparent_imagegen_source_v05.png` is the **rejected too-faint first water trial**; `restroom_leak_stronger_transparent_imagegen_source_v05b.png` is the active source. Neither PNG is a canonical production asset.
- Worker mask footprint: x=55–128 and y=121–176 at 1×. Leak footprint: nominal x=101–135 and y=104–138. These are source-derived scale/registration *proxies*, not manually authored native pixels.
- Every unmasked background RGB pixel is **byte-identical** to accepted muted v04. Exact 4× previews are nearest-neighbor duplicates of the 1× samples; they do not prove independently crafted source pixels.
- The stream must later be redrawn to read more naturally as emerging from the third basin's valve/pipe rather than simply appearing beside the helper. The generated cutout's clustered edge shapes and small human-feature pixels also require deliberate native-grid hand polish.
- `python3 build_restroom_conditional_review.py` rebuilds and checks both results from included source PNGs. Existing approved images and canonical art stay unchanged.

## Chapter 2 + concurrent Chapter 5 reference policy

Selected Chapter 2 `biology_park/conveniences_bureau.png` remains the sharp, restrained room benchmark. This pass is also evaluated against Chapter 5's **owner-approved B10 main-scene design** pinned in [pilot05](../pilot05/README.md). While this pass was being prepared, Chapter 5 advanced to **owner-approved B11 fence/foam aftermath vignettes** on [review PR #62](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/62), useful for 1× clarity, the chosen low-saturation palette and exact integer-scale pixel display. B11 reference copies here are pinned to PR #62 head `4d35e567d84e32a2c9e9de79e158f393dcedfafd`, with SHA-256 `52457110642418bc59a0e2bf64be80c25bc5e6724e82252c625745dfe684182d` (fence) and `d999a55afa2c1a7400912616f2e5cf24e5cba141670142408aeea099bf4f0f29` (foam). B12 and B13 are contemporary *review drafts*, not owner-approved baselines. Chapter 5 will continue to be rechecked before new Chapter 4 art batches; Ch2 and owner-approved Ch5 are equally meaningful art-direction references, while serving distinct scene and fatality forms.

## Next

Rebuild B2-18 **flood onset** (including the overturned towel basket/character beat) and **stall-lifting** as two further state-specific assemblies on the same muted v04 room. Crane/stall removal requires a separate visual read and may demand a deliberate background occlusion/state plate; do not call a floating object a simple sprite if it would leave the old stall behind. Preserve the selected originals until the whole state family passes 1×/4×, native-pixel craftsmanship, scale, narrative and owner selection gates. No merge, story/registry changes, or private game update is authorized by this pilot.
