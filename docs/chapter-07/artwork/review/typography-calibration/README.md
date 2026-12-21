# Native typography correction — regular I/T stems

Nate identified inconsistent letter weight. The legacy 4×7 I and T used two-pixel stems; the rest of the condensed font is mostly one-pixel line weight. The corrected glyphs retain the original four-pixel cell and letter positions but use three-pixel caps and a single-pixel centered stem. The 4×9 derivative inherits the correction. E11's current proportional lettering already uses one-pixel stems and is unchanged.

[Actual before/after sign crops at 4×](CH7_typography_before_after_4x.png) · [Corrected reusable font](font4x7_regular.json) · [Revision receipt](CH7_TYPOGRAPHY_REVISION_RECEIPT.json)

- E01 station title v03: 21 pixels.
- E06 nine trim views v02: 28 pixels per frame. Existing screen overlays unchanged, revised shell reconstructs all nine candidate views and ten historical result proofs exactly apart from the I/T pixels.
- E09 two door views v02: 28 pixels each; original door/release overlay still composes exactly.
- E12 receiving title v02: 36 pixels.

No other pixels or palettes changed. Original pending art and approved assets remain preserved; only latest pending review references were updated. All 13 new native frames have exact 4× previews. No narrative, activation, merge, or deploy. Current E source audit repeated separately.

## Standing rule for new signs

Use visually uniform **one-native-pixel strokes** at the condensed 3–5 pixel letter sizes. Avoid double-wide vertical strokes for I and T. For even-width character cells, use an appropriately narrow proportional cap with a trailing margin rather than thickening the central stem. Keep lettering in native pixels and enforce actual legibility at display scale. Use the corrected reusable 4×7 font and derive larger-height caps consistently. Do not retrospectively alter approved art without review.
