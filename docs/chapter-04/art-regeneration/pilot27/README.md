# Chapter 4 / Pilot 27: service-area detail-density audit

**Read-only comparison, not a new art concept or selection.** This checkpoint
responds to Nate's observation that the service environments are also too
busy against Chapter 2 and approved Chapter 5. It uses **only images already
in the review branch or selected asset tree**; it does not generate, redraw,
filter, palette-convert or register art.

## Review

- `service_density_ch2_ch5_all_main_1x_review.png` — ten existing 314×206
  views: selected Chapter 2, approved Chapter 5 B10, Service Passage empty
  and conditional action, Maintenance, Service Stairs and Loading Dock
  concept proxies, plus original selected service scenes.
- `service_passage_density_hold_1x_exact4x.png` — existing approved-layout
  Service Passage action shown at actual 1× and exact 4× nearest-neighbor,
  with selected Chapter 2 irrigation at 1×. No pixels are altered.

The version labels distinguish **owner-selected sources** from **UNSELECTED
new composition concepts**. Their presence on the comparison board is not
an endorsement or a substitute for image approval.

## Findings and priority

1. **Service Passage — definite density cleanup.** Its composition and
   porter scale were accepted earlier, but repeated pipe clamps, wall chips,
   door rivets and fragmented gold floor reflections read busier than the
   cleaner Chapter 2/5 service spaces. Focus on *material texture*, not room
   layout, doorway positions, porter size or chair silhouette.
2. **Maintenance — next density review.** The proposed reusable empty-room
   direction corrects the source's permanently crouched worker. However
   equipment dial marks, parallel pipes, far stair edges and long floor
   glints need careful material simplification at native 1×. Its new concept
   is still UNSELECTED: do not silently treat it as approved.
3. **Service Stairs — watch.** The rail perspective, foreman scale, cake
   cart/piano and dual freight-lift staging are story-critical. Trim small
   ceiling/railing/wall sparkles only after scene geometry is explicitly
   approved. Proposed concept remains UNSELECTED.
4. **Loading Dock — lower immediate priority.** The newer 48/64-color
   concept has broader, less noisy material shapes than the old selected
   image. It remains UNSELECTED; no new approval is inferred.

Colors alone do not measure visual density. Chapter 2 has detailed leaves,
mechanical contours and signs, but its shapes are organized into readable
clusters. We therefore prioritize connected shapes and material hierarchy,
not blind global filtering or aggressive palette reduction. The unsuccessful
automatic Boiler density trials were quarantined outside the review branch,
not promoted.

Rebuild diagnostics only with Pillow:

```bash
python docs/chapter-04/art-regeneration/pilot27/build_service_density_audit.py
```

No canonical asset, selected image, story, registry, game or publication was
changed. The unapproved saturated Restroom experiment is excluded.
