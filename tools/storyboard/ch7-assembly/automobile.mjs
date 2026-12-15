// Approved demonstration automobile only (07.57–113). Integrated chauffeur; one actual journey.
import {a,s,next,once,gate,effect,desc,say,act,S,F,NF,FI,H,itemEntry,checked} from './common.mjs';
export function buildAutomobile(g){
 const {add,reply,fatal}=g, salesman='ch7_car_salesman', voice='ch7_automatic_chauffeur';
 const hub='ch7_automobile', approach='ch7_auto_approach', door='ch7_car_door', interior='ch7_car_interior', toilet='ch7_car_toilet', selector='ch7_car_selector', table='ch7_car_table', mode='ch7_car_sanitation_mode', started='ch7_car_started', completed='ch7_car_completed', seat='ch7_car_seat', curtain='ch7_curtain_closed', plate='ch7_sanitation_plate_known', disabled='ch7_car_toilet_disabled', handle='ch6_detachable_selector_handle', screw='ch7_flathead_screwdriver', peri='ch7_pocket_periscope', dinner='ch6_complimentary_dinner_voucher', handleTried='ch7_car_handle_attempted', screwTried='ch7_car_screw_attempted', access='ch7_car_selector_access';
 const road='ch7_car_first_road', attempt='ch7_car_toilet_motion', delayed='ch7_car_delayed', suspension='ch7_car_suspension', finish='ch7_car_finish', feedback='ch7_car_feedback';
 const vc=(id,cp,lines,to,extra={})=>reply(id,cp,'car_interior',voice,lines,to,extra);
 const sc=(id,cp,lines,to,extra={})=>reply(id,cp,'automobile',salesman,lines,to,extra);
 const speak=(line,c)=>say(voice,line,c);
 const safe=(flags={})=>effect({[disabled]:true,[seat]:'opposite',...flags});
 const tool=(choice,item,suffix)=>({[item]:itemEntry(choice,item,suffix)});
 add(hub,'07.57–58','automobile',['A cream-colored automobile revolves slowly on a polished platform. Tail fins, chrome and an enormous panoramic windshield. You look inside. Two upholstered benches face one another across a folding table. No steering wheel. No pedals.','NOW EVERYONE CAN BE A PASSENGER.'],[
 a('salesman','LISTEN TO THE SALESMAN.','ch7_car_salesman',gate(NF(started))),a('feedback','APPROACH THE SALESMAN.',feedback,gate(F(completed))),a('auto','EXAMINE THE AUTOMOBILE.','ch7_car_exterior_inspect',gate(NF(started))),a('chauffeur','EXAMINE THE AUTOMATIC CHAUFFEUR.','ch7_car_chauffeur',gate(NF(started))),a('taxi','AUTOMATIC TAXI SERVICE.','ch7_taxi'),a('back','RETURN TO THE PROMENADE.','ch7_promenade'),a('approach','RETURN TO THE AUTOMOBILE APPROACH.',approach)
 ],{effects:[{if:NF('ch7_car_mode_initialized'),set:{[mode]:'automatic',ch7_car_mode_initialized:true}}]});
 add('ch7_car_salesman','07.58–61','automobile',[say(salesman,'Just imagine! No more driving. No more parking. No more worrying about which pedal to press!'),act('The salesman lifts a section of the passenger cushion. Beneath it is a porcelain toilet.'),say(salesman,'Our Integrated Personal Convenience System eliminates the need for unnecessary interruptions to your journey.')],[
 s('work','DOES IT WORK?','ch7_car_work',once('ch7_car_work_asked')),s('try','CAN I TRY IT?','ch7_car_try',once('ch7_car_try_asked')),s('where','WHERE DOES EVERYTHING GO?','ch7_car_waste',once('ch7_car_waste_asked')),s('destination','HOW DO I TELL IT WHERE TO GO?','ch7_car_destination',once('ch7_car_destination_asked')),s('ride',"I'D LIKE TO TRY IT.",door),a('back','STEP AWAY.',hub)
 ],{mode:'dialogue',speaker:salesman});
 sc('ch7_car_work','07.59',['Certainly! The convenience system only operates while the automobile is in motion.',act('You glance at the revolving platform.'),'The automobile itself must be moving.'],'ch7_car_salesman');
 sc('ch7_car_try','07.59–60',['Of course! Our demonstration road features several different surfaces. I would recommend waiting until after the cobblestones.'],'ch7_car_salesman');
 sc('ch7_car_waste','07.60',["Well, I couldn't tell you exactly. That's the beauty of automatic sanitation!"],'ch7_car_salesman');
 sc('ch7_car_destination','07.61',['Simply tell the automatic chauffeur where you wish to go. Try to be specific! It determines when it is appropriate to stop. Our demonstration automobiles are restricted to the exhibition network. For longer journeys, try Automatic Taxi Service.'],'ch7_car_salesman');
 add('ch7_car_exterior_inspect','07.57–58','automobile','You examine the enormous panoramic windshield, the absence of any driver’s position and the upholstered passenger compartment. It looks much more like a living room than an automobile.',[a('door','EXAMINE THE PASSENGER COMPARTMENT.',door),a('back','STEP AWAY.',hub)]);
 add(door,'07.62','automobile',['The salesman presses a button on his remote. The revolving platform stops. The passenger door opens.'],[
 a('toilet','SIT ON THE TOILET-EQUIPPED BENCH.','ch7_car_board_toilet'),a('opposite','SIT OPPOSITE.','ch7_car_board_opposite'),a('inspect','EXAMINE THE PASSENGER COMPARTMENT.',interior),s('cancel',"I'VE CHANGED MY MIND.",hub)
 ]);
 add(interior,'07.63','car_interior',['The interior resembles a small living room. A folding table, a cigarette lighter and an artificial flower. A polished panel lights up: READY / HAPPY.'],[
 a('chauffeur','EXAMINE THE CHAUFFEUR.','ch7_car_chauffeur_inner'),a('cushion','LIFT THE TOILET CUSHION.',toilet),a('table','EXAMINE THE FOLDING TABLE.',table),a('back','RETURN TO THE PASSENGER DOOR.',door)
 ]);
 for(const [id,back] of [['ch7_car_chauffeur',hub],['ch7_car_chauffeur_inner',interior]]){
 add(id,'07.64','car_chauffeur',[speak('Good afternoon! My purpose is to ensure your safety, comfort and satisfaction, unless otherwise instructed by the manufacturer.')],[
 s('home','CAN YOU TAKE ME HOME?',id+'_home',once('ch7_car_home_asked')),s('toilet','HOW DO I USE THE TOILET?',id+'_toilet',once('ch7_car_toilet_asked')),s('emergency','WHAT IF THERE IS AN EMERGENCY?',id+'_emergency',once('ch7_car_emergency_asked')),a('back','STEP AWAY.',back)
 ],{mode:'dialogue',speaker:voice});
 vc(id+'_home','07.64',['Our demonstration journey lasts approximately four minutes, returning to this exhibition.'],id);
 vc(id+'_toilet','07.64',['Simply lift the cushion. Please do not interrupt the automatic sanitation procedure.'],id);
 vc(id+'_emergency','07.64',['Rest assured. I will notify you when I have determined that one exists.'],id);
 }
 add(toilet,'07.65','car_toilet',['You lift the cushion. The concealed porcelain toilet has two unlit lamps: AVAILABLE IN MOTION / SANITATION IN PROGRESS. A recessed control reads MANUAL OVERRIDE. The handle is missing.'],[
 a('override','EXAMINE THE MANUAL OVERRIDE.',selector),a('under','LOOK BENEATH THE SEAT.','ch7_car_underseat'),a('lower','LOWER THE CUSHION.',interior)
 ],{mode:'focus',focus:'transportation/car_toilet/convenience'});
 const handleChoice=checked('handle','USE DETACHABLE SELECTOR HANDLE.','car_selector','handle',handleTried,'ch7_car_handle_pass','ch7_car_handle_fail',{if:H(handle)});
 const screwChoice=checked('screw','USE FLATHEAD SCREWDRIVER.','car_selector','screwdriver',screwTried,'ch7_car_screw_pass','ch7_car_screw_fail',{if:H(screw)});
 add(selector,'07.66–69','car_selector',['AUTOMATIC / MANUAL / PURGE. A pressure-sensitive mechanism detects the smallest change in passenger weight.',speak('Passenger departure is detected automatically.')],[
 handleChoice,screwChoice,a('select','SELECT SANITATION MODE.','ch7_car_mode',gate(F(access))),a('back','LEAVE THE SELECTOR ALONE.',toilet)
 ],{use:{...tool(handleChoice,handle,'selector'),...tool(screwChoice,screw,'selector')}});
 add('ch7_car_handle_pass','07.67','car_selector','The detachable handle fits perfectly. With a little effort, the selector turns.',[next('ch7_car_mode')],effect({[access]:true}));
 add('ch7_car_handle_fail','07.67','car_selector','The detachable handle fits perfectly. It refuses to turn. You put it away.',[next(interior)]);
 add('ch7_car_screw_pass','07.68','car_selector','The screwdriver catches the slot. You carefully turn the selector.',[next('ch7_car_mode')],effect({[access]:true}));
 add('ch7_car_screw_fail','07.68','car_selector',['The screwdriver slips out of the slot.',speak('Good afternoon! Please refrain from servicing me.')],[next(interior)]);
 add('ch7_car_mode','07.69','car_selector',['The selector is accessible. You can choose AUTOMATIC, MANUAL or PURGE.'],[
 ...['automatic','manual','purge'].map(m=>a(m,'SELECT '+m.toUpperCase()+'.',toilet,effect({[mode]:m}))),a('back','LEAVE THE SETTING UNCHANGED.',toilet)
 ]);
 const periscope=a('periscope','USE POCKET PERISCOPE.','ch7_car_plate',once(plate,{has:peri}));
 add('ch7_car_underseat','07.70','car_underseat',['A considerable quantity of pipes, cables and cylinders occupies the space beneath the seat. An instruction plate faces away from you.'],[
 a('read','TRY TO READ THE PLATE.','ch7_car_partial_plate',once('ch7_car_partial_plate_read')),s('ask','WHAT IS ALL THAT MACHINERY?','ch7_car_obstruction',once('ch7_car_obstruction_asked')),periscope,a('back','RETURN TO THE TOILET.',toilet)
 ],{use:tool(periscope,peri,'plate')});
 add('ch7_car_partial_plate','07.70','car_underseat','You manage to read two words: PASSENGER REMOVAL.',[next('ch7_car_underseat')]);
 vc('ch7_car_obstruction','07.70',['The automatic sanitation apparatus removes obstructions. Please do not obstruct it.'],'ch7_car_underseat');
 add('ch7_car_plate','07.71','car_underseat',['You extend the periscope beneath the seat.','1. Detect passenger departure.\n2. Secure seat assembly.\n3. Engage sanitation apparatus.\nCAUTION: Passenger departure must be confirmed before commencing sanitation.'],[next('ch7_car_underseat')]);
 add(table,'07.72','car_table',['The folding table incorporates cup holders, an ashtray and three illuminated buttons: REFRESHMENTS / ENTERTAINMENT / PRIVACY. There is no STOP button.'],[
 a('ref','REFRESHMENTS.','ch7_car_stationary_refreshments',once('ch7_car_stationary_ref_seen')),a('ent','ENTERTAINMENT.','ch7_car_stationary_entertainment'),a('privacy','PRIVACY.','ch7_car_privacy'),a('back','RETURN TO THE COMPARTMENT.',interior)
 ]);
 add('ch7_car_stationary_refreshments','07.73','car_table',['A little compartment opens. It is empty.',speak('Beverages are available during your journey, at a temperature appropriate to prevailing road conditions.')],[next(table)]);
 add('ch7_car_stationary_entertainment','07.74','car_table',[speak('Welcome to the wonderful world of automatic motoring! The average motorist spends approximately ninety percent of the time in an automobile traveling somewhere.')],[
 a('on','LEAVE THE RECORDING ON.',table,effect({ch7_car_entertainment_on:true})),a('off','TURN OFF THE RECORDING.',table,effect({ch7_car_entertainment_on:false}))
 ]);
 add('ch7_car_privacy','07.75','car_interior',['A substantial pale green washable curtain follows a curved rail around the toilet-equipped bench.',speak('Your privacy is assured. I will, of course, continue monitoring your activities.'),'PLEASE REMAIN INSIDE UNTIL THE PROCEDURE IS COMPLETE.'],[
 a('close','CLOSE THE CURTAIN.',table,{if:NF(curtain),effects:S({[curtain]:true})}),a('open','RETRACT THE CURTAIN.',table,{if:F(curtain),effects:S({[curtain]:false})}),a('leave','LEAVE IT AS IT IS.',table)
 ]);
 for(const [key,body] of [['toilet',[speak('Welcome aboard! Passenger detected. Personal convenience facilities are unavailable until we are underway.'),'You are pleased to encounter a piece of equipment that appears to address your particular requirements.']],['opposite',[speak('Welcome aboard! Please make yourself comfortable.'),'You have an excellent view of a toilet. This is not quite the relationship you had hoped for.']]]){
 add('ch7_car_board_'+key,'07.76–77','car_interior',body,[
 a('launch','BEGIN THE JOURNEY.',road,{if:NF(started),effects:S({[started]:true,[seat]:key})}),a('change','CHANGE SEATS.','ch7_car_board_'+(key==='toilet'?'opposite':'toilet')),s('door','PLEASE OPEN THE DOOR.','ch7_car_open_door')
 ]);
 }
 vc('ch7_car_open_door','07.77',['Certainly! Thank you for considering automatic motoring. Your journey has been recorded as satisfactory.'],hub);
 add(road,'07.78','car_interior',['The salesman waves. The automobile begins moving.',speak('We are now demonstrating our Ideal Road Surface.'),'The absence of discomfort is quite impressive.',desc('AVAILABLE IN MOTION illuminates in green.',NF(disabled)),speak('Welcome to the wonderful world of automatic motoring!',F('ch7_car_entertainment_on'))],[
 a('toilet','ATTEMPT TO USE THE TOILET.',attempt),a('refresh','REFRESHMENTS.','ch7_car_refreshments'),a('entertainment','ENTERTAINMENT.','ch7_car_entertainment'),s('stop','PLEASE STOP THE AUTOMOBILE.','ch7_car_stop'),a('enjoy','SIT BACK AND ENJOY THE JOURNEY.','ch7_car_enjoy'),a('close','CLOSE THE CURTAIN.',road,{if:NF(curtain),effects:S({[curtain]:true})}),a('open','RETRACT THE CURTAIN.',road,{if:F(curtain),effects:S({[curtain]:false})})
 ]);
 add(attempt,'07.79','car_toilet',['You lift the cushion. No locked door. No attendant. No certificate to complete. Just a toilet.',speak('We are now approaching a demonstration of Traditional Road Construction. You may experience a slight variation in passenger comfort.')],[
 a('automatic','SIT DOWN ON THE TOILET.','ch7_car_automatic',{if:FI(mode,'automatic'),effects:S({[seat]:'toilet'})}),a('manual','SIT DOWN ON THE TOILET.','ch7_car_manual',{if:FI(mode,'manual'),effects:S({[seat]:'toilet'})}),a('purge','SIT DOWN ON THE TOILET.','ch7_car_purge',{if:FI(mode,'purge'),effects:S({[seat]:'toilet'})}),a('wait','WAIT UNTIL THE ROAD IS SMOOTH.',delayed),a('lower','LOWER THE CUSHION AND RETURN TO YOUR SEAT.',delayed)
 ]);
 const immediate=checked('escape','ESCAPE TO THE OPPOSITE BENCH.','car_auto_escape','immediate','ch7_car_auto_escape_attempted','ch7_car_auto_escape_pass','ch7_car_f04');
 const delayEscape=checked('escape','ABANDON THE CONVERSATION AND ESCAPE.','car_auto_escape','delayed','ch7_car_auto_escape_attempted','ch7_car_auto_escape_pass','ch7_car_f04');
 const emergencyHandle=checked('handle','USE DETACHABLE SELECTOR HANDLE.','car_emergency_handle','handle',handleTried,'ch7_car_emergency_handle_pass','ch7_car_emergency_handle_fail',{if:H(handle)});
 add('ch7_car_automatic','07.80','car_toilet_hazard',['You encounter the first cobblestone. Then several hundred more. You bounce slightly above the seat.',speak('Passenger departure detected. Thank you for using our Integrated Personal Convenience System.'),'You land back on the seat. The green lamp goes out. The red lamp lights.',speak('Commencing automatic sanitation.')],[
 immediate,s('still_here',"I'M STILL HERE!",'ch7_car_still_here'),checked('still','REMAIN PERFECTLY STILL.','car_auto_still','still','ch7_car_auto_still_attempted','ch7_car_auto_still_pass','ch7_car_auto_still_fail'),emergencyHandle
 ],{effects:S({ch7_car_automatic_malfunction:true}),use:tool(emergencyHandle,handle,'emergency')});
 add('ch7_car_auto_escape_pass','07.81','car_toilet_hazard','You throw yourself onto the opposite bench. Behind you, mechanical arms descend and cleaning fluid sprays across the seat. The only relief you experience is the relief of watching it from here.',[next(delayed)],safe());
 add('ch7_car_still_here','07.82','car_toilet_hazard',[speak('Are you absolutely certain you’re still there?')],[
 s('certain',"YES, I'M ABSOLUTELY CERTAIN.",'ch7_car_certain'),s('again','CHECK AGAIN.','ch7_car_check_again'),delayEscape
 ]);
 vc('ch7_car_certain','07.82',['Thank you. Sanitation is already in progress. Please remain clear.'],'ch7_car_f04');
 add('ch7_car_check_again','07.82','car_toilet_hazard',[speak('Passenger detected. How extraordinary! You appear to have arrived during sanitation.'),'The apparatus retracts. The facilities have been temporarily withdrawn. You move to the opposite bench.'],[next(delayed)],safe());
 add('ch7_car_auto_still_pass','07.83','car_toilet_hazard',[speak('Passenger detected. Passenger departure detected. Passenger detected.'),'The machinery repeatedly starts and stops.',speak('Personal convenience facilities have been temporarily withdrawn.'),'You move to the opposite bench.'],[next(delayed)],safe());
 vc('ch7_car_auto_still_fail','07.83',[act('The automobile strikes a substantial cobblestone.'),'Passenger departure confirmed.'],'ch7_car_f04');
 add('ch7_car_emergency_handle_pass','07.84','car_toilet_hazard',['You fit the handle and turn the selector to MANUAL. The sanitation arms stop.',speak('Cleanliness is now your responsibility.'),'You move away from the toilet.'],[next(delayed)],safe({[mode]:'manual'}));
 vc('ch7_car_emergency_handle_fail','07.84',[act('The handle refuses to turn.'),'Manual intervention is unavailable during automatic operation.'],'ch7_car_f04');
 fatal('ch7_car_f04','07.81–84','car_toilet_hazard','The sanitation system encounters a particularly stubborn obstruction. It completes the procedure regardless.','ch7_personal_convenience','PERSONAL CONVENIENCE','Passenger compartment successfully sanitized.','ch7_personal_convenience');
 add('ch7_car_manual','07.85','car_toilet',['The indicator alternates between PASSENGER DETECTED and PASSENGER DEPARTURE DETECTED.',speak('You have elected to assume responsibility for cleanliness.'),'The water is moving considerably more than the automobile. WASTE RECEPTACLE FULL. You haven’t even started.'],[
 s('empty','CAN YOU EMPTY IT?','ch7_car_manual_empty'),a('flush','FLUSH MANUALLY.','ch7_car_manual_flush'),a('give_up','GIVE UP.','ch7_car_manual_giveup')
 ]);
 add('ch7_car_manual_empty','07.86','car_toilet',[speak('Waste is disposed of automatically at the conclusion of your journey. Unfortunately, we are currently in the middle. Would you care to be reminded?')],[s('no','NO.','ch7_car_manual_giveup'),s('sigh','*SIGH*','ch7_car_manual_giveup')]);
 add('ch7_car_manual_flush','07.87','car_toilet',['A pump operates. The water rises. It continues rising.',speak('Recommended capacity reached.')],[
 a('close','CLOSE THE CUSHION.','ch7_car_manual_close'),s('deal','DO SOMETHING ABOUT IT.','ch7_car_manual_deal'),a('move','MOVE TO THE OPPOSITE BENCH.','ch7_car_manual_move')
 ],{effects:S({ch7_car_overflow:true})});
 add('ch7_car_manual_close','07.87','car_toilet','Water escapes around the edges. You have converted a toilet problem into an upholstery problem.',[next('ch7_car_manual_giveup')]);
 vc('ch7_car_manual_deal','07.87',['You selected manual operation. I would not wish to undermine your independence.'],'ch7_car_manual_giveup');
 vc('ch7_car_manual_move','07.87',['Congratulations on your selection of a different seating arrangement.'],'ch7_car_manual_giveup');
 add('ch7_car_manual_giveup','07.88','car_interior','You have gone to considerable trouble to prevent the toilet from killing you. It might have been nice if it had done something else.',[next(delayed)],safe());
 add('ch7_car_purge','07.89','car_toilet_hazard',['An amber lamp flashes. Several nozzles emerge.',speak('Please remove your belongings from the immediate vicinity. Confirm that the area is unoccupied.')],[
 s('occupied','THE AREA IS OCCUPIED.','ch7_car_purge_occupied'),s('confirmed','CONFIRMED.','ch7_car_purge_clear'),a('lower','LOWER THE CUSHION AND MOVE AWAY.','ch7_car_purge_leave'),a('ignore','IGNORE THE WARNING AND SIT.','ch7_car_purge_obstruction')
 ]);
 add('ch7_car_purge_occupied','07.90','car_toilet_hazard',[speak('Purge postponed. Please notify me when the area is unoccupied.'),'You retreat to the opposite bench.'],[next(delayed)],safe());
 add('ch7_car_purge_clear','07.91','car_toilet_hazard',['You move clear of the apparatus. The curtain closes. High-pressure water rushes into the bowl. The compartment shudders. When the curtain opens, there is considerably less water and considerably less toilet bowl.'],[next(delayed)],safe({[curtain]:false,ch7_car_purge_activated:true}));
 add('ch7_car_purge_leave','07.92','car_toilet_hazard',[speak('Purge awaiting confirmation.'),'You lower the cushion and move away.'],[next(delayed)],safe());
 add('ch7_car_purge_obstruction','07.93','car_toilet_hazard',[speak('Passenger detected. Obstruction detected. Initiating obstruction removal prior to purge operation.')],[
 checked('escape','ESCAPE TO THE OPPOSITE BENCH.','car_purge_escape','escape','ch7_car_purge_escape_attempted','ch7_car_purge_escape_pass','ch7_car_f05'),s('cancel','CANCEL PURGE!','ch7_car_purge_cancel'),a('hold','HOLD ON TIGHT.','ch7_car_f05')
 ],{effects:S({ch7_car_purge_activated:true})});
 add('ch7_car_purge_escape_pass','07.93','car_toilet_hazard',['You scramble onto the opposite bench.',speak('Thank you for your assistance in obstruction removal.')],[next(delayed)],safe());
 vc('ch7_car_purge_cancel','07.93',['Purge canceled. Obstruction removal will continue.'],'ch7_car_f05');
 fatal('ch7_car_f05','07.93','car_toilet_hazard','The Automobile of Tomorrow successfully removes its last remaining passenger.','ch7_flushed_with_success','FLUSHED WITH SUCCESS','Obstruction removed. Ready for next passenger.','ch7_flushed_with_success');
 add(delayed,'07.94','car_interior',['The artificial flower vibrates until the cobblestones give way to a smoother surface.',speak('Traditional Road Construction demonstration complete.'),desc('The AVAILABLE IN MOTION lamp remains illuminated.',NF(disabled))],[
 a('toilet','ATTEMPT TO USE THE TOILET NOW.','ch7_car_delayed_toilet',gate(NF(disabled))),s('surface','WHAT IS THE NEXT ROAD SURFACE?','ch7_car_pothole_warning',once('ch7_pothole_warning')),a('forget','FORGET THE TOILET.','ch7_car_forget')
 ]);
 add('ch7_car_delayed_toilet','07.95','car_toilet',['You lift the cushion. The green lamp goes out.',speak('The Advanced Suspension demonstration requires the passenger seat. Personal convenience facilities are temporarily unavailable.')],[
 s('duration','HOW LONG?','ch7_car_duration'),s('other','I NEED IT FOR SOMETHING ELSE.','ch7_car_something_else'),a('lower','LOWER THE CUSHION.','ch7_car_forget')
 ],{effects:S({[disabled]:true})});
 vc('ch7_car_duration','07.95',['Approximately the remainder of your journey.'],'ch7_car_forget');
 vc('ch7_car_something_else','07.95',['Your interest in alternative seating applications has been recorded.'],'ch7_car_forget');
 vc('ch7_car_pothole_warning','07.96',['We have painstakingly reproduced the worst city roads. Several improvements include larger potholes.'],suspension);
 add('ch7_car_forget','07.97','car_interior','You have a perfectly good toilet at home. You really must stop being distracted by toilets, even when they come to you.',[next(suspension)]);
 const voucherChoice=a('voucher','SHOW COMPLIMENTARY DINNER VOUCHER.','ch7_car_voucher',once('ch7_car_voucher_shown',{has:dinner}));
 add('ch7_car_refreshments','07.98','car_table',['A porcelain cup appears.',speak('Complimentary coffee, served using our advanced beverage stabilization system.')],[
 a('leave','LEAVE THE CUP IN THE HOLDER.','ch7_car_coffee_table'),checked('sip','PICK UP THE CUP AND TAKE A SIP.','car_coffee','sip','ch7_car_coffee_attempted','ch7_car_coffee_pass','ch7_car_coffee_fail'),s('lid','CAN I HAVE A LID?','ch7_car_coffee_cover'),voucherChoice
 ],{show:tool(voucherChoice,dinner,'coffee')});
 add('ch7_car_coffee_table','07.98','car_table','The cup remains stationary. Its contents do not. Coffee spills across the table.',[next(delayed)],effect({ch7_car_coffee_table:true}));
 add('ch7_car_coffee_pass','07.98','car_table','You manage to drink a little surprisingly good coffee.',[next(delayed)]);
 add('ch7_car_coffee_fail','07.98','car_table',['The cup strikes your nose. Coffee runs down your shirt.',speak('Would you care for another?')],[next(delayed)],effect({ch7_car_coffee_shirt:true}));
 add('ch7_car_coffee_cover','07.98','car_table','A porcelain saucer descends neatly onto the cup. The coffee survives.',[next(delayed)],effect({ch7_car_coffee_covered:true}));
 add('ch7_car_voucher','07.99','car_table',[act('You hold the voucher to an optical reader.'),speak('I can offer you the equivalent in complimentary coffee.')],[s('much','HOW MUCH COFFEE?','ch7_car_voucher_amount'),s('no','NO, THANK YOU.','ch7_car_refreshments')]);
 vc('ch7_car_voucher_amount','07.99',['Approximately forty-seven cups.'],'ch7_car_refreshments');
 add('ch7_car_entertainment','07.100','car_interior',[speak('Welcome to the wonderful world of automatic motoring! Past motorists were burdened with decisions about when to accelerate, when to turn and when to stop. Thanks to modern technology, you need never make these decisions again.')],[
 a('listen','LISTEN TO THE REST.','ch7_car_entertainment_listen'),a('off','TURN IT OFF.','ch7_car_entertainment_off'),s('other','IS THERE ANYTHING ELSE TO LISTEN TO?','ch7_car_entertainment_other')
 ]);
 vc('ch7_car_entertainment_listen','07.100',['Our researchers discovered that thinking about your destination is a considerable distraction to motorists. Our engineers have eliminated this distraction.',desc('You glimpse the departure building.')],delayed);
 vc('ch7_car_entertainment_off','07.100',['Complimentary silence selected.'],delayed,{effects:S({ch7_car_entertainment_on:false})});
 vc('ch7_car_entertainment_other','07.100',['Welcome to the wonderful world of automatic motoring!',act('You turn it off.')],delayed,{effects:S({ch7_car_entertainment_on:false})});
 add('ch7_car_stop','07.101','car_interior',[speak('Certainly. I will bring the automobile to a complete stop upon reaching our destination. We anticipate arriving at precisely the location from which we departed.')],[
 s('now','STOP NOW.','ch7_car_stop_now'),s('emergency','THIS IS AN EMERGENCY.','ch7_car_emergency'),s('home','TAKE ME HOME INSTEAD.','ch7_car_go_home'),a('give_up','GIVE UP.','ch7_car_enjoy')
 ]);
 vc('ch7_car_stop_now','07.102',['I appreciate your enthusiasm for arriving. However, an incomplete journey would fail to demonstrate the successful completion of our journey.'],delayed);
 add('ch7_car_emergency','07.103','car_interior',[speak('Please identify the nature of your emergency.')],[
 s('toilet','I NEED A BATHROOM.','ch7_car_emergency_toilet'),s('unsafe','THIS AUTOMOBILE IS UNSAFE.','ch7_car_emergency_unsafe'),s('leave',"I DON'T WANT TO BE HERE.",'ch7_car_emergency_leave')
 ]);
 vc('ch7_car_emergency_toilet','07.103',['You are already traveling in the most appropriate vehicle for your requirements. Our Integrated Personal Convenience System is designed to accommodate them.'],delayed);
 vc('ch7_car_emergency_unsafe','07.103',['Comprehensive self-assessment complete. Emergency resolved.'],delayed);
 vc('ch7_car_emergency_leave','07.103',['Your dissatisfaction has been recorded.',desc('The HAPPY lamp goes out briefly, then illuminates again.')],delayed);
 vc('ch7_car_go_home','07.104',[act('You provide your address.'),'Address recognized. Regrettably, your residence is outside our demonstration roadway. I recommend our Automatic Taxi Service. All the advantages of automatic motoring with the additional advantage of going somewhere.'],delayed);
 add('ch7_car_enjoy','07.105','car_interior','You find it rather relaxing to have absolutely no influence over your circumstances. You suppose that is what they mean by progress.',[next(delayed)]);
 add(suspension,'07.106','car_suspension',['The automobile slows before a particularly neglected stretch of roadway. Some of the potholes appear to have been deliberately excavated.',speak('We will now demonstrate our revolutionary Independent Passenger Suspension System. Conventional suspension systems attempt to compensate for irregularities in the road surface. Our engineers have approached the problem from an entirely different direction.'),act('Something clicks beneath your seat.'),speak('We have suspended the passengers independently of the automobile.'),'Your bench rises several inches.'],[
 a('remain','REMAIN SEATED.','ch7_car_comfort'),a('inspect','EXAMINE THE SUSPENSION MECHANISM.','ch7_car_suspension_inspect'),s('decline',"I'D PREFER NOT TO PARTICIPATE.",'ch7_car_decline_suspension'),a('feet','PLACE YOUR FEET FIRMLY ON THE FLOOR.','ch7_car_feet')
 ]);
 add('ch7_car_comfort','07.107','car_suspension',['The automobile descends into the first pothole. You don’t. For a brief moment, the experience is quite impressive. The automobile emerges from the pothole. Your seat descends. The two movements coincide rather abruptly.',speak('As you can see, we have successfully reduced two separate impacts to a single impact.')],[next('ch7_car_road_end')]);
 add('ch7_car_suspension_inspect','07.108','car_suspension',['Each bench is supported by a pair of telescoping hydraulic cylinders. A manufacturer’s plate reads INDEPENDENT PASSENGER SUSPENSION / Automatically adjusts to passenger weight / DO NOT REMOVE PASSENGER WHILE IN OPERATION.','You are becoming rather tired of machinery referring to you as a removable component.'],[
 s('how','HOW DOES IT WORK?','ch7_car_suspension_how',once('ch7_car_suspension_asked')),checked('change','ATTEMPT TO CHANGE SEATS.','car_seat_change','change','ch7_car_seat_change_attempted','ch7_car_seat_pass','ch7_car_seat_fail'),a('sit','SIT BACK.','ch7_car_road_end')
 ]);
 vc('ch7_car_suspension_how','07.108',['Your seat is constantly attempting to determine where you would be if the road were perfectly smooth. It then attempts to put you there. Occasional discrepancies are to be expected.'],'ch7_car_suspension_inspect');
 add('ch7_car_seat_pass','07.108','car_suspension',['You land neatly on the opposite bench.',speak('Passenger redistribution detected.'),'Both benches adjust their height. You are rewarded with precisely the same degree of comfort.'],[next('ch7_car_road_end')],{effects:[{if:FI(seat,'toilet'),set:{ch7_car_new_seat:'opposite'}},{if:FI(seat,'opposite'),set:{ch7_car_new_seat:'toilet'}},{if:FI('ch7_car_new_seat','toilet'),set:{[seat]:'toilet'}},{if:FI('ch7_car_new_seat','opposite'),set:{[seat]:'opposite'}}]});
 add('ch7_car_seat_fail','07.108','car_suspension',['The opposite bench rises just as you attempt to sit on it. You land beneath the folding table.',speak('Unconventional seating arrangement detected. Please be advised that this position is not independently suspended.')],[next('ch7_car_road_end')],effect({[seat]:'under_table'}));
 add('ch7_car_decline_suspension','07.109','car_suspension',[speak('Of course. Participation in our suspension demonstration is entirely voluntary.'),'Your bench descends.',speak('You are now experiencing conventional motoring.'),'The automobile strikes a pothole. Then another. Then something you suspect may once have been a pothole before undergoing considerable enlargement.',speak('Would you care to reconsider?')],[
 s('yes','YES, PLEASE.','ch7_car_reconsider_yes'),s('no','NO, THANK YOU.','ch7_car_reconsider_no')
 ]);
 vc('ch7_car_reconsider_yes','07.109',[act('Your bench rises again.'),'Thank you for your renewed confidence in modern engineering.',desc('You hadn’t intended to express anything of the sort.')],'ch7_car_road_end');
 vc('ch7_car_reconsider_no','07.109',['Very well. Your preference for discomfort has been recorded.',act('The automobile strikes another pothole.'),desc('You immediately regret establishing a preference.')],'ch7_car_road_end');
 add('ch7_car_feet','07.110','car_suspension',['You place both feet firmly on the floor. The automobile descends into a pothole. Your seat remains suspended. The lower and upper halves of your body are participating in two entirely different demonstrations.',speak('Resistance to passenger suspension detected. Increasing compensation.'),'Your bench rises farther.'],[
 a('lift','LIFT YOUR FEET.','ch7_car_feet_lift'),checked('resist','CONTINUE RESISTING.','car_suspension_resist','resist','ch7_car_resist_attempted','ch7_car_resist_pass','ch7_car_resist_fail'),s('stop','STOP COMPENSATING!','ch7_car_feet_stop')
 ]);
 vc('ch7_car_feet_lift','07.110',[act('The bench returns to its previous height.'),'Passenger cooperation restored.',desc('You wonder how many machines have congratulated you today for doing absolutely nothing.')],'ch7_car_road_end');
 vc('ch7_car_resist_pass','07.110',[act('You brace yourself against the floor. The suspension reaches its maximum extension and disengages.'),'Passenger weight exceeds demonstration parameters.',desc('You find this unnecessarily personal.')],'ch7_car_road_end');
 add('ch7_car_resist_fail','07.110','car_suspension','Your feet slide forward. The bench rises sharply. Your head strikes the padded ceiling. You have just experienced our supplementary passenger cushioning system.',[next('ch7_car_road_end')]);
 vc('ch7_car_feet_stop','07.110',['Certainly. Compensation discontinued.',act('The bench descends.'),'Please accept my apologies for the uncompensated portion of your journey.'],'ch7_car_road_end');
 add('ch7_car_road_end','07.107–110','car_interior',[
 desc('A little wave of coffee travels across the table and disappears into the ashtray.',F('ch7_car_coffee_table')),
 desc('You are pleased to discover that the coffee stain is no longer spreading.',F('ch7_car_coffee_shirt')),
 desc('The saucer rises into the air, rotates neatly and returns beneath the cup. Apparently, it was designed for that position after all.',F('ch7_car_coffee_covered')),
 desc('A small quantity of water emerges from beneath the toilet seat.',F('ch7_car_overflow')),
 desc('The curtain sways violently around the toilet bench.',F(curtain)),
 'The last of the potholes disappears behind you.'
 ],[next(finish)]);
 add(finish,'07.111','car_interior',['The road becomes smooth again. Both benches descend to their original positions. Outside, you recognize the exhibition building, the revolving platform and the salesman. He is standing almost exactly where you left him.',speak('We have arrived at our destination. Journey duration: four minutes. Distance traveled: approximately one mile. Net displacement: zero. Thank you for choosing the Automobile of Tomorrow.'),desc('You extricate yourself from beneath the table.',FI(seat,'under_table'))],[
 a('exit','EXIT THE AUTOMOBILE.',feedback),s('toilet','CAN I USE THE TOILET NOW?','ch7_car_finish_toilet'),s('point','WHAT WAS THE POINT OF THAT?','ch7_car_finish_point')
 ],effect({[completed]:true}));
 vc('ch7_car_finish_toilet','07.111',[speak('Personal convenience facilities are unavailable while stationary.',NF(disabled)),speak('Personal convenience facilities are currently undergoing assessment. Your interest in their continued operation has been noted.',F(disabled)),act('You open the passenger door.')],feedback);
 vc('ch7_car_finish_point','07.111',['You have successfully demonstrated that it is possible to travel without operating an automobile.',desc('HAPPY illuminates.'),'Where you travel is an entirely separate consideration.'],feedback);
 add(feedback,'07.112–113','automobile',[say(salesman,'Well! What did you think? Remarkable, isn’t it? Four minutes ago you were standing right here, wondering what it would be like to experience the future. And now here you are!')],[
 s('nowhere',"I HAVEN'T GONE ANYWHERE.",'ch7_car_feedback_nowhere',once('ch7_car_feedback_nowhere_asked')),s('toilet',"THERE'S SOMETHING WRONG WITH YOUR TOILET.",'ch7_car_feedback_toilet',once('ch7_car_feedback_toilet_asked')),s('taxi','TELL ME ABOUT THE AUTOMATIC TAXIS.','ch7_car_feedback_taxi',once('ch7_car_feedback_taxi_asked')),a('leave','LEAVE.',approach)
 ],{mode:'dialogue',speaker:salesman});
 sc('ch7_car_feedback_nowhere','07.112',["Well, no. It's a demonstration automobile. You wouldn't expect a demonstration refrigerator to come with a week's groceries, would you?",act('You stare at him.'),"Perhaps you'd be more interested in our taxi service."],feedback);
 // Compute precedence for mutually exclusive variant text: actual malfunction outranks selected mode.
 add('ch7_car_feedback_toilet','07.113','automobile',[
 say(salesman,"Ah, yes. We've had some difficulty distinguishing between passengers who have left the seat and passengers who are temporarily above it. We're hoping to resolve that before production begins.",F('ch7_car_automatic_malfunction')),
 say(salesman,"Oh, dear. That's going to affect the next demonstration of our waterproof upholstery.",F('ch7_car_overflow')),
 say(salesman,"I see you've discovered the industrial setting. We don't normally demonstrate that.",F('ch7_car_purge_activated')),
 say(salesman,'Well, it is rather difficult to demonstrate the convenience of something without inconveniencing somebody.',NF('ch7_car_actual_malfunction'))
 ],[next(feedback)],{mode:'dialogue',speaker:salesman,effects:[S({ch7_car_actual_malfunction:false}),...['ch7_car_automatic_malfunction','ch7_car_overflow','ch7_car_purge_activated'].map(f=>({if:F(f),set:{ch7_car_actual_malfunction:true}}))]});
 sc('ch7_car_feedback_taxi','07.113',['Same basic technology, of course. Rather less luxurious. No refreshments, entertainment or personal convenience facilities. But they can actually leave the exhibition grounds.',act('He points toward a nearby covered roadway.'),'Departures are just over there.'],feedback);
}
