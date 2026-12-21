# Built-in ImageGen edit prompts — D03 v02

All calls used `transparent_background:false`. Original images and all v01 candidates remain intact. ImageGen renders were sampled nearest-neighbor to314×206 and mapped to the112-color master palette without dithering. Only the four disjoint state masks contribute to variants; changes elsewhere in generated sources are discarded. Exact4× previews are1256×824.

## 1. Master

Input: ../D03a_taxi_head_forward_v01_314x206.png. Output: sources/cabin_master_imagegen.png.

Use case: style-transfer. Edit this exact rear-seat taxi game scene, preserving the exact camera, object placement, silhouettes, proportions and colors. Make a LIGHT reduction of crunchy microdetail: consolidate isolated white/dark speckles and short noisy marks into calmer coherent pixel clusters, especially road, distant buildings/trees, chrome edges, roof and cream seat upholstery. Keep purposeful seams, controls, body shapes, driver cap, robot head and hands. Retain native crisp pixel art designed at 314x206, with exact hard square pixel edges, moderate controlled material ramps, cream upholstery, teal dashboard/uniform, blue sky. No blur, softening, dithering, added outlines or loss of clear shapes. Match all geometry precisely; do not move or add any objects, windows, seats, hands or controls. Driver faces forward, only back of head visible. Ordinary taxi with steering wheel; no extra faces or lettering. Single image full frame same aspect ratio.

## 2. Rearward head

Inputs: native112-color master trial (identical to final A); ../D03b_taxi_head_rearward_v01_314x206.png. Output: sources/head_rearward_imagegen.png.

Precise-object-edit of image1 only. This is rear passenger camera in an ordinary taxi. Turn ONLY the robot chauffeur HEAD exactly180degrees to face rear passenger as in image2. Match Model C identity from image2: ivory molded synthetic face, glass blue-green eyes, painted brows, ear discs, jaw seams, permanently molded closed smile; teal cap blank cream badge. Copy image1 cleaned calm pixel art treatment with fewer isolated dark/bright flecks and coherent restrained material clusters. Keep exact image1 cab geometry, camera, roof, chrome, windshield road, mirror, cream seats, dashboard, controls, body, shoulders and both hands completely unchanged. Head only rotates on chrome neck, body remains facing windshield. No chest badge visible. Native game scene at314x206 aspect ratio, crisp hard pixel edges, no blur or dither, no facial emotion change. One full scene.

## 3. Loop window

Inputs: native master trial; ../D03c_loop_landmarks_forward_v01_314x206.png. Output: sources/loop_landmarks_imagegen.png.

Precise-object-edit: change ONLY central windshield exterior view in image1 to the fountain, small gold/cream flowerbed, municipal buildings and courtesy roadside sign arrangement from image2. Same exact cab camera and geometry in image1, same forward-facing robot rear head, body/hands, wheel, roof, mirror, seats, dashboard meter/directory/drum, doors completely unchanged. Image1 is cleaned pixel art master: keep its calmer coherent clusters, avoid noisy single-pixel texture in road trees and stone. One fountain only. Sign on right reads DRIVE SAFELY stacked; simple native text. Sunny blue sky. Native crisp game pixel art intended314x206, restrained palette, no blur/dither/extra outlines, no new objects, one full scene.

## 4. Arrival

Inputs: native master trial; ../D03f_arrival_door_open_rearward_v01_314x206.png. Output: sources/arrival_imagegen.png.

Precise-object-edit of image1 with exact image1 cleaned pixel art master cab camera/geometry. Only three changes for stopped arrival: central windshield exterior becomes generic cream municipal building/teal windows and curb as image2; fare-meter tiny side lever lowered; extreme RIGHT REAR passenger door opens outward as image2, cream inner panel and yellow edge, outside sidewalk visible. Keep FRONT-right door closed teal and its chrome handle unchanged. Keep image1 driver head facing forward (back of head), body shoulders both hands, steering wheel, cream seats, mirror, roof, meter housing and directory drum unchanged. Image2 only reference for arrival state, do not take rear-facing head. Calm coherent native pixel clusters with reduced isolated bright/dark speckles, no texture noise; restrain street facade microdetail. No words or new characters. Crisp retro game pixel art for314x206 scene, no blur/dither. Single full scene.

## Assembly

See build_review.py. ImageGen cannot guarantee byte-exact geometry: v02 is a separate family with minor rendering differences from v01. Inside v02, exact continuity is enforced through one fixed master and pairwise-disjoint masks. No mixed-family runtime use. Existing native3×5 courtesy lettering is redrawn inside the sign. No narrative, canonical selection or runtime edits.
