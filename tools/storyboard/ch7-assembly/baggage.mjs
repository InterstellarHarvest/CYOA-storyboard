// 07.169–176, including receiving-side convergence from 07.148.
import {a,s,next,once,gate,effect,desc,say,S,F,NF,FI,H,checked,itemEntry} from './common.mjs';
export function buildBaggage(g){
 const {add,reply,fatal}=g;
 const att='ch7_baggage_attendant',voice='ch7_baggage_announcement',loader='ch7_loading_attendant';
 const fedora='ch7_brown_fedora',pass='pavilion_temporary_staff_pass',hook='park_boathook';
 const hub='ch7_baggage',intake='ch7_baggage_intake',carousel='ch7_baggage_carousel',sort='ch7_baggage_sorting',loading='ch7_baggage_loading';
 const hazard='ch7_baggage_conveyor_attempted',auth='ch7_baggage_board_authorized';
 add(hub,'07.169','baggage_exhibit',[
  'A series of conveyor belts carries brightly colored suitcases through an elaborate arrangement of rollers, mechanical arms and rotating platforms.',
  'AUTOMATIC BAGGAGE TRANSPORTATION\nYour belongings can be there before you are!',
  "You watch a brown suitcase disappear through a rubber curtain. Moments later, an identical suitcase emerges from another opening. You aren't entirely certain it is the same suitcase. An attendant stands beside the baggage intake counter."
 ],[a('attendant','APPROACH THE BAGGAGE ATTENDANT.','ch7_baggage_attendant'),a('intake','EXAMINE THE BAGGAGE INTAKE.',intake),a('carousel','INSPECT THE COLLECTION CAROUSEL.',carousel),a('leave','LEAVE THE EXHIBITION.','ch7_promenade')]);
 const questions=[
  ['home','HOME.',["Excellent! Will you be traveling with your belongings or independently of them?",say('you',"I'd prefer to travel with them."),"Then I would recommend arranging transportation for yourself separately. Your belongings needn't be inconvenienced simply because you're having difficulty getting somewhere."]],
  ['luggage',"I'M NOT ACTUALLY CARRYING ANY LUGGAGE.",[say(att,'Personal effects are generally considered baggage when accompanied by a person. Without the person, they become freight.',F('ch7_has_belongings')),say(att,'Oh! Then everything appears to be in order.',NF('ch7_has_belongings'))]],
  ['transport','CAN YOU TRANSPORT ME?',['Certainly not. Our equipment has been specifically designed for objects incapable of complaining about their treatment.']],
  ['how','HOW DOES THIS WORK?',['Our automatic system identifies, sorts, transports and delivers your luggage without human intervention. Simply place an article on the intake conveyor and our equipment will determine its requirements.',desc('You look toward the conveyor. You wonder whether those requirements will correspond to your own.')]]
 ];
 add('ch7_baggage_attendant','07.170','baggage_exhibit',[say(att,'Good afternoon! Where will your luggage be traveling today?'),'You look down at your belongings.'],[
  ...questions.map(([id,text])=>s(id,text,'ch7_baggage_q_'+id,once('ch7_baggage_q_'+id+'_asked'))),a('leave','STEP AWAY.',hub)
 ],{mode:'dialogue',speaker:att,pose:'default',...g.inventorySnapshot});
 for(const [id,,lines] of questions)reply('ch7_baggage_q_'+id,'07.170','baggage_exhibit',att,lines,'ch7_baggage_attendant');
 const hat=a('hat','USE BROWN FEDORA.','ch7_baggage_hat',once('ch7_baggage_hat_tested',H(fedora)));
 add(intake,'07.171','baggage_intake',[
  'You approach a waist-high conveyor belt leading into a chrome sorting machine.',
  'IDENTIFY - CLASSIFY - TRANSPORT',
  desc('A small brown demonstration suitcase sits beside the conveyor.',NF('ch7_baggage_demo_sent')),
  desc('A little indicator reads DELIVERY IN PROGRESS.',F('ch7_baggage_demo_sent'))
 ],[
  a('demo','PLACE THE DEMONSTRATION SUITCASE ON THE CONVEYOR.','ch7_baggage_demo',once('ch7_baggage_demo_sent')),
  hat,a('inspect','EXAMINE THE SORTING MACHINE.','ch7_baggage_machine',once('ch7_baggage_machine_seen')),a('away','STEP AWAY.',hub)
 ],{use:{[fedora]:itemEntry(hat,fedora,'use')}});
 add('ch7_baggage_demo','07.171','baggage_intake',[
  'The suitcase moves beneath a mechanical sensing apparatus. Several indicator lights illuminate.',
  say(voice,'Baggage successfully identified. Destination information unavailable. Selecting most appropriate destination.'),
  'The suitcase disappears into the machine. A little indicator reads DELIVERY IN PROGRESS.'
 ],[next(intake)]);
 add('ch7_baggage_hat','07.171','baggage_intake',['The machine examines your hat.',say(voice,'Incomplete consignment detected. Associated head not present.'),'The conveyor reverses and returns your hat. You decide not to provide the missing component.'],[next(intake)]);
 add('ch7_baggage_machine','07.171','baggage_intake',[
  'Through a reinforced glass panel, you can see mechanical arms sorting articles according to their shape and size.',
  'One conveyor leads toward the collection carousel. Another disappears through an opening marked OUTBOUND BAGGAGE. You wonder where that one goes.'
 ],[next(intake)]);
 add(carousel,'07.172','baggage_carousel',[
  'A circular conveyor carries an assortment of suitcases past you at regular intervals. Some are practically identical.',
  say(voice,'Please ensure that the baggage you collect is the baggage you intended to collect.')
 ],[a('collect','COLLECT THE DEMONSTRATION SUITCASE.','ch7_baggage_demo_claim',{if:{flag:'ch7_baggage_demo_sent',notFlag:'ch7_baggage_demo_claimed'},effects:S({ch7_baggage_demo_claimed:true})}),
  a('unclaimed','EXAMINE THE UNCLAIMED BAGGAGE.','ch7_baggage_unclaimed',once('ch7_baggage_unclaimed_seen')),
  a('enquiries','FOLLOW THE BAGGAGE ENQUIRIES SIGN.',sort,effect({ch7_baggage_entry:'public'})),a('intake','RETURN TO THE INTAKE AREA.',intake)]);
 add('ch7_baggage_demo_claim','07.172','baggage_carousel',[
  'You recognize the brown suitcase and lift it off the carousel. A bell rings.',say(voice,'Please verify the contents of your baggage.'),
  'You open the suitcase. Inside is a smaller brown suitcase. You open that one. Inside is a photograph of a suitcase. You close everything and return it to the carousel.'
 ],[next(carousel)]);
 add('ch7_baggage_unclaimed','07.172','baggage_carousel',[
  'Several suitcases have accumulated beside the conveyor.',
  'UNCLAIMED BAGGAGE WILL BE TRANSPORTED TO THE LOST PROPERTY DEPARTMENT FOR SUBSEQUENT LOSS.','You leave them alone.'
 ],[next(carousel)]);
 add('ch7_baggage_receiving_entry','07.148, 07.173','baggage_sorting','You follow the conveyor into the adjoining room.',[next(sort)],{effects:S({ch7_baggage_entry:'receiving'})});
 add(sort,'07.173','baggage_sorting',[
  'You enter a large industrial room filled with intersecting conveyor belts. One carries suitcases toward the collection carousel. Another leads through an automatic protective wrapping machine toward an outbound loading platform.',
  'A pedestrian walkway runs alongside the machinery.'
 ],[
  a('indicator','EXAMINE THE OUTBOUND DESTINATION INDICATOR.','ch7_baggage_indicator',once('ch7_baggage_destination_seen')),
  a('walk','FOLLOW THE PEDESTRIAN WALKWAY.',loading),
  a('conveyor','CLIMB ONTO THE OUTBOUND CONVEYOR.','ch7_baggage_wrap',gate(NF(hazard))),
  a('back_public','GO BACK.',carousel,gate(FI('ch7_baggage_entry','public'))),
  a('back_receiving','GO BACK.','ch7_mono_receiving',gate(FI('ch7_baggage_entry','receiving')))
 ]);
 add('ch7_baggage_indicator','07.173','baggage_sorting',['NEXT OUTBOUND BAGGAGE DELIVERY - MUNICIPAL TRANSPORTATION EXCHANGE','Apparently, the suitcases have somewhere to go.'],[next(sort)]);
 const leap=checked('jump','JUMP ONTO THE MAINTENANCE PLATFORM.','baggage_conveyor','jump',hazard,'ch7_baggage_escape','ch7_f08');
 const tool=checked('boathook','USE BOATHOOK - REACH THE PLATFORM RAILING.','baggage_conveyor','boathook',hazard,'ch7_baggage_escape','ch7_f08',{if:H(hook)});
 add('ch7_baggage_wrap','07.174','baggage_wrapping',[
  'The conveyor carries you toward a pair of enormous rotating drums.',
  say(voice,'Irregularly shaped baggage detected. Preparing consignment for protective packaging.'),
  'The drums begin to rotate. You notice a maintenance platform alongside the conveyor.'
 ],[leap,tool,a('remain','REMAIN MOTIONLESS.','ch7_f08',effect({[hazard]:true}))],{use:{[hook]:itemEntry(tool,hook,'use')}});
 add('ch7_baggage_escape','07.174','baggage_wrapping',[
  'You scramble onto the maintenance platform as the conveyor carries on beneath you.',
  say(voice,'Consignment removed prior to packaging.'),"You sincerely hope it doesn't come looking for you."
 ],[next(loading)],{effects:S({[auth]:true})});
 fatal('ch7_f08','07.174','baggage_wrapping',['The machine closes around you.',say(voice,'Preparing baggage for maximum storage efficiency.'),'The conveyor continues moving.'],'ch7_sealed_for_your_protection','SEALED FOR YOUR PROTECTION','Baggage prepared for convenient transportation and storage.','transportation/sealed_for_your_protection');
 const staff=a('pass','SHOW STAFF PASS.','ch7_baggage_staff',once('ch7_baggage_staff_shown',H(pass)));
 add(loading,'07.175','baggage_loading',[
  'A small motorized baggage vehicle stands beside the loading platform. Mechanical arms deposit suitcases onto its flat cargo bed. An attendant checks the outbound manifest.',
  say(loader,'Please stand clear. This vehicle is scheduled to depart shortly.')
 ],[s('destination','WHERE IS THIS GOING?','ch7_baggage_loading_destination',once('ch7_baggage_loading_asked')),
  s('exit','HOW DO I GET OUT OF HERE?','ch7_baggage_loading_exit',once('ch7_baggage_exit_asked')),staff,
  a('pedestrian','FOLLOW THE PEDESTRIAN SIGNS.','ch7_pedestrian_exit',gate(F('ch7_baggage_exit_asked'))),
  a('board','CLIMB ABOARD THE BAGGAGE VEHICLE.','ch7_baggage_vehicle',{if:{flag:auth,notFlag:'ch7_baggage_vehicle_departed'}}),
  a('return','RETURN TO THE EXHIBITION.',hub)
 ],{show:{[pass]:itemEntry(staff,pass,'show')}});
 reply('ch7_baggage_loading_destination','07.175','baggage_loading',loader,['Municipal Transportation Exchange.',desc('You look at the vehicle. It certainly seems more dependable than some of your previous transportation options.')],loading);
 reply('ch7_baggage_loading_exit','07.175','baggage_loading',loader,['Through the gate beside the loading yard. Follow the pedestrian signs.'],loading);
 reply('ch7_baggage_staff','07.175','baggage_loading',loader,[desc('The attendant examines your pass.'),'Oh! Personnel.', "You're welcome to accompany the consignment if you're responsible for its delivery.",desc('You find yourself acquiring responsibilities despite no longer being employed.')],loading,{effects:S({[auth]:true})});
 add('ch7_baggage_vehicle','07.176','baggage_vehicle',[
  'You settle yourself between two large suitcases. The baggage vehicle pulls away from the loading platform. You pass through a service gate, travel along a public road and eventually arrive at another municipal building.',
  'The vehicle stops. A loading mechanism begins transferring the suitcases. You climb down before it decides to transfer you as well.',
  'MUNICIPAL TRANSPORTATION EXCHANGE','You have finally managed to travel as a piece of baggage without actually becoming one.'
 ],[next('ch7_exchange_arrival')],{effects:S({ch7_baggage_vehicle_departed:true,ch7_exit_route:'transportation_exchange',ch7_exit_approach:'baggage'})});
}
