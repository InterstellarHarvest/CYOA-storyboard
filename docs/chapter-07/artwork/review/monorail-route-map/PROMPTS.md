# E03 monorail route-map production

Built-in ImageGen supplied only the physical cabinet. The required topology, lettering and destination illustrations are code-native pixel graphics in build_review.py. No generated map information is trusted or used.

## Cabinet prompt

Reference: ../monorail-station-pilot/E02_monorail_booth_v01_314x206.png, station materials and calm native detail only. transparent_background:false. Output sources/route_cabinet_imagegen.png.

Use case: stylized-concept. New MAIN scene physical monorail route-map cabinet for Out of Order, designed at314x206 native, aspect157:103. Reference only governs SAME cream/teal/chrome 1950s exhibition station materials and calm native pixel clusters, not a crop. Front-on closer view of a wall-mounted illuminated route board beside ticket booth, cabinet almost fills frame, thin cream masonry margin only. Rounded cream casing with restrained polished chrome double rim and dark teal enamel trim, a few purposeful screws, gentle daylight. Reserve EXACT simple flat blank panes for a precise diagram and native typography inserted later: top dark teal header rectangle roughlyx18..296 y13..43; central blank flat pale ivory backlit map glass x18..296 y49..173; bottom dark teal footer rectangle x18..296 y177..195. Make header and footer full width to fit large lettering. NO TEXT, no pseudo-letters, no routes, icons, lights, buttons, grid or map detail inside the blank panes. Physical casing only, exact information will be drawn separately. No woman/person/extra doorway/TV or simulator machinery. Purposeful hard-edged NATIVE pixel-art clusters, restrained broad cream/teal/chrome material ramps, low noise/detail, no tiny highlight glitter, dither, grain, blur, gradients that become banding, photo or smooth vector look. Single full frame opaque cabinet, larger readable panel layout.

## Native diagram and states

314×206 nearest-neighbor sampling,72-color cabinet palette and fixed explicit diagram/material ramps. Final base93 colors; previews96–98 colors. Native5×7/3×5 fonts; main title is native2×5×7 for larger lettering. Frame geometry is adapted to the actual blank source panes, not forced to the prompt's approximate coordinates.

One exhibition boarding platform is represented in plan with one carriage icon. Four separate ports terminate on this same platform, each with its own direct line and terminal. No shared rail segment, crossing, intermediate stop, transfer or junction symbol. route_topology.json records the exact semantic diagram. City blue, residential yellow, Exchange orange, riverside violet match E02/P06 passive selector marks.

Each fixed terminal has a small illustration: skyline, houses/lawn, Exchange building, river/trees. All four baseline lines are colored and illuminated. The preview only brightens that line's core, its round button and the same illustration/panel. It does not generate a different city image or change topology/text. Four local masks are pairwise disjoint; all other pixels are identical to base. ExactNN4× previews1256×824 for every frame. No blur, dithering, intermediate resize or date lettering.

Only the current destination-preview node should emphasize a route. The four nodes survive graph compaction. Return to ch7_mono_map reuses exact baseline, regardless of seen/selected/started flags. No canonical binding or gameplay activation is included.
