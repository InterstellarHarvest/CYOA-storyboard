# Chapter 4 / Pilot 28: Service Passage material restraint v03

**UNSELECTED native-grid texture-cleanup candidate.** This is not a new
composition. It only addresses Nate's feedback that the approved-direction
service scenes are still too detailed relative to Chapters 2 and 5.

Input backdrop: `../pilot24/service_passage_native_empty_v01_1x.png`.
Input action: `../pilot25/porter_chair_approved_scale_native_detail_v02_rgba.png`.
The accepted empty/action room layout, porter and chair silhouettes and
relative person-to-STAFF-door scale remain untouched.

## What changes at real 1×

- **696 pixels:** remove excessive fragmented warm floor reflections from
  selected distant floor material, retaining the floor joints and yellow
  route line. This makes the corridor less polished and visually fussy.
- **58 pixels:** blend only tiny isolated rust flecks into their existing
  surrounding plaster shade; broad hotel wear remains, so the room does not
  become pristine.
- **212 pixels:** merge close-valued steel-pipe shading specks into connected
  clusters, excluding brass hardware, hard outlines and fixtures.
- **Total 966 changed pixels**, all colors taken from the previously
  established empty image's exact 49-color RGB palette. No global palette
  transform, new scene objects, image generation, dithering or interpolation.

## Exact conditional registration

- Empty background is still 314×206 opaque RGB; conditional action is
  composed from the *same* new empty background.
- Porter/chair RGBA bytes and its binary 0/255 alpha are unchanged from
  the prior approved-scale detail pass. The foreground mask retains its
  `(54,84,131,160)` bounding box.
- For every alpha-zero pixel, empty and action image bytes are asserted
  identical. The actor never appears in the 15-node reusable empty state.
- Exact nearest 4× files are 1256×824 with a read-back equality check.

## Review

- `service_passage_material_restraint_v03_ch2_ch5_1x_comparison.png` —
  old/new empty and action pairs plus Chapter 2 and approved Chapter 5.
- `service_passage_material_restraint_v03_1x_exact4x_review.png` —
  true 1× comparison with a large exact 4× pixel inspection.
- `service_passage_empty_material_restraint_v03_1x.png` and
  `service_passage_action_material_restraint_v03_1x.png` — native images.

Reproduce with Pillow from repository root:

```bash
python docs/chapter-04/art-regeneration/pilot28/build_passage_material_restraint.py
```

This is a conservative material-reduction step, **not** evidence that the
entire Service Passage is now a fully independent pixel-art master. The
underlying architectural source is still source-derived. Further native
craft and final visual approval remain open. No canonical art, selected
images, story, registry, game, merge or publication changes were made.
