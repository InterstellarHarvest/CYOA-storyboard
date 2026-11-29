# CH05 B00 — approved "DON'T WHIZ ON THE ELECTRIC FENCE!"

**Review-only evidence.** Owner approved the exact visual on 2026-11-28. This
branch does not merge or integrate anything and does not edit the canonical art
registry. Target record: `deathScreens:security_park/dont_whiz`, fatal node
`ch5_open_fatal_well_grounded`.

![Approved B00 art, exact 4× nearest-neighbor](dont_whiz_4x_nearest.png)

## Approval and technical verification

- Native PNG: [dont_whiz_approved_314x206_RGB.png](dont_whiz_approved_314x206_RGB.png)
- Review display: [dont_whiz_4x_nearest.png](dont_whiz_4x_nearest.png)
- Native image: **314×206 opaque RGB**, no alpha.
- Review enlargement: **1256×824**, byte-equal to a 4× nearest-neighbor
  enlargement of the native image.
- SHA-256 (native): `524c82ebe97e9400481c1243fd710aa9d2d05242ba14220953d97f15da10f60e`.
- Visual change on format correction: **zero**. The approved 314×206 RGBA
  image had alpha=255 everywhere; conversion to RGB retained every RGB pixel.
- Design locks: physical freestanding vintage game box; no external hands,
  protagonist seen from behind; dominant exact title **DON'T WHIZ ON THE
  ELECTRIC FENCE!**; electrified flowering hedge, Expo Park sign; no anatomy,
  face, urine or gore; tiny packaging copy removed.

## Production provenance and exception

The exact image approved by Nate was source-derived: a detailed AI-created
illustration was reduced to 314×206 for a visual-size check, then the owner
chose to preserve those exact visible pixels. It has 28,279 unique colors.
**Do not describe it as independently authored native-grid pixel art.** This
is an owner-approved visual exception to the general native-grid craftsmanship
process in docs/129. The format correction only removed the unused alpha
channel; it did not alter image content.

Next registrar step (not performed in this PR): after checking the selected
image and provenance, use `tools/sync/register-art.mjs` with
`deathScreens:security_park/dont_whiz` and the committed source file, using
the complete source commit SHA. That step must be separately reviewed,
followed by `check-canon`. Do not set gameplay `assetPath`, clear
`notForGameplay`, modify the private game, or mark integrated here.
