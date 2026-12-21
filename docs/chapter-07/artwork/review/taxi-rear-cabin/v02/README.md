# D03 v02 — lighter detail

Owner feedback: “maybe a little too pixelated detail?” Five revised candidates and one composition-QA frame remain pending visual approval. All v01 files are preserved.

The built-in ImageGen edited the existing master and the three localized state sources to reduce isolated bright/dark texture marks. Seats, roof, road and foliage have calmer, larger shade clusters. There is no blur, dithering or median filter. Native sampling is314×206; all exact4× previews are1256×824. A112-color master palette supplies every state, retaining material ramps. This is a detail revision of the same rear-bench camera, with minor within-camera rendering differences from v01; v01/v02 are separate families and must not be mixed.

[Before/after, native](D03_detail_comparison_1x.png) · [Before/after, exact2×](D03_detail_comparison_2x.png) · [Key states, native](D03_key_states_review_1x.png) · [Key states, exact2×](D03_key_states_review_2x.png) · [All six states](D03_all_states_review_1x.png) · [Receipt](CH7_D03_REAR_CABIN_RECEIPT.json)

| Frame | Use | Native | Exact4× |
|---|---|---|---|
| D03a | Road, head forward | [D03a_taxi_head_forward_v02_314x206.png](D03a_taxi_head_forward_v02_314x206.png) | [4×](D03a_taxi_head_forward_v02_4x.png) |
| D03b | Road, head rearward | [D03b_taxi_head_rearward_v02_314x206.png](D03b_taxi_head_rearward_v02_314x206.png) | [4×](D03b_taxi_head_rearward_v02_4x.png) |
| D03c | Repeating landmarks, head forward | [D03c_loop_landmarks_forward_v02_314x206.png](D03c_loop_landmarks_forward_v02_314x206.png) | [4×](D03c_loop_landmarks_forward_v02_4x.png) |
| D03d | QA: landmarks + head rearward (QA only) | [D03d_loop_landmarks_rearward_QA_v02_314x206.png](D03d_loop_landmarks_rearward_QA_v02_314x206.png) | [4×](D03d_loop_landmarks_rearward_QA_v02_4x.png) |
| D03e | Stopped, door open, head forward | [D03e_arrival_door_open_forward_v02_314x206.png](D03e_arrival_door_open_forward_v02_314x206.png) | [4×](D03e_arrival_door_open_forward_v02_4x.png) |
| D03f | Stopped, door open, head rearward | [D03f_arrival_door_open_rearward_v02_314x206.png](D03f_arrival_door_open_rearward_v02_314x206.png) | [4×](D03f_arrival_door_open_rearward_v02_4x.png) |

Four pairwise-disjoint native masks isolate head, windshield, meter lever and extreme rear-right door. The same master supplies every other pixel. Both hands, torso, front seats, front-right closed door, mirror, meter housing and directory drum are invariant. Patch order commutes. D remains QA only. Arrival opens only rear door; head turns mechanically without moving body. Fountain frame is reused for every circuit. Route-specific arrival reconciliation remains future binding work.

[Build and assertions](build_review.py) · [Prompts](PROMPTS.md) · [Checkpoint](CONTINUATION_CHECKPOINT.md). Built-in ImageGen, followed by nearest-neighbor native sampling, shared-palette matching and explicit masked state composition. Review only; canonical selection and gameplay unchanged.
