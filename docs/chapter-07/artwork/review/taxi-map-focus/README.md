# Chapter 7 — taxi service-map Focus

**Two candidates pending Nate's visual approval.** Independent564×278 camera; exact2× and4× previews. [Both states](F03_taxi_map_states_review_1x.png) · [Receipt](CH7_TAXI_MAP_FOCUS_RECEIPT.json).

| State | Native | Exact2× | Exact4× |
|---|---|---|---|
| Authorized / released | [F03a](F03a_taxi_map_authorized_v01_564x278.png) | [2×](F03a_taxi_map_authorized_v01_2x.png) | [4×](F03a_taxi_map_authorized_v01_4x.png) |
| Expanded, button held only | [F03b](F03b_taxi_map_expanded_held_v01_564x278.png) | [2×](F03b_taxi_map_expanded_held_v01_2x.png) | [4×](F03b_taxi_map_expanded_held_v01_4x.png) |

The green region ends abruptly just before the home symbol. Numerous connected streets continue beyond it. The Municipal Transportation Exchange illustration and small public-restroom pictogram are inside authorized coverage. The yellow region covers nearly the whole city and includes home, only while the service-area button is held. Native lettering reads EXPANDED SERVICE AREA — COMING SOON! The baseline returns exactly on release.

The cabinet is a new built-in ImageGen illustration based on the taxi stand's cream/teal/chrome materials, not a crop of D01. The map diagram and typography are authored at native resolution for exact coverage relationships. Material ramps and restrained pixel clusters keep the Focus legible. No blur, dither or interpolated exports.

## Continuity and binding limits

All street lines, house/Exchange/restroom symbols, cabinet, header and button pixels are identical across states. The delta is confined to the map and status strip; release is proven byte-identical to F03a. Source, full prompt, script, font and masks are preserved.

The expanded state is **cue-review only**. The narrative folds press, yellow illumination and release into one outcome. Verify actual intra-node display support before binding; never select yellow by `ch7_taxi_map_button_seen` or persist it for the full node. No new flags or narrative changes. D01's wide-scene expanded variant remains planned until visible need/cue support is established. The existing565×451 placeholder is unchanged; later binding must use verified564×278 Focus policy.

D03 lighter-detail v02 and prior candidates remain pending; “cont” is not approval. No canonical selection, runtime, activation, main merge or deployment changes.

[Build and assertions](build_review.py) · [Prompts](PROMPTS.md) · [Continuation checkpoint](CONTINUATION_CHECKPOINT.md).
