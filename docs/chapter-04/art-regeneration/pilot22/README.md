# Chapter 4 / Pilot 22: Service Stairs into Loading Dock

**UNSELECTED single-node composition proposal.** Original selected main-scene
PNG, chapter story and game are untouched.

## Why a stronger re-composition was warranted

The audit identified dissolving tiny people, mixed rail/detail scale and a
scene whose action was difficult to read at native 314×206. The single
`hotel_maintenance_dock_exit` story node says:

- The player descends a rattling **iron stair** through a swinging door.
- At the bottom is the **hotel loading dock**, crowded with crates, furniture
  and a **grand piano**.
- An elaborate **wedding cake on a trolley** is being wheeled dangerously
  close to the freight elevator.
- A foreman spots the player and **points toward moving equipment**.

The original image has a stair railing but depicts indistinct small figures
and a wedding gown-like shape in the corridor; the cake, piano and freight
lift geography do not reliably read. Because this scene is used for only one
story node, a stable foreground-action composition is permissible here.

## v01 study

The new v01 foregrounds an iron staircase and the open green swinging service
door. Beyond it, the dock's two green freight lifts, rolling black grand
piano and sensible three-tier wedding cake cart form separate, readable masses.
Only **one** foreman is pictured at the right-hand door jamb, at a larger,
more plausible scale than the selected original. The cake is smaller than a
person and set near, not inside, the freight-lift threshold.

Chapter 4 Loading Dock pilot12 supplied architectural continuity; selected
Chapter 2 selected scenes supplied native-pixel craft guidance; approved
Chapter 5 B10 supplied a recent low-dither comparison. The scene remains
industrial retro-futurist hotel service space, not a polished ballroom.

## Files and repeatable checks

- `service_stairs_v01_1x_ch2_ch5_comparison.png`: old, 48/64-color new,
  adjacent Loading Dock v01, Chapter 2 and Chapter 5 at exact native size.
- `service_stairs_v01_64c_1x_4x_review.png`: recommended 314×206 1×
  candidate displayed again at 1256×824 nearest-neighbor 4×.
- `service_stairs_v01_48c_1x.png`, `service_stairs_v01_64c_1x.png` and
  exact-4× companions: two no-dither palette reductions for inspection.
- `service_stairs_imagegen_source_v01.png`: retained generated composition
  source. This is NOT a native-painted master.
- `build_service_stairs_review.py`: deterministic sampling, no-dither
  median-cut, RGB/mode/color count/4× assertions, and sheet reproduction.

Run from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot22/build_service_stairs_review.py
```

## Unfinished review/production gates

The generated v01 sampled into 314×206 pixel format is a **source-derived
proxy**, not independently constructed native-grid pixel art. Before final
selection, hand-build the stair and rail clusters and refine the foreman's
pointing gesture, cake wheels, piano/hazard geometry, useful material details,
and true 1× foreground/far-depth silhouettes. The swing-door/dock view must
match the separate Loading Dock scene. Do not show the protagonist's face.

Owner approval, native-pixel finishing, final hashes, and explicit registration
and integration authorization remain separate. No selected files are changed.
