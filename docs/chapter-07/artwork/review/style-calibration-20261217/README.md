# Chapter 7 — style calibration after C03/C04 review

**Owner feedback:** “things are starting to get blurry from too much detail and wide palettes”.

**Review-only style calibration; none of the approved A, B1, B2, C1 or C2 imagery has been changed.** C03/C04 v01 are held for style revision and C05 is paused. The pilots do not replace scene selections.

[Before / after comparison (2×)](C03_style_comparison_2x.png)

| Pilot | Native | Exact 4× |
|---|---|---|
| Balanced cabin reveal | [314×206](C03_wide_balanced_314x206.png) | [4×](C03_wide_balanced_4x.png) |
| Balanced underseat mechanism | [314×206](C03e_underseat_balanced_314x206.png) | [4×](C03e_underseat_balanced_4x.png) |

### Native color audit

| Sample | Distinct RGB colors |
|---|---:|
| Ch2 formal entrance | 61 |
| Ch5 demonstration yard | 40 |
| Ch6 cafeteria | 80 |
| Ch7 A01 exterior | 64 |
| Ch7 A02 concourse | 68 |
| Ch7 B01 promenade | 38,042 |
| Ch7 B03 leisurely sidewalk | 35,078 |
| Ch7 B06 executive sidewalk | 33,890 |
| Ch7 B09 automobile approach | 41,739 |
| Ch7 B10 lost property | 32,769 |
| Ch7 C01 automobile | 38,274 |
| Ch7 C02 stationary cabin | 32,511 |
| C03 v01 toilet reveal | 34,515 |
| C03e v01 underseat | 30,484 |
| C03a v01 availability | 34,523 |
| C03b v01 rising water | 34,518 |
| C03c v01 manual selector | 34,517 |
| C03d v01 purge selector | 34,508 |
| C04a v01 sanitation | 35,071 |
| C04b v01 purge warning | 34,691 |
| C04c v01 obstruction | 34,809 |
| C03 calibration | 96 |
| C03e calibration | 94 |

These are measured unique RGB values, not a mandatory palette cap. The previous C1/C2 base and B1/B2 approved examples are affected by the drift, so only patching C03/C04 fixture pixels cannot remove the wider cabin blur. Do not alter approved bytes without owner approval.

### Calibration method

Built-in ImageGen generation/editing with actual earlier chapter references, a first simplified test and a second balanced redrawing pass (maintain material character and meaningful details), followed by native nearest-neighbor sampling and a common calibrated 96-color representative palette with high-chroma signal accents. No dithering or interpolated preview. Prior native panel glyphs and three-position slot marks were reused for continuity. The result is deliberately less detailed but avoids the excessively flat initial pilot. These are full-scene **style comparison candidates**, with the wide calibration slightly redrawn rather than an exact C02 delta. They must not be mixed into existing approved cabin states.

### Proposed production gate

- Confirm at native 314×206 before evaluating 4×. Avoid smooth gradients, tiny detail and resampled photographic appearance; use connected clusters with discrete, readable material ramps.
- Check unique-color count at review. Earlier chapters and Batch A are practical benchmarks; extreme RGB counts require a style revision. Do not force everything to an arbitrary 64-color cap or wash out accent colors.
- Consistent style must be enforced across master and all variants. If the balanced calibration is accepted, review a coordinated C1/C2 cabin master and states correction before re-deriving C03/C04. Audit previously approved B1/B2 separately, retaining all exact source bytes unless owner authorizes revision.
- Do not start C05 until style direction is settled.

[Detailed audit and QA receipt](STYLE_CALIBRATION_RECEIPT.json) · [Shared trial palette](shared_palette.json).
