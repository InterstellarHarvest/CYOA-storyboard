# Chapter 6 — Batch 02: public restroom

Draft after owner approval of Batch 01. The public restroom is functional on first approach. Its water supply is diverted when the big dishwasher starts; the attendant blocks access and the door is locked on inspection or return. No successful relief, no fatality, no hidden check. On revisits the initial queue never replays. Later scullery writing must establish the cause consistently and must not reopen the restroom.

New narrative state: ch6_public_wc_seen, ch6_wc_closed, ch6_water_fault_known (only when the dishwasher explanation is heard), ch6_wc_door_locked (inspection or departure from revisit). ch6_tray_status is read and changed to diverted/returned only by the matching dish-return choice. It tracks service disposition; no real inventory object added or removed. No dependency on any pre-Chapter-6 item. Review boundaries are temporary, not exits. No removed commercial kitchen, staff restroom or private dining room restored.

Art demand, not art approval: restroom passage with attendant, Focus A of restroom doorway with ordinary toilet visible, dish-return approach with belt. Attendant dialogue requires a portrait; the waiter remains background/voice-free. Reuse cafeteria background when appropriate.

Basic graph traversal and unique choice IDs, exact timeline coverage checked during commit construction. Full browser/schema/route-state QA not run. Chapter 6 remains notForGameplay.
