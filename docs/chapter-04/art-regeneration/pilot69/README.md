# Pilot 69 — six native-grid contact and cluster studies (UNSELECTED)

**One grouped review; not final native-art signoff.** Pilot 68 gave six
genuinely transparent action layers registered over immutable approved empty
Chapter 4 backgrounds. This follow-up is a local **314×206 pixel-grid**
cleanup of those registered layers, not a new full-frame scene generation.

## Compare all six

- [P68 source-derived transparent actions vs P69 native-grid contact v04 at true 1×](pilot69_six_native_contacts_1x_review.png)
- [All six comparison crops at exact nearest-neighbor 4×](pilot69_six_native_contacts_exact4x_review.png)

| Conditional scene | P69 change relative to P68 | Changed pixels |
| --- | --- | ---: |
| Service Alley / sofa procession | Selected upholstery color-cluster consolidation and tiny floor contacts under movers and trolley | 675 |
| Service Alley / reversing delivery | Only native wheel/shoe contact shades. **Truck panel and hinge detail deliberately preserved**; whole-body smoothing was tested and rejected | 77 |
| Loading Lane / staircase crew | Limited clothing-cluster consolidation and ramp/foot contacts; existing staircase and signs untouched | 158 |
| Loading Dock / wedding cake trolley | Local clothing shading and foot/trolley-wheel ground contacts | 214 |
| Ballroom / organizer and florist | Limited coat/skirt cluster consolidation and contacts over the carpet | 252 |
| Upper Salvage / clipboard clerk | Limited workwear cluster consolidation and **144 pixels of original-approved rail restored in front of the clerk** | 249 |

The **six separate `*_native_contacts_v04_rgba.png` layers** remain optional
action overlays. Their associated `_1x.png` and `_exact4x.png` previews
preserve the approved architecture, signs, base object counts, palette and
camera. Both mutually exclusive Service Alley conditions remain separate.

## Rebuild and gates

From repository root:

```bash
python -B docs/chapter-04/art-regeneration/pilot69/build_native_contact_review.py
```

The script SHA-256-locks all six base plates through the Pilot 67 source
ledger. It verifies the P68 transparent layer recomposes exactly over its
base; applies local source-palette-only contact shadows; regularizes limited
interior color clusters while preserving actor alpha and small face/hand
details; restores original rail pixels only where the salvage actor would
improperly cover them; and saves exact 4× with pixel-perfect round-trip.

All six pass:

- 314×206 opaque RGB review state plus a separate binary-alpha RGBA layer;
- only approved **40-color** source palettes (64 for Ballroom);
- every pixel outside the conditional action alpha equals the approved
  background byte-for-byte;
- each change from P68 lies inside an explicit local action ROI;
- 1256×824 nearest-neighbor 4× and pixel-perfect downsample checks.

## Not yet finished

These are still source-derived foregrounds with a small native-grid finishing
pass, **not independent hand-authored production sprites**. A further artist
pass must resolve actual grip mechanics and anatomy, stair tread and rail
depth, facial detail, the sideways crate's visual joke, and 1× cluster
workmanship compared directly against selected Chapter 2 and approved
Chapter 5 artwork. The Upper Salvage rail restore improves depth but should
be judged at 1× before signoff; it is not proof of final geometry.

No selected production artwork, story JSON, manifest, registry, public
storyboard, private game, PR merge or publication was changed. PR #60 remains
draft/review-only; the separate Boiler Room/Boiler Access pair are still the
only **2/16 final environment-art signoffs**, with **0/16 replacements
integrated**.
