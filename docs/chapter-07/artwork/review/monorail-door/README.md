# E09 — Emergency passenger door

Same sole passenger door as E05; new camera only to make the recessed covered red emergency release and warning readable. Closed and ajar artwork state, not separate scene identities.

| State | Native | Game-scale |
|---|---|---|
| Closed / cover down | [314×206](E09a_door_closed_v01_314x206.png) | [4×](E09a_door_closed_v01_4x.png) |
| Ajar / cover open / handle pulled | [314×206](E09b_door_ajar_v01_314x206.png) | [4×](E09b_door_ajar_v01_4x.png) |

[Comparison](E09_door_review_1x.png) · [QA receipt](CH7_E09_DOOR_RECEIPT.json)

The gap reveals only the narrow walkway, railing and close concrete wall. No additional service door, tracks, open air, or early chamber reveal. E05's highlighted cream sliding leaf stays recognizable. Native labels read EMERGENCY EXIT RELEASE and DO NOT OPERATE WHILE IN MOTION. The close-in plaque size and exact opening width are artistic interpretations; not an alteration of text or mechanics.

Both are 314×206 opaque RGB, exact NN4×, 68 and 82 colors respectively. 21,740-pixel allowed mask across the door interior and release; 42,944 pixels outside it are byte-identical in both states. Binary-alpha overlay preserves exact composite. Fixed outer frame, walls, floor, bench and signage. Source edits not imported outside masks.

Closed at ch7_mono_emergency, ajar at ch7_mono_door after release; no independent boathook, walkway-known, request-off, refusal or attempted escape scenes. Successful exit goes to E10; close/fail return to E05 arrival. No CRT reset; no new narrative/selection/runtime bindings. Pending owner visual review.
