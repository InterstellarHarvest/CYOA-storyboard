# Pilot 44 — Service Alley sign legibility cleanup (v05)

**Owner-approved 2026-11-30**, preserved on the Chapter 4 art-regeneration review branch. This is a targeted revision of Pilot 43's pneumatic-tube scene; all other scene art stays unchanged. Canonical selected artwork and game integration remain separate.

The prior manual sign replaced the wall's actual plaque with a big, camera-facing panel, then warped each 3×5 glyph into the same quadrilateral. At native resolution that destroyed several of the letter strokes, and the sign overlapped the door surround.

This version retains the **original inset brass-framed plaque** generated with the hotel wall, and paints only its native-pixel content:

- `STAFF` / `AND` / `VISITORS`, centered as three clean 3×5 bitmap lines.
- Proportional width (narrow `I` glyph) keeps the 27-pixel `VISITORS` line on the 30-pixel wall sign without merging adjacent letters.
- No warped text, large pasted panel, extra pictograms, or texture.
- Pneumatic tube with one capsule and glass inspection sleeve stays exactly as in v04.
- 40 and 48 undithered colors; native 314×206 and exact nearest 4× 1256×824.

Review `service_alley_pneumatic_v05_40c_1x_exact4x_review.png` and `service_alley_pneumatic_v05_1x_comparison.png`. The recommended candidate is `service_alley_pneumatic_v05_40c_sign_1x.png`.

Rebuild: `python docs/chapter-04/art-regeneration/pilot44/build_service_alley_v05_sign_review.py`. The copied 1547×1016 source comes from Pilot 43 so the review candidate is self-contained.

No selected art, story, storyboard registry, or game files were edited. This approval authorizes review-branch storage, not canonical integration.
