# Chapter 4 / Pilot 30: Boiler Room craft rebuild

**Status: UNSELECTED full-rebuild style/construction review. Not approved for game integration.**

Nate rejected the idea that Pilot 29's restrained floor reflections brought Boiler
Room anywhere close to Chapter 5 quality. That critique is correct. The earlier
"retain and polish" recommendation for **Boiler Room** is withdrawn. Its selected
composition is authoritative; its drawing is now a **full art-quality rebuild**.
Boiler Access has not been reclassified by this decision.

## Approved content locks

- Selected original: `assets/selected/art/scenes/grand_bellevue/boiler_room.png`
  (SHA-256 `c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c`).
- Preserve framing, left brass wheel and gauge, central chained door, green
  boiler, protective barrier, low pipe ceiling, receding trench and right-side
  engineer. No new scene beats, NPCs, props, readable signs or gameplay state.
- Benchmarks: selected Chapter 2 `lower_irrigation.png` and owner-approved
  Chapter 5 B10 service-depot art at native 314×206.

## What changed

- Redrew noisy small machinery and wall fragments into broader groups of
  steel, desaturated brass and green. Rebalanced large planes toward muted
  slate/green rather than uniform bright gold.
- Rebuilt the front wheel with fewer readable spokes, pressure gauge with a
  simpler hand, boiler as larger rounded masses, boiler barrier with sparse
  vertical bars, and floor with only broad muted reflection shapes.
- Removed invented additions from the first generated attempt (a cloth,
  numbered boiler, and arched rear windows). That first attempt is not included
  as a candidate. The source **v02** is the corrected edit.
- Native reviews are 314×206 opaque RGB; proxies have 48 or 64 colors, no
  dithering or blur, and exact nearest-neighbor 4× enlargements. 48 colors is
  the more restrained candidate to review first.

## Honest limits

This is a **generated source-derived mockup**, not finished independent
native-grid pixel art. The 4× zoom still shows uneven chain, fence and door
grille pixel groupings. Surface and actor reconstruction also needs scrutiny
against the selected reference. The source scene contains a number of details
that are intentionally simplified, but the resulting stylistic judgment is
**not yet owner-approved** and must not be treated as a final selection.

## Review files

1. `boiler_room_rebuild_v02_ch2_ch5_1x_comparison.png` — selected old scene,
   two reduced-density candidates, and Ch2/Ch5 references at actual game size.
2. `boiler_room_rebuild_v02_48c_1x_exact4x_review.png` — preferred 48c concept,
   4× pixel inspection with old/new 1× insets.
3. `boiler_room_rebuild_v02_64c_1x_exact4x_review.png` — 64c alternate.

Rebuild deterministic proxies with:

```bash
python docs/chapter-04/art-regeneration/pilot30/build_boiler_room_rebuild_review.py
```

No original selected art, NPC registration, script, asset manifest or game
logic was changed. Do not copy these files into `assets/selected` without
Nate reviewing the finished native-grid version.
