# Inventory continuity · 52 definitions

36 obtainable items have slot and inspection assets. 23 have READ. The compiled game has 48 SHOW and 61 USE bindings. These are authored inventory actions, separate from ordinary cards mentioning an item. INVENTORY-F.json gives every ID, art path, inspection and READ state, effect path, predicate and binding. Paths identify the source to inspect for incoming choices, order and roll outcomes. The six visible positions follow possession order. No permanent numerical slots.

| Item | Example source | READ | SHOW | USE | Continuity test |
|---|---|---|---:|---:|---|
| TERMINATION NOTICE | drone_presents_notice | yes | 3 | 0 | Show the notice before or after telling the neighbor. Once fed to the bin it stays gone. |
| APPLAUSE TIMING CLICKER | effects_box_full | yes | 1 | 6 | Keep the six-second motif. Track physical possession through storage, recovery and optional preparations. |
| SMALL DESK PLANT | effects_box_full | yes | 1 | 3 | Naming does not surrender the plant. Preserve the House handover, beverage encounter, garden watering and voluntary windowsill placement. |
| PERSONAL EFFECTS BOX | personal_effects_handoff | — | 0 | 0 | Inspect once to exchange the sealed box for four articles and an empty box. The unopened chute route forfeits its contents. |
| EMPTY PERSONAL EFFECTS BOX | effects_box_full | — | 0 | 0 | Discard only the cardboard after unpacking. |
| RED SWANGLINE STAPLER | effects_box_full | yes | 1 | 5 | Loss to the feeder, records machine, shrubs or robot must rule out later use. The refuse tag finally takes an ordinary staple. |
| RUBBER-BAND BALL | effects_box_full | yes | 0 | 3 | Trade or surrender can cost the ball. The lamp consumes a single band and leaves the ball intact. |
| EXPOSITION PROPERTY CLAIM TICKET | expo_property_counter | yes | 2 | 0 | Three or four stored articles. Fold, unfold, feed or redeem once. Show for forwarding without surrender. Never substitute Lot 53. |
| TEMPORARY EXAMINER BADGE | reception_badge_issued | yes | 10 | 0 | Inquiry access. Showing at the residential terminal is not requesting correction. |
| FACILITIES KEY | reception_directions | yes | 2 | 3 | Separate knowing about the key from actually possessing it. Keep the Pavilion encounter available without pocket READ. |
| COMPLIMENTARY FAMILY PORTRAIT | portrait_print | yes | 3 | 0 | Match visible shoes. The terminal authenticates the stamp without disputing arrival. |
| ACTING DIRECTOR OF VEGETATION CREDENTIAL | gardener_promotion | yes | 2 | 0 | Keep the chair permission and vegetable judgment distinct from examiner powers. |
| CERTIFIED BOTANICAL SEED CANISTER | courier_assignment | yes | 1 | 0 | Check destruction and distribution against the later presenter offer. |
| PUBLIC BOTANICAL ANTIDOTE | public_kit_focus | yes | 0 | 1 | Public route only. See FR16–17 and ED008 for the three labels, treatment and return variants. |
| MAINTENANCE BOTANICAL ANTIDOTE | maintenance_kit_focus | yes | 0 | 1 | Maintenance route only. Same dosing rules. No comparison with an unseen public kit. |
| CUSTOMS BOTANICAL ANTIDOTE | customs_kit_focus | yes | 0 | 1 | Customs route only. Use is optional. Do not carry a consumed dose. |
| TEMPORARY STAFF PASS | unauthorized_presenter | yes | 6 | 0 | Only active Pavilion pass. Keep the ribbon misconception separate from actual possession. |
| LOT 53 DISPUTE TICKET | hotel_auction_dispute_ticket | yes | 0 | 0 | Hotel dispute and paper routes only. This cannot claim stored articles. |
| WEDDING RING | hotel_ring_retrieved | yes | 1 | 0 | Direct or collection recovery. Showing retains the ring. Handing it to the bride removes it. See ED039 for the ribbon. |
| YELLOW MAINTENANCE CLOTH | ch5_keep_conversation | — | 2 | 2 | Check loan, camera placement and recovery before the later garden detector. |
| TEASPOON | ch5_bin_spoon | — | 0 | 6 | Bin search and retrieval remain distinct. Board selector, capsule and sample clip require possession. |
| BOATHOOK | ch5_boathouse_cabinet | — | 0 | 8 | Keep the hook after retrieval attempts. Preserve the platform rail, bottle ledge and bath chain. |
| PILE OF BROKEN BITS | ch5_station_broken | — | 1 | 1 | Broken returns in the park may buy the washer. Home breakage comes too late for that exchange. |
| FOAM-RELEASE CARTRIDGE | take_cartridge | yes | 0 | 2 | One discharge only across the park, exhibition dinner and refuse foam. Check both card and USE. |
| EDUCATIONAL WOODEN BALL | ch6_digestive_ball | — | 0 | 1 | Distinct from the rubber-band ball. Check launch and later recovery at the automobile exhibition. |
| CONCENTRATED EMERGENCY DINNER | ch6_food_emergency_dinner | yes | 0 | 0 | Keep the kitchen recollection. No eating action needed. |
| DETACHABLE SELECTOR HANDLE | ch6_pressure_handle_keep | — | 0 | 4 | After restoring the washer, optional pocketing enables car, bridge and cistern. Retain after both bridge outcomes. |
| COMPLIMENTARY DINNER VOUCHER | ch6_banquet_voucher | yes | 1 | 0 | Show for refreshments. No invented payoff. |
| COMPLIMENTARY SINGLE-JOURNEY TICKET | ch7_information | yes | 9 | 0 | Showing differs from surrendering for travel. Preserve consumption on actual taxi or bus boarding. |
| ROUTE 27 BUS TIMETABLE | ch7_info_bus | yes | 0 | 0 | Keep pocket READ and board route text separate. No new USE needed. |
| FLATHEAD SCREWDRIVER | ch7_departures_panel | — | 0 | 5 | Preserve independent board, cabinet, car, sample and cistern attempts. |
| BROWN FEDORA | ch7_business_hat | — | 1 | 1 | Leaving at Lost Property surrenders the hat. Retain the baggage test as authored. |
| POCKET PERISCOPE | ch7_unclaimed | — | 0 | 4 | Allow earlier use before the taxi and later use at the collection intake. |
| LOCAL SERVICE TOKEN | ch8_bottle_return | — | 0 | 2 | One operation. Spending at the bridge rules out the clock. Declining the clock keeps it. |
| EVENING BULLETIN | ch8_news_sample | yes | 1 | 1 | Taking need not imply reading. Backing the tag forfeits kitchen inspection. Preserve the READ article. |
| HOUSEHOLD REPAIR WASHER | ch8_repair_quote | — | 0 | 1 | Trade broken property once. Installation consumes the washer. A jug remains available. |

## State boundaries

The sealed-box inspection is the origin of all four desk items. A drawer recovery restores just the actual confiscated item. An intact property parcel restores only deposits, even after a retained object is lost. Never reconstruct a retained object merely because inventory lacks it. Check all four retained identities and the full deposit, with a flat or folded ticket, intact and broken results. Test an earlier claim, a destroyed ticket, refusal, Chapter 8 forwarding without redemption and home redemption. Verify scrolling after every multi-item return, save, reload and retry. Test both READ states independently of scene reading. Generic baggage tally predicates are indexed as references, not specific jokes or uses.

## Retired Pavilion drafts

The compiled game marks these 16 unobtainable. Source drafts remain in the matrix for reconciliation only. Do not activate them or require art.

- pavilion_approved_departure_authorization — APPROVED DEPARTURE AUTHORIZATION
- pavilion_certified_record_discrepancy — CERTIFIED IDENTITY DISCREPANCY
- pavilion_presentation_service_authorization — PRESENTATION SERVICE AUTHORIZATION
- pavilion_representation_diagnostic_record — REPRESENTATION DIAGNOSTIC RECORD
- pavilion_broadcast_override_sequence — BROADCAST OVERRIDE SEQUENCE
- certificate_fulfilled_requirements — SATISFACTION CERTIFICATE
- pavilion_discrepancy_receipt — DISCREPANCY RECEIPT
- pavilion_original_appearance_order — ORIGINAL APPEARANCE ORDER
- pavilion_proof_of_life — PROOF OF LIFE CERTIFICATE
- pavilion_duplicate_routing_tag — DUPLICATE ROUTING TAG
- pavilion_empty_claimant_photo — EMPTY CLAIMANT PHOTOGRAPH
- pavilion_unapproved_exposure — UNAPPROVED EXPOSURE
- pavilion_source_contribution_receipt — SOURCE CONTRIBUTION RECEIPT
- pavilion_household_routing_strip — HOUSEHOLD ROUTING STRIP
- pavilion_registration_provenance_strip — REGISTRATION PROVENANCE STRIP
- pavilion_satisfaction_certificate — SATISFACTION CERTIFICATE
