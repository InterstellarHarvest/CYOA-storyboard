// Fully authored exterior and surviving-ending fragment. Not a registered chapter until all fragments assemble.
import {a,s,next,once,gate,effect,desc,say,act,S,F,NF,FI,H,itemEntry} from './common.mjs';

export function buildExterior(g) {
 const {add,reply}=g;
 const ctl='ch7_traffic_control', attendant='ch7_street_furniture_attendant', driver='ch7_bus_driver';
 const ticket='ch7_single_journey_ticket', timetable='ch7_route27_timetable';
 const known='ch7_bus_stop_known';
 const exchange='ch7_exchange_arrival';
 const walk='ch7_walk_exchange';
 const street='ch7_pedestrian_exit';
 const exterior='ch7_exterior'; // entry supplied by the opening fragment
 const arrival=(route,approach)=>effect({ch7_exit_route:route,ch7_exit_approach:approach});
 add('ch7_city_road','07.177','city_center_road',[
  'You follow the road away from the exhibition. In the distance, you can see the familiar outline of the city.',
  'CITY CENTER\nPUBLIC TRANSPORT ACCESS ONLY\nPrivate automobile access has been discontinued for your convenience.',
  "You don't have an automobile. This is the first transportation restriction today that appears to be in your favor."
 ],[a('continue','CONTINUE ALONG THE ROAD.','ch7_traffic_barrier'),a('return','RETURN TO THE EXHIBITION.',exterior),a('pedestrian','LOOK FOR THE PEDESTRIAN EXIT.',street)]);
 add('ch7_traffic_barrier','07.178','traffic_control',[
  'You approach an automatic traffic barrier. A small speaker crackles into life.',
  say(ctl,'Good afternoon. Please remain in your vehicle while your access authorization is verified.'),'You look around.'
 ],[s('walking',"I'M WALKING.",'ch7_traffic_walking',once('ch7_traffic_walking_asked')),
   s('vehicle',"I DON'T HAVE A VEHICLE.",'ch7_traffic_vehicle',once('ch7_traffic_vehicle_asked')),
   a('gate','EXAMINE THE PEDESTRIAN GATE.','ch7_traffic_gate'),a('back','TURN BACK.','ch7_city_road')]);
 reply('ch7_traffic_walking','07.178','traffic_control',ctl,['Pedestrian transportation is not subject to motor vehicle restrictions. Please proceed through the pedestrian access point.'],'ch7_traffic_barrier');
 reply('ch7_traffic_vehicle','07.178','traffic_control',ctl,['No vehicle detected. Congratulations on your compliance with municipal traffic restrictions.'],'ch7_traffic_barrier');
 add('ch7_traffic_gate','07.178','traffic_control','Beside the elaborate traffic barrier stands a perfectly ordinary pedestrian gate. You push it open. It works. You are almost disappointed.',[next('ch7_pedestrian_footpath')]);
 add('ch7_pedestrian_footpath','07.179','pedestrian_footpath',[
  'Beyond the barrier, a narrow pavement follows the road toward the city.',
  'MUNICIPAL TRANSPORTATION EXCHANGE\nMUNICIPAL BUS STOP - ROUTE 27',
  "You consider the state of your bladder. Walking isn't particularly appealing, but neither is another experimental transportation system."
 ],[a('walk','WALK TO THE TRANSPORTATION EXCHANGE.',walk),a('bus','FOLLOW THE SIGN TO THE BUS STOP.',street),a('return','RETURN TO THE EXHIBITION.',exterior)]);
 add(walk,'07.179, 07.180, 07.183, 07.184','pedestrian_footpath',[
  'You walk. Nothing straps you into a seat, measures your weight, asks you to identify yourself or determines your destination on your behalf.',
  'Eventually, you arrive at the Municipal Transportation Exchange. You had forgotten that transportation could be so straightforward.'
 ],[next(exchange)],arrival('transportation_exchange','walked'));
 add(street,'07.180','original_bus_stop',[
  'You arrive at a traditional bus stop pole beside the pavement. There is no shelter. A notice has been attached to the pole.',
  'ROUTE 27 - TEMPORARY STOP RELOCATION\nFor improved passenger comfort, your existing bus shelter has been relocated to the Street Furniture of Tomorrow exhibition.',
  'An arrow points toward a nearby pavilion.'
 ],[
  a('display','FOLLOW THE ARROW TO THE EXHIBITION.','ch7_street_furniture'),
  a('notice','EXAMINE THE RELOCATION NOTICE.','ch7_bus_relocation_notice',once(known)),
  a('timetable','READ ROUTE 27 TIMETABLE.','ch7_bus_timetable_notice',{if:{has:timetable,notFlag:known}}),
  a('temporary','FOLLOW THE DIRECTIONS TO THE TEMPORARY STOP.','ch7_temporary_bus_stop',gate(F(known))),
  a('temporary_read','FOLLOW THE DIRECTIONS TO THE TEMPORARY STOP.','ch7_temporary_bus_stop',{if:{item:[timetable,'read'],notFlag:known}}),
  a('walk','WALK TO THE TRANSPORTATION EXCHANGE.',walk),
  a('return','RETURN TO THE TRANSPORTATION EXHIBITION.',exterior)
 ]);
 add('ch7_bus_relocation_notice','07.180','original_bus_stop','At the bottom of the notice, a smaller arrow indicates the temporary boarding point beyond the pavilion.',[next(street)]);
 add('ch7_bus_timetable_notice','07.180','original_bus_stop','The timetable confirms that the stop has been relocated. Follow the directions on the notice beyond the pavilion.',[next(street)],{effects:{set:{[known]:true},mark:[[timetable,'read']]}});
 add('ch7_street_furniture','07.181','street_furniture',[
  'You enter a small outdoor exhibition featuring litter bins, benches, streetlights and public conveniences.',
  'Under an impressive new canopy stands a remarkably ordinary bus shelter. Its sign still reads ROUTE 27.'
 ],[
  a('sit','SIT IN THE BUS SHELTER.','ch7_bus_shelter',once('ch7_bus_shelter_sat')),
  s('where','WHERE DOES THE BUS STOP?','ch7_exhibit_bus_directions',once('ch7_exhibit_bus_asked')),
  a('toilet','INSPECT THE AUTOMATIC PUBLIC CONVENIENCE.','ch7_street_furniture_toilet',gate(NF('ch7_street_toilet_finished'))),
  a('continue','CONTINUE TO THE TEMPORARY BUS STOP.','ch7_temporary_bus_stop'),
  a('back','RETURN TO THE ORIGINAL STOP.',street)
 ]);
 add('ch7_bus_shelter','07.181','street_furniture',[
  'You sit down. A bus passes the exhibition without stopping. You watch it disappear around the corner.',
  say(attendant,"Very comfortable, isn't it? The shelter has been quite popular since we relocated it.")
 ],[next('ch7_street_furniture')]);
 reply('ch7_exhibit_bus_directions','07.181','street_furniture',attendant,['At the temporary stop, naturally.',desc('He points toward the pavement beyond the pavilion.'),"We couldn't very well have buses driving through the exhibition."],'ch7_street_furniture',{effects:S({[known]:true})});
 add('ch7_street_furniture_toilet','07.182','public_convenience_display',[
  'A compact, gleaming cubicle stands beside the display.','THE PUBLIC CONVENIENCE OF TOMORROW\nComing soon to public spaces everywhere!',
  'You approach the door with renewed optimism.'
 ],[
  a('open','OPEN THE DOOR.','ch7_street_toilet_cutaway',once('ch7_street_toilet_opened')),
  s('working','IS THIS WORKING?','ch7_street_toilet_working',once('ch7_street_toilet_asked')),
  a('leave','WALK AWAY.','ch7_street_furniture',effect({ch7_street_toilet_finished:true}))
 ]);
 add('ch7_street_toilet_cutaway','07.182','public_convenience_display','The door opens smoothly. Inside, you discover an illuminated cutaway showing the plumbing and mechanical equipment that will eventually occupy the cubicle. There is no toilet. You close the door.',[next('ch7_street_furniture_toilet')]);
 reply('ch7_street_toilet_working','07.182','street_furniture',attendant,['The door is absolutely functional. The remaining components are currently in development.',desc('You consider which component you would have prioritized.')],'ch7_street_furniture_toilet');
 add('ch7_temporary_bus_stop','07.183','temporary_bus_stop',[
  'A small pole stands beside the road. There is no bench, no shelter and no experimental equipment of any description.',
  'TEMPORARY ROUTE 27 STOP','You find its lack of sophistication immensely reassuring.'
 ],[
  a('wait','WAIT FOR THE BUS.','ch7_bus_arrives',gate(NF('ch7_bus_waited'))),
  a('timetable','READ THE TIMETABLE.','ch7_temp_stop_timetable',{if:{has:timetable,itemNot:[timetable,'read']}}),
  a('walk','WALK TO THE TRANSPORTATION EXCHANGE.',walk),a('return','RETURN TO THE EXHIBITION.',exterior)
 ],{effects:S({[known]:true})});
 add('ch7_temp_stop_timetable','07.183','temporary_bus_stop','Weekday departures every twenty minutes. You appreciate this relatively straightforward information.',[next('ch7_temporary_bus_stop')],{effects:{mark:[[timetable,'read']]}});
 add('ch7_bus_arrives','07.183','municipal_bus','After a short wait, a municipal bus approaches and stops beside you. The doors open. An ordinary human driver looks down at you.',[next('ch7_bus_boarding')],{effects:S({ch7_bus_waited:true})});
 const ticketChoice=a('ticket','SHOW SINGLE-JOURNEY TICKET.','ch7_bus_ticket',{if:H(ticket)});
 add('ch7_bus_boarding','07.184','municipal_bus',[say(driver,'Getting on?')],[
  s('town','DOES THIS GO TOWARD TOWN?','ch7_bus_town',once('ch7_bus_town_asked')),
  ticketChoice,s('change',"I DON'T HAVE ANY CHANGE.",'ch7_bus_deferred'),
  a('walk','DECIDE TO WALK INSTEAD.',walk)
 ],{show:{[ticket]:itemEntry(ticketChoice,ticket,'show')}});
 reply('ch7_bus_town','07.184','municipal_bus',driver,['Stops at the Transportation Exchange. Plenty of connections from there.'],'ch7_bus_boarding');
 add('ch7_bus_ticket','07.184','municipal_bus',[say(driver,"That'll do."),'You board the bus.'],[
  a('depart','TAKE A SEAT.','ch7_bus_journey',{effects:{take:[ticket],set:{ch7_bus_departed:true,ch7_bus_deferred_fare:false}}}),
  a('leave','DECIDE TO WALK INSTEAD.',walk)
 ],{mode:'dialogue',speaker:driver,pose:'default'});
 add('ch7_bus_deferred','07.184','municipal_bus',[say(driver,'You can settle the fare at the Exchange. Go on, take a seat.'),'You board the bus.'],[
  a('depart','TAKE A SEAT.','ch7_bus_journey',effect({ch7_bus_departed:true,ch7_bus_deferred_fare:true})),
  a('leave','DECIDE TO WALK INSTEAD.',walk)
 ],{mode:'dialogue',speaker:driver,pose:'default'});
 add('ch7_bus_journey','07.185','municipal_bus',[
  'You take a seat. The doors close. The bus pulls away from the stop.',
  'There are no announcements about the future of transportation. Nobody weighs you. Nothing attempts to classify you. You watch real buildings pass the window.',
  'Eventually, the driver calls out.',say(driver,'Transportation Exchange!'),
  'The bus stops and you step onto the pavement. You have successfully traveled somewhere using a bus. Somehow, this feels like the most remarkable demonstration of the entire exhibition.'
 ],[next(exchange)],arrival('transportation_exchange','bus'));
 add(exchange,'07.186','transportation_exchange',[
  'MUNICIPAL TRANSPORTATION EXCHANGE\nThe connection that makes the difference!',
  'You stand before the Municipal Transportation Exchange. People emerge from the building and disappear into the surrounding streets.',
  'For the first time today, you seem to be surrounded by people who are actually going somewhere.'
 ],[
  a('restroom','FOLLOW THE RESTROOM SIGN.','ch7_exchange_restroom',once('ch7_exchange_restroom_seen')),
  a('residential','CONTINUE TOWARD THE RESIDENTIAL DISTRICT.','ch7_exchange_depart')
 ],{notes:'Shared arrival. Approach set by actual taxi, pneumatic, baggage, walking or bus source. Deferred taxi fee already invoiced.'});
 add('ch7_exchange_restroom','07.186','exchange_restroom',[
  'You follow the familiar symbol toward a set of doors. A notice has been attached to them.',
  'PUBLIC CONVENIENCES TEMPORARILY CLOSED\nWe are making your convenience more convenient.',
  'You stare at the notice. Of course you are.'
 ],[next(exchange)]);
 add('ch7_exchange_depart','07.186','transportation_exchange',[
  desc('Before you leave, a fare clerk records the bus fare against your residential address.',{flag:'ch7_bus_deferred_fare',notFlag:'ch7_bus_fare_recorded'}),
  'You find a street sign pointing toward the part of town where you live. You follow it.'
 ],[a('continue','CONTINUE TOWARD HOME.','ch7_final_exit',{effects:[{if:F('ch7_bus_deferred_fare'),set:{ch7_bus_fare_recorded:true}}]})]);
 add('ch7_residential_exit','07.187','residential_collection_point',[
  'You step outside into a quiet residential street. You recognize the surrounding area. You turn in the direction of home.',
  'For once, the next stage of your journey requires nothing more complicated than putting one foot in front of the other.'
 ],[a('walk','WALK TOWARD HOME.','ch7_final_exit')],arrival('residential_collection_point','pneumatic'));
 add('ch7_parcel_exit','07.188','central_parcel_street',[
  'You step outside the distribution building. Delivery vehicles pass through the loading yard. Across the road, a familiar street sign points toward the residential district.',
  'You decide that you would rather walk the remaining distance than risk being delivered anywhere else.'
 ],[a('walk','FOLLOW THE SIGN TOWARD HOME.','ch7_final_exit')],arrival('central_parcel_office','pneumatic_misdelivery'));
 add('ch7_final_exit','07.189','residential_street',[
  'You begin to recognize the streets. Somewhere beyond the next few blocks is your house.\n\nYour furniture.\n\nYour belongings.\n\nYour toilet.',
  'You have never thought of your own home as a particularly remarkable technological achievement. Today, it seems like paradise.',
  'You keep walking.','END CHAPTER 7.'
 ],[{id:'begin_again',kind:'system',text:'BEGIN AGAIN',restart:true}],{end:true,notes:'Surviving terminal. Preserve route and approach markers, all inventory and prior flags. Chapter 8 starts in actual residential neighborhood; no manifest link until Chapter 8 exists.'});
}
