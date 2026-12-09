# Chapter 6 — At Your Service: storyboard artwork integration captures

Screenshot-only review branch for **[PR #91](https://github.com/InterstellarHarvest/CYOA-storyboard/pull/91)**. Never merge it.

Captured from the real storyboard viewer (`tools/storyboard/index.html`) at `6f10635a7f77ad962006fa662d6319176fdf57ef` by `tools/storyboard/qa-ch6-artwork-browser.mjs` (Chromium, device scale 1, zoom dialog at display scale).

- The strips are the viewer's pixel-exact zoom renders. Scene strips are halved exactly, keeping every other pixel of the 4x render, so they show an exact 2x nearest-neighbour image. Portraits and Focus are at 1x; fatalities at 2x.
- `zoom/` holds lossless crops at full display scale: scenes 4x, portraits and Focus 1x, fatalities 2x. The suite checks each one against an exact nearest-neighbour enlargement of the installed PNG; every pixel matches.
- `inspector/` holds full-window inspector screenshots (JPEG) in Chromium and Firefox.

Bindings, priorities and open items: [CH6_STORYBOARD_INTEGRATION_20261209.md](https://github.com/InterstellarHarvest/CYOA-storyboard/blob/art/ch06-at-your-service-review-20261206/docs/chapter-06/artwork/CH6_STORYBOARD_INTEGRATION_20261209.md).
Per-node mapping: [CH6_NODE_ART_MAP_20261209.tsv](https://github.com/InterstellarHarvest/CYOA-storyboard/blob/art/ch06-at-your-service-review-20261206/docs/chapter-06/artwork/CH6_NODE_ART_MAP_20261209.tsv).

## State transitions and families

### 01 entrance tray

Entrance tray: retracted default; tray extended at ch6_tray / ch6_tray_choice / ch6_tray_returned.

![01_entrance_tray](strips/01_entrance_tray.png)

### 02 cafeteria trolley

Lunch trolley: pursuing while ch6_tray_status = following (incl. supervisor conversation), blocked on a race win, soup spill on a race fail.

![02_cafeteria_trolley](strips/02_cafeteria_trolley.png)

### 03 restroom

Restroom: queue on first arrival > CLOSED default > auxiliary dishwashing once restored (overrides both).

![03_restroom](strips/03_restroom.png)

### 04 dish return

Dish return diverted once restored.

![04_dish_return](strips/04_dish_return.png)

### 05 beverage

Beverage promenade: torrent (safe / win / fatal) > family (redirected) > institutional off (attempted, not redirected).

![05_beverage](strips/05_beverage.png)

### 06 refill diner

Diner departure, shown from ch6_refill_solved on (the three solving nodes keep him seated).

![06_refill_diner](strips/06_refill_diner.png)

### 07 banquet

Banquet priority: tablecloth outcome > pudding > registration marker > default.

![07_banquet](strips/07_banquet.png)

### 08 six second dinner

Six-second dinner on the main scene: expanded (watch / commit / win / fatal) > deflated (foam) > slumped (finished).

![08_six_second_dinner](strips/08_six_second_dinner.png)

### 09 pudding

Pudding saved / spilled (nonfatal only).

![09_pudding](strips/09_pudding.png)

### 10 scullery landing

Dishwasher active / standby on the scullery and the maintenance-landing cameras.

![10_scullery_landing](strips/10_scullery_landing.png)

### 11 doors and labels

Backstage service door, personnel exit and delivery label states.

![11_doors_and_labels](strips/11_doors_and_labels.png)

### 12 other scenes

Single-state scenes.

![12_other_scenes](strips/12_other_scenes.png)

### 13 portraits 1x

All six dialogue portraits at 1x: background + binary-alpha foreground composited by the viewer.

![13_portraits_1x](strips/13_portraits_1x.png)

### 14 focus 1x

All 13 Focus A defaults at 1x.

![14_focus_1x](strips/14_focus_1x.png)

### 15 fatalities 2x

All seven fatality aftermaths at 2x.

![15_fatalities_2x](strips/15_fatalities_2x.png)

### 16 focus alternates 1x

Focus alternates (installed references; game-owned binding), with their conditions; C06b-d are unbound (O-2).

![16_focus_alternates_1x](strips/16_focus_alternates_1x.png)

## Full-scale zoom crops (lossless)

- [chromium_zoom_1x_focus_catering_industrial_scullery_pressure_cabinet.png](zoom/chromium_zoom_1x_focus_catering_industrial_scullery_pressure_cabinet.png)
- [chromium_zoom_1x_portraits_ch6_catering_supervisor_default.png](zoom/chromium_zoom_1x_portraits_ch6_catering_supervisor_default.png)
- [chromium_zoom_1x_portraits_ch6_restroom_attendant_default.png](zoom/chromium_zoom_1x_portraits_ch6_restroom_attendant_default.png)
- [chromium_zoom_2x_deathScreens_catering_serves_one.png](zoom/chromium_zoom_2x_deathScreens_catering_serves_one.png)
- [chromium_zoom_2x_deathScreens_catering_table_for_one.png](zoom/chromium_zoom_2x_deathScreens_catering_table_for_one.png)
- [chromium_zoom_4x_scenes_catering_banquet_hall_states_broken_crockery.png](zoom/chromium_zoom_4x_scenes_catering_banquet_hall_states_broken_crockery.png)
- [chromium_zoom_4x_scenes_catering_cafeteria_states_soup_spill.png](zoom/chromium_zoom_4x_scenes_catering_cafeteria_states_soup_spill.png)
- [chromium_zoom_4x_scenes_catering_restroom_passage_states_queue.png](zoom/chromium_zoom_4x_scenes_catering_restroom_passage_states_queue.png)
- [chromium_zoom_4x_scenes_catering_service_exit_states_departure.png](zoom/chromium_zoom_4x_scenes_catering_service_exit_states_departure.png)

## Inspector screenshots

![chromium_ch6_01_chapter_start.jpg](inspector/chromium_ch6_01_chapter_start.jpg)

![chromium_ch6_02_restroom_first_arrival_states.jpg](inspector/chromium_ch6_02_restroom_first_arrival_states.jpg)

![chromium_ch6_03_supervisor_dialogue_trolley.jpg](inspector/chromium_ch6_03_supervisor_dialogue_trolley.jpg)

![chromium_ch6_04_banquet_table_priorities.jpg](inspector/chromium_ch6_04_banquet_table_priorities.jpg)

![chromium_ch6_05_beverage_boundary_states.jpg](inspector/chromium_ch6_05_beverage_boundary_states.jpg)

![chromium_ch6_06_pressure_cabinet_focus.jpg](inspector/chromium_ch6_06_pressure_cabinet_focus.jpg)

![chromium_ch6_07_fatal_serves_one.jpg](inspector/chromium_ch6_07_fatal_serves_one.jpg)

![chromium_ch6_08_departure_staff_passage.jpg](inspector/chromium_ch6_08_departure_staff_passage.jpg)

![chromium_ch6_09_attendant_dialogue.jpg](inspector/chromium_ch6_09_attendant_dialogue.jpg)

![firefox_ch6_01_chapter_start.jpg](inspector/firefox_ch6_01_chapter_start.jpg)

![firefox_ch6_02_restroom_first_arrival_states.jpg](inspector/firefox_ch6_02_restroom_first_arrival_states.jpg)

![firefox_ch6_03_supervisor_dialogue_trolley.jpg](inspector/firefox_ch6_03_supervisor_dialogue_trolley.jpg)

![firefox_ch6_04_banquet_table_priorities.jpg](inspector/firefox_ch6_04_banquet_table_priorities.jpg)

![firefox_ch6_05_beverage_boundary_states.jpg](inspector/firefox_ch6_05_beverage_boundary_states.jpg)

![firefox_ch6_06_pressure_cabinet_focus.jpg](inspector/firefox_ch6_06_pressure_cabinet_focus.jpg)

![firefox_ch6_07_fatal_serves_one.jpg](inspector/firefox_ch6_07_fatal_serves_one.jpg)

![firefox_ch6_08_departure_staff_passage.jpg](inspector/firefox_ch6_08_departure_staff_passage.jpg)

![firefox_ch6_09_attendant_dialogue.jpg](inspector/firefox_ch6_09_attendant_dialogue.jpg)

