// 07.151–168, full draft dispatch/return/delivery fragment.
import {a,s,next,once,gate,effect,desc,say,S,F,NF,FI,H,checked,itemEntry} from './common.mjs';
export function buildPneumatic(g) {
 const {add,reply,fatal,inventorySnapshot}=g;
 const attendant='ch7_pneumatic_attendant', voice='ch7_pneumatic_announcement', clerk='ch7_parcel_clerk';
 const ticket='ch7_single_journey_ticket', spoon='park_teaspoon', staff='pavilion_temporary_staff_pass';
 const hub='ch7_pneumatic', dispatch='ch7_pneumatic_dispatch', capsule='ch7_pneumatic_capsule', demo='ch7_pneumatic_demo_arrival', map='ch7_pneumatic_map';
 const started='ch7_pneumatic_started',label='ch7_pneumatic_label',tight='ch7_pneumatic_tight',secured='ch7_pneumatic_secured',braced='ch7_pneumatic_braced';
 const known='ch7_pneumatic_button_known',divert='ch7_pneumatic_divert',upright='ch7_pneumatic_upright',central='ch7_pneumatic_central',residential='ch7_pneumatic_residential';
 const setDestination=(dest)=>({[residential]:dest==='residential',[central]:dest==='central'});
 const initial=(dest)=>({...setDestination(dest),[label]:'standard',[tight]:false,[secured]:false,[braced]:false,[divert]:false,[upright]:false});
 add(hub,'07.151','pneumatic_exterior',[
  'Enormous tubes rise and curve over the building before disappearing beneath the pavement.',
  'PNEUMATIC EXPRESS\nWHY TRAVEL WHEN YOU CAN BE DELIVERED?\nTHE SPEED OF COMMUNICATION. THE CONVENIENCE OF POSTAGE.',
  'Another rushing sound passes through the pipes. You wonder whether that was somebody.'
 ],[a('dispatch','APPROACH THE DISPATCH ATTENDANT.',dispatch),a('capsule','EXAMINE THE PASSENGER CAPSULE.',capsule),a('arrivals','EXAMINE THE ARRIVALS TERMINAL.',demo),a('map','EXAMINE THE DESTINATION BOARD.',map),a('leave','RETURN TO THE PROMENADE.','ch7_promenade')]);
 const inquiries=[
  ['home','I JUST WANT TO GET HOME.',['Certainly! Is your residence equipped with a pneumatic receiving terminal?',desc('You shake your head.'),"Not to worry. We offer a collection service at several convenient municipal locations. You simply collect yourself upon arrival!"]],
  ['how','HOW DOES THIS WORK?',['The principle is remarkably simple. We place you inside a protective capsule, establish a considerable difference in air pressure and allow nature to take its course. In many respects, you are already familiar with the technology. Have you ever used a drinking straw?',desc('You suddenly feel a considerable amount of sympathy for the contents of a drinking straw.')]],
  ['safe','IS IT SAFE?',['Oh, absolutely! Our capsules have been tested extensively using delicate glassware.',desc('He produces a small porcelain cup.'),'This particular cup has made the journey seventeen times!',desc('The cup has no handle. You decide against asking about it.')]],
  ['cost','HOW MUCH DOES IT COST?',['Ordinary dispatch charges are determined by weight and destination. However, we are currently offering complimentary passenger transportation as part of our public demonstration program. We still have to weigh you, of course. The machinery needs to know how enthusiastically to propel you.']]
 ];
 const showTicket=a('ticket','SHOW SINGLE-JOURNEY TICKET.','ch7_pneumatic_ticket',once('ch7_pneumatic_ticket_shown',H(ticket)));
 add(dispatch,'07.152','pneumatic_dispatch',[say(attendant,'Good afternoon! Are you sending something today?'),desc('You glance toward the passenger capsule.'),say(attendant,'Or will you be sending yourself?')],[
  ...inquiries.map(([id,text])=>s(id,text,'ch7_pneumatic_q_'+id,once('ch7_pneumatic_q_'+id+'_asked'))),
  showTicket,a('destination','EXAMINE THE DESTINATION BOARD.',map),a('leave','STEP AWAY FROM THE COUNTER.',hub)
 ],{mode:'dialogue',speaker:attendant,pose:'default',show:{[ticket]:itemEntry(showTicket,ticket,'show')}});
 for(const [id,,lines] of inquiries)reply('ch7_pneumatic_q_'+id,'07.152','pneumatic_dispatch',attendant,lines,id==='home'?map:dispatch);
 reply('ch7_pneumatic_ticket','07.152','pneumatic_dispatch',attendant,['Ah! A passenger transportation ticket.',desc('He examines both sides.'),'Unfortunately, our department operates under the municipal parcel delivery scheme. Technically speaking, you cease to be a passenger when we put you inside the capsule.',desc('He returns your ticket. You find this distinction somewhat troubling.')],dispatch);
 add(capsule,'07.153','pneumatic_capsule',[
  'An aluminum capsule rests on a horizontal cradle. It has two rubber rings, a hinged upper half, a reclining upholstered seat and an adjustable restraint.',
  'PERSONAL DISPATCH CAPSULE\nCAPACITY: ONE STANDARD ADULT\nREUSABLE CONTAINER - RETURN AFTER DELIVERY',
  'You have seen more inviting containers for sandwiches.'
 ],[a('restraint','EXAMINE THE RESTRAINT.','ch7_pneumatic_restraint',once('ch7_pneumatic_restraint_seen')),
  a('vents','EXAMINE THE VENTILATION HOLES.','ch7_pneumatic_vents',once('ch7_pneumatic_vents_seen')),
  a('lid','EXAMINE INSIDE OF THE LID.','ch7_pneumatic_lid',once(known)),
  s('out','HOW DO I GET OUT?','ch7_pneumatic_lid_open',once('ch7_pneumatic_how_out_asked')),
  a('leave','STEP AWAY.',hub)]);
 add('ch7_pneumatic_restraint','07.153','pneumatic_capsule',['The padded bar resembles an amusement ride restraint. SECURE CONTENTS BEFORE DISPATCH.',say(attendant,"That's particularly important when we send things around corners."),"You hadn't given much consideration to corners until now."],[next(capsule)]);
 add('ch7_pneumatic_vents','07.153','pneumatic_capsule',['You count six small holes.',say(attendant,"We've made several modifications to accommodate the requirements of living contents."),desc('You point toward the holes.'),say(attendant,'Yes! Those are among the most significant.'),'You wonder what the other modifications might be.'],[next(capsule)]);
 add('ch7_pneumatic_lid','07.153','pneumatic_capsule',[
  'INSTRUCTIONS FOR CONTENTS\nRemain securely restrained. Keep personal belongings away from ventilation openings. Do not attempt to determine your orientation during dispatch. Await collection.',
  'Beside the notice is a large illuminated DELIVERY ACKNOWLEDGEMENT button. You make a mental note of it.'
 ],[next(capsule)]);
 reply('ch7_pneumatic_lid_open','07.153','pneumatic_dispatch',attendant,['The receiving terminal opens the capsule automatically upon successful delivery. There is no need for the contents to concern themselves with the opening procedure.',desc("You are becoming increasingly uncomfortable with being referred to as the contents.")],capsule);
 add(demo,'07.154','pneumatic_receiving_demo',[
  'A descending tube curves into a horizontal receiving chamber. A padded cradle holds a demonstration capsule.',
  'PASSENGER COLLECTION POINT\nPLEASE COLLECT YOURSELF PROMPTLY UPON ARRIVAL',
  desc('A bell rings. The capsule shudders and rolls onto the cradle. The indicator changes from AWAITING DELIVERY to DELIVERED.',NF('ch7_pneumatic_demo_open')),
  desc('The opened capsule contains a department-store mannequin.',F('ch7_pneumatic_demo_open'))
 ],[
  a('wait','WAIT FOR THE CAPSULE TO OPEN.','ch7_pneumatic_demo_wait',{if:{notFlag:'ch7_pneumatic_demo_waited',flagIs:['ch7_pneumatic_demo_open',false]},effects:S({ch7_pneumatic_demo_waited:true})}),
  a('label','EXAMINE THE DELIVERY LABEL.','ch7_pneumatic_demo_label',once('ch7_pneumatic_demo_label_seen')),
  a('button','PRESS COLLECTION BUTTON.','ch7_pneumatic_demo_button',once('ch7_pneumatic_demo_open')),
  a('mechanism','EXAMINE THE RECEIVING MECHANISM.','ch7_pneumatic_demo_mechanism',once('ch7_pneumatic_demo_mechanism_seen')),
  a('return','RETURN TO THE DISPATCH AREA.',hub)
 ],{effects:[{if:NF('ch7_pneumatic_demo_open'),set:{ch7_pneumatic_demo_open:false}}]});
 add('ch7_pneumatic_demo_wait','07.154','pneumatic_receiving_demo',[
  'A minute passes.',say(voice,'An uncollected delivery is awaiting collection. Please collect your delivery. Uncollected deliveries will be returned to sender.'),
  'The capsule remains closed. You wonder how somebody inside it is supposed to collect it.'
 ],[next(demo)]);
 add('ch7_pneumatic_demo_label','07.154','pneumatic_receiving_demo',['PNEUMATIC EXPRESS\nCONTENTS: DEMONSTRATION PASSENGER\nHANDLING: FRAGILE\nDELIVERY STATUS: SUCCESSFUL\nTHIS END FIRST','The arrow is upside down.'],[next(demo)]);
 add('ch7_pneumatic_demo_button','07.154','pneumatic_receiving_demo',[
  'The green button disengages the clamps. The lid opens. A department-store mannequin in a business suit and tie lies inside, its head neatly beside its feet.',
  say(voice,'Delivery successfully completed! Thank you for choosing Pneumatic Express.'),
  "You examine the mannequin's detached head. You sincerely hope it was dispatched in this condition."
 ],[next(demo)]);
 add('ch7_pneumatic_demo_mechanism','07.154','pneumatic_receiving_demo',['A spring assembly absorbs the impact. A mechanical SUCCESSFUL DELIVERIES counter reads 00847. There does not appear to be a corresponding counter for the condition of the contents.',"You are beginning to understand the department's definition of success."],[next(demo)]);
 add(map,'07.155','pneumatic_map',[
  'An illuminated board shows colored lines extending from the exhibition toward several receiving terminals.',
  'MUNICIPAL PNEUMATIC NETWORK\nDIRECT DELIVERY TO DESIGNATED RECEIVING TERMINALS\nCondition of contents may vary upon arrival.'
 ],[
  a('residential','EXAMINE THE RESIDENTIAL COLLECTION POINT.','ch7_pneumatic_map_residential'),
  a('exchange','EXAMINE THE MUNICIPAL TRANSPORTATION EXCHANGE.','ch7_pneumatic_map_exchange'),
  a('central','EXAMINE THE CENTRAL PARCEL OFFICE.','ch7_pneumatic_map_central',once('ch7_pneumatic_central_seen')),
  s('home','CAN YOU DELIVER ME DIRECTLY TO MY HOUSE?','ch7_pneumatic_map_home',once('ch7_pneumatic_house_asked')),
  a('leave','STEP AWAY.',hub)
 ]);
 for(const [dest,text] of [
  ['residential',[say(attendant,'An excellent choice! All deliveries to residential collection points are held until collected by the intended recipient. In this particular instance, that would be yourself.'),'You recognize several streets in the illustration of the residential neighborhood.']],
  ['exchange',[say(attendant,'A very popular destination! Our receiving terminal is conveniently located within the building. We can deliver you directly into the municipal transportation system!'),"You aren't entirely sure you want to be inside the municipal transportation system. You've spent most of the day trying to get out of it."]]
 ])add('ch7_pneumatic_map_'+dest,'07.155','pneumatic_map',text,[
  a('select','SELECT THIS DESTINATION.','ch7_pneumatic_weigh',{if:NF(started),effects:S(initial(dest))}),a('back','LOOK AT OTHER DESTINATIONS.',map)
 ]);
 reply('ch7_pneumatic_map_central','07.155','pneumatic_dispatch',attendant,['Ah! Our principal distribution facility. Unfortunately, that particular terminal is not yet authorized to receive living contents.',desc('He studies the directory.'),'We are hoping to resolve that distinction shortly.',desc('You decide against asking how.')],map);
 reply('ch7_pneumatic_map_home','07.155','pneumatic_dispatch',attendant,['Do you have a pneumatic receiving terminal installed at your residence?',desc('You shake your head.'),'We do offer a residential installation service! Would you like us to arrange for an engineer to visit your home?',desc('You would rather arrange for yourself to visit your home.')],map);
 add('ch7_pneumatic_weigh','07.156','pneumatic_dispatch',[say(attendant,'We will first need to establish the gross weight of the contents.')],[
  a('scale','STEP ON SCALE.','ch7_pneumatic_scale'),
  s('contents','WHAT DO YOU MEAN BY CONTENTS?','ch7_pneumatic_contents',once('ch7_pneumatic_contents_asked')),
  s('cancel',"I'VE CHANGED MY MIND.",hub)
 ],{mode:'dialogue',speaker:attendant,pose:'default'});
 reply('ch7_pneumatic_contents','07.156','pneumatic_dispatch',attendant,['Yourself and everything you intend to carry with you.'],'ch7_pneumatic_weigh');
 add('ch7_pneumatic_scale','07.156','pneumatic_dispatch',[
  'You step onto the scale. The attendant studies the indicator.',
  ...[
   ['none','Traveling light! Excellent.'],['light','A modest quantity of personal effects. Perfectly acceptable.'],
   ['moderate',"I see you've accumulated a few souvenirs during your visit."],['many','Are you sending yourself or moving house?'],
   ['freight','Good heavens! Have you considered our commercial freight service?']
  ].map(([x,line])=>say(attendant,line,FI('ch7_inventory_bucket',x))),
  say(attendant,'Very well.')
 ],[next('ch7_pneumatic_handling')],inventorySnapshot);
 add('ch7_pneumatic_handling','07.157','pneumatic_dispatch',[say(attendant,'Are you particularly fragile? Please select your preferred handling classification.')],[
  ...[['fragile','FRAGILE'],['urgent','URGENT'],['upright','THIS WAY UP'],['standard','STANDARD']].map(([v,x])=>a(v,x,'ch7_pneumatic_loading',effect({[label]:v})))
 ],{mode:'dialogue',speaker:attendant,pose:'default'});
 add('ch7_pneumatic_loading','07.158','pneumatic_capsule','You climb inside the capsule. The attendant lowers the padded restraint without checking its fit.',[
  a('tighten','TIGHTEN RESTRAINT.','ch7_pneumatic_tighten',once(tight)),
  a('secure','SECURE PERSONAL BELONGINGS.','ch7_pneumatic_secure',once(secured,F('ch7_has_belongings'))),
  s('ready',"I'M READY.",'ch7_pneumatic_await',effect({[started]:true})),
  s('cancel',"I'VE CHANGED MY MIND.",'ch7_pneumatic_cancel')
 ],inventorySnapshot);
 add('ch7_pneumatic_tighten','07.158','pneumatic_capsule','You pull the padded restraint a little closer.',[next('ch7_pneumatic_loading')]);
 add('ch7_pneumatic_secure','07.158','pneumatic_capsule','You carefully tuck your personal belongings out of the way of the ventilation openings.',[next('ch7_pneumatic_loading')]);
 add('ch7_pneumatic_cancel','07.158','pneumatic_capsule','The attendant releases the restraint. You climb out before the lid closes.',[next(hub)]);
 const impactIncident=[
  'You are pressed into the padded seat as the capsule gathers speed.',
  say(voice,'You are now traveling considerably faster than conventional surface transportation. Please enjoy the time you are saving.'),
  'A metallic rumble grows louder. Without warning, the capsule changes direction.'
 ];
 const impactChoices=[
  ['brace','BRACE YOURSELF.',true],['grip','GRIP THE RESTRAINT.',false],['relax','REMAIN RELAXED.',false]
 ].map(([id,text,b])=>{
  const c=checked(id,text,'pneumatic_impact','impact','ch7_pneumatic_impact_attempted','ch7_pneumatic_impact_survive','ch7_f07',{suffix:id,effects:[S({[braced]:b})]});
  // Actual game evaluates bonus before applying choice effects: encode BRACE as
  // a method bonus on that card, rather than reading its just-set flag.
  c.check.mods=c.check.mods.filter(m=>m.if?.flag!==braced);
  if(b)c.check.mods.push({add:1});
  return c;
 });
 add('ch7_pneumatic_await','07.159','pneumatic_interior',[
  'The lid closes above you, leaving you in near darkness. A small amber indicator illuminates the interior of the capsule.',
  say(attendant,'Destination confirmed. Please remain comfortable during transportation.'),'A mechanical clunk sounds beneath you.',
  say(attendant,'Your journey will commence automatically when sufficient pressure becomes available.'),
  'You wait. Somewhere outside, a motor begins to hum. The amber indicator turns green.',say(attendant,'Thank you for choosing Pneumatic Express.'),
  'The capsule suddenly accelerates.'
 ],impactChoices);
 fatal('ch7_f07','07.160','pneumatic_interior',[...impactIncident,'The capsule strikes the junction with a tremendous metallic bang. Everything goes black.',say(voice,'Delivery interruption detected. We apologize for any inconvenience to the recipient.')],'ch7_damaged_in_transit','DAMAGED IN TRANSIT','Some contents may have shifted during transportation.','transportation/damaged_in_transit');
 add('ch7_pneumatic_impact_survive','07.160','pneumatic_interior',[
  ...impactIncident,'Your entire body jerks sideways against the restraint. For a moment, you are fairly certain you are traveling backward.',say(voice,'Your delivery remains on schedule.'),
  'You sincerely hope the same can be said for your internal organs.'
 ],[
  next('ch7_pneumatic_obstruction','CONTINUE.'),
 ],{effects:[S({ch7_pneumatic_loose:false}),{if:{flag:'ch7_has_belongings',notFlag:secured},set:{ch7_pneumatic_loose:true}}]});
 add('ch7_pneumatic_obstruction','07.161','pneumatic_interior',[
  desc('Something lands beside your head. Several of your possessions have escaped from their usual places. One is now covering the ventilation openings. The amber indicator begins flashing.',F('ch7_pneumatic_loose')),
  say(voice,'An obstruction has been detected. Please ensure that the contents of your consignment do not interfere with the comfort of the contents of your consignment.',F('ch7_pneumatic_loose')),
  desc('The capsule continues along the tube.',NF('ch7_pneumatic_loose'))
 ],[
  a('move','MOVE YOUR BELONGINGS.','ch7_pneumatic_move_belongings',gate(F('ch7_pneumatic_loose'))),
  a('ignore','IGNORE THE WARNING.','ch7_pneumatic_ignore_belongings',{if:F('ch7_pneumatic_loose'),effects:S({[divert]:true})}),
  a('continue','CONTINUE.','ch7_pneumatic_orientation',gate(NF('ch7_pneumatic_loose')))
 ]);
 add('ch7_pneumatic_move_belongings','07.161','pneumatic_interior',['You gather your possessions and hold them against your chest. The amber light goes out.',say(voice,'Thank you for cooperating with yourself.')],[next('ch7_pneumatic_orientation')]);
 add('ch7_pneumatic_ignore_belongings','07.161','pneumatic_interior',['A second warning sounds.',say(voice,'Your consignment has been identified for inspection. Your delivery destination is subject to amendment.'),'You feel the capsule change direction.'],[next('ch7_pneumatic_orientation')]);
 add('ch7_pneumatic_orientation','07.162','pneumatic_interior',[
  'The capsule slows as it enters a sorting mechanism. You hear a series of metallic clicks as the capsule gradually rotates. Your stomach informs you that you are now upside down.',
  say(voice,'Your consignment is undergoing automatic orientation verification. Please refrain from adjusting your own orientation.'),
  desc('The capsule rotates again until you are lying comfortably against the seat.',F(upright)),
  say(voice,'Special handling requirements acknowledged. Correct orientation confirmed.',F(upright)),
  desc('For once, something works exactly as advertised.',F(upright)),
  desc('The rotation stops. You remain suspended upside down by the padded restraint.',NF(upright)),
  say(voice,'No special orientation requirements detected. Your consignment is correctly positioned for onward transportation.',NF(upright)),
  desc('You would strongly disagree.',NF(upright)),'The capsule resumes its journey.'
 ],[next('ch7_pneumatic_sort')],{effects:[S({[upright]:false}),{if:FI(label,'upright'),set:{[upright]:true}}]});
 add('ch7_pneumatic_sort','07.163','pneumatic_interior',[
  'The capsule comes to a halt. You hear several relays clicking in succession.',
  say(voice,'Your consignment has reached the municipal distribution junction. Please stand by for automatic destination verification.'),
  say(voice,'Inspection requirement confirmed. Forwarding to Central Parcel Office.',F(divert))
 ],[
  a('inspection','CONTINUE.','ch7_pneumatic_arrival',{if:F(divert),effects:S(setDestination('central'))}),
  a('continue','CONTINUE.','ch7_pneumatic_verify',gate(NF(divert)))
 ]);
 const sorted='ch7_pneumatic_verify_attempted';
 add('ch7_pneumatic_verify','07.163','pneumatic_interior',[
  say(voice,'Priority consignment detected. Destination verification waived.',F('ch7_pneumatic_priority')),
  desc('Your capsule immediately accelerates into the next tube, toward your chosen destination.',F('ch7_pneumatic_priority')),
  say(voice,'Destination label could not be verified. Default destination: Central Parcel Office.',NF('ch7_pneumatic_priority')),
  desc('You remember what the attendant said about the Central Parcel Office not being authorized to receive living contents.',NF('ch7_pneumatic_priority')),
  say(voice,'Please state your intended destination clearly.',NF('ch7_pneumatic_priority'))
 ],[
  a('urgent','CONTINUE.','ch7_pneumatic_arrival',gate(F('ch7_pneumatic_priority'))),
  checked('residential','RESIDENTIAL COLLECTION POINT!','pneumatic_recognition','residential',sorted,'ch7_pneumatic_recognized','ch7_pneumatic_unrecognized',{kind:'spoken',if:NF('ch7_pneumatic_priority'),passEffects:S(setDestination('residential')),failEffects:S(setDestination('central'))}),
  checked('exchange','MUNICIPAL TRANSPORTATION EXCHANGE!','pneumatic_recognition','exchange',sorted,'ch7_pneumatic_recognized','ch7_pneumatic_unrecognized',{kind:'spoken',if:NF('ch7_pneumatic_priority'),passEffects:S(setDestination('exchange')),failEffects:S(setDestination('central'))}),
  s('person',"I'M NOT A PARCEL!",'ch7_pneumatic_not_parcel',{if:NF('ch7_pneumatic_priority'),effects:S({...setDestination('central'),[sorted]:true})}),
  a('silent','SAY NOTHING.','ch7_pneumatic_silence',{if:NF('ch7_pneumatic_priority'),effects:S({...setDestination('central'),[sorted]:true})})
 ],{effects:[S({ch7_pneumatic_priority:false}),{if:FI(label,'urgent'),set:{ch7_pneumatic_priority:true}}]});
 // Keep the shared sort-attempt gate above; the non-priority condition is a distinct flagIs key.
 for(const c of g.nodes.ch7_pneumatic_verify.choices.filter(c=>c.check))c.if={notFlag:sorted,flagIs:['ch7_pneumatic_priority',false]};
 add('ch7_pneumatic_recognized','07.163','pneumatic_interior',[say(voice,'Destination confirmed. Thank you for clarifying your delivery requirements.')],[next('ch7_pneumatic_arrival')]);
 add('ch7_pneumatic_unrecognized','07.163','pneumatic_interior',[say(voice,'Destination not recognized. Proceeding to default destination.')],[next('ch7_pneumatic_arrival')]);
 add('ch7_pneumatic_not_parcel','07.163','pneumatic_interior',[say(voice,'Unclassified contents detected. Forwarding to Central Parcel Office for identification.')],[next('ch7_pneumatic_arrival')]);
 add('ch7_pneumatic_silence','07.163','pneumatic_interior',[say(voice,'No correction received. Proceeding to default destination.')],[next('ch7_pneumatic_arrival')]);
 const collection='ch7_pneumatic_collection_attempted';
 const reach=checked('reach','PRESS DELIVERY ACKNOWLEDGEMENT.','pneumatic_collection','reach',collection,'ch7_pneumatic_collected','ch7_pneumatic_return_start',{if:FI(upright,false)});
 const useSpoon=checked('spoon','USE SPOON - REACH THE BUTTON.','pneumatic_collection','spoon',collection,'ch7_pneumatic_collected','ch7_pneumatic_return_start',{if:{has:spoon,flagIs:[upright,false]}});
 add('ch7_pneumatic_arrival','07.164','pneumatic_interior',[
  'The capsule slows, rattles through a final section of tubing and settles into a receiving cradle. A bell rings somewhere outside.',
  say(voice,'Delivery successfully completed. Please collect your consignment.'),'You wait for the lid to open. It does not. The small DELIVERY ACKNOWLEDGEMENT button illuminates.',
  say(voice,'Uncollected deliveries will be returned to sender.')
 ],[
  a('press','PRESS DELIVERY ACKNOWLEDGEMENT.','ch7_pneumatic_collected',{if:F(upright),effects:S({[collection]:true})}),
  reach,useSpoon,a('wait','WAIT FOR SOMEONE TO OPEN THE CAPSULE.','ch7_pneumatic_return_start',effect({[collection]:true}))
 ],{use:{[spoon]:itemEntry(useSpoon,spoon,'use')}});
 add('ch7_pneumatic_collected','07.164','pneumatic_interior',[
  'The indicator turns green.',say(voice,'Recipient identification confirmed. Thank you for collecting yourself.'),
  'The clamps disengage and the lid opens.'
 ],[
  a('central','GET OUT OF THE CAPSULE.','ch7_central_parcel',gate(F(central))),
  a('authorized','GET OUT OF THE CAPSULE.','ch7_pneumatic_destination_dispatch',gate(NF(central)))
 ]);
 add('ch7_pneumatic_destination_dispatch','07.164','pneumatic_receiving',[
  'You emerge at your assigned receiving terminal.'
 ],[
  a('residential','CONTINUE.','ch7_residential_collection',gate(F(residential))),
  a('exchange','CONTINUE.','ch7_pneumatic_exchange',gate(NF(residential)))
 ]);
 add('ch7_pneumatic_return_start','07.164–165','pneumatic_interior',[
  'Before you can do anything else, the capsule moves.',say(voice,'Collection period expired. Returning undelivered contents to sender.'),'You hear a familiar mechanical hum.'
 ],[next('ch7_pneumatic_returned')]);
 add('ch7_pneumatic_returned','07.165','pneumatic_dispatch',[
  'After another thoroughly unpleasant journey, the capsule comes to rest. You hear someone press a button outside. The lid opens. The dispatch attendant peers down at you.',
  say(attendant,"Ah! You're back! Unfortunately, the intended recipient was unavailable to accept delivery."),'You stare at him.'
 ],[
  s('recipient','I WAS THE INTENDED RECIPIENT.','ch7_return_recipient',once('ch7_return_recipient_asked')),
  s('automatic','YOU SAID IT WOULD OPEN AUTOMATICALLY.','ch7_return_automatic',once('ch7_return_automatic_asked')),
  a('out','GET OUT OF THE CAPSULE.','ch7_return_get_out')
 ]);
 reply('ch7_return_recipient','07.165','pneumatic_dispatch',attendant,["Yes, that's what makes it particularly unfortunate. We generally recommend arranging for someone to be available at the destination."],'ch7_pneumatic_returned');
 reply('ch7_return_automatic','07.165','pneumatic_dispatch',attendant,['And it has!',desc('He gestures toward the open lid.')],'ch7_pneumatic_returned');
 add('ch7_return_get_out','07.165','pneumatic_dispatch',[
  'You release the restraint and climb unsteadily onto the platform.',say(attendant,'Thank you for demonstrating our complimentary return service!'),
  'You leave the dispatch area feeling considerably less grateful than he seems to think you should be.'
 ],[next(hub)]);
 add('ch7_residential_collection','07.166','residential_collection_point',[
  'You climb out of the capsule into a small municipal building lined with parcel lockers. Beyond the glass doors, you can see houses, parked cars and neatly trimmed hedges.',
  'Actual houses. Not demonstration houses.',say(voice,'Welcome to your designated Residential Collection Point. We hope your contents have arrived in satisfactory condition.'),
  'You straighten your clothes. For the first time since entering the World of Transportation, you appear to have been transported somewhere useful.'
 ],[a('map','EXAMINE THE NEIGHBORHOOD MAP.','ch7_residential_map',once('ch7_residential_map_seen')),a('leave','LEAVE THE COLLECTION POINT.','ch7_residential_exit')]);
 add('ch7_residential_map','07.166','residential_collection_point',['A red YOU ARE HERE marker identifies your location. You recognize several nearby streets. You are not home, but you are considerably closer than you were before. At least you know which direction to walk.'],[next('ch7_residential_collection')]);
 add('ch7_pneumatic_exchange','07.167','exchange_receiving',[
  'You emerge from the capsule into a receiving room. Along one wall, several pneumatic tubes disappear into the ceiling. A small sign directs passengers toward the public entrance.',
  say(voice,'Your delivery is complete. For onward travel, please consult one of our convenient transportation services.'),
  'You are becoming rather apprehensive about the word convenient.'
 ],[a('exit','FOLLOW THE EXIT SIGN.','ch7_exchange_arrival')],{effects:S({ch7_exit_route:'transportation_exchange',ch7_exit_approach:'pneumatic'})});
 const showPass=a('staff','SHOW STAFF PASS.','ch7_parcel_staff',gate(H(staff)));
 add('ch7_central_parcel','07.168','central_parcel_office',[
  'You emerge into an enormous parcel sorting room. Conveyors carry cardboard boxes beneath mechanical sorting arms. A clerk approaches your capsule, holding a clipboard. He looks at you. Then he looks at his clipboard.',
  say(clerk,"Oh, dear. We aren't authorized to receive living contents. Are you the recipient or the consignment?")
 ],[s('both','BOTH.','ch7_parcel_both'),s('wrong',"I'VE BEEN DELIVERED TO THE WRONG ADDRESS.",'ch7_parcel_wrong',once('ch7_parcel_wrong_asked')),
  s('return','PLEASE SEND ME BACK.','ch7_parcel_return'),showPass
 ],{show:{[staff]:itemEntry(showPass,staff,'show')}});
 add('ch7_parcel_both','07.168','central_parcel_office',[say(clerk,'That would certainly simplify the paperwork. Sign here, please.'),'You sign for yourself. He examines your signature, stamps the consignment record and points toward the public exit.'],[next('ch7_parcel_exit')]);
 reply('ch7_parcel_wrong','07.168','central_parcel_office',clerk,["Yes. That's generally how people end up here.",desc('He studies his clipboard.'),"If nobody is expecting you, you're perfectly welcome to collect yourself."],'ch7_central_parcel');
 add('ch7_parcel_return','07.168','central_parcel_office',[say(clerk,'Certainly. Undelivered goods are returned free of charge.'),'You reluctantly climb back into the capsule.'],[next('ch7_pneumatic_returned')]);
 add('ch7_parcel_staff','07.168','central_parcel_office',[say(clerk,'Identification confirmed.'),desc('He compares your name with the delivery record.'),say(clerk,'I can release the consignment into your custody.'),'You take custody of yourself and proceed toward the public exit.'],[next('ch7_parcel_exit')]);
}
