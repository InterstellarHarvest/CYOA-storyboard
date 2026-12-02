# Chapter 4 — full NPC/action scene correction review

**Review candidates only.** Owner accepted the room backgrounds; freeze them. Public Corridor flooded NPC remains the accepted quality reference and has not been changed. These are complete scenes, not standalone character studies. No art has been integrated or final-approved here.

Native scenes: 314×206; all 1256×824 companions were verified pixel-for-pixel against exact nearest-neighbor enlargement. Approved empty plates were read from checkpoint `6ce697ab07d90129fa8f796206d0a548c91cb017` and remain unchanged. Foregrounds use independent colors; local contact shadows and the rope are part of the action, not background redraws. Source-derived NPCs are not represented as hand-authored native-grid art.

## Full scene review

### Service Alley · complete delivery truck

![Service Alley · complete delivery truck at native size](service_alley_delivery_1x.png)

[Inspect the complete scene at exact 4×](service_alley_delivery_exact4x.png)

### Service Alley · sofa crew

![Service Alley · sofa crew at native size](service_alley_sofa_1x.png)

[Inspect the complete scene at exact 4×](service_alley_sofa_exact4x.png)

### Loading Lane · pushing and pulling

![Loading Lane · pushing and pulling at native size](loading_lane_1x.png)

[Inspect the complete scene at exact 4×](loading_lane_exact4x.png)

### Loading Dock · foreman and cake trolley

![Loading Dock · foreman and cake trolley at native size](loading_dock_1x.png)

[Inspect the complete scene at exact 4×](loading_dock_exact4x.png)

### Ballroom · organizer and florist

![Ballroom · organizer and florist at native size](ballroom_1x.png)

[Inspect the complete scene at exact 4×](ballroom_exact4x.png)

### Upper Salvage · clerk

![Upper Salvage · clerk at native size](upper_salvage_1x.png)

[Inspect the complete scene at exact 4×](upper_salvage_exact4x.png)

### Restroom · active leak

![Restroom · active leak at native size](restroom_active_1x.png)

[Inspect the complete scene at exact 4×](restroom_active_exact4x.png)

### Restroom · contained

![Restroom · contained at native size](restroom_contained_1x.png)

[Inspect the complete scene at exact 4×](restroom_contained_exact4x.png)

### Restroom · crane

![Restroom · crane at native size](restroom_crane_1x.png)

[Inspect the complete scene at exact 4×](restroom_crane_exact4x.png)


## Scope and remaining states

- Complete truck and intact sideways crate, not clipped or reduced to driver alone.
- Retained the original Loading Lane staircase and Restroom sinks; changed the actor/action layers only.
- Restroom contained, active and crane share the revised worker treatment. The prior single-Eddie basket flood state is intentionally unchanged and still needs separate review; no new flood sprite is inferred.
- Other environments, original canonical assets, registry and story remain untouched. No merge authorization or final-art signoff inferred.
- Construction data: `overlay_payload.json` stores compressed indexed native action pixels; `compose_core.js` stores the deterministic decoder, compositor and encoder. Base plates are the accepted P64 Alley/Ballroom/Salvage, P63 Loading Lane/Dock, P06 Restroom; active uses P62/P10 jet difference, crane preserves the P61 upper-right hoist region.
