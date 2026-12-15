// Opening, information desk, departures board, sidewalk routes and lost property (07.01–56).
import {a,s,next,once,gate,effect,desc,say,act,S,F,NF,FI,H,itemEntry,checked} from './common.mjs';
export function buildOpening(g){
 const {add,reply,fatal,inventorySnapshot}=g, ext='ch7_exterior', conc='ch7_concourse', desk='ch7_information', prom='ch7_promenade', approach='ch7_auto_approach', board='ch7_departures', panel='ch7_departures_panel', selector='ch7_board_selector', actual='ch7_board_actual', boardMode='ch7_board_source';
 const info='ch7_information_attendant', walkatt='ch7_manual_demonstrator', maint='ch7_sidewalk_attendant', prop='ch7_lost_property_attendant';
 const ticket='ch7_single_journey_ticket', timetable='ch7_route27_timetable', screw='ch7_flathead_screwdriver', spoon='park_teaspoon', fedora='ch7_brown_fedora', peri='ch7_pocket_periscope', hook='park_boathook', clicker='timing_clicker', wood='ch6_educational_wooden_ball', rubber='rubber_band_ball', key='wc_key', notice='termination_notice';
 const sidewalks='ch7_sidewalks', leisure='ch7_leisurely', business='ch7_business', exec='ch7_executive', economy='ch7_executive_economy', execRide='ch7_executive_ride', cabinet='ch7_sidewalk_cabinet', locked='ch7_cabinet_locked', econ='ch7_exec_economy';
 const item=(c,id,suffix)=>({[id]:itemEntry(c,id,suffix)});
 const ir=(id,cp,lines,to,extra={})=>reply(id,cp,'information_desk',info,lines,to,extra);
 add('ch7_arrival','07.01–03','exterior',[
 desc('You follow the public walkway beyond the cafeteria.',FI('ch6_exit_route','public_walkway')),
 desc('You leave the digestive demonstration behind you and follow the path across the grounds.',FI('ch6_exit_route','exhibition_side')),
 desc('You follow the pavement outside the staff passage.',FI('ch6_exit_route','staff_passage')),
 desc('You leave the dispatch road and continue on foot.',FI('ch6_exit_route','dispatch_road')),
 'It has been a very long day. You have lost your job. You have been offered an extraordinary number of solutions to problems you did not know you had.',
 desc('For all your travels, you have nothing to show for them.',FI('ch7_inventory_bucket','none')),
 desc('You glance at the few things you have acquired along the way.',FI('ch7_inventory_bucket','light')),
 desc('You have acquired a curious assortment of things you never intended to own.',FI('ch7_inventory_bucket','moderate')),
 desc('You appear to have accumulated the contents of a small cupboard.',FI('ch7_inventory_bucket','many')),
 desc('You are beginning to resemble a person who is moving house.',FI('ch7_inventory_bucket','freight')),
 'You have a perfectly ordinary toilet at home. No permits. No demonstrations. No instructions. You would very much like to use it.'
 ],[next(ext)],{...inventorySnapshot,objective:'GET HOME'});
 add(ext,'07.01–03','exterior',['Ahead, an enormous sign crowns a collection of buildings and elevated tracks. THE WORLD OF TRANSPORTATION.','You consider the possibility that somebody here might know how to get you home.'],[
 a('enter','ENTER THE EXHIBITION.',conc),a('city','FOLLOW THE CITY CENTER ROAD.','ch7_city_road'),a('pedestrian','LOOK FOR THE PEDESTRIAN EXIT.','ch7_pedestrian_exit')
 ]);
 add(conc,'07.04','concourse',['Several large clocks disagree about the time. A mechanical departures board clatters above a circular information desk. Signs point toward passenger transportation.','ATTENTION, PLEASE. VISITORS WHO ARE NOT GOING ANYWHERE ARE REQUESTED TO KEEP MOVING.'],[
 a('information','APPROACH THE INFORMATION DESK.',desk),a('board','EXAMINE THE DEPARTURES BOARD.',board),a('transport','FOLLOW PASSENGER TRANSPORTATION SIGNS.',prom),a('back','GO BACK OUTSIDE.',ext)
 ]);
 const showNotice=a('notice','SHOW TERMINATION NOTICE.','ch7_information_ticket',{if:{has:notice,notFlag:'ch7_ticket_awarded'},effects:{set:{ch7_ticket_awarded:true},give:[ticket]}});
 add(desk,'07.05–13','information_desk',[say(info,'Good afternoon! How may we assist you with your transportation requirements?'),say(info,"Oh, good. They've finally fixed it.",FI(boardMode,'actual')),desc('She returns to her crossword.',FI(boardMode,'actual'))],[
 s('home','HOW DO I GET HOME?','ch7_info_home',once('ch7_info_home_asked')),s('quick','WHAT IS THE QUICKEST WAY OUT OF HERE?','ch7_info_quick',once('ch7_info_quick_asked')),s('bus','IS THERE A BUS INTO TOWN?','ch7_info_bus',once('ch7_info_bus_asked')),s('time','WHAT TIME IS IT?','ch7_info_time',once('ch7_info_time_asked')),
 s('express','WHAT IS THE EXPRESS SERVICE?','ch7_info_express',once('ch7_info_express_asked')),s('monorail','WHAT ABOUT THE MONORAIL?','ch7_info_mono',once('ch7_info_mono_asked')),showNotice,a('back','RETURN TO THE CONCOURSE.',conc)
 ],{mode:'dialogue',speaker:info,show:item(showNotice,notice,'ticket')});
 add('ch7_info_home','07.05–08','information_desk',[say(info,'Certainly! How did you arrive at the exhibition?')],[
 s('walk','I WALKED.','ch7_info_walk'),s('work','I CAME STRAIGHT FROM WORK.','ch7_info_work'),s('relevance','WHAT DOES THAT HAVE TO DO WITH IT?','ch7_info_relevance')
 ],{mode:'dialogue',speaker:info});
 ir('ch7_info_walk','07.06',['Ah! Independently operated transportation. The pedestrian exit is beyond the automobile exhibition. You can take one of our moving sidewalks.'],desk);
 ir('ch7_info_work','07.07',['I see. Perhaps you would prefer to take the municipal bus.'],desk);
 ir('ch7_info_relevance','07.08',['For our transportation records, naturally. If you prefer not to provide your arrival method, simply proceed to the pedestrian exit.'],desk);
 ir('ch7_info_quick','07.09',['The pedestrian exit is beyond the automobile exhibition. Our moving sidewalks are designed to save you the inconvenience of walking there.'],desk);
 ir('ch7_information_ticket','07.10',[act('You hold up your termination notice.'),'Oh, dear! In that case you are eligible for a complimentary single-journey transportation ticket.',act('She hands you a little printed ticket.'),'Valid for one continuous journey. Arrival at a destination is not guaranteed.'],desk);
 add('ch7_info_bus','07.11','information_desk',[say(info,'Certainly! Route 27. The municipal bus stop near the pedestrian exit has been temporarily relocated. Its shelter is currently on display at the Street Furniture of Tomorrow exhibition.')],[
 s('timetable','MAY I HAVE A TIMETABLE?','ch7_info_timetable',{if:NF('ch7_timetable_awarded'),effects:{give:[timetable],set:{ch7_timetable_awarded:true}}}),a('back','RETURN TO THE CONVERSATION.',desk)
 ],{mode:'dialogue',speaker:info});
 ir('ch7_info_timetable','07.11',[act('She hands you a printed timetable.'),'Departures every twenty minutes on weekdays. See the notice at the original stop for relocation details.'],desk);
 ir('ch7_info_express','07.12',['Our Pneumatic Express is an enlarged version of the pneumatic mail tube. It provides an entirely new perspective on the postal service.'],desk);
 ir('ch7_info_mono','07.12',['The monorail is our longest-established experimental transportation service.'],desk);
 ir('ch7_info_time','07.13',['The evening rush will commence as soon as it is announced.'],desk);
 add(board,'07.14–15','departures_board',[desc('Mechanical destination drums revolve. CITY CENTER: PLEASE INQUIRE / PLEASE WAIT / WAITING / THANK YOU.',NF('ch7_board_actual')),desc('Every row reads NO INFORMATION AVAILABLE.',F('ch7_board_actual'))],[
 a('wait','WAIT FOR THE DEPARTURES BOARD TO UPDATE.','ch7_board_wait',once('ch7_board_waited')),a('wait_again','WAIT.','ch7_board_wait_short',gate(F('ch7_board_waited'))),a('side','EXAMINE THE SIDE OF THE BOARD.',panel),a('desk','APPROACH THE INFORMATION ATTENDANT.',desk),a('back','RETURN TO THE CONCOURSE.',conc)
 ]);
 add('ch7_board_wait','07.15','departures_board',[desc('PLEASE INQUIRE. PLEASE WAIT. WAITING. THANK YOU.',NF('ch7_board_actual')),desc('NO INFORMATION AVAILABLE.',F('ch7_board_actual')),'You are no better informed.'],[next(board)]);
 add('ch7_board_wait_short','07.15','departures_board','Thank you for waiting.',[next(board)]);
 add(panel,'07.16–17','departures_panel',['The maintenance panel is open. A stool stands beside the mechanism.',desc('A small flathead screwdriver rests on the stool.',NF('ch7_screwdriver_acquired'))],[
 a('take','TAKE THE FLATHEAD SCREWDRIVER.','ch7_screwdriver_pickup',{if:NF('ch7_screwdriver_acquired'),effects:{give:[screw],set:{ch7_screwdriver_acquired:true}}}),a('mechanism','EXAMINE THE MECHANISM.',selector),a('back','RETURN TO THE FRONT OF THE BOARD.',board)
 ]);
 add('ch7_screwdriver_pickup','07.17','departures_panel','You pick up the screwdriver. You find its simplicity rather comforting. Turning it in one direction tightens things. Turning it in the other loosens them. You sincerely hope nobody is working on an improvement.',[next(panel)]);
 const checks=[['finger','TURN THE SELECTOR WITH YOUR FINGER.',null,panel],['spoon','USE TEASPOON.',spoon,board],['screwdriver','USE FLATHEAD SCREWDRIVER.',screw,conc]].map(([id,label,it,fail])=>checked(id,label,'board_selector',id,'ch7_board_'+id+'_attempted','ch7_board_'+id+'_pass','ch7_board_'+id+'_fail',{if:it?H(it):{}}));
 add(selector,'07.18','departures_selector',['A perforated paper loop passes through the mechanism. A recessed selector reads INFORMATION SOURCE / DEMO / ACTUAL.'],[...checks,a('back','LEAVE THE SELECTOR ALONE.',panel)],{use:{...item(checks[1],spoon,'source'),...item(checks[2],screw,'source')}});
 const toggle=[S({ch7_board_toggle_old:false}),{if:F('ch7_board_actual'),set:{ch7_board_toggle_old:true}},{if:F('ch7_board_toggle_old'),set:{ch7_board_actual:false,[boardMode]:'demo'}},{if:NF('ch7_board_toggle_old'),set:{ch7_board_actual:true,[boardMode]:'actual'}}];
 for(const [id,pass,fail,target] of [
 ['finger','With considerable effort, you manage to turn the selector. You examine your fingertip. It now has a small indentation.','You press your fingertip against the selector and twist. Your finger turns. The selector doesn’t. You take your hand out of the panel and examine your fingertip.',panel],
 ['spoon','The spoon fits surprisingly well. You turn the selector with a satisfying click.','The edge of the spoon slips out of the slot and strikes the surrounding panel. Somewhere inside the machine, a little bell rings. You walk around to the front. Nothing changes.',board],
 ['screwdriver','The selector turns precisely as intended. A refreshingly uneventful experience.','The screwdriver slips out of the slot. Apparently, even a screwdriver requires a certain degree of competence.',conc]
 ]){add('ch7_board_'+id+'_pass','07.18–19','departures_selector',[pass,desc('The drums stop. Every row rotates to NO INFORMATION AVAILABLE. You suspect this is the most accurate the board has been all day.',F('ch7_board_actual'))],[next(board)],{effects:toggle});add('ch7_board_'+id+'_fail','07.18','departures_panel',[fail,...(id==='screwdriver'?[say(info,'Please leave that to maintenance.')]:[])],[next(target)]);}
 add(prom,'07.20','promenade',['WALKING WITHOUT WALKING\nPut Your Feet Up While Standing Up!','Three independent moving sidewalks extend toward the automobile exhibition. An ordinary walkway runs alongside them. Signs point toward other transportation exhibitions.'],[
 a('sidewalks','EXAMINE THE MOVING SIDEWALKS.',sidewalks),a('walk','WALK NORMALLY.','ch7_manual_walk'),a('taxi','AUTOMATIC TAXI SERVICE.','ch7_taxi'),a('mono','MONORAIL OF TOMORROW.','ch7_monorail'),a('pneumatic','PNEUMATIC EXPRESS.','ch7_pneumatic'),a('baggage','AUTOMATIC BAGGAGE TRANSPORTATION.','ch7_baggage'),a('back','RETURN TO THE CONCOURSE.',conc)
 ]);
 add(sidewalks,'07.21','sidewalks',['LEISURELY / BUSINESS / EXECUTIVE.',desc('A supplementary sign on the Executive lane reads ECONOMY MODE.',F(econ))],[
 a('leisurely','BOARD THE LEISURELY SIDEWALK.',leisure),a('business','BOARD THE BUSINESS SIDEWALK.',business),a('executive','BOARD THE EXECUTIVE SIDEWALK.',exec,gate(NF(econ))),a('economy','BOARD THE EXECUTIVE SIDEWALK — ECONOMY.',economy,gate(F(econ))),a('controls','EXAMINE SPEED CONTROLS.',cabinet,gate(NF(locked))),a('locked','EXAMINE SPEED CONTROLS.','ch7_cabinet_locked_view',gate(F(locked))),a('walk','RECONSIDER WALKING.','ch7_manual_walk'),a('back','RETURN TO THE PROMENADE.',prom)
 ]);
 add(leisure,'07.22–27','leisurely_sidewalk',['You stand on the Leisurely sidewalk. An elderly woman walking beside it overtakes you. A little farther along, she stops to examine a display, resumes walking, and overtakes you again.'],[
 a('wait','WAIT UNTIL YOU ARRIVE.','ch7_leisurely_wait'),a('walk','WALK ALONG THE SIDEWALK.','ch7_leisurely_walk'),a('transfer','ATTEMPT TO TRANSFER TO BUSINESS.','ch7_leisurely_transfer',gate(NF('ch7_leisurely_transfer_attempted'))),a('man','TALK TO THE ELDERLY GENTLEMAN.','ch7_leisurely_gentleman',once('ch7_leisurely_gentleman_met'))
 ]);
 add('ch7_leisurely_wait','07.22','auto_approach','You finally arrive at the automobile exhibition. The woman is already eating an ice cream.',[next(approach)]);
 add('ch7_leisurely_walk','07.23','leisurely_sidewalk',['PLEASE DO NOT DUPLICATE THE SERVICE.','You reach the automobile exhibition.'],[next(approach)]);
 add('ch7_leisurely_transfer','07.24–25','leisurely_sidewalk','Business is moving considerably faster than Leisurely. You approach the dividing rail.',[
 checked('transfer','STEP ONTO THE BUSINESS SIDEWALK.','leisurely_transfer','transfer','ch7_leisurely_transfer_attempted','ch7_leisurely_transfer_pass','ch7_leisurely_transfer_fail'),a('decline','RECONSIDER.',leisure)
 ]);
 add('ch7_leisurely_transfer_pass','07.25','business_sidewalk','You manage to transfer to the faster sidewalk. The Leisurely sidewalk slips behind you.',[next(business)]);
 add('ch7_leisurely_transfer_fail','07.25','leisurely_sidewalk','Your trousers snag. You free them and spend the remainder of the journey sitting down. The automobile exhibition eventually arrives.',[next(approach)]);
 const gent='ch7_elderly_gentleman';
 add('ch7_leisurely_gentleman','07.26–27','leisurely_sidewalk',[say(gent,'Lovely way to spend the afternoon, isn’t it?')],[
 s('pleasure','WHERE ARE YOU GOING?','ch7_gent_pleasure',once('ch7_gent_pleasure_asked')),s('hat','WHERE IS YOUR HAT?','ch7_gent_hat',once('ch7_gent_hat_asked')),s('bus','HOW DID YOU GET HERE?','ch7_gent_bus',once('ch7_gent_bus_asked')),a('leave','LEAVE HIM TO HIS JOURNEY.','ch7_gent_leave')
 ],{mode:'dialogue',speaker:gent});
 for(const [id,lines] of Object.entries({pleasure:["Nowhere in particular! My wife's looking at the automobiles. I rather enjoy going round."],hat:['Lost it on the Business sidewalk. They collect hats and things at the far end.'],bus:['By bus. You can find the pedestrian exit beyond the automobiles.']}))reply('ch7_gent_'+id,'07.26–27','leisurely_sidewalk',gent,lines,'ch7_leisurely_gentleman');
 add('ch7_gent_leave','07.27','auto_approach','You arrive at the automobile exhibition. The gentleman decides to go round again.',[next(approach)]);
 add(business,'07.28–31','business_sidewalk',['Your feet depart before the rest of you. Several hats lie beside the railing. PREPARE TO DISEMBARK / The stationary floor is traveling toward you at considerable speed.'],[
 a('rail','DISMOUNT USING THE HANDRAIL.','ch7_business_rail'),checked('run','RUN OFF THE END.','business_dismount','run','ch7_business_run_attempted','ch7_business_run_pass','ch7_business_run_fail'),
 a('transfer','TRANSFER TO EXECUTIVE.','ch7_business_exec_transfer',{if:{notFlag:'ch7_business_transfer_attempted'}}),a('hat','TRY TO RETRIEVE A HAT.','ch7_business_hat',gate(NF('ch7_hat_attempted')))
 ]);
 add('ch7_business_rail','07.28','auto_approach','You hold tightly to the handrail and step onto stationary ground. You feel unusually accomplished.',[next(approach)]);
 add('ch7_business_run_pass','07.29','auto_approach','You dismount gracefully. Reflexively, you wait for the applause.',[next(approach)]);
 add('ch7_business_run_fail','07.29','auto_approach',[desc('You land inside a promotional tire. It settles around your waist. A salesman helps you out.')],[next(approach)]);
 add('ch7_business_exec_transfer','07.30','business_sidewalk','The Executive sidewalk is moving at a remarkable speed.',[
 checked('transfer','TRANSFER TO EXECUTIVE.','business_executive_transfer','transfer','ch7_business_transfer_attempted',execRide,'ch7_f01_transfer',{if:NF(econ)}),a('economy','TRANSFER TO EXECUTIVE ECONOMY.',economy,gate(F(econ))),a('decline','RECONSIDER.',business)
 ]);
 // Separate active-speed flag to combine with the shared one-attempt gate.
 g.nodes['ch7_business_exec_transfer'].effects=[S({ch7_exec_standard:true}),{if:F(econ),set:{ch7_exec_standard:false}}];
 g.nodes['ch7_business_exec_transfer'].choices[0].if.flag='ch7_exec_standard';
 const reach=checked('reach','REACH FOR THE HAT.','hat_retrieval','reach','ch7_hat_attempted','ch7_hat_pass','ch7_hat_fail');
 const hookHat=checked('hook','USE BOATHOOK.','hat_retrieval','boathook','ch7_hat_attempted','ch7_hat_pass','ch7_hat_fail',{if:H(hook)});
 add('ch7_business_hat','07.31','business_sidewalk','A brown felt fedora is about to disappear into the next lane.',[reach,hookHat,a('decline','LEAVE THE HAT.','ch7_hat_decline',effect({ch7_hat_attempted:true}))],{use:item(hookHat,hook,'hat')});
 add('ch7_hat_pass','07.31','business_sidewalk','You catch the brown fedora and make it to stationary ground.',[next(approach)],{effects:{give:[fedora]}});
 add('ch7_hat_fail','07.31','business_sidewalk','The fedora disappears onto the Executive sidewalk. You reach the automobile exhibition without it.',[next(approach)]);
 add('ch7_hat_decline','07.31','business_sidewalk','You leave the hat to its own journey and dismount at the automobile exhibition.',[next(approach)]);
 const click=a('clicker','USE TIMING CLICKER.','ch7_exec_clicker',once('ch7_exec_clicker_prepared',{has:clicker}));
 const ball=a('wood','USE EDUCATIONAL WOODEN BALL.','ch7_exec_wood',{if:{has:wood,notFlag:'ch7_exec_wood_prepared'},effects:{take:[wood],set:{ch7_exec_wood_prepared:true,ch7_wood_in_transit:true}}});
 const rubberTest=checked('rubber','USE RUBBER-BAND BALL.','executive_rubber_band_test','ball','ch7_exec_rubber_attempted','ch7_exec_rubber_pass','ch7_exec_rubber_fail',{if:H(rubber)});
 add(exec,'07.32–35','executive_entrance',['COMMIT FULLY WHEN BOARDING\nManagement cannot accommodate partial commitments.','The yellow marks at the boarding platform seem continuous.'],[
 checked('board','BOARD THE EXECUTIVE SIDEWALK.','executive_board','board','ch7_exec_board_attempted',execRide,'ch7_f01_board'),a('prepare','INSPECT THE BOARDING PLATFORM.','ch7_exec_preparation'),a('back','RECONSIDER.',sidewalks)
 ]);
 add('ch7_exec_preparation','07.33–35','executive_entrance','You watch the yellow marks rush past. It is difficult to judge their speed.',[
 click,ball,rubberTest,a('back','RETURN TO THE BOARDING POINT.',exec)
 ],{use:{...item(click,clicker,'prep'),...item(ball,wood,'prep'),...item(rubberTest,rubber,'prep')}});
 add('ch7_exec_clicker','07.33','executive_entrance','You time the yellow marks. You have a considerably better idea when to step.',[next('ch7_exec_preparation')]);
 add('ch7_exec_wood','07.34','executive_entrance','You place the wooden ball on the moving sidewalk. It shoots away. A distant wooden clatter comes from the automobile exhibition.',[next('ch7_exec_preparation')]);
 add('ch7_exec_rubber_pass','07.35','executive_entrance','The rubber-band ball bounces back into reach. You catch it. At least you know what the sidewalk does to things dropped onto it.',[next('ch7_exec_preparation')],effect({ch7_exec_rubber_prepared:true}));
 add('ch7_exec_rubber_fail','07.35','executive_entrance','The ball disappears at extraordinary speed. You step back.',[next(sidewalks)],{effects:{take:[rubber]}});
 add(execRide,'07.36–39','executive_sidewalk',['The exhibits pass at a remarkable speed. A sign informs you that you have approximately three seconds to enjoy the remainder of your journey.'],[
 checked('rail','GRAB THE HANDRAIL AND DISMOUNT.','executive_dismount','handrail','ch7_exec_rail_attempted','ch7_exec_rail_pass','ch7_f02'),checked('tire','JUMP INTO THE TIRE DISPLAY.','executive_dismount','tire','ch7_exec_tire_attempted','ch7_exec_tire_pass','ch7_f03'),a('stop','PRESS THE EMERGENCY STOP.','ch7_exec_stop')
 ]);
 add(economy,'07.32–39','executive_sidewalk','The Executive sidewalk carries you along at its newly reduced speed. You step off at the automobile exhibition without difficulty.',[next(approach)]);
 add('ch7_exec_rail_pass','07.37','auto_approach','You seize the handrail and manage to dismount. The world resumes its customary speed.',[next(approach)]);
 add('ch7_exec_tire_pass','07.38','auto_approach',['You land inside a large tractor tire and roll to a stop.','A salesman congratulates you on demonstrating its shock-absorbing qualities.'],[next(approach)]);
 add('ch7_f01_transfer','07.30','executive_sidewalk','The Executive sidewalk accepts your shoes. The rest of you is not traveling at executive speed.',[next('ch7_f01')]);
 add('ch7_f01_board','07.32','executive_sidewalk','Your shoes disappear toward the automobile exhibition. You do not accompany them.',[next('ch7_f01')]);
 fatal('ch7_f01','07.30–32','executive_sidewalk','Your shoes arrive at the automobile exhibition ahead of you.','ch7_executive_speed','EXECUTIVE SPEED','Thank you for choosing our fastest service.','ch7_executive_speed');
 fatal('ch7_f02','07.37','executive_sidewalk','The sidewalk completes its circuit. So do you.','ch7_return_service','RETURN SERVICE','Continuous service for your convenience.','ch7_return_service');
 fatal('ch7_f03','07.38','executive_sidewalk','You put your faith in the cushioning properties of reinforced concrete.','ch7_display_model_only','DISPLAY MODEL ONLY','Actual product may differ from illustration.','ch7_display_model_only');
 add('ch7_exec_stop','07.39–40','executive_sidewalk',['You press the emergency stop. The sidewalk slides to a halt. You walk the remaining distance. A maintenance attendant approaches.',say(maint,'Did you have an emergency?')],[
 s('yes','YES.','ch7_exec_emergency_yes'),s('trying','I WAS TRYING TO GET OFF.','ch7_exec_emergency_trying'),s('over',"IT'S OVER NOW.",'ch7_exec_emergency_over')
 ]);
 for(const [id,line] of Object.entries({yes:'Our first confirmed emergency today. We have had several suspected emergencies.',trying:'We have received complaints about difficulty disembarking. We are considering moving the automobile exhibition farther away.',over:'Emergency reported and resolved.'}))reply('ch7_exec_emergency_'+id,'07.40','executive_sidewalk',maint,[line,act('The attendant restarts the sidewalk.')],approach);
 add(cabinet,'07.41–43','sidewalk_controls',['PEDESTRIAN VELOCITY CONTROL\nADJUST ONLY WHEN PASSENGERS ARE IN MOTION.'],[
 a('leisure','INCREASE LEISURELY SPEED.','ch7_cabinet_leisure',once('ch7_cabinet_leisure_used')),a('reduce','REDUCE EXECUTIVE SPEED.','ch7_cabinet_reduce',{if:NF(econ),effects:S({[econ]:true})}),a('equal','EQUALIZE ALL THREE SPEEDS.','ch7_cabinet_equal',once('ch7_cabinet_equalized')),a('back','LEAVE IT ALONE.',sidewalks)
 ]);
 add('ch7_cabinet_leisure','07.41','sidewalk_controls',['The elderly passengers on the Leisurely sidewalk are delighted. WHEEEEEEE!','A maintenance attendant restores the original setting.'],[next(cabinet)]);
 add('ch7_cabinet_reduce','07.42','sidewalk_controls','The Executive sidewalk slows. A new indicator lights: ECONOMY MODE.',[next(cabinet)]);
 add('ch7_cabinet_equal','07.43','sidewalk_controls',[say(maint,'How are people supposed to know which service they are using?'),'The queues become confused.'],[
 s('same',"THEY'RE ALL GOING TO THE SAME PLACE.",'ch7_cabinet_same'),s('signs','CHANGE THE SIGNS.','ch7_cabinet_signs'),a('leave','WALK AWAY.','ch7_cabinet_relock')
 ]);
 reply('ch7_cabinet_same','07.43','sidewalk_controls',maint,["They're supposed to get there differently."],'ch7_cabinet_relock');
 reply('ch7_cabinet_signs','07.43','sidewalk_controls',maint,['That is a different department.'],'ch7_cabinet_relock');
 add('ch7_cabinet_relock','07.43','sidewalk_controls','The attendant restores the original settings and locks the cabinet.',[next(sidewalks)],effect({[locked]:true,[econ]:false}));
 const keyChoice=a('key','USE FACILITIES KEY.','ch7_cabinet_key',gate(H(key)));
 const cabinetScrew=checked('screw','USE FLATHEAD SCREWDRIVER.','cabinet_open','screwdriver','ch7_cabinet_screw_attempted','ch7_cabinet_screw_pass','ch7_cabinet_screw_fail',{if:H(screw)});
 add('ch7_cabinet_locked_view','07.44','sidewalk_controls',['PLEASE DO NOT IMPROVE THE EQUIPMENT.'],[keyChoice,cabinetScrew,a('back','LEAVE IT ALONE.',sidewalks)],{use:{...item(keyChoice,key,'cabinet'),...item(cabinetScrew,screw,'cabinet')}});
 add('ch7_cabinet_key','07.44','sidewalk_controls','The facilities key turns. Apparently, it opens everything except the thing you originally wanted it to open.',[next(cabinet)],effect({[locked]:false}));
 add('ch7_cabinet_screw_pass','07.44','sidewalk_controls','You release the latch with the screwdriver.',[next(cabinet)],effect({[locked]:false}));
 add('ch7_cabinet_screw_fail','07.44','sidewalk_controls','You succeed in scratching the cabinet. The latch remains closed.',[next(sidewalks)]);
 const walking='ch7_manual_walk';
 add(walking,'07.45–48','manual_walkway',['MANUAL TRANSPORTATION\nDemonstration Area.','A young uniformed attendant stands beside a painted starting line with a stopwatch.',say(walkatt,'Ready when you are!')],[
 s('ready','READY FOR WHAT?','ch7_manual_ready'),a('bypass','WALK PAST HIM.',approach),s('reverse','WOULD YOU LIKE ME TO TIME YOU INSTEAD?','ch7_manual_reverse')
 ]);
 add('ch7_manual_ready','07.46–48','manual_walkway',[say(walkatt,'For the Manual Transportation demonstration!')],[
 a('walk','WALK.','ch7_manual_normal'),a('run','RUN.','ch7_manual_run'),a('backward','WALK BACKWARD.','ch7_manual_backward'),s('reverse','WOULD YOU LIKE ME TO TIME YOU INSTEAD?','ch7_manual_reverse'),a('decline','DECLINE.',approach)
 ]);
 reply('ch7_manual_normal','07.46','manual_walkway',walkatt,['Thirty-eight seconds! Considerably faster than we expected.'],approach);
 reply('ch7_manual_run','07.47','manual_walkway',walkatt,['I’m afraid that invalidates the walking test.'],approach);
 reply('ch7_manual_backward','07.48','manual_walkway',walkatt,['Negative journey recorded.'],approach);
 const showClick=a('clicker','SHOW TIMING CLICKER.','ch7_manual_clicker',once('ch7_manual_clicker_shown',{has:clicker}));
 add('ch7_manual_reverse','07.48–49','manual_walkway',[say(walkatt,'Do you have any experience in timing manual transportation?')],[
 s('experience','YES.','ch7_manual_time'),s('easy','HOW HARD CAN IT BE?','ch7_manual_time'),showClick,a('decline','DECLINE.',approach)
 ],{show:item(showClick,clicker,'manual')});
 reply('ch7_manual_clicker','07.49','manual_walkway',walkatt,['Excellent! You appear to have the appropriate equipment.'],'ch7_manual_time');
 add('ch7_manual_time','07.49–50','manual_walkway',['The attendant hands you his stopwatch. He walks the length of the demonstration area. Thirty-six seconds.'],[
 s('actual','THIRTY-SIX SECONDS.','ch7_manual_actual'),s('six','SIX SECONDS. ACCEPTED.','ch7_manual_six'),s('again','ANOTHER ATTEMPT, PLEASE.','ch7_manual_again')
 ]);
 reply('ch7_manual_actual','07.50','manual_walkway',walkatt,['Faster than the Leisurely service!',act('You return his stopwatch.')],approach);
 reply('ch7_manual_six','07.50','manual_walkway',walkatt,['Excellent! I’ll inform the Executive Transportation department.',act('You return his stopwatch.')],approach);
 add('ch7_manual_again','07.50','manual_walkway','He prepares to make another attempt. You return his stopwatch and continue toward the automobile exhibition.',[next(approach)]);
 add(approach,'07.51','auto_approach',['You arrive at the automobile exhibition. A gleaming automobile revolves on a platform beside a lost-property table. A sign points toward the pedestrian exit.'],[
 a('lost','EXAMINE LOST PROPERTY.','ch7_lost_property'),a('auto','APPROACH THE AUTOMOBILE DISPLAY.','ch7_automobile'),a('pedestrian','FOLLOW THE PEDESTRIAN EXIT SIGN.','ch7_pedestrian_exit'),a('back','RETURN ALONG THE ORDINARY WALKWAY.',prom)
 ]);
 const property='ch7_lost_property';
 const hatShow=a('fedora','SHOW BROWN FEDORA.','ch7_lost_hat',{if:H(fedora)});
 add(property,'07.52–55','lost_property',[say(prop,'Most of our lost property comes from the Executive sidewalk.'),'The attendant sorts several mismatched shoes. Unclaimed property is sent to the auction hall at the end of the day.'],[
 a('wood','RECOVER THE EDUCATIONAL WOODEN BALL.','ch7_lost_wood',{if:{flag:'ch7_wood_in_transit',lacks:wood},effects:{give:[wood],set:{ch7_wood_in_transit:false}}}),hatShow,a('unclaimed','EXAMINE UNCLAIMED PROPERTY.','ch7_unclaimed'),a('back','STEP AWAY.',approach)
 ],{show:item(hatShow,fedora,'property')});
 add('ch7_lost_wood','07.53','lost_property','A tag reads DESCRIPTION: ROUND. You recognize the little wooden ball.',[next(property)]);
 add('ch7_lost_hat','07.54–55','lost_property',[say(prop,'Business sidewalk. Would you like to leave it here?')],[
 a('leave','LEAVE THE FEDORA.','ch7_lost_hat_left',{effects:{take:[fedora]}}),a('keep','KEEP THE FEDORA.',property)
 ]);
 reply('ch7_lost_hat_left','07.55','lost_property',prop,['Thank you. We’ll add it to the lost-property collection.'],property);
 add('ch7_unclaimed','07.56','lost_property',['Three left shoes. A pair of lensless spectacles. A toupee tagged DESCRIPTION: UNKNOWN ANIMAL.',desc('The attendant offers you a little pocket periscope.',NF('ch7_periscope_acquired'))],[
 a('take','TAKE THE POCKET PERISCOPE.','ch7_periscope_pickup',{if:NF('ch7_periscope_acquired'),effects:{give:[peri],set:{ch7_periscope_acquired:true}}}),s('lost','WHERE DID SOMEBODY LOSE THAT?','ch7_periscope_lost',once('ch7_periscope_lost_asked')),a('other','EXAMINE THE OTHER BELONGINGS.','ch7_property_other',once('ch7_property_other_seen')),a('leave','LEAVE THE UNCLAIMED PROPERTY.',property)
 ]);
 add('ch7_periscope_pickup','07.56','lost_property','You take the compact little two-mirror device.',[next('ch7_unclaimed')]);
 reply('ch7_periscope_lost','07.56','lost_property',prop,['That came off the Business sidewalk.'],'ch7_unclaimed');
 add('ch7_property_other','07.56','lost_property','You decide against taking any of the left shoes.',[next('ch7_unclaimed')]);
}
