# E05d — Platform departure and common arrival playback

Seven review-only native main scene candidates, each preserving the same E05 cabin. The passenger door is the original single door; the booth and staircase are visible through it when open. The simulated windows show an anonymous terminal at arrival, not the actual station.

| State | Native | Game scale |
|---|---|---|
| Original platform, closed | [314×206](E05p_platform_predeparture_closed_v01_314x206.png) | [4×](E05p_platform_predeparture_closed_v01_4x.png) |
| Boarding, open door | [314×206](E05q_platform_boarding_open_v01_314x206.png) | [4×](E05q_platform_boarding_open_v01_4x.png) |
| Common arrival playback, closed | [314×206](E05r_arrival_playback_closed_v01_314x206.png) | [4×](E05r_arrival_playback_closed_v01_4x.png) |
| Arrival, real open doorway, visible display | [314×206](E05s_arrival_open_visible_v01_314x206.png) | [4×](E05s_arrival_open_visible_v01_4x.png) |
| Arrival, washed left display | [314×206](E05t_arrival_open_washed_v01_314x206.png) | [4×](E05t_arrival_open_washed_v01_4x.png) |
| Arrival, dark left display | [314×206](E05u_arrival_open_dark_v01_314x206.png) | [4×](E05u_arrival_open_dark_v01_4x.png) |
| Arrival, disabled left display | [314×206](E05v_arrival_open_disabled_v01_314x206.png) | [4×](E05v_arrival_open_disabled_v01_4x.png) |

[Native comparison sheet](E05_platform_arrival_review_1x.png) · [Door detail 4×](E05_door_open_detail_4x.png) · [Disabled display + detached panel proof 4×](qa/E05_arrival_disabled_detached_PROOF_4x.png) · [QA receipt](CH7_E05_PLATFORM_ARRIVAL_RECEIPT.json)

## Continuity and timing

The departure views use the original exhibition hall/globe and cream station platform/teal handrail/round ticket booth. Boarding door and arrival door reuse the exact same native aperture insert. Arrival playback uses a generic anonymous elevated terminal common to all destinations, based on E11's fifth tape machine, ARRIVAL — ALL DESTINATIONS. The actual recognizable station is revealed through the door at ch7_mono_arrival text[4], not by suddenly restoring the window screens. The exact viewing angles and the generic terminal scenery are artwork interpretations rather than narrative specifications.

The departure/boarding proofs have an intact plate; the arrival proofs use the loose normal-pressure panel. Increased/decreased pressure retain the hanging/detached compositions respectively; prior dark/disabled left display remains identical to the corresponding E05b glass, and washed remains gray. Continuing stable uses visible or washed media without the momentary OSD. One underlying common arrival tape pair; no destination-specific station alternative.

## Technical proof

Two source ImageGen PNGs, [prompts](PROMPTS.md), five native media inserts, eight independent full-canvas binary-alpha overlays (zero hidden RGB), native builder, masks and hashes. Native RGB 314×206; exact nearest-neighbor 1256×824 previews; 96–101 colors. Window region 9,151 pixels, door aperture 2,118 pixels, panel region 1,336 pixels; all disjoint. Door frame, release, benches, rack, speaker, ceiling and other shell pixels preserved exactly. All 96 arrival combinations (four prior destination masters × four persistent display states × three physical panel states × two door poses) checked offline; byte-identical arrival for each matching state across all four destinations (24 unique configurations). No runtime compositor, cue timing, selector, or canonical binding implemented. All candidates pending explicit visual approval; no narrative edit, gameplay activation, merge or deployment.
