# Chapter 4 Ballroom — depth restored v05 (pilot38)

**OWNER-APPROVED REVIEW DIRECTION (2026-11-30).** Nate accepted the v05 depth-restored treatment with “better, continue.” This is a follow-up on v04, which had looked too flat. The 48/64-color files remain review variants: no final native-grid master, palette choice, canonical selection, or game integration is implied.

## What changed

The wedding entrance keeps its perspective and major staging: open teal paired doors, left piano, arched rear hall, wedding drapery and flowers, exposed ventilation, right-side utility door and rightward toilet pictogram. There are no permanent NPCs. Compared with the flatter v04 direction, the generated scene uses warmer lamp spill, richer foreground teal bevels, a dimmer rear hall, subtle shadows under the arch and piano and broad tonal breakup on floor tiles. Some light wall wear prevents a pristine look without adding heavy dithering.

The first depth-generation attempt produced a too-wide 2:1 canvas and was discarded for game use; this follow-up was explicitly reframed to the production 314:206 aspect ratio, with all doorways preserved. The final source measures 1547×1016, which is the intended ratio to within one source pixel.

## Review files

- [64-color v05 at 1× and 4×](ballroom_depth_v05_64c_1x_exact4x_review.png)
- [1× comparison with the archived v03 and approved chapter references](ballroom_depth_v05_ch2_ch5_1x_comparison.png)
- [48-color 1×](ballroom_depth_v05_48c_1x.png) / [64-color 1×](ballroom_depth_v05_64c_1x.png)

Run `python3 build_ballroom_depth_v05_review.py` to reproduce the 314×206, undithered 48/64-color palette studies and exact 1256×824 nearest-neighbor previews from `ballroom_depth_source_v05.png`.

This is generated-source-derived study art and needs native-pixel cleanup if selected; it does not change selected canonical scenes, story JSON, registry, or private game. The v05 visual direction is owner-approved; native-pixel finishing, final palette selection and production integration remain separate gates.
