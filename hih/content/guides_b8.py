"""Batch 8 (30-guide plan, part 1): water meter shut-off, leaking shut-off valve, low water pressure,
weak-flushing toilet, bathroom exhaust fan not working, noisy bathroom exhaust fan."""
from guides_b6 import step, fig

GUIDES_B8 = [
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "how-to-turn-off-water-at-the-meter",
 "title": "How to Turn Off Water at the Meter (Curb Stop)",
 "summary": "Shut off water at the meter box in an emergency: open the lid, find the customer valve, turn it a quarter turn with a meter key, and confirm at a faucet.",
 "tags": ["Beginner", "Plumbing", "Emergency", "Under 15 minutes"],
 "difficulty": "Beginner", "time": "10–20 minutes", "cost": "$0–$25",
 "tools": ["Water meter key (curb key)", "Meter box lid key or large flat screwdriver", "Flashlight", "Work gloves", "Adjustable wrench"],
 "materials": [],
 "video": "https://www.youtube.com/watch?v=jsHCSaQ3hFo",
 "intro": "When a pipe bursts and the main shut-off inside the house won't work, the valve at the water meter is your backup. This guide shows how to find the meter box, tell your valve from the utility's, and shut it off safely. Do this once in calm weather so you're ready in an emergency.",
 "safety": "<strong>Safety:</strong> wear gloves and look before you reach into a meter box: spiders, wasps and snakes like them. Don't force a stuck valve or break a utility seal or lock. Some utilities allow only their own staff to operate the curb stop; call yours if you're not sure.",
 "steps": [
  step("Find the meter box",
   "<p>On most city water, the meter sits in a buried box near the street or the front property line, under a concrete, plastic or cast-iron lid marked WATER. In cold climates, the meter is often inside the basement where the main line enters, with the curb stop in a narrow pipe-like box in the yard. Your water bill or utility website usually shows the location.</p>"
   "<p><strong>Done right:</strong> you've found the meter lid (or the indoor meter) and the curb stop box.</p>"),
  step("Open the lid",
   "<p>Many lids lock with a pentagon or slotted fastener that needs a meter box key. Unlock it, then lift the lid with the key or a large flat screwdriver in the slot. Set it aside face up, and clear out soil or water so you can see the valves.</p>"
   "<p><strong>Done right:</strong> the lid is off and you can see the meter dial.</p>"),
  step("Identify the right valve",
   "<p>Look on both sides of the meter. The valve on the <strong>street side</strong> belongs to the utility. Some meters also have a <strong>customer valve</strong> on the house side, often with a small handle or a flat tab. Use the customer valve if you have one. If there's only the street-side valve, check your utility's rules before you turn it.</p>"
   "<p><strong>Done right:</strong> you know which valve you're allowed to use.</p>"),
  step("Turn the valve a quarter turn",
   "<p>Fit the notched end of the meter key over the valve's tab or the adjustable wrench onto its handle. Turn it a quarter turn clockwise until the tab sits <strong>across</strong> the pipe. Most meter valves are quarter-turn ball or plug valves, so there's nothing to crank. If it barely moves, stop rather than bend the key.</p>"
   "<p><strong>Done right:</strong> the tab or handle sits at a right angle to the pipe.</p>"),
  step("Confirm the water is off",
   "<p>Open a faucet inside, on the lowest floor. It should run for a few seconds and stop. You can also watch the meter's small flow indicator (often a triangle or star): when the water is off, it stops spinning.</p>"
   "<p><strong>Done right:</strong> the faucet runs dry and the flow indicator stands still.</p>"),
  step("Turn the water back on slowly",
   "<p>When the repair is done, close the indoor faucets except one, then turn the valve back a quarter turn until the tab is <strong>in line</strong> with the pipe. Open it slowly to avoid a water hammer bang. Let the open faucet run until it flows smoothly without spitting air, then close it and replace the lid.</p>"
   "<p><strong>Done right:</strong> water flows normally, the faucet has stopped spitting air, and the lid is locked back on.</p>"),
 ],
 "pro": "<strong>Call your water utility if:</strong> the valve won't turn, the tab is broken off, the box is flooded and you can't see the valves, or the meter or the line on the street side is leaking. Leaks on the house side of the meter are usually the owner's responsibility, so call a licensed plumber for those.",
 "faq": [
  ("Can I turn off my own water at the meter?", "Usually yes, using the customer valve on the house side of the meter. Some utilities don't allow homeowners to operate the street-side curb stop, so check your utility's rules or call them."),
  ("Which way do you turn a water meter valve to shut it off?", "Turn it a quarter turn clockwise until the tab sits across the pipe. In line with the pipe means open; across the pipe means closed."),
  ("What tool do I need to turn off water at the meter?", "A water meter key, also called a curb key: a long T-shaped steel tool with a notched end. Many lids also need a meter box key to unlock them. Both are sold at hardware stores."),
  ("Should I turn off water at the meter when I go on vacation?", "Many people close the main shut-off inside the house instead, which is easier and protects the house the same way. Use the meter valve only if your indoor valve doesn't work."),
 ],
},
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "water-shut-off-valve-leaking",
 "title": "Water Shut-Off Valve Leaking? How to Fix It",
 "summary": "Fix a leaking water shut-off valve: tighten the packing nut, repack the stem, or tighten the compression nut, and know when the valve must be replaced.",
 "tags": ["Beginner", "Plumbing", "Valves", "Repair"],
 "difficulty": "Beginner", "time": "15–60 minutes", "cost": "$0–$25",
 "tools": ["Two adjustable wrenches", "Flashlight", "Towel and small bucket", "Screwdriver"],
 "materials": ["Graphite packing string or packing washer", "Replacement quarter-turn stop valve (if needed)"],
 "video": "https://www.youtube.com/watch?v=BXk4SjhEY1M",
 "intro": "A shut-off valve usually leaks in one of three places: around the stem under the handle, at the nut where it joins the pipe or supply line, or through the valve body. Where it leaks tells you the fix. This guide covers the main shut-off and the small stop valves under sinks and toilets.",
 "safety": "<strong>Safety:</strong> keep a towel and bucket under the valve, and know where the next valve upstream is, usually the main shut-off. Hold the valve body with one wrench while you turn a nut with the other, so you don't twist the pipe.",
 "steps": [
  step("Find where it's leaking",
   "<p>Dry the valve completely with a towel, then watch it with a flashlight. A drip that forms around the stem, just under the handle, is a <strong>packing leak</strong>. A drip at a nut where the valve meets the pipe or the supply line is a <strong>connection leak</strong>. Water seeping from a crack or the body itself means the valve has to be replaced.</p>"
   "<p><strong>Done right:</strong> you know whether the leak is at the stem, a connection or the body.</p>"),
  step("Tighten the packing nut",
   "<p>For a stem leak on a multi-turn valve, open the valve fully, then turn the packing nut (the nut right under the handle) clockwise about one-eighth of a turn while holding the handle still. Dry it and check again after a few minutes. Don't overtighten: the handle should still turn by hand.</p>"
   "<p><strong>Done right:</strong> the stem stays dry and the handle still turns smoothly.</p>"),
  step("Repack the stem if it still drips",
   "<p>Shut off the water upstream and open a faucet to relieve pressure. Remove the handle screw and handle, unscrew the packing nut, and pull out the old packing. Wrap graphite packing string clockwise around the stem two or three times, or slide on a new packing washer, then put the nut and handle back.</p>"
   "<p><strong>Done right:</strong> with the water back on, the stem is dry in both the open and closed positions.</p>"),
  step("Tighten a leaking compression nut",
   "<p>Many stop valves connect to copper pipe with a compression nut and brass ring (ferrule). Hold the valve body with one wrench and turn the compression nut a quarter turn clockwise with the other. For a leak at the supply line nut on top of the stop, snug that nut the same way.</p>"
   "<p><strong>Done right:</strong> the connection stays dry after you dry it and wait 10 minutes.</p>"),
  step("Replace the valve if it won't seal",
   "<p>If the body leaks, the stem keeps leaking, or the valve won't stop the water when it's closed, replace it. Under a sink or toilet, a quarter-turn compression stop costs about $10–$25 and fits over the old ferrule if it's in good shape; match the inlet size (often 1/2 in) and outlet size (often 3/8 in). The main shut-off is usually soldered or threaded, so that one is a job for a plumber.</p>"
   "<p><strong>Done right:</strong> the new valve is in, the water is back on, and nothing drips.</p>"),
  step("Exercise valves once a year",
   "<p>Valves that sit untouched for years stick and start leaking the day you finally need them. Once a year, turn each shut-off closed and open again slowly, then check the stem for drips.</p>"
   "<p><strong>Done right:</strong> every valve in the house turns by hand and stays dry.</p>"),
 ],
 "pro": "<strong>Call a licensed plumber if:</strong> the main shut-off leaks from its body or connections, a valve is soldered in place, the pipe is corroded or galvanized steel, or tightening a nut makes the leak worse. If the main shut-off won't stop a serious leak, shut the water off at the meter.",
 "faq": [
  ("Why is my water shut-off valve leaking?", "Usually because the packing around the stem has dried out or worn, especially after the valve is turned for the first time in years. Leaks at the nuts come from loose or worn compression fittings."),
  ("Can you fix a leaking shut-off valve without turning off the water?", "Often, yes: snugging the packing nut or a compression nut can be done with the water on. Repacking the stem or replacing the valve needs the water off upstream."),
  ("Is a leaking shut-off valve an emergency?", "A slow drip at the stem isn't, but put a container under it and fix it soon, since it can rot cabinets and floors. A leak from the valve body or a steady stream is urgent: shut off the water upstream."),
  ("How much does it cost to replace a shut-off valve?", "A quarter-turn stop valve under a sink or toilet costs about $10–$25 if you replace it yourself. Replacing a main shut-off usually means hiring a plumber."),
 ],
},
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "low-water-pressure-in-house",
 "title": "Low Water Pressure in House? Causes and Fixes",
 "summary": "Low water pressure? Test it with a $10 gauge, check the main valve and pressure regulator, clean aerators, and find leaks before you call a plumber.",
 "tags": ["Beginner", "Plumbing", "Troubleshooting", "Water"],
 "difficulty": "Beginner", "time": "30–60 minutes", "cost": "$10–$30",
 "tools": ["Water pressure test gauge (hose thread)", "Adjustable wrench", "Old toothbrush", "Flashlight", "Bowl"],
 "materials": ["White vinegar", "Plumber's tape (PTFE)"],
 "video": "https://www.youtube.com/watch?v=37LJFCOkMlc",
 "intro": "Weak water flow can come from one clogged faucet or from a problem that affects the whole house. Testing first saves you from guessing. This guide shows how to measure your pressure, narrow down the cause, and fix the common ones yourself.",
 "safety": "<strong>Safety:</strong> turn valves slowly, and don't adjust a pressure regulator above 80 psi; pressure that high can damage pipes, water heaters and appliances.",
 "steps": [
  step("Check if it's one fixture or the whole house",
   "<p>Run cold water at a few faucets on different floors and the shower. If only one faucet or showerhead is weak, the problem is at that fixture. If everything is weak, or hot and cold are both low, the problem is in the main supply.</p>"
   "<p><strong>Done right:</strong> you know whether you're fixing one fixture or the whole house.</p>"),
  step("Test the pressure with a gauge",
   "<p>Screw a water pressure test gauge (about $10) onto the outdoor faucet or the washing machine valve closest to where the water enters the house. Make sure no other water is running, then open the faucet fully and read the gauge. Most homes should read between 40 and 80 psi, and many plumbers aim for about 50.</p>"
   "<p><strong>Done right:</strong> you've written down a reading in psi.</p>"),
  step("Make sure the main shut-off is fully open",
   "<p>A main valve left partly closed after a repair is a common cause of low pressure everywhere. Turn a gate valve counterclockwise until it stops, or set a ball valve lever in line with the pipe. Check the meter valve too, if someone was working on the line.</p>"
   "<p><strong>Done right:</strong> the main shut-off is fully open.</p>"),
  step("Check the pressure regulator",
   "<p>Many homes on city water have a pressure-reducing valve (PRV), a bell-shaped brass valve near the main shut-off. To raise the pressure, loosen the locknut on top and turn the adjusting screw clockwise a quarter turn at a time, checking the gauge each time. If the reading stays low or keeps jumping, the regulator may be failing.</p>"
   "<p><strong>Done right:</strong> the gauge reads 45–60 psi, or you know the regulator needs replacing.</p>"),
  step("Clean clogged aerators and showerheads",
   "<p>For a single weak fixture, unscrew the aerator from the faucet tip (wrap the jaws of your wrench in tape to protect the finish). Rinse out grit, scrub the screen with a toothbrush, and soak it in white vinegar for an hour if it's crusted with minerals. Do the same with a showerhead's inlet screen.</p>"
   "<p><strong>Done right:</strong> the fixture runs a full, even stream.</p>"),
  step("Look for a hidden leak",
   "<p>A leak steals pressure and shows up on your water bill. Turn off every faucet and water-using appliance, then watch the meter's flow indicator for 15 minutes. If it moves, something is leaking: check toilets, outdoor faucets and the water heater's relief valve first.</p>"
   "<p><strong>Done right:</strong> the meter stays still with everything off, or you've found the leak.</p>"),
  step("Ask your water utility",
   "<p>If the pressure is low right at the meter, the problem may be on the utility side: main breaks, high demand or low pressure in your area. Neighbors with the same problem are a good sign of this. Call the utility and give them your gauge reading.</p>"
   "<p><strong>Done right:</strong> you know whether the low pressure starts before or after your meter.</p>"),
 ],
 "pro": "<strong>Call a licensed plumber if:</strong> the pressure regulator needs replacing, you have old galvanized steel pipes (they clog inside with rust), the pressure is fine at the meter but low everywhere inside, or you find a leak you can't reach.",
 "faq": [
  ("What is normal water pressure for a house?", "Most homes should be between 40 and 80 psi, and many plumbers set it around 50. Below 40 psi usually feels weak, and above 80 psi can damage pipes and appliances."),
  ("Why did my water pressure suddenly drop?", "Common causes are a partly closed main valve after a repair, a failing pressure regulator, a leak, or a problem on the utility's side such as a main break. A clog usually builds up slowly instead."),
  ("Why is only my shower pressure low?", "Usually a clogged showerhead or flow restrictor, or a worn shower cartridge. Clean the showerhead first; if both hot and cold are weak only at that shower, the valve cartridge is the next suspect."),
  ("Can a water softener cause low water pressure?", "Yes. A clogged resin bed, a stuck valve or a softener that's too small for the house can all reduce flow. Put the softener in bypass: if the pressure comes back, the softener is the cause."),
 ],
},
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "toilet-weak-flush",
 "title": "Toilet Has a Weak Flush? How to Fix It",
 "summary": "Fix a weak flushing toilet: raise the tank water level, adjust the chain and flapper, clean clogged rim jets and the siphon jet, and clear partial clogs.",
 "tags": ["Beginner", "Plumbing", "Bathroom", "Toilets"],
 "difficulty": "Beginner", "time": "30–90 minutes", "cost": "$0–$20",
 "tools": ["Small mirror", "Stiff wire or a straightened coat hanger", "Toilet auger or flange plunger", "Rubber gloves", "Small cup or sponge"],
 "materials": ["White vinegar (1 quart)", "Waterproof duct tape"],
 "video": "https://www.youtube.com/watch?v=dfZ_qxW2DnU",
 "intro": "A toilet flushes well when a lot of water drops from the tank into the bowl very fast. Anything that lowers the amount of water or slows it down, such as a low tank level, a flapper that closes early or mineral-clogged jets, weakens the flush. Work through these checks in order; the first ones take minutes.",
 "safety": "<strong>Safety:</strong> wear rubber gloves, and never mix vinegar or toilet cleaners with bleach. Don't use chemical drain openers in a toilet; they can damage it and splash back.",
 "steps": [
  step("Check the tank water level",
   "<p>Lift the tank lid. The water should come to the fill line marked inside the tank, usually about 1 in below the top of the overflow tube. If it's lower, raise the float: turn the adjustment screw on the fill valve, or slide the float clip up its rod. Flush and let it refill to check.</p>"
   "<p><strong>Done right:</strong> the tank fills to the line, about 1 in below the overflow tube.</p>"),
  step("Adjust the chain and flapper",
   "<p>Hold the handle down and watch the flapper. If it drops shut before the tank is mostly empty, the chain is too long or the flapper is too buoyant. Leave about 1/2 in of slack in the chain. On an adjustable flapper, turn the dial to a setting that keeps it open longer.</p>"
   "<p><strong>Done right:</strong> a normal tap on the handle empties most of the tank.</p>"),
  step("Check the bowl water level",
   "<p>The refill tube from the fill valve should clip to the overflow tube so some water refills the bowl after each flush. If it has fallen off, the bowl stays low and the flush is weaker. Clip it back on, pointing into the overflow tube.</p>"
   "<p><strong>Done right:</strong> the refill tube is clipped on and the bowl refills to its normal level.</p>"),
  step("Look at the rim jets",
   "<p>Hold a small mirror under the rim of the bowl and look at the row of small holes. White or brown crust around them, or a weak, uneven swirl when you flush, means minerals are blocking them. Poke each hole gently with a stiff wire to break up the crust.</p>"
   "<p><strong>Done right:</strong> you can see open holes all the way around the rim.</p>"),
  step("Soak the jets in vinegar",
   "<p>Turn off the water at the stop valve and flush to empty the tank. Cover the rim jets with waterproof duct tape, then pour about 1 quart of white vinegar into the overflow tube. It runs into the rim channel and stays there. Leave it for at least 1 hour, or overnight for heavy buildup. Remove the tape, turn the water on and flush a few times.</p>"
   "<p><strong>Done right:</strong> after the soak, water swirls evenly around the bowl.</p>"),
  step("Clear the siphon jet",
   "<p>Most toilets also have a larger hole low in the bowl that points into the drain: the siphon jet. Bail the bowl water out with a cup or sponge, then clear the crust from that hole with the wire. A vinegar-soaked rag pressed into it for an hour helps with heavy buildup.</p>"
   "<p><strong>Done right:</strong> you can push the wire freely into the siphon jet.</p>"),
  step("Clear a partial clog",
   "<p>If the bowl fills high and drains slowly, something is partly blocking the trap. Use a flange plunger first, then a toilet auger: feed the cable into the drain opening, crank it clockwise, and pull it back. Flush to test.</p>"
   "<p><strong>Done right:</strong> the bowl empties with one flush and refills to its normal level.</p>"),
 ],
 "pro": "<strong>Call a licensed plumber if:</strong> several drains are slow or gurgle when you flush (a main line or vent problem), the toilet still flushes weakly after all these checks, or the toilet is cracked. A very old toilet may simply be worth replacing.",
 "faq": [
  ("Why does my toilet flush weak but isn't clogged?", "The usual causes are a low tank water level, a flapper that closes too early, or mineral deposits clogging the rim jets and siphon jet. All three reduce how much water reaches the bowl, and how fast."),
  ("How do you clean clogged toilet jets?", "Turn off the water, flush to empty the tank, tape over the rim holes, and pour about a quart of white vinegar into the overflow tube. Let it sit at least an hour, then remove the tape and flush."),
  ("Can low water pressure cause a weak flush?", "Not directly. A gravity toilet flushes with the water stored in the tank, so pressure only affects how fast the tank refills. If the tank fills to the line, pressure isn't the problem."),
  ("How high should the water be in a toilet tank?", "Up to the fill line marked inside the tank, usually about 1 in below the top of the overflow tube."),
 ],
},
{
 "blog": "bathroom", "blog_title": "Bathroom Fixes",
 "handle": "bathroom-exhaust-fan-not-working",
 "title": "Bathroom Exhaust Fan Not Working? Troubleshooting",
 "summary": "Bathroom fan dead, humming or not pulling air? Check the breaker and GFCI, clean the blower, free a seized motor, test the damper and duct, then repair.",
 "tags": ["Beginner", "Bathroom", "Electrical", "Troubleshooting"],
 "difficulty": "Beginner", "time": "30–90 minutes", "cost": "$0–$60",
 "tools": ["Non-contact voltage tester", "Screwdriver", "Vacuum with brush attachment", "Step ladder", "Flashlight"],
 "materials": ["Replacement fan motor (exact model match, if needed)", "Toilet paper square (for the airflow test)"],
 "video": "https://www.youtube.com/watch?v=S7QFIzAZ1LU",
 "intro": "A bathroom fan that stops working lets moisture build up, which leads to mildew and peeling paint. What the fan does when you switch it on tells you where to look: silent means power or the switch, humming means a stuck motor, and running with no suction means a blocked damper or duct.",
 "safety": "<strong>Safety:</strong> turn the circuit off at the breaker before you remove the grille or touch the motor, and confirm it's off with a non-contact voltage tester. Leave wiring repairs inside the switch box or ceiling to an electrician if you're not comfortable with them.",
 "steps": [
  step("Note what the fan does",
   "<p>Switch the fan on and listen. <strong>Silent</strong> points to power, the switch or wiring. <strong>Hums but doesn't spin</strong> points to a seized motor or a blower jammed with dust. <strong>Runs but steam lingers</strong> points to a stuck damper or a blocked duct.</p>"
   "<p><strong>Done right:</strong> you know which of the three problems you have.</p>"),
  step("Check the breaker and GFCI",
   "<p>Bathroom circuits are often protected by a GFCI outlet, sometimes in another bathroom, the garage or outside. Press <strong>Reset</strong> on every GFCI nearby, then check the breaker panel for a tripped breaker. If the fan has a timer or humidity switch, make sure it's set to run.</p>"
   "<p><strong>Done right:</strong> GFCIs and breaker are reset, and the fan either runs or is still silent with power available.</p>"),
  step("Clean the grille and blower",
   "<p>With the breaker off, pull the grille down and squeeze its spring clips to remove it. Vacuum the dust off the blower wheel and housing with a brush attachment. A thick layer of dust slows the blower and can make the motor overheat.</p>"
   "<p><strong>Done right:</strong> the blower wheel is clean and you can see its blades.</p>"),
  step("Spin the blower by hand",
   "<p>Turn the blower wheel with a finger. It should spin freely for a moment. If it's stiff or won't turn, the motor bearings are seizing. A drop of light machine oil on the shaft sometimes frees it, but a motor that hummed and seized will usually fail again soon.</p>"
   "<p><strong>Done right:</strong> the wheel spins freely, or you know the motor needs replacing.</p>"),
  step("Test the damper and duct",
   "<p>Turn the power back on, run the fan and hold a square of toilet paper against the grille. A working fan holds it in place. If it falls, check that the flap (damper) in the housing outlet swings open, and that the outside vent cap opens when the fan runs. Look in the attic for a crushed, disconnected or kinked duct.</p>"
   "<p><strong>Done right:</strong> the fan holds the tissue against the grille.</p>"),
  step("Replace the motor or the fan",
   "<p>If the motor is seized or burned out, note the model number on the label inside the housing and order the exact replacement motor. It usually unplugs from a socket in the housing and comes off with one or two screws. If the fan is old, noisy or undersized, a whole new fan or an upgrade kit that fits the existing housing is often the better buy.</p>"
   "<p><strong>Done right:</strong> the fan runs, holds the tissue test, and clears the mirror within about 20 minutes after a shower.</p>"),
 ],
 "pro": "<strong>Call a licensed electrician if:</strong> there's no power at the fan with the breaker and GFCI reset, the breaker trips again, you smell burning, or the wiring needs work. Call a contractor for a duct that's missing or vents into the attic instead of outside.",
 "faq": [
  ("Why is my bathroom fan humming but not spinning?", "The motor is getting power but can't turn, usually because its bearings are seizing or the blower wheel is jammed with dust. Clean it and spin it by hand; if it stays stiff, replace the motor."),
  ("How do I know if my bathroom fan is working?", "Hold a square of toilet paper against the grille with the fan running. If the fan holds it in place, it's pulling air. If it falls, check the damper and duct."),
  ("Why did my bathroom fan suddenly stop working?", "Most often a tripped GFCI or breaker, a failed switch or timer, or a motor that overheated and seized. Check power first, then the motor."),
  ("Can I replace just the motor in a bathroom fan?", "Yes, if you can find the exact replacement for your model. The motor usually unplugs inside the housing. For older fans, a full replacement or an upgrade kit is often easier."),
 ],
},
{
 "blog": "bathroom", "blog_title": "Bathroom Fixes",
 "handle": "noisy-bathroom-exhaust-fan",
 "title": "How to Fix a Noisy Bathroom Exhaust Fan",
 "summary": "Stop a loud bathroom fan: clean the blower, tighten loose parts, oil or replace a worn motor, free the damper, and fix a rattling duct or vent cap.",
 "tags": ["Beginner", "Bathroom", "Repair", "Under 1 hour"],
 "difficulty": "Beginner", "time": "30–60 minutes", "cost": "$0–$60",
 "tools": ["Non-contact voltage tester", "Screwdriver", "Vacuum with brush attachment", "Step ladder", "Flashlight"],
 "materials": ["Light machine oil (non-detergent)", "Foil HVAC tape", "Replacement fan motor (exact model match, if needed)"],
 "video": "https://www.youtube.com/watch?v=kfUBWt-2c-c",
 "intro": "Most bathroom fans get louder over time because dust unbalances the blower, a screw works loose, or the motor bearings wear. The kind of noise points to the cause: rattling usually means something loose, grinding or squealing means the motor, and flapping or whistling means the damper or duct.",
 "safety": "<strong>Safety:</strong> turn off the fan's breaker and check with a non-contact voltage tester before you remove the grille or touch the blower. Work from a stable ladder.",
 "steps": [
  step("Listen to the noise",
   "<p>Run the fan and note the sound. <strong>Rattle or vibration</strong>: loose grille, motor plate or housing. <strong>Grinding, squealing or humming</strong>: worn motor bearings. <strong>Ticking</strong>: the blower wheel rubbing the housing. <strong>Flapping or whistling</strong>: the damper or the outside vent cap.</p>"
   "<p><strong>Done right:</strong> you know which part to check first.</p>"),
  step("Clean the grille and blower",
   "<p>With the power off, remove the grille and vacuum the blower wheel and housing. Dust packs unevenly on the blades and throws the wheel off balance, which makes it wobble and hum. Wash the grille in warm soapy water and let it dry.</p>"
   "<p><strong>Done right:</strong> the blower wheel and housing are free of dust.</p>"),
  step("Tighten everything that can loosen",
   "<p>Tighten the screws that hold the motor plate to the housing, and check that the blower wheel is pushed fully onto the motor shaft. Bend the grille's spring clips slightly outward so the grille sits tight against the ceiling. Check that the housing itself is firmly fastened to the joist.</p>"
   "<p><strong>Done right:</strong> nothing moves when you wiggle the motor plate or the grille.</p>"),
  step("Oil or replace a noisy motor",
   "<p>Spin the blower by hand. If it feels rough or squeaks, put one or two drops of light non-detergent machine oil where the shaft enters the motor, if the motor isn't sealed. If the grinding comes back within weeks, or the wheel wobbles on a bent shaft, replace the motor with the exact model listed on the housing label.</p>"
   "<p><strong>Done right:</strong> the blower spins smoothly and quietly by hand.</p>"),
  step("Fix a flapping damper or vent cap",
   "<p>The damper flap at the housing outlet should swing freely and close fully. Clean it, and bend it back into shape if it's sticking. Outside, check the wall or roof vent cap: a broken or missing flap rattles in the wind and lets cold air in. Replace a damaged cap.</p>"
   "<p><strong>Done right:</strong> the damper opens and closes smoothly, and the vent cap flap seats closed when the fan is off.</p>"),
  step("Secure the duct",
   "<p>In the attic, check that the duct is fastened to the fan outlet with a clamp or foil HVAC tape, isn't resting on the housing, and runs as short and straight as possible to the outside. A duct that sags or is crushed makes the fan strain and roar. Insulated duct also cuts noise and condensation.</p>"
   "<p><strong>Done right:</strong> the duct is attached, supported and free of kinks.</p>"),
 ],
 "pro": "<strong>Replace the fan or call a pro if:</strong> the fan is still loud after cleaning and a new motor, it's rated above about 1.5 sones, or the duct needs to be rerouted through a finished ceiling. For a quiet fan, look for a sone rating of 1.0 or lower when you replace it.",
 "faq": [
  ("Why is my bathroom fan so loud all of a sudden?", "A sudden change usually means something came loose, the blower wheel picked up dust and lost balance, or the motor bearings started to fail. Clean and tighten it first, then check the motor."),
  ("Can I oil a bathroom exhaust fan motor?", "If the motor isn't sealed, one or two drops of light non-detergent machine oil on the shaft can quiet it. Many newer motors are sealed and can't be oiled; replace them when they get noisy."),
  ("What is a quiet bathroom fan rating?", "Fan noise is rated in sones. Around 1.0 sone or lower is considered quiet; older fans are often 3 to 4 sones."),
  ("Why does my bathroom fan rattle when it's windy?", "The flap in the outside vent cap or the damper in the fan is moving in the wind. Clean or bend the damper so it closes fully, and replace a broken vent cap."),
 ],
},
]

AFFILIATE_B8 = {}
