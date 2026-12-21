# E05b — Monorail visual-system progression

Review only, pending visual approval. Twenty-eight native main-scene candidates (four destinations × seven state variants), plus one city-only transient collapse-line QA proof, not a binding candidate.

## Review sheets
- [City](E05_city_display_states_review_1x.png)
- [Residential](E05_residential_display_states_review_1x.png)
- [Transportation Exchange](E05_exchange_display_states_review_1x.png)
- [Riverside](E05_riverside_display_states_review_1x.png)
- [Primary aperture close comparison](E05_display_apertures_review_2x.png)

Each comparison includes the clean reference and seven new states. Individual native 314×206 and exact nearest-neighbor 4×1256×824 PNGs are beside these sheets. No new ImageGen background: original E05a source/media/masks are preserved.

| State | Visible design |
|---|---|
| scanlines | Four restrained horizontal lines, seven small birds entirely within actual sky pixels, one with shortened wing. Static single representative formation; replay is narrative, not an implemented animation. |
| rolling | Inverted image with vertical wrap, black rolling band and a few hard scanlines. One representative phase, not motion. |
| dark | Blank powered glass, two subtle cabin-light reflection shapes; no landscape or player likeness. |
| washed | Six low-contrast gray-green steps, faint scenery only on affected pane. |
| stable | Stable color picture with legible native PLAY / PROGRAM 04 OSD at reveal. |
| stable_washed | Same stable OSD on the gray picture if hold passed after contrast adjustment. |
| disabled | Dead dark pane, no scenery, reflection silhouette, OSD or collapse line. |

All rendered states preserve 60,032 native pixels outside the single 4,652-pixel left aperture; right pane and its scenery identical for each corresponding clean destination. Palette 97–105 colors. No dither, blur, generated full-scene replacements, global desaturation, or changed seating/door/floor/rack/speaker. No explicit protagonist reflection; source narrative still describes it.

## Timing and context

Read exact compact nodes from approved narrative. Scanlines belong to ch7_mono_scenery; rolling belongs to ch7_mono_glitch, both initially visible. Primary/left choice is a production convention (narrative says this side/opposite side but not left/right). Opposite pane appears normal; backward motion of people/cars/animals and repeat birds are not claimed as animation. The stable/disabled outcomes lead straight to ch7_mono_hazard through folded result; no unvalidated forced artwork change over another scene. Brightness or brightness_gray sets display dark; contrast sets washed. Vertical hold pass sets stable and playback knowledge; fail sets disabled. Post-attendant text confirms scenery shortage on one side only. The stable_washed branch is stable after the explicit contrast history, not a new flag or state. The player adjusts brightness only from visible/washed, then primary image disappears.

Playback OSD belongs to the reveal moment; do not assume persistent OSD in hazard/panel/arrival. For a continued stable display without OSD, exact E05a clean destination (or washed state after contrast) is available. Validate folded-result cue timing/reset/save/replay before selecting reveal variants. City collapse-line QA proof is one representative moment before disable; intrinsic left-only graphic can be combined with any destination if a result-scoped cue later becomes supported. Never use it as settled disabled art. No runtime timing or canonical artwork binding in this batch.

Next: E05c physical floor-panel state overlays plus platform/arrival continuity, compose independently from screen flags. Then E06 physical close-up (controls), E07 pressure hazards and subsequent register tasks. E04 approval preserved, E05a not yet approved.
