# Chapter 4 / Pilot 55 — Boiler Room detail-craft experiment

**UNSELECTED, review only.** Following Nate's positive reaction to Pilot 30's
quieter slate/green/brass style, this is one narrow source-edit experiment on
the already-liked **Boiler Room v02**, not a replacement of its approved story
composition and not a new canonical master.

## Locked content and approval provenance

- Pilot 30 v02 is the liked *art direction*, following rejection of Pilots 26
  and 29 as sufficient Boiler Room finishing. That feedback did not select a
  final native-grid replacement.
- Selected master SHA-256 is asserted in the build script:
  `c4441ea36243bf1b6161359b4d5d3956b70e612a293bd144f7fef107e29e121c`.
- The big foreground brass wheel/gauge, chained lavatory door, green boilers,
  railing, trench, low pipes and one right-hand engineer are unchanged in
  narrative role, overall framing and approximate size. No new sign, person,
  tool, toilet, opening or story beat is authorized.

## Target and limitations

The ImageGen edit of Pilot 30's preserved high-resolution source concentrates
on joining the chain links and padlock, tidying the engineer's hand/boots and
making the perspective lines more coherent. The door window's meshing became
**coarser and more checkerboard-like**, which may be a regression versus the
old diagnostic. Treat it as a deliberate **open craft issue**, not as an
unquestioned improvement. The v03 source remains source-derived at 1548×1016,
not a hand-pixelled 314×206 production master.

The build script nearest-samples to 314×206 opaque RGB, quantizes without
dither to 48/64 colors, and produces **exact nearest 1256×824** 4× views.
This shows real game-size legibility but does not prove native-grid authorship.

## Inspection files

- `boiler_room_detail_v03_ch2_ch5_1x_comparison.png`: selected original,
  Pilot 30, new variants, selected Chapter 2 and approved Chapter 5 B10.
- `boiler_room_detail_v03_48c_1x_exact4x_review.png`: primary evaluation,
  side by side with Pilot 30 at true 1×.
- `boiler_room_detail_v03_64c_1x_exact4x_review.png`: higher-color alternative.

Reproduce from repository root:

```sh
python docs/chapter-04/art-regeneration/pilot55/build_boiler_room_detail_review.py
```

**Recommendation:** keep Pilot 30 v02 as the current liked review baseline.
This v03 is an optional diagnostic of its chain, mesh and human figure details,
pending native-grid pixel craft and owner review. Do not infer approval of
v03 from the approval of the earlier direction.

No selected assets, story JSON, registry, portraits, Focus A, private game,
merges or publication have been modified.
