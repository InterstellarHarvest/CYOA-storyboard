# Chapter 4 Loading Dock — quieter depth study and 40-color v03 approval (pilot39)

**OWNER-APPROVED REVIEW DIRECTION: v03 at 40 colors.** It is backed up for later native-grid polishing and integration; it is not yet a canonical selected scene. No selected scene, story JSON, registry, or private game file is changed.

## Palette adjustment v03 (after owner feedback)

The owner liked v02's detail but found it had too many colors. The [32/40/48/64-color native-size comparison](loading_dock_quiet_v03_palette_1x_comparison.png) and [40-color exact 4× review](loading_dock_quiet_v03_40c_1x_exact4x_review.png) preserve the underlying 314×206 geometry and pixel positions while narrowing its undithered palette. **The owner approved the 40-color option on November 30, 2026.** Run `python3 build_loading_dock_palette_v03_review.py` to reproduce it from the same source; the original 48/64 studies and 32-color diagnostic remain as archival comparisons only, not separate approvals.

## Scene and staging

This revisits pilot12 after the Ballroom v05 depth pass. It retains the intended three narrative uses of `grand_bellevue/loading_dock`:

- Receiving bay with **two distinct freight lift doors** and simple amber/red indicators.
- Left foreground **small chandelier** suspended by overhead hoist into a fabric-padded shipping crate.
- A large black grand piano on a wheeled trolley, apparently **too wide for the right service door**.
- Left corridor door and farther right exterior pedestrian gate as separate choices. The gate shows plain greenery and hotel grounds, not later park hazards.
- No permanent workers or foreman, who remain portrait/dialogue staging.

The v02 candidate adds stronger grounded shadows, muted warm light, slight wear, restrained color accents and a smaller amount of broad floor-tone variation. Clear camera perspective and a traversable aisle are preserved, with boxes kept to edges. There is no readable signage text.

## Review assets

- [True 1× comparison including old selected art, Chapter 2, approved Chapter 5 and approved Ballroom](loading_dock_quiet_v02_ch2_ch5_1x_comparison.png)
- [64-color scene at 1× and exact 4×, with prior v01](loading_dock_quiet_v02_64c_1x_exact4x_review.png)
- [48-color 1×](loading_dock_quiet_v02_48c_1x.png) / [64-color 1×](loading_dock_quiet_v02_64c_1x.png)

`python3 build_loading_dock_quiet_v02_review.py` regenerates both 314×206 palette reductions (median-cut, no dither), exact 1256×824 nearest enlargements and review boards from the preserved 1548×1016 generated source. It is **a source-derived pixel-art study, not native-grid hand-authoring**. Production selection still requires native-grid cleanup and final hit-region QA.
