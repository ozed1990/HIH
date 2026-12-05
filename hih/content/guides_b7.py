"""Batch 7 (content plan, week 2): water softener not regenerating; water valve open or closed."""
from guides_b6 import step, fig

GUIDES_B7 = [
{
 "blog": "maintenance", "blog_title": "Home Maintenance",
 "handle": "water-softener-not-regenerating",
 "title": "Water Softener Not Regenerating? How to Troubleshoot It",
 "summary": "Water softener not regenerating? Test a manual cycle, reset the clock, check settings, salt, injector and drain line, then listen for the motor.",
 "tags": ["Beginner", "Home Maintenance", "Water", "Troubleshooting"],
 "difficulty": "Beginner", "time": "30–90 minutes", "cost": "$0–$25",
 "tools": ["Flashlight", "Broom handle or long wooden dowel", "Bucket", "Water hardness test strips"],
 "materials": ["Water softener salt (pellets or crystals)", "Silicone grease (for injector O-rings)"],
 "video": "https://www.youtube.com/watch?v=Frg103lNZyc",
 "intro": "Regeneration is the cycle that washes hardness off the resin with brine, usually at night. If it stops, hard water comes back within days. This guide shows how to tell whether yours is regenerating and how to find the cause, from a reset clock to a worn motor. Use your manual for model-specific buttons.",
 "safety": "<strong>Safety:</strong> unplug the softener and put it in bypass before you open the valve head or remove the injector cap, and release pressure the way your manual shows. Don't open the control head's electrical cover.",
 "steps": [
  step("Run a manual regeneration and watch",
   "<p>Start a manual or immediate regeneration with the button or dial your manual shows. A working softener makes the motor click or hum as it moves between cycles, sends water to the drain, and lowers the water level in the brine tank during the brine draw.</p>"
   "<p><strong>Done right:</strong> you know whether the cycle starts, whether water reaches the drain, and whether the brine level drops.</p>"),
  step("Check power and reset the clock",
   "<p>Make sure the softener is plugged in, the outlet works and the display is on. A power outage often resets the clock, so the softener regenerates at the wrong hour or skips it. Set the time of day again.</p>"
   "<p><strong>Done right:</strong> the display is on and shows the correct time.</p>"),
  step("Check the regeneration settings",
   "<p>Look up the regeneration time, hardness and schedule in your manual. Regeneration is usually set for the middle of the night, when no one uses water. If the hardness is set too low or the days between cycles too high, it rarely regenerates. On a metered softener, run a cold tap and check that the display shows water flowing.</p>"
   "<p><strong>Done right:</strong> the settings match a recent water test, and a metered unit counts water when a tap runs.</p>"),
  step("Check the salt and brine tank",
   "<p>The softener can't make brine without salt in contact with water. Keep the tank at least one-third full, and push a broom handle through the salt to find a salt bridge or mush at the bottom. Our <a href=\"/blogs/maintenance/water-softener-not-using-salt\">water softener not using salt guide</a> covers both fixes.</p>"
   "<p><strong>Done right:</strong> there's enough salt, and the handle reaches the bottom of the tank.</p>"),
  step("Clean the injector and screen",
   "<p>If the cycle runs but the brine level never drops, the injector (venturi) is probably clogged. With the softener in bypass and pressure released, remove the injector cap, rinse the screen and nozzle in warm water, put a little silicone grease on the O-rings and reassemble.</p>"
   "<p><strong>Done right:</strong> on the next manual regeneration, the brine tank's water level drops.</p>"),
  step("Check the drain and brine lines",
   "<p>Follow the drain line from the valve head to the drain. It must not be kinked, crushed, frozen or clogged at the end. Then check that the small brine line between the valve and the brine tank is firmly connected and not kinked.</p>"
   "<p><strong>Done right:</strong> both lines run free, and water flows from the drain line during regeneration.</p>"),
  step("Listen for the motor",
   "<p>Start another manual regeneration and listen at the valve head. If the display shows a regeneration but you hear no motor and no water moves, the motor, timer or control valve has likely failed. Note the model number on the valve head before you call for service.</p>"
   "<p><strong>Done right:</strong> you hear the motor move through the cycles, or you know the control head needs service.</p>"),
 ],
 "pro": "<strong>Call a water treatment technician if:</strong> the motor is silent during a manual regeneration, the cycle stops partway or never ends, water keeps running to the drain, the control valve leaks, or the softener is 10 to 15 years old and the water stays hard.",
 "faq": [
  ("How do I know if my water softener is regenerating?", "Start a manual regeneration. You should hear the motor change cycles, water should run to the drain, and the brine tank's water level should drop during the brine draw."),
  ("How long does a water softener regeneration take?", "Usually 1 to 2 hours, depending on the model and settings. Check your manual for the cycle times on yours."),
  ("Can I use water while my softener regenerates?", "You can, but water used during regeneration usually bypasses the resin and comes out hard. That's why regeneration is normally set for the middle of the night."),
  ("How often should a water softener regenerate?", "It depends on your water hardness, how much water you use and the size of the softener. Many regenerate every few days; metered models regenerate when they've treated a set amount of water."),
  ("Why did my softener stop regenerating after a power outage?", "Many timer-based softeners lose the time of day in an outage and then regenerate at the wrong hour or not at all. Reset the clock, and check that the settings are still correct."),
 ],
},
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "is-water-valve-open-or-closed",
 "title": "Is a Water Valve Open or Closed? How to Tell Every Type",
 "summary": "Lever parallel to the pipe means open. Learn to read ball valves, gate valves and fixture stops, and confirm a valve is closed before you start a repair.",
 "tags": ["Beginner", "Plumbing", "Valves", "Under 15 minutes"],
 "difficulty": "Beginner", "time": "5–15 minutes", "cost": "$0",
 "tools": ["Flashlight", "Rag or towel"],
 "materials": [],
 "video": "https://www.youtube.com/watch?v=gBPwhDOBnbI",
 "intro": "Before any plumbing repair, you need to know whether the water is really off. Some valves show it at a glance; others look exactly the same open or closed. This guide covers the valves in a typical U.S. home: lever ball valves, round-handle gate valves, and the small stop valves under sinks and toilets.",
 "safety": "<strong>Safety:</strong> turn old valves gently by hand. If a valve won't move, don't force it with a long wrench or pipe: old gate valves and stops can snap or start leaking at the stem.",
 "steps": [
  step("Identify the valve type",
   "<p>Look at the handle. A flat lever is usually a <strong>ball valve</strong>, which needs only a quarter turn. A round wheel handle is a <strong>gate valve</strong>, which takes several turns. The small valves under sinks and toilets are <strong>stop valves</strong>: an oval handle usually means a multi-turn stop, and a small lever means a quarter-turn stop.</p>"
   "<p><strong>Done right:</strong> you know whether your valve is a quarter-turn or a multi-turn type.</p>",
   fig("is-water-valve-open-or-closed-step-1", "Diagram of a ball valve with its lever parallel to the pipe (open) and across the pipe (closed), next to a round-handle gate valve", "Ball valve: lever along the pipe is open, across the pipe is closed. A gate valve looks the same either way.")),
  step("Read a ball valve by the lever",
   "<p>On a ball valve, the lever shows the position of the ball inside. If the lever runs along the pipe, the valve is open. If it crosses the pipe at a right angle, it's closed. Don't rely on which way to turn it; go by where the lever ends up.</p>"
   "<p><strong>Done right:</strong> the lever sits fully parallel (open) or fully across (closed), not in between.</p>"),
  step("Test a gate valve by turning it",
   "<p>A gate valve's wheel looks the same whether the valve is open or closed, so you have to turn it to know. Turn the wheel clockwise gently until it stops: that's closed. Turn it counterclockwise until it stops: that's fully open. When you open a gate valve, back it off about a quarter turn from the stop so it's less likely to stick.</p>"
   "<p><strong>Done right:</strong> you felt the wheel stop, so you know which end of its travel it's at.</p>"),
  step("Read the stop valves under sinks and toilets",
   "<p>An oval-handle stop closes clockwise, usually in several turns. A quarter-turn stop works like a small ball valve: handle in line with the outlet is open, across it is closed. Turn the handle until it stops, without forcing it.</p>"
   "<p><strong>Done right:</strong> the stop turns smoothly and stops firmly at the end of its travel.</p>"),
  step("Confirm with a faucet",
   "<p>After closing a valve, open a faucet it feeds (for the main shut-off, use one on the lowest floor). A short burst followed by nothing means the valve is closed. A steady flow, even a weak one, means it's still open or isn't sealing.</p>"
   "<p><strong>Done right:</strong> the faucet runs dry within a few seconds.</p>"),
  step("Check for drips and open it again slowly",
   "<p>Look at the valve stem with a flashlight and wipe it dry. A small drip at the stem of a multi-turn valve often stops if you snug the packing nut under the handle about an eighth of a turn. When the work is done, open the valve slowly to avoid a bang in the pipes, then close the faucet.</p>"
   "<p><strong>Done right:</strong> the valve is fully open again, with no drips at the stem.</p>"),
 ],
 "pro": "<strong>Call a licensed plumber if:</strong> a valve won't turn by hand, it won't stop the water when fully closed, the stem keeps leaking after you snug the packing nut, or you need the main shut-off and it fails. Your water utility can usually shut off water at the street in an emergency.",
 "faq": [
  ("Is a water valve open when the handle is parallel to the pipe?", "Yes, for a ball valve. A lever that runs along the pipe means open, and a lever across the pipe means closed. Gate valves don't show their position this way."),
  ("Which way do you turn a water valve to shut it off?", "Clockwise for gate valves and multi-turn stops (righty-tighty). For a ball valve, turn the lever a quarter turn until it crosses the pipe."),
  ("How can I tell if a gate valve is open?", "You can't by looking. Turn the wheel gently: if it turns clockwise several times before stopping, it was open. If it won't turn clockwise at all, it's already closed."),
  ("Why is water still coming out after I closed the valve?", "A little water draining from the pipes is normal. Steady flow means the valve isn't sealing, which is common on old gate valves. Use the next valve upstream or the main shut-off, and consider replacing it."),
  ("Should a gate valve be left fully open?", "Open it fully, then back it off about a quarter turn. That keeps it from sticking in the open position."),
 ],
},
]

AFFILIATE_B7 = {
 "water-softener-not-regenerating": [],
 "is-water-valve-open-or-closed": [],
}
