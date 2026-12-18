"""
HIH flagship guides, source of truth until they are saved as Shopify drafts.
Shape follows the Guide contract in hih-guide-writer.
Media tokens: src="hih-media://<file-stem>" are replaced by Shopify CDN URLs at push time (scripts/push_guides.py).
"""

def step(title, body, fig=None):
    return {"title": title, "body": body, "fig": fig}

def fig(stem, alt, caption):
    return {"stem": stem, "alt": alt, "caption": caption}

GUIDES = [
# 1 ─────────────────────────────────────────────────────────────── Kitchen
{
 "blog": "kitchen", "blog_title": "Kitchen",
 "handle": "peel-and-stick-tile-backsplash",
 "title": "How to Install a Peel-and-Stick Tile Backsplash",
 "summary": "Install a peel-and-stick tile backsplash in one afternoon: prep the wall, set a level line, cut around outlets, and seal the edges so it lasts.",
 "tags": ["Beginner", "Kitchen", "Backsplash", "Weekend project"],
 "difficulty": "Beginner", "time": "3–5 hours", "cost": "$100–$250",
 "tools": ["Tape measure", "2 ft level", "Pencil", "Utility knife with fresh blades", "Metal straightedge", "Heavy-duty scissors", "Non-contact voltage tester", "Screwdriver"],
 "materials": ["Peel-and-stick tiles (area + 10–15%)", "Degreasing cleaner", "Clean lint-free rags", "Outlet box extenders (if needed)", "Clear silicone or paintable caulk"],
 "video": "https://www.youtube.com/watch?v=vLZCdt0OY9o",
 "intro": "Peel-and-stick tile gives you the look of a tiled backsplash without mortar, grout or a wet saw. This guide is for a standard kitchen run between countertop and upper cabinets, on painted drywall in good shape.",
 "safety": "<strong>Safety:</strong> you'll remove outlet and switch covers, so switch off the breaker for that circuit and confirm the outlets are dead with a non-contact voltage tester before you start. Keep tiles at least 8 in above a gas cooktop that has no rear metal guard, and 2 in away from countertop toaster ovens.",
 "steps": [
  step("Check the wall and let fresh paint cure", "<p>Tiles need a smooth, sound, sealed surface. Fill dents with spackle and sand them flat. If you just painted, wait about three weeks before tiling: adhesive grips cured paint, not fresh paint.</p><p><strong>Done right:</strong> you can run your palm over the wall and feel no bumps, flaking or texture ridges.</p>"),
  step("Degrease and dry the wall", "<p>Kitchen walls carry an invisible film of cooking grease. Wipe the whole area with a degreasing cleaner, rinse with a damp cloth, and let it dry for at least an hour.</p><p><strong>Done right:</strong> a strip of painter's tape pressed onto the wall pulls off with firm resistance.</p>"),
  step("Mark a level start line", "<p>Countertops are rarely level, so don't use them as your guide. Find the lowest point of the counter along the run, measure 1/8 in up from it, and draw a level line across the whole wall. Your first row sits on this line. The small gap gets caulked at the end.</p><p><strong>Done right:</strong> the line is level end to end, and it is never more than about 1/4 in above the counter at its highest point.</p>",
       fig("peel-and-stick-tile-backsplash-step-3", "Diagram of a level pencil line drawn 1/8 inch above the lowest point of the countertop", "Start from a level line, not from the countertop.")),
  step("Dry-fit and plan the cuts", "<p>Hold tiles against the wall (backing still on) to see where the last column lands. If you'd end with a sliver under 2 in wide at a visible edge, shift your starting point so both ends get a wider piece. Start in the most visible spot, usually behind the sink, and work outward.</p><p><strong>Done right:</strong> no visible edge ends in a sliver.</p>"),
  step("Stick the first tile, then work along the row", "<p>Peel back half the backing, align the tile with your line, and press lightly from the center outward. Peel off the rest and smooth it down. Overlap or butt the next tile exactly as the manufacturer's instructions show, then press every tile firmly once it's straight. Light pressure lets you reposition; firm pressure sets the bond.</p><p><strong>Done right:</strong> joints line up and pattern lines run straight across the seams.</p>"),
  step("Cut around outlets and switches", "<p>With the power still off, lay the tile over the box, mark the opening, and cut it with scissors or a utility knife against a straightedge. Cut just inside the line: the cover plate hides the edge. If the tile adds noticeable thickness, add a plastic box extender so the device stays flush and secure.</p><p><strong>Done right:</strong> the cover plate sits flat and covers every cut edge.</p>",
       fig("peel-and-stick-tile-backsplash-step-6", "Diagram showing how to mark and cut a tile around an outlet box, cutting slightly inside the box outline", "Cut inside the line; the cover plate hides the edge.")),
  step("Trim the ends and seal the edges", "<p>Cut end tiles with a fresh blade against a straightedge. Run a thin bead of clear silicone along the countertop gap and any edge near the sink, then smooth it with a wet fingertip. Reinstall cover plates and restore power.</p><p><strong>Done right:</strong> the bottom edge is sealed, and no tile edge lifts when you run a fingernail along it.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the wall is soft, water-stained or crumbling behind the sink (that points to a leak), or an outlet box is loose or scorched. Fix those first, because tile will hide the problem, not solve it.",
 "faq": [
  ("Can you put peel-and-stick tile over existing tile?", "Often yes, if the old tile is flat, glossy-clean and the grout lines are shallow. Deep grout lines show through thin vinyl tiles, so skim them with a thin coat of patching compound first. Check your product's instructions."),
  ("Does peel-and-stick backsplash work behind a stove?", "Many products allow it, with conditions. A common manufacturer rule is to keep tiles at least 8 in above a gas cooktop that has no rear metal guard. Read the specific product's heat guidance before you buy."),
  ("How long does a peel-and-stick backsplash last?", "On a well-prepared, degreased wall, quality tiles can last for years. Most early failures come from grease or fresh paint under the adhesive."),
  ("Can you remove it later without damaging the wall?", "Usually, if you warm the tiles with a hair dryer and peel slowly at a low angle. Expect some paint touch-up afterward."),
 ],
},
# 2 ─────────────────────────────────────────────────────────────── Bathroom
{
 "blog": "bathroom", "blog_title": "Bathroom",
 "handle": "how-to-recaulk-a-bathtub",
 "title": "How to Recaulk a Bathtub (Clean Lines, No Mold)",
 "summary": "Remove old caulk, prep the joint, and lay a clean, watertight silicone bead around your tub, using painter's tape for perfectly straight lines.",
 "tags": ["Beginner", "Bathroom", "Caulking", "Under 3 hours"],
 "difficulty": "Beginner", "time": "2–3 hours + 24 h cure", "cost": "$25–$50",
 "tools": ["Plastic razor scraper or caulk removal tool", "Utility knife", "Caulk gun", "Painter's tape", "Shop vacuum", "Drop cloth"],
 "materials": ["100% silicone kitchen-and-bath caulk", "Caulk remover (for stubborn residue)", "Rubbing alcohol", "Clean rags", "Mildew cleaner (if there is mold)"],
 "video": "https://www.youtube.com/watch?v=AcgErpZ_D0c",
 "intro": "Cracked, peeling or moldy caulk lets water behind your tub surround, where it rots framing and grows mold you can't see. Recaulking is one of the highest-value two-hour jobs in the house. This guide covers the joint between a tub and its tile or surround.",
 "safety": "<strong>Safety:</strong> open a window or run the exhaust fan while you use rubbing alcohol and silicone. Wear gloves. Use a plastic blade on acrylic or fiberglass tubs, because metal scratches them.",
 "steps": [
  step("Protect the tub and cut the old caulk", "<p>Close the drain and lay a drop cloth in the tub. Score along both edges of the old bead with a utility knife held at a low angle, so you cut the caulk and not the tub.</p><p><strong>Done right:</strong> both edges of the bead are free along the whole joint.</p>"),
  step("Pull and scrape out every trace", "<p>Grab the cut bead and pull it out in strips. Scrape the leftovers with a plastic razor or caulk removal tool, and use caulk remover on stubborn film. New silicone won't stick to old silicone.</p><p><strong>Done right:</strong> when you drag a fingernail along the joint, nothing rubbery catches.</p>"),
  step("Kill mold and dry the joint completely", "<p>Treat any black spots with mildew cleaner, rinse, then vacuum out the gap. Wipe both surfaces with rubbing alcohol and let the joint dry overnight if you can. Trapped moisture is the main reason fresh caulk fails or mold returns.</p><p><strong>Done right:</strong> the joint is bone dry and spotless.</p>"),
  step("Tape both sides of the joint", "<p>Run painter's tape along the tub and along the wall, leaving a gap about 1/4 in wide centered on the joint. This sets the width of your finished bead and gives you razor-straight edges.</p><p><strong>Done right:</strong> two parallel tape lines, the same distance from the corner all the way around.</p>",
       fig("how-to-recaulk-a-bathtub-step-4", "Cross-section diagram of a tub-to-tile joint with painter's tape on both sides leaving a 1/4 inch gap", "Tape sets the bead width and keeps the edges straight.")),
  step("Run one continuous bead", "<p>Cut the nozzle at a 45° angle to make a small opening. Holding the gun at a steady angle, push the bead along the joint in one smooth pass per side, squeezing evenly. Pushing, rather than pulling, drives silicone into the gap.</p><p><strong>Done right:</strong> the gap is filled with no voids or bubbles, and the bead stays between the tape lines.</p>"),
  step("Tool the bead, then pull the tape while wet", "<p>Smooth the bead with a wet fingertip or a caulk-finishing tool in one pass per section, pressing it into a slight concave curve. Pull the tape right away, away from the bead at a low angle, before the silicone skins over.</p><p><strong>Done right:</strong> a smooth, concave bead with crisp edges.</p>",
       fig("how-to-recaulk-a-bathtub-step-6", "Diagram comparing a correct concave caulk bead with an incorrect bulging bead", "A slight concave curve sheds water and grips both surfaces.")),
  step("Let it cure before using the tub", "<p>Silicone skins over in about 30 minutes but needs about 24 hours to cure. Keep water off it until then, or follow your product's cure time if it's longer.</p><p><strong>Done right:</strong> after 24 hours the bead is firm and doesn't dent when pressed.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the wall tiles or surround flex when pressed, grout is crumbling, or the subfloor near the tub feels soft. Those are signs water has already gotten behind the wall.",
 "faq": [
  ("Can I caulk over old caulk?", "No. New silicone doesn't bond to old caulk or its residue, so it peels quickly. Remove it completely and clean the joint first."),
  ("Silicone or acrylic caulk for a bathtub?", "Use 100% silicone rated for kitchen and bath. It stays flexible and waterproof in wet areas. Acrylic latex is easier to tool and paintable, but it doesn't last as long in a shower."),
  ("How long before I can shower after caulking?", "Most silicone is touch-dry in about 30 minutes and fully cured in about 24 hours. Check your tube; some products are rated for water sooner."),
  ("Why does mold come back in new caulk?", "Usually because the joint wasn't fully dry or clean, or the bathroom isn't ventilated. Run the fan for 20–30 minutes after showers."),
 ],
},
# 3 ─────────────────────────────────────────────────────────────── Flooring
{
 "blog": "flooring", "blog_title": "Flooring",
 "handle": "how-to-install-vinyl-plank-flooring",
 "title": "How to Install Luxury Vinyl Plank Flooring",
 "summary": "Install click-lock luxury vinyl plank (LVP) flooring: prep a flat subfloor, plan the layout, stagger seams, and leave the right expansion gap.",
 "tags": ["Intermediate", "Flooring", "Vinyl plank", "Weekend project"],
 "difficulty": "Intermediate", "time": "1–2 days per room", "cost": "$2–$5 per sq ft",
 "tools": ["Tape measure", "Utility knife", "Speed square", "Rubber mallet and tapping block", "Pull bar", "Spacers", "Pry bar", "Jamb saw or oscillating tool", "Knee pads"],
 "materials": ["Click-lock vinyl plank (area + 10–15%)", "Underlayment (only if the manufacturer allows it)", "Floor-leveling compound (for low spots)", "Transition strips", "Quarter round or baseboard"],
 "video": "https://www.youtube.com/watch?v=Qc4crkKnmLU",
 "intro": "Click-lock vinyl plank floats over most flat, solid subfloors, needs no glue, and stands up to water better than laminate. This guide covers a typical bedroom or living room. Your product's installation sheet always wins over general advice, especially on gap size and underlayment.",
 "safety": "<strong>Safety:</strong> wear knee pads and eye protection when cutting. If you're pulling up old sheet vinyl or tile in a home built before the 1980s, don't sand or break it until it has been tested for asbestos.",
 "steps": [
  step("Prep the room and the subfloor", "<p>Remove baseboards (number them for reinstallation), old carpet and staples. Vacuum thoroughly. Lay a long straightedge across the floor and fill dips with leveling compound. Grind or sand high spots. Click joints break over humps and hollows.</p><p><strong>Done right:</strong> the floor is clean, solid, and as flat as your product's tolerance requires (often about 3/16 in over 10 ft).</p>"),
  step("Undercut door jambs", "<p>Lay a plank on a scrap of underlayment against the door casing and cut the casing along its top with a jamb saw. The new floor slides underneath, giving you a clean edge without trim.</p><p><strong>Done right:</strong> a plank slides under the casing with a little room to spare.</p>"),
  step("Plan the layout so both walls get wide boards", "<p>Measure the room's width and divide by the plank's face width. If the last row would be narrower than half a plank, rip the first row narrower so the first and last rows match. Run planks parallel to the longest wall or toward the main light source.</p><p><strong>Done right:</strong> no row on either side is narrower than half a plank.</p>",
       fig("how-to-install-vinyl-plank-flooring-step-3", "Floor plan diagram showing balanced first and last rows and end joints staggered at least 6 inches apart", "Balance the edge rows and stagger end joints at least 6 in.")),
  step("Install the first row with spacers", "<p>Trim the tongue off the long edge of the first-row planks that face the wall. Set spacers against the wall to hold the expansion gap your manufacturer specifies (commonly about 1/4 in), and click each plank's short end into the last.</p><p><strong>Done right:</strong> the first row is dead straight, so check it with a string line, and the gap is consistent.</p>",
       fig("how-to-install-vinyl-plank-flooring-step-4", "Section diagram showing a vinyl plank stopping short of the wall with an expansion gap hidden under the baseboard", "The baseboard hides the expansion gap; never pin the floor to the wall.")),
  step("Stagger seams and click rows together", "<p>Start each new row with the offcut from the previous row, as long as it's at least 8 in long and the end joints land at least 6 in from those in the row before. Angle the long edge into the previous row, lower it, and tap the short end closed with a tapping block.</p><p><strong>Done right:</strong> joints close fully with no gaps or lifted edges, and no seams line up into an obvious pattern.</p>"),
  step("Fit the last row and tight spots", "<p>Measure the last row at several points, subtract the expansion gap, and rip planks to width. Use the pull bar where you can't swing a mallet. Mix planks from several boxes as you go to spread out color and pattern repeats.</p><p><strong>Done right:</strong> the last row is snug, with the gap kept all the way around.</p>"),
  step("Add transitions and reinstall trim", "<p>Install transition strips at doorways and where the floor meets other flooring. Reinstall baseboards or add quarter round, nailing into the wall, never into the floor.</p><p><strong>Done right:</strong> all edges are covered, and the floor can still move freely under the trim.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the subfloor is bouncy or soft, there's moisture coming up through a concrete slab, or you're laying over radiant heat. Each needs work beyond a standard floating install.",
 "faq": [
  ("Do I need underlayment under vinyl plank?", "Only if the manufacturer allows it. Many planks have a pad already attached, and adding more can void the warranty and stress the locking joints. Over concrete, a vapor barrier may be required."),
  ("Do I need to acclimate vinyl plank flooring?", "Follow your product's instructions. Many brands recommend leaving the boxes in the room for about 48 hours at normal living temperature before you install."),
  ("How big should the expansion gap be?", "It depends on the product. Around 1/4 in is common for rooms of normal size, and larger rooms may need more or a transition break."),
  ("Can I install vinyl plank over tile?", "Often, if the tile is solid and flat and the grout lines are shallow. Deep grout lines should be filled first."),
 ],
},
# 4 ─────────────────────────────────────────────────────────────── Painting & Walls
{
 "blog": "painting-walls", "blog_title": "Painting & Walls",
 "handle": "how-to-patch-a-hole-in-drywall",
 "title": "How to Patch a Hole in Drywall (Any Size)",
 "summary": "Patch drywall holes from nail-size to fist-size: pick the right method, apply thin coats, feather the edges, and get a repair that disappears under paint.",
 "tags": ["Beginner", "Walls", "Drywall", "Under 2 hours"],
 "difficulty": "Beginner", "time": "1 hour + drying time", "cost": "$10–$30",
 "tools": ["4 in and 6 in drywall knives", "Utility knife", "Drywall saw", "Drill-driver", "Sanding sponge (fine)", "Pencil and square", "Flashlight"],
 "materials": ["Lightweight spackling or premixed joint compound", "Self-adhesive mesh patch (for 1–4 in holes)", "Scrap drywall (for larger holes)", "Drywall screws", "Primer and matching paint"],
 "video": "https://www.youtube.com/watch?v=PLGmTzEGSIY",
 "intro": "Doorknob dings, anchor holes and moving-day gouges are a few dollars and a little patience to fix. The secret is matching the method to the hole size and using several thin coats instead of one thick one.",
 "safety": "<strong>Safety:</strong> before cutting into a wall, shine a flashlight into the hole to check for wires and pipes, which usually run along studs. Wear a dust mask while sanding.",
 "steps": [
  step("Pick the method for your hole size", "<p>Small holes up to about 1/2 in (nails, screws, anchors) get spackle alone. Holes from 1/2 in to about 4 in get a self-adhesive mesh patch. Anything larger gets a new piece of drywall.</p><p><strong>Done right:</strong> you know which of the three methods you're using before you open a tub of compound.</p>",
       fig("how-to-patch-a-hole-in-drywall-step-1", "Chart of three drywall hole sizes and matching repair methods: spackle, mesh patch, drywall piece", "Match the method to the hole.")),
  step("Clean up the edges", "<p>Cut away torn paper and crumbled gypsum with a utility knife, and push in any loose anchor. Lightly sand ridges so the patch sits flat.</p><p><strong>Done right:</strong> the hole has firm edges with no paper fuzz sticking out.</p>"),
  step("Small holes: fill flush with spackle", "<p>Press spackle in with a putty knife, then scrape the surface level in a single pass. Overfill very slightly, because spackle shrinks a little as it dries.</p><p><strong>Done right:</strong> after drying and a light sanding, the spot is flush and invisible to your fingertips.</p>"),
  step("Medium holes: cover with a mesh patch", "<p>Center the self-adhesive patch over the hole and press it flat. Spread a thin coat of compound over it, extending 2 in beyond the patch on every side.</p><p><strong>Done right:</strong> the mesh is fully covered but you can still faintly see its outline. Don't try to hide it in one coat.</p>"),
  step("Large holes: screw in a drywall patch", "<p>Cut a square of scrap drywall slightly larger than the hole. Trace it on the wall and cut out the damaged area along the lines. Screw a wood backer strip across the inside of the opening, then screw the patch to the backer. Tape the seams with mesh tape.</p><p><strong>Done right:</strong> the patch sits flush with the wall and doesn't move when you press it.</p>"),
  step("Apply thin coats and feather the edges", "<p>Spread two or three thin coats, letting each dry fully. Each coat should be wider than the last (6 in, then 10 in) and pressed thin at the edges. Wide, thin coats blend in. Thick coats leave a bump you'll see in raking light.</p><p><strong>Done right:</strong> a straightedge held across the patch rocks on nothing.</p>",
       fig("how-to-patch-a-hole-in-drywall-step-6", "Section diagram showing three progressively wider, thinner coats of joint compound feathered over a patch", "Each coat wider and thinner than the last.")),
  step("Sand, prime and paint", "<p>Sand lightly with a fine sponge, wipe off the dust, and prime the patch so it doesn't flash through the paint as a dull spot. Then paint, feathering out past the primer.</p><p><strong>Done right:</strong> from across the room, and with a flashlight held flat against the wall, you can't find the repair.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the damage is from water (stains, soft or swollen drywall), there's a crack that keeps reopening, or the wall is old plaster rather than drywall. Each needs a different repair.",
 "faq": [
  ("Spackle or joint compound?", "Spackle shrinks less and dries faster, which makes it best for small holes. Joint compound spreads more easily over large areas, which makes it better over patches and tape."),
  ("How long does joint compound take to dry?", "Thin coats of premixed compound typically dry in a few hours to overnight, depending on thickness and humidity. Setting-type (powder) compounds harden in a set time printed on the bag."),
  ("Why can I still see the patch after painting?", "Usually there was no primer under the paint, the edges weren't feathered wide enough, or the wall's texture doesn't match. Prime the patch, and feather the compound farther out."),
  ("Do I need to prime before painting a patch?", "Yes. Compound absorbs paint differently than the wall around it, so unprimed patches show as dull spots."),
 ],
},
# 5 ─────────────────────────────────────────────────────────────── Plumbing
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "how-to-fix-a-running-toilet",
 "title": "How to Fix a Running Toilet",
 "summary": "Find out why your toilet keeps running with a 10-minute dye test, then fix the flapper, chain or fill valve yourself with basic tools.",
 "tags": ["Beginner", "Plumbing", "Toilet", "Under 1 hour"],
 "difficulty": "Beginner", "time": "30–60 minutes", "cost": "$5–$30",
 "tools": ["Sponge", "Bucket", "Adjustable pliers", "Flashlight"],
 "materials": ["Food coloring", "Replacement flapper matching your flush valve (2 in or 3 in)", "Replacement fill valve (if needed)"],
 "video": "https://www.youtube.com/watch?v=7ePc9cz__FM",
 "intro": "A running toilet can waste hundreds of gallons a day, and the fix is almost always one of three cheap parts inside the tank: the flapper, the chain, or the fill valve. Diagnose first, then replace only what's actually wrong.",
 "safety": "<strong>Safety:</strong> tank water is clean, but set the lid somewhere it can't fall. It's heavy and porcelain cracks. Turn supply valves gently. If the shut-off under the toilet won't turn or starts leaking, stop and use your home's main shut-off.",
 "steps": [
  step("Get to know the tank", "<p>Lift the lid. The fill valve (left) refills the tank and shuts off when its float rises. The overflow tube (center) drains excess water into the bowl. The flapper (bottom) seals the flush valve and lifts on a chain when you flush.</p><p><strong>Done right:</strong> you can point to the fill valve, float, overflow tube, flapper and chain.</p>",
       fig("how-to-fix-a-running-toilet-step-1", "Labeled diagram of a toilet tank showing fill valve, float, overflow tube, flapper, chain and water line", "The water line should sit about 1 in below the top of the overflow tube.")),
  step("Run the dye test", "<p>Add a few drops of food coloring to the tank and don't flush for 15–20 minutes. If color appears in the bowl, water is leaking past the flapper. If not, but the toilet still refills by itself, water is probably spilling into the overflow tube from a fill valve set too high.</p><p><strong>Done right:</strong> you know whether you have a flapper problem or a fill-level problem.</p>"),
  step("Check the water level", "<p>Look at the water against the overflow tube. If it's running over the top, lower the float by turning the adjustment screw or sliding the clip on the fill valve's float, until the level settles about 1 in below the top of the tube or at the mark inside the tank.</p><p><strong>Done right:</strong> after a flush, the water stops below the top of the overflow tube and stays there.</p>"),
  step("Adjust the chain", "<p>A chain that's too tight holds the flapper open slightly. One that's too long can get caught under it. With the flapper closed, the chain should have about 1/2 in of slack.</p><p><strong>Done right:</strong> the flapper drops cleanly and seats flat every time you flush.</p>"),
  step("Replace a worn flapper", "<p>Shut off the supply valve and flush to drain the tank. Unhook the chain, slide the flapper's ears off the pegs on the overflow tube, and take it to the store so you can match the size (2 in or 3 in) and style. Install the new flapper, hook the chain with the right slack, and turn the water back on.</p><p><strong>Done right:</strong> the dye test now shows no color in the bowl.</p>"),
  step("Replace the fill valve if it still runs", "<p>If the fill valve hisses, refills constantly or won't shut off at the right level, replace it. Shut off the water, drain and sponge the tank dry, disconnect the supply line, and unscrew the locknut under the tank. Set the new fill valve to the height in its instructions, tighten the locknut hand-tight plus a quarter turn, then reconnect and test.</p><p><strong>Done right:</strong> the tank fills to the right level, shuts off cleanly, and nothing drips under the tank.</p>"),
 ],
 "pro": "<strong>Call a plumber if:</strong> the shut-off valve leaks or won't turn, water is leaking where the tank meets the bowl, or the flush valve seat itself is cracked. Those mean taking the tank off.",
 "faq": [
  ("How much water does a running toilet waste?", "A steady leak can waste hundreds of gallons a day, often enough to show up on your water bill."),
  ("Why does my toilet run every few minutes on its own?", "That's a slow leak past the flapper (called phantom flushing). The tank slowly drains into the bowl until the fill valve kicks on to top it up. The dye test confirms it."),
  ("Are universal flappers really universal?", "Not quite. Flappers come in 2 in and 3 in sizes and several mounting styles, and some brands use their own designs. Bring the old one to the store to compare."),
  ("Should I replace the flapper and fill valve together?", "Only if both are worn. They're cheap, so replacing both on an older toilet saves a second trip, but diagnose first."),
 ],
},
# 6 ─────────────────────────────────────────────────────────────── Electrical
{
 "blog": "electrical", "blog_title": "Electrical Basics",
 "handle": "how-to-replace-a-light-switch",
 "title": "How to Replace a Light Switch (Single-Pole)",
 "summary": "Safely replace a standard single-pole light switch: kill and verify power, label wires, connect ground and terminals correctly, and test.",
 "tags": ["Intermediate", "Electrical", "Switches", "Under 1 hour"],
 "difficulty": "Intermediate", "time": "30–45 minutes", "cost": "$5–$25",
 "tools": ["Non-contact voltage tester", "Screwdrivers (flat and Phillips)", "Wire strippers", "Needle-nose pliers", "Masking tape and marker", "Flashlight"],
 "materials": ["Single-pole switch rated for your circuit (15 A or 20 A)", "Cover plate"],
 "video": "https://www.youtube.com/watch?v=ro3DSQQHfbM",
 "intro": "A single-pole switch is the one-switch-one-light type. It has two brass terminals and a green ground screw, and replacing one is a manageable first electrical job. If your box holds a switch with three or more terminals (not counting ground), it's a 3-way or 4-way. That's a different guide.",
 "safety": "<strong>Safety:</strong> this job is only safe with the power off <em>and verified off</em>. Switch off the breaker, then test the wires with a non-contact voltage tester you've just checked on a known live outlet. Never work on aluminum wiring (dull silver conductors) yourself. Check your local rules: some areas require a permit or licensed electrician even for like-for-like replacements.",
 "steps": [
  step("Turn off the breaker and verify the power is off", "<p>Switch off the breaker for the circuit, then flip the light switch. The light should stay off. Remove the cover plate, and hold your tester near each wire and terminal. Test the tester on a live outlet first, so you know it works.</p><p><strong>Done right:</strong> the tester stays silent on every wire in the box, and it beeped on the known live outlet.</p>"),
  step("Pull the switch out and label the wires", "<p>Remove the two mounting screws and gently pull the switch out. Before disconnecting anything, take a photo and put a tape label on each wire: the two wires on the brass screws, plus the bare or green ground. If there are extra wires spliced at the back of the box with a wire nut, leave them alone.</p><p><strong>Done right:</strong> you have a photo, and every wire attached to the switch is labeled.</p>"),
  step("Check the new switch's terminals", "<p>On a single-pole switch, the two brass terminals are interchangeable, and the green screw is for ground. Match the new switch's amp rating (stamped on it) to the old one's.</p><p><strong>Done right:</strong> the new switch has the same terminal layout and rating as the old one.</p>",
       fig("how-to-replace-a-light-switch-step-3", "Diagram of a single-pole light switch showing two brass terminals and a green ground screw", "Two brass terminals for the hot wires, green screw for ground.")),
  step("Connect the ground first", "<p>Loosen the green screw, wrap the bare copper ground wire clockwise around it, and tighten. Clockwise matters: tightening the screw then pulls the loop in instead of pushing it off.</p><p><strong>Done right:</strong> the ground is snug under the screw head, with no copper strands sticking out.</p>",
       fig("how-to-replace-a-light-switch-step-4", "Diagram showing a wire hook wrapped clockwise around a terminal screw versus counter-clockwise", "Wrap clockwise so tightening pulls the wire in.")),
  step("Connect the two hot wires", "<p>Bend a hook in each labeled wire (strip to about 5/8 in if needed) and wrap one around each brass terminal clockwise. Tighten firmly. Use the screw terminals rather than the push-in holes on the back of the switch, because screws make a more reliable connection.</p><p><strong>Done right:</strong> each wire is tight under its screw, insulation reaches close to the screw, and no bare copper extends past the screw head.</p>"),
  step("Fold it in, mount it, and test", "<p>Fold the wires neatly into the box, screw the switch in straight with \"OFF\" reading right side up, and add the cover plate. Turn the breaker back on and test the switch.</p><p><strong>Done right:</strong> the light works, the switch sits flush and doesn't feel warm after several minutes of use.</p>"),
 ],
 "pro": "<strong>Call a licensed electrician if:</strong> you find aluminum wiring, scorched or brittle insulation, no ground wire where you expected one, a box that's loose in the wall, or more wires than this guide describes. Also call one if a breaker trips when you restore power.",
 "faq": [
  ("Which wire goes on which screw on a single-pole switch?", "On a standard single-pole switch, the two hot wires can go on either brass screw. They're interchangeable. The bare copper or green wire always goes on the green ground screw."),
  ("Do I need a permit to replace a light switch?", "It depends on where you live. Many U.S. jurisdictions allow homeowners to replace a switch like-for-like without a permit, and others don't. Check with your local building department."),
  ("What if there's a white wire on the switch?", "In some older switch loops, a white wire is used as a hot and should be marked with black or red tape. Reconnect it exactly as it was, and consider asking an electrician to confirm the wiring."),
  ("Why does my new switch feel warm?", "A dimmer can run slightly warm, but a standard switch shouldn't. Turn off the power and check for loose connections. If it's still warm, call an electrician."),
 ],
},
# 7 ─────────────────────────────────────────────────────────────── Doors & Windows
{
 "blog": "doors-windows", "blog_title": "Doors & Windows",
 "handle": "how-to-weatherstrip-a-door",
 "title": "How to Weatherstrip an Exterior Door",
 "summary": "Stop drafts around an exterior door: find the leaks, replace kerf-in weatherstripping or add new seals, and adjust the sweep for a tight close.",
 "tags": ["Beginner", "Doors", "Energy savings", "Under 2 hours"],
 "difficulty": "Beginner", "time": "1–2 hours", "cost": "$20–$60",
 "tools": ["Tape measure", "Utility knife", "Hacksaw or snips", "Putty knife", "Screwdriver or drill-driver", "Flashlight"],
 "materials": ["Kerf-in foam or silicone weatherstrip (if your frame has a groove)", "Adhesive foam or V-strip (if it doesn't)", "Door sweep or threshold seal", "Rubbing alcohol and rag"],
 "video": "https://www.youtube.com/watch?v=wEJvpoVrwLk",
 "intro": "Even a gap of 1/8 in around an exterior door lets in a surprising amount of air. New weatherstripping is one of the cheapest energy upgrades you can make, and it also cuts noise, dust and bugs. This guide covers a standard hinged entry door.",
 "safety": "<strong>Safety:</strong> wear gloves when cutting metal-backed weatherstrip, because cut edges are sharp. If you lift the door off its hinges, have a helper. Exterior doors are heavy.",
 "steps": [
  step("Find where the air gets in", "<p>On a cold or windy day, run your hand around the closed door's edges. At night, have a helper shine a flashlight around the perimeter from outside while you look for light from inside. Close the door on a sheet of paper in several spots: if it slides out easily, the seal there is too weak.</p><p><strong>Done right:</strong> you've marked the leaky zones, usually the latch side, the top corners and the bottom.</p>",
       fig("how-to-weatherstrip-a-door-step-1", "Front view of an exterior door frame with common air leak zones highlighted at the latch side, top corners and bottom", "Most leaks hide at the latch side, top corners and bottom.")),
  step("Identify your weatherstrip type", "<p>Look at the doorstop, the molding the door closes against. Most modern doors have a slot (kerf) with a foam or rubber strip pressed into it. Older doors may have nailed-on strips or none at all. Buy the matching type.</p><p><strong>Done right:</strong> you know whether you need kerf-in strip or surface-mounted seals.</p>",
       fig("how-to-weatherstrip-a-door-step-2", "Section diagrams comparing kerf-in weatherstrip pressed into a groove with surface-applied adhesive foam", "Kerf-in strip presses into a groove; adhesive foam sticks to the stop.")),
  step("Remove the old weatherstrip", "<p>Kerf-in strip pulls straight out: grab the end and peel it along its length. For adhesive foam, scrape it off with a putty knife and clean the residue with rubbing alcohol.</p><p><strong>Done right:</strong> the groove or stop is clean and dry along its whole length.</p>"),
  step("Install the new strip on the head, then the sides", "<p>Cut the top piece to fit between the side jambs and press it in. Then run each side piece from the top down, cutting it to length at the floor. Push kerf-in strip in with your thumb, not a tool, so you don't tear the flange.</p><p><strong>Done right:</strong> the strip is continuous, with tight corners and no gaps or stretched sections.</p>"),
  step("Seal the bottom", "<p>Check the door sweep or threshold seal. Replace a torn sweep, then adjust it so it brushes the threshold lightly. Many thresholds also have adjustment screws that raise them to meet the door.</p><p><strong>Done right:</strong> no light shows under the door, and it still opens without dragging.</p>"),
  step("Test the close and adjust", "<p>New weatherstrip is thicker than worn-out strip, so the door may need a firmer push to latch for the first few days. If it won't latch at all, adjust the strike plate slightly outward. Repeat the paper test.</p><p><strong>Done right:</strong> the door latches with a normal push, and the paper is gripped firmly everywhere.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the door is warped, the frame is rotted (soft wood near the bottom of the jambs), or there's a gap you can see even with new seals. Those need frame repair or a door adjustment, not just weatherstripping.",
 "faq": [
  ("How do I know if my door needs new weatherstripping?", "Drafts you can feel, light visible around the edges, a sheet of paper that slides out when the door is closed on it, or strips that are flattened, cracked or missing."),
  ("What's the best weatherstripping for an exterior door?", "If your frame has a kerf slot, use the matching kerf-in foam or silicone. It's the most durable option. Adhesive foam works on doors without a slot but wears faster."),
  ("Why won't my door close after new weatherstripping?", "New seals are fuller than old ones. Give them a few days to compress, or move the strike plate slightly."),
  ("How often should door weatherstripping be replaced?", "Inspect it every fall. Most strips last a few years before they flatten or crack."),
 ],
},
# 8 ─────────────────────────────────────────────────────────────── Outdoor & Garden
{
 "blog": "outdoor-garden", "blog_title": "Outdoor & Garden",
 "handle": "how-to-build-a-raised-garden-bed",
 "title": "How to Build a Raised Garden Bed",
 "summary": "Build a 4×8 ft cedar raised garden bed: pick a sunny site, assemble a square frame, block weeds and burrowing pests, and fill it with the right soil mix.",
 "tags": ["Beginner", "Garden", "Outdoor", "Weekend project"],
 "difficulty": "Beginner", "time": "3–4 hours", "cost": "$150–$350",
 "tools": ["Drill-driver", "Tape measure", "Speed square", "4 ft level", "Flat shovel", "Rake", "Staple gun", "Utility knife"],
 "materials": ["Six 2×6 cedar boards, 8 ft (two are cut in half for the ends)", "One 4×4 cedar post, 8 ft (cut into 4 corner blocks)", "3 in exterior deck screws", "1/2 in galvanized hardware cloth (optional, for gophers and moles)", "Cardboard or landscape fabric", "Bed fill: about 1 cu yd of topsoil and compost mix"],
 "video": "https://www.youtube.com/watch?v=RI184FlM-IM",
 "intro": "A raised bed warms up earlier in spring, drains better than most yard soil, and keeps your vegetables at a comfortable height. A 4×8 ft bed 11 in deep is a classic first build: everything is in arm's reach and it uses standard lumber lengths.",
 "safety": "<strong>Safety:</strong> call 811 before digging, even shallowly. It's free, and it marks buried utility lines. Don't use old railroad ties or pressure-treated lumber of unknown age for food beds. Wear gloves when cutting hardware cloth.",
 "steps": [
  step("Pick a sunny, level spot", "<p>Most vegetables need at least 6–8 hours of direct sun. Choose a spot near a hose bib, away from tree roots, with room to walk around all sides. Keep the bed no wider than 4 ft so you can reach the center from either side.</p><p><strong>Done right:</strong> the site gets full sun most of the day, and the bed's center is within 2 ft of an edge.</p>",
       fig("how-to-build-a-raised-garden-bed-step-1", "Plan diagram of a 4 by 8 foot raised bed showing a 2 foot reach zone from each side", "At 4 ft wide, every plant is within a 2 ft reach.")),
  step("Cut the boards and corner posts", "<p>Cut two of the 8 ft 2×6s in half to make four 4 ft end boards. Cut the 4×4 into four corner blocks 11 in long, matching two stacked 2×6s (each 5.5 in actual).</p><p><strong>Done right:</strong> you have four 8 ft sides, four 4 ft ends, and four 11 in corner blocks.</p>"),
  step("Assemble the frame", "<p>Screw the side and end boards into the corner blocks with two 3 in deck screws per board end, stacking two boards per side. Pre-drill near board ends to prevent splitting.</p><p><strong>Done right:</strong> the frame is square: its two diagonal measurements match within 1/4 in.</p>"),
  step("Level the bed in place", "<p>Set the frame on the site. Skim off the grass, then dig down under high corners until the frame is level both ways. Don't prop low corners up on blocks.</p><p><strong>Done right:</strong> the level reads true along each side, and the frame touches the soil everywhere.</p>"),
  step("Block pests and weeds", "<p>If gophers or moles are a problem where you live, staple 1/2 in hardware cloth across the bottom of the frame. Then lay plain cardboard (tape and labels removed) over the grass. It smothers the weeds and breaks down within a season.</p><p><strong>Done right:</strong> the base is covered edge to edge, with no gaps where grass can poke through.</p>"),
  step("Fill with a loose, rich mix", "<p>A 4×8 ft bed 11 in deep holds about 29 cubic feet, a bit over 1 cubic yard. A simple mix is about 60% screened topsoil and 40% compost. Fill to an inch or two below the rim, water deeply, and top up after it settles.</p><p><strong>Done right:</strong> the soil is loose enough to push your fingers in to the knuckle, and it settles evenly after watering.</p>",
       fig("how-to-build-a-raised-garden-bed-step-6", "Cross-section of a raised bed showing hardware cloth, cardboard layer and topsoil-compost fill", "Base layers stop pests and weeds; the mix feeds the plants.")),
 ],
 "pro": "<strong>Get help if:</strong> the site has a steep slope (beds need terracing), you're near buried utilities or a septic field, or you want built-in irrigation tied to your house's water supply, which may need a backflow preventer.",
 "faq": [
  ("How deep should a raised garden bed be?", "About 10–12 in suits most vegetables, especially when the bed sits on loosened native soil. Root crops like carrots like more depth."),
  ("What wood is best for raised beds?", "Cedar and redwood resist rot naturally and are popular for food gardens. Modern pressure-treated lumber is considered safer than older formulas, but many gardeners still prefer untreated cedar."),
  ("How much soil do I need for a 4×8 raised bed?", "Multiply length × width × depth in feet. A 4×8 ft bed 11 in deep needs about 29 cubic feet, or about 1.1 cubic yards."),
  ("Should I put anything in the bottom of a raised bed?", "Cardboard smothers grass and weeds, and hardware cloth stops burrowing animals. Skip gravel layers: they don't improve drainage in a raised bed."),
 ],
},
# 9 ─────────────────────────────────────────────────────────────── Storage
{
 "blog": "storage", "blog_title": "Storage & Organization",
 "handle": "how-to-install-floating-shelves",
 "title": "How to Install Floating Shelves That Don't Sag",
 "summary": "Install floating shelves level and solid: find the studs, mount the hidden bracket with the right fasteners, and slide on the shelf for a clean look.",
 "tags": ["Beginner", "Storage", "Shelving", "Under 2 hours"],
 "difficulty": "Beginner", "time": "1–2 hours", "cost": "$40–$150",
 "tools": ["Stud finder", "4 ft level (or laser level)", "Drill-driver and bits", "Tape measure", "Pencil", "Painter's tape"],
 "materials": ["Floating shelf with hidden bracket", "Structural screws for studs (typically 2.5–3 in)", "Heavy-duty drywall anchors rated for the load (only where there's no stud)"],
 "video": "https://www.youtube.com/watch?v=o4nks0K8AQE",
 "intro": "Floating shelves hide their hardware, so all the strength comes from how the bracket is fastened to the wall. Screwing into studs is the difference between a shelf that holds books and one that slowly droops. This guide covers the common hidden-rod bracket style on drywall.",
 "safety": "<strong>Safety:</strong> scan for wires and pipes before drilling, and avoid drilling directly above or below outlets and switches, where wires usually run. Never rely on anchors alone for heavy loads or over seating or beds.",
 "steps": [
  step("Decide the height and spacing", "<p>Mark the shelf height with painter's tape and step back to judge it. Common spacing between stacked shelves is 12–16 in, more for tall items. Over a counter, leave at least 15–18 in of clearance.</p><p><strong>Done right:</strong> the tape line looks right from the doorway and clears what's below.</p>"),
  step("Find and mark the studs", "<p>Run a stud finder along the tape and mark both edges of each stud. Studs are usually 16 in apart, center to center. Confirm each one by driving a finish nail through the tape line where the bracket will cover the hole.</p><p><strong>Done right:</strong> you have at least two confirmed stud centers within the bracket's width.</p>",
       fig("how-to-install-floating-shelves-step-2", "Wall diagram showing studs at 16 inches on center behind drywall with bracket screw holes aligned to studs", "Line up the bracket's screw holes with stud centers.")),
  step("Level and pre-drill the bracket", "<p>Hold the bracket on the line, put a level on top, and mark the screw holes that fall on studs. Pre-drill those holes. Many brackets have slotted holes so you can fine-tune the level after the first screw.</p><p><strong>Done right:</strong> the bubble is centered with the bracket held at your marks.</p>"),
  step("Fasten into studs, anchor only the gaps", "<p>Drive the first screw snug but not tight, re-check the level, then drive the rest. Use the bracket's slotted holes over studs wherever possible. If a hole doesn't land on a stud, use a heavy-duty anchor rated for the load, never the plastic plugs in the box.</p><p><strong>Done right:</strong> the bracket doesn't flex or rock when you push down hard on the rods.</p>",
       fig("how-to-install-floating-shelves-step-4", "Side section of a floating shelf bracket screwed through drywall into a stud with the shelf slid over the rods", "The load hangs on the studs, not the drywall.")),
  step("Slide on the shelf and secure it", "<p>Slide the shelf over the rods until it's tight to the wall. Most kits include set screws driven from underneath that lock the shelf to the bracket. Install them so the shelf can't slide off.</p><p><strong>Done right:</strong> no gap between shelf and wall, and the shelf doesn't move when tugged.</p>"),
  step("Load it gradually and check level", "<p>Respect the kit's weight rating, which assumes stud mounting. Put the heaviest items near the wall and over the studs. Check the level after a day of use.</p><p><strong>Done right:</strong> the shelf stays level under its load.</p>"),
 ],
 "pro": "<strong>Get help if:</strong> you're mounting on plaster and lath, tile, or brick, or the shelf will hold heavy items like stoneware, a TV or an aquarium. Those need different fasteners or added blocking inside the wall.",
 "faq": [
  ("How much weight can a floating shelf hold?", "It depends on the bracket, the shelf depth and what it's fastened to. Mounted into studs, sturdy kits are often rated for 30–75 lb or more. On drywall anchors alone, the capacity is far lower."),
  ("Can I install floating shelves without studs?", "For light decor, yes, with heavy-duty anchors rated for the load. For books or dishes, catch at least one stud, or add blocking inside the wall."),
  ("Why is my floating shelf sagging?", "Usually the bracket is anchored only in drywall, the screws aren't fully tightened into studs, or the shelf is loaded past its rating."),
  ("How far apart are wall studs?", "Most U.S. homes frame walls with studs 16 in on center, and some use 24 in. Always confirm with a stud finder and a test nail."),
 ],
},
# 10 ────────────────────────────────────────────────────────────── Maintenance
{
 "blog": "maintenance", "blog_title": "Home Maintenance",
 "handle": "how-to-clean-gutters",
 "title": "How to Clean Your Gutters Safely",
 "summary": "Clean gutters and downspouts safely: set up your ladder with the 4-to-1 rule, scoop out debris, flush the system, and spot problems early.",
 "tags": ["Beginner", "Maintenance", "Gutters", "Seasonal"],
 "difficulty": "Beginner", "time": "2–4 hours", "cost": "$0–$40",
 "tools": ["Extension ladder rated for your weight plus tools", "Ladder stabilizer (standoff)", "Gutter scoop or small plastic trowel", "Bucket with a hook", "Garden hose with spray nozzle", "Work gloves", "Safety glasses"],
 "materials": ["Tarp for debris", "Gutter sealant (for small leaks)", "Replacement gutter hangers (if loose)"],
 "video": "https://www.youtube.com/watch?v=IX-pv3cH6Y4",
 "intro": "Clogged gutters overflow against your siding and fascia and dump water at the foundation, which is how small problems become wet basements. Clean them at least twice a year, in late spring and after the leaves drop. This guide covers single-story homes. For two stories or steep sites, hire a pro.",
 "safety": "<strong>Safety:</strong> falls from ladders are a leading cause of home-injury deaths. Never work alone, never work in wind or rain, and keep three points of contact at all times. Stay at least 10 ft away from overhead power lines, including the service drop to your house. Don't lean the ladder on the gutter itself.",
 "steps": [
  step("Set up the ladder with the 4-to-1 rule", "<p>Place the ladder on firm, level ground. For every 4 ft of height to the point where the ladder rests, move its feet 1 ft out from the wall. Use a stabilizer so the ladder bears on the roof or wall, not the gutter. If you're stepping onto the roof, the ladder must extend 3 ft above the edge.</p><p><strong>Done right:</strong> standing at the base with your toes at the feet, your outstretched arms reach the rungs comfortably.</p>",
       fig("how-to-clean-gutters-step-1", "Diagram of an extension ladder set at a 4 to 1 angle against a house with 3 feet extending above the roof edge", "1 ft out for every 4 ft up; 3 ft above the edge if you'll step off.")),
  step("Scoop out debris by hand", "<p>Start near a downspout and work away from it. Scoop leaves and grit into a bucket hooked to the ladder or drop them onto a tarp. Move the ladder often. Overreaching is how falls happen. Keep your belt buckle between the rails.</p><p><strong>Done right:</strong> the gutter bottom is visible along the whole run.</p>"),
  step("Flush the gutters", "<p>Run a hose from the far end toward the downspout. The water should flow steadily to the outlet without pooling. Standing water marks a low spot where the gutter needs re-pitching (about 1/4 in of drop per 10 ft of gutter is typical).</p><p><strong>Done right:</strong> water reaches the downspout with no puddles left behind.</p>"),
  step("Clear the downspouts", "<p>If water backs up at the outlet, the downspout is clogged. Flush it from the top with the hose. If that fails, run water up from the bottom, or tap the elbows to loosen packed debris. Make sure the outlet discharges at least 4–6 ft from the foundation, using an extension or splash block.</p><p><strong>Done right:</strong> water exits the bottom at full flow and drains away from the house.</p>",
       fig("how-to-clean-gutters-step-4", "Diagram of a gutter and downspout with water flowing to an extension that discharges several feet from the foundation", "Send water at least 4–6 ft away from the foundation.")),
  step("Check hangers, seams and the fascia", "<p>While you're up there, look for loose hangers, dripping seams, rust holes, and soft or stained fascia boards. Tighten or replace hangers, and seal small seam leaks with gutter sealant on a dry day.</p><p><strong>Done right:</strong> the gutter is firmly attached along its length, and no seams drip during the flush test.</p>"),
 ],
 "pro": "<strong>Hire a pro if:</strong> your home is two stories or more, the roof is steep, the ground is uneven, power lines run near the gutters, or the fascia is rotted. A pro clean is far cheaper than a fall or a rebuilt fascia.",
 "faq": [
  ("How often should gutters be cleaned?", "At least twice a year, usually late spring and late fall. Homes under trees may need it more often."),
  ("Do gutter guards eliminate cleaning?", "They reduce it but don't eliminate it. Fine debris and roof grit still build up, and guards themselves need occasional clearing."),
  ("Can I clean gutters from the ground?", "On a single story, telescoping gutter wands and leaf-blower attachments can handle light debris without a ladder. Packed, wet debris usually still needs hand scooping."),
  ("What's the 4-to-1 ladder rule?", "Set the ladder's feet 1 ft away from the wall for every 4 ft of height to where the top rests. It gives a stable angle of about 75°."),
 ],
},
]


# Affiliate placeholders: the first occurrence of each phrase in the steps becomes a sponsored link
# with href "#add-affiliate-link". The owner pastes the real affiliate URL in Shopify admin.
AFFILIATE = {
 "peel-and-stick-tile-backsplash": ["degreasing cleaner", "clear silicone"],
 "how-to-recaulk-a-bathtub": ["caulk removal tool", "caulk-finishing tool"],
 "how-to-install-vinyl-plank-flooring": ["leveling compound", "jamb saw", "tapping block"],
 "how-to-patch-a-hole-in-drywall": ["self-adhesive patch", "spackle"],
 "how-to-fix-a-running-toilet": ["new flapper", "new fill valve"],
 "how-to-replace-a-light-switch": ["tester"],
 "how-to-weatherstrip-a-door": ["kerf-in strip", "door sweep"],
 "how-to-build-a-raised-garden-bed": ["deck screws", "hardware cloth"],
 "how-to-install-floating-shelves": ["stud finder", "heavy-duty anchor"],
 "how-to-clean-gutters": ["stabilizer", "gutter sealant"],
}

# ══════════════════════════════════════════════════════════════════ Batch 2 (Nov 2026)
GUIDES += [
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "how-to-winterize-outdoor-faucets",
 "title": "How to Winterize Outdoor Faucets Before a Freeze",
 "summary": "Protect outdoor faucets from burst pipes: disconnect hoses, shut off and drain the line, and insulate the spigot before the first hard freeze.",
 "tags": ["Beginner", "Plumbing", "Seasonal", "Under 1 hour"],
 "difficulty": "Beginner", "time": "15–30 minutes per faucet", "cost": "$0–$15",
 "tools": ["Flashlight", "Bucket", "Adjustable wrench (for stuck bleeder caps)"],
 "materials": ["Insulated faucet cover", "Rag or towel"],
 "video": "https://www.youtube.com/watch?v=Seto2lJV938",
 "intro": "Water left in an outdoor faucet or its pipe freezes, expands, and can split the pipe inside your wall, where you won't see the leak until spring. Winterizing takes a few minutes per faucet. Do it before the first night forecast below 32°F.",
 "safety": "<strong>Safety:</strong> interior shut-off valves are often in tight basement or crawl-space spots. Use a flashlight and watch for sharp edges and nails. If a valve won't turn by hand, don't force it with a long wrench: old valves can snap.",
 "steps": [
  step("Disconnect and drain every hose", "<p>Unscrew hoses, splitters and timers from each outdoor faucet. A hose left attached traps water in the faucet, even on a frost-free model. Drain the hoses and store them indoors.</p><p><strong>Done right:</strong> nothing is attached to any outdoor faucet.</p>"),
  step("Identify your faucet type", "<p>A <em>frost-free</em> faucet has a long body that reaches inside the wall, so its valve closes in the warm part of the house. You can often spot one by a faucet that sits at an angle, or a body that's 6–12 in long when viewed from inside. A <em>standard</em> faucet closes right at the outside wall and needs to be shut off from inside.</p><p><strong>Done right:</strong> you know which type each faucet is.</p>",
       fig("how-to-winterize-outdoor-faucets-step-2", "Cross-section comparing a standard outdoor faucet that seals at the outside wall with a frost-free faucet that seals inside the heated house", "A frost-free faucet closes inside the warm wall; a standard one closes outside.")),
  step("Shut off the interior valve (standard faucets)", "<p>Follow the pipe from the faucet inward to find its shut-off valve, usually in the basement or crawl space just inside the wall. Turn it clockwise until it stops.</p><p><strong>Done right:</strong> when you open the outdoor faucet, the water slows to a trickle and stops.</p>"),
  step("Drain the line", "<p>Open the outdoor faucet and leave it open. Back inside, place a bucket under the shut-off valve and open its small bleeder cap, if it has one, to let the water trapped between the valve and the faucet drain out. Close the cap again once it stops dripping.</p><p><strong>Done right:</strong> no more water drips from the outdoor faucet or the bleeder cap.</p>"),
  step("Insulate the faucet", "<p>Fit an insulated faucet cover over each spigot and tighten its strap or loop. This matters most for standard faucets and on walls that face the wind.</p><p><strong>Done right:</strong> the cover sits flat against the siding with no gaps.</p>"),
  step("Check after the first hard freeze", "<p>After the first cold snap, look inside near each faucet's pipe for damp spots or drips. In spring, open the interior valve slowly and watch for leaks before you reconnect the hose.</p><p><strong>Done right:</strong> no dampness near the pipes all winter, and no leaks when you turn the water back on.</p>"),
 ],
 "pro": "<strong>Call a plumber if:</strong> you can't find an interior shut-off, the valve leaks or won't close, you see water inside the wall when the faucet runs, or you want to upgrade to frost-free faucets.",
 "faq": [
  ("Do frost-free faucets need to be winterized?", "Mostly not, but you still must disconnect the hose. A hose left attached traps water inside the faucet body, which can freeze and split it."),
  ("Should I leave the outdoor faucet open all winter?", "Yes, for standard faucets with the interior valve shut off. Leaving it open lets any remaining water drain and gives ice room to expand."),
  ("When should I winterize outdoor faucets?", "Before the first night forecast below freezing (32°F). In much of the U.S. that's October or early November."),
  ("Do faucet covers alone prevent freezing?", "They help, but on a standard faucet they don't replace shutting off and draining the line. Use both."),
 ],
},
{
 "blog": "doors-windows", "blog_title": "Doors & Windows",
 "handle": "how-to-install-a-door-sweep",
 "title": "How to Install a Door Sweep",
 "summary": "Close the drafty gap under an exterior door with a screw-on door sweep: measure, cut to width, set the height, and fasten it in under 30 minutes.",
 "tags": ["Beginner", "Doors", "Energy savings", "Under 1 hour"],
 "difficulty": "Beginner", "time": "20–40 minutes", "cost": "$10–$30",
 "tools": ["Tape measure", "Pencil", "Hacksaw or miter box", "Drill-driver", "Awl or small drill bit", "Utility knife"],
 "materials": ["Screw-on door sweep (or U-shaped sweep)", "Screws (usually included)"],
 "video": "https://www.youtube.com/watch?v=nl11XrBAKZY",
 "intro": "If you can see daylight under your exterior door, you're paying to heat the outdoors. A door sweep is a strip of vinyl, rubber or brush on a metal or plastic carrier that seals that gap. This guide covers the screw-on type that mounts on the inside face of the door, so you don't have to take the door off.",
 "safety": "<strong>Safety:</strong> wear eye protection when cutting the aluminum carrier, and file sharp cut edges smooth.",
 "steps": [
  step("Measure the door and the gap", "<p>Measure the door's width from edge to edge on the inside face. Close the door and check the gap at the threshold at both ends and in the middle. Buy a screw-on door sweep that's at least as wide as the door and designed for your gap size.</p><p><strong>Done right:</strong> you have the door width and the largest gap measurement written down.</p>"),
  step("Cut the sweep to width", "<p>Mark the door width on the sweep's carrier. Cut it with a hacksaw or a miter box, then trim the flexible seal to match with a utility knife. Cut it about 1/8 in short so it clears the door stop on the latch side.</p><p><strong>Done right:</strong> the sweep fits across the door without rubbing the frame when the door closes.</p>"),
  step("Set the height", "<p>Close the door. Hold the sweep against the inside face so the seal lightly touches the threshold along its whole length, and mark the screw holes through its slots. The seal should brush the threshold, not be crushed against it.</p><p><strong>Done right:</strong> the seal touches the threshold evenly from end to end.</p>",
       fig("how-to-install-a-door-sweep-step-3", "Side view of a door sweep screwed to the inside face of a door with its seal lightly touching the threshold", "Set the seal to brush the threshold, not crush it.")),
  step("Fasten the sweep", "<p>Make a pilot hole at each mark with an awl or small bit. On metal doors, use the self-tapping screws that came with the sweep. Drive the screws through the slotted holes so you can still fine-tune the height.</p><p><strong>Done right:</strong> the sweep is snug against the door and doesn't move when you push on it.</p>"),
  step("Test and adjust", "<p>Open and close the door several times. If it drags or springs back, loosen the screws, raise the sweep slightly, and retighten. At night, check from inside for light under the door.</p><p><strong>Done right:</strong> the door swings freely, latches normally, and no light shows underneath.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the gap is uneven by more than about 1/4 in from end to end (the door may be sagging), the threshold is rotted, or water comes in under the door during rain. Those need door or threshold repair.",
 "faq": [
  ("What's the best type of door sweep?", "Screw-on sweeps are the easiest to install and adjust. U-shaped sweeps slide over the door's bottom edge and seal better, but you usually have to take the door off to fit them."),
  ("Do adhesive door sweeps work?", "They're fine for interior doors and light drafts, but adhesive often lets go on exterior doors with temperature swings and daily use."),
  ("Should a door sweep touch the floor?", "It should lightly touch the threshold along its full length. Too much pressure makes the door hard to close and wears the seal quickly."),
  ("How long do door sweeps last?", "A few years with daily use. Replace one when the seal is torn, flattened, or no longer touches the threshold."),
 ],
},
{
 "blog": "maintenance", "blog_title": "Home Maintenance",
 "handle": "how-to-change-hvac-air-filter",
 "title": "How to Change Your HVAC Air Filter",
 "summary": "Change your furnace or AC filter the right way: find the slot, match the size, point the airflow arrow correctly, and know how often to swap it.",
 "tags": ["Beginner", "Maintenance", "HVAC", "Under 15 minutes"],
 "difficulty": "Beginner", "time": "5–10 minutes", "cost": "$5–$30 per filter",
 "tools": ["Flashlight", "Screwdriver (some return grilles)", "Marker"],
 "materials": ["Replacement air filter in the exact size printed on the old one"],
 "video": "https://www.youtube.com/watch?v=sOcfx5o9-B4",
 "intro": "A clogged filter makes your furnace and AC work harder, raises energy bills, and lets more dust circulate. Swapping it is a five-minute job. The two things people get wrong are the size and the direction.",
 "safety": "<strong>Safety:</strong> turn the system off at the thermostat before pulling the filter, so the blower doesn't pull dust into the system while the slot is open.",
 "steps": [
  step("Turn off the system", "<p>Set the thermostat to off. Wait a minute for the blower to stop.</p><p><strong>Done right:</strong> no air is moving through the vents.</p>"),
  step("Find the filter", "<p>Most filters sit in a slot where the return duct meets the furnace or air handler, or behind a large return-air grille in a wall or ceiling. Some homes have more than one return grille, each with its own filter.</p><p><strong>Done right:</strong> you've found every filter location in the house.</p>"),
  step("Read the size and remove the old filter", "<p>The dimensions are printed on the filter's frame (for example 16×25×1). Note them, along with the direction the airflow arrow points, then slide the old filter out. Buy a replacement filter in exactly that size.</p><p><strong>Done right:</strong> you have the exact size written down, including the thickness.</p>"),
  step("Insert the new filter with the arrow toward the furnace", "<p>The arrow on the frame shows the direction air flows. Point it toward the furnace or blower, away from the return duct you're facing.</p><p><strong>Done right:</strong> the arrow points toward the equipment, and the filter sits flat in its slot with no gaps around the edges.</p>",
       fig("how-to-change-hvac-air-filter-step-4", "Diagram of a furnace with return air flowing through a filter whose arrow points toward the blower", "The arrow follows the air: toward the furnace.")),
  step("Write the date and restart", "<p>Write today's date on the new filter's frame, close the slot or grille, and turn the system back on. Set a reminder for the next change.</p><p><strong>Done right:</strong> air is flowing at the vents, and the date is visible on the filter.</p>"),
 ],
 "pro": "<strong>Call an HVAC technician if:</strong> the filter turns black quickly, you see dust blowing from vents even with a new filter, there's no filter slot at all, or the system makes new noises after a change.",
 "faq": [
  ("How often should I change my air filter?", "For standard 1 in filters, every 1–3 months. Change it monthly if you have pets, allergies or construction dust. Thicker 4–5 in media filters often last 6–12 months."),
  ("Which way does the arrow go on an air filter?", "Toward the furnace or air handler, in the direction the air is moving."),
  ("What MERV rating should I buy?", "Many homes do well with MERV 8–11. Higher ratings trap more particles but can restrict airflow in some systems, so check your equipment manual."),
  ("Can I use a filter that's slightly smaller?", "No. Air bypasses a filter that doesn't fill the slot, and the dust goes straight into the system."),
 ],
},
{
 "blog": "painting-walls", "blog_title": "Painting & Walls",
 "handle": "how-to-fix-drywall-nail-pops",
 "title": "How to Fix Drywall Nail Pops for Good",
 "summary": "Fix drywall nail pops so they don't come back: secure the panel with new screws, set the old nail, then fill, sand and touch up the paint.",
 "tags": ["Beginner", "Walls", "Drywall", "Under 2 hours"],
 "difficulty": "Beginner", "time": "30 minutes + drying time", "cost": "$10–$25",
 "tools": ["Drill-driver with a drywall dimpler bit", "Hammer and nail set", "4 in putty knife", "Fine sanding sponge", "Stud finder"],
 "materials": ["1-5/8 in coarse-thread drywall screws", "Lightweight spackling or joint compound", "Primer and matching paint"],
 "video": "https://www.youtube.com/watch?v=Pyf1o1nbTao",
 "intro": "Nail pops are small round bumps or cracks where a drywall nail has worked loose, usually as the framing shrinks and swells with the seasons. Just spackling over them doesn't last. You need to lock the drywall to the stud first.",
 "safety": "<strong>Safety:</strong> nail pops are on studs, but wires sometimes run nearby. Don't drive screws near outlets or switches. Wear eye protection when setting nails.",
 "steps": [
  step("Press to find loose drywall", "<p>Push on the wall around the pop. If the panel moves, it's loose against the stud. Check above and below too: pops often run in a vertical line along one stud.</p><p><strong>Done right:</strong> you've marked every pop and loose spot along that stud.</p>"),
  step("Drive new screws above and below", "<p>Press the drywall tight to the stud and drive a drywall screw about 1-1/2 in above and another about 1-1/2 in below the popped nail. Set each one just below the surface so it leaves a shallow dimple without tearing the paper. A dimpler bit does this automatically.</p><p><strong>Done right:</strong> the panel no longer moves when pressed, and the screw heads sit in dimples with the paper intact.</p>",
       fig("how-to-fix-drywall-nail-pops-step-2", "Diagram of a popped drywall nail with new screws driven 1.5 inches above and below it into the stud", "New screws hold the panel; the old nail just gets set.")),
  step("Set or remove the old nail", "<p>Tap the popped nail below the surface with a nail set. If it's loose enough to pull out with pliers, remove it instead.</p><p><strong>Done right:</strong> nothing sticks out above the wall surface.</p>"),
  step("Fill the dimples", "<p>Spread spackle over each screw and the old nail hole with a putty knife, then scrape it flush. Let it dry, then apply a second thin coat slightly wider than the first.</p><p><strong>Done right:</strong> the dimples are filled level with the wall.</p>"),
  step("Sand, prime and paint", "<p>Sand lightly, wipe off the dust, prime each spot, and paint, feathering out past the patch.</p><p><strong>Done right:</strong> under a flashlight held flat against the wall, you can't see the repairs.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> pops come with large cracks, sagging ceilings, or doors that suddenly stick. Those can point to structural movement or moisture, not just normal wood shrinkage.",
 "faq": [
  ("What causes drywall nail pops?", "Usually framing lumber shrinking and swelling with humidity changes, which pushes nails outward over time. They're most common in newer homes during their first few years."),
  ("Can I just spackle over a nail pop?", "It will look fixed for a while, but the loose drywall keeps moving and the pop comes back. Secure the panel with screws first."),
  ("Should I use screws or nails to fix nail pops?", "Screws. Drywall screws grip the stud far better than nails and don't back out the same way."),
  ("Are nail pops a sign of a structural problem?", "Usually not. A few scattered pops are normal. Many pops together with cracks, sloping floors or sticking doors are worth a professional look."),
 ],
},
{
 "blog": "electrical", "blog_title": "Electrical Basics",
 "handle": "gfci-outlet-wont-reset",
 "title": "GFCI Outlet Won't Reset? How to Troubleshoot It",
 "summary": "A GFCI outlet that won't reset usually has no power or is tripped upstream. Check these causes in order, safely and without opening the box.",
 "tags": ["Beginner", "Electrical", "Troubleshooting", "Under 30 minutes"],
 "difficulty": "Beginner", "time": "10–30 minutes", "cost": "$0",
 "tools": ["Plug-in outlet tester or a lamp you know works", "Flashlight"],
 "materials": [],
 "video": "https://www.youtube.com/watch?v=Lk1aHR4a4vE",
 "intro": "GFCI outlets (the ones with TEST and RESET buttons) cut power in a fraction of a second when they sense current leaking somewhere it shouldn't. When one won't reset, it's usually not broken. Most often it has no power reaching it, or another GFCI upstream has tripped. This guide covers the checks you can do without removing any cover plates.",
 "safety": "<strong>Safety:</strong> never bypass or tape down a GFCI. It's protecting you from shock in wet areas. If you see scorch marks, smell burning, or the outlet is hot, stop and turn off that circuit's breaker. If an outdoor outlet is wet, let it dry before you try again.",
 "steps": [
  step("Press TEST, then RESET firmly", "<p>Press TEST until it clicks, then press RESET hard until it clicks and stays in. A half-pressed RESET is common.</p><p><strong>Done right:</strong> RESET stays in, and a lamp or plug-in outlet tester shows power. If it won't stay in, go to the next step.</p>"),
  step("Check the breaker", "<p>Most GFCIs won't reset without power. At the panel, look for a breaker that's in the middle position or off. Push it fully OFF, then back ON. Don't hold a breaker on if it trips again immediately.</p><p><strong>Done right:</strong> every breaker is firmly in the ON position.</p>"),
  step("Look for another GFCI upstream", "<p>One GFCI often protects several outlets downstream, sometimes in another room: a bathroom GFCI might protect the outlets in a second bathroom, or a garage GFCI the outdoor outlets. Check every GFCI in the house and press RESET on any that has tripped.</p><p><strong>Done right:</strong> you've checked every GFCI in the bathrooms, kitchen, garage, basement and outside.</p>",
       fig("gfci-outlet-wont-reset-step-3", "Diagram of one GFCI outlet protecting several downstream outlets in other rooms", "One tripped GFCI can kill outlets in other rooms.")),
  step("Unplug everything on the circuit", "<p>A faulty appliance or a wet extension cord can trip a GFCI as soon as it resets. Unplug everything from the GFCI and the outlets downstream of it, then press RESET again.</p><p><strong>Done right:</strong> if RESET now holds, plug items back in one at a time. The one that trips it is the problem.</p>"),
  step("Know when the outlet itself has failed", "<p>GFCIs wear out, often after 10 or more years. Newer models are designed to refuse to reset once their protection fails. If the outlet still won't reset after the steps above, it likely needs replacing.</p><p><strong>Done right:</strong> you've ruled out power, upstream GFCIs and plugged-in devices before replacing the outlet.</p>"),
 ],
 "pro": "<strong>Call a licensed electrician if:</strong> the breaker trips again right away, the GFCI or cover plate is warm or scorched, outdoor outlets keep tripping in dry weather, or you aren't comfortable replacing the GFCI yourself.",
 "faq": [
  ("Why won't my GFCI reset?", "Most often there's no power reaching it: a tripped breaker or another GFCI upstream. Less often, a connected device has a fault, or the GFCI itself has reached the end of its life."),
  ("Can a GFCI go bad?", "Yes. They wear out, and newer ones are designed to stop resetting when their protection fails. Test them monthly with the TEST button."),
  ("Why do my outdoor outlets have no power?", "Outdoor outlets are often protected by a GFCI in the garage, a bathroom or the basement. Find and reset that one."),
  ("Is it safe to replace a GFCI myself?", "It's an intermediate job that needs the power off and verified off, plus correct LINE and LOAD wiring. Many jurisdictions allow it, but if you're unsure, hire an electrician."),
 ],
},
{
 "blog": "kitchen", "blog_title": "Kitchen",
 "handle": "how-to-unclog-a-kitchen-sink",
 "title": "How to Unclog a Kitchen Sink Without Chemicals",
 "summary": "Clear a clogged kitchen sink in order: check the disposal, plunge correctly, clean the P-trap, then snake the drain, with no harsh chemicals.",
 "tags": ["Beginner", "Kitchen", "Plumbing", "Under 1 hour"],
 "difficulty": "Beginner", "time": "15–60 minutes", "cost": "$0–$30",
 "tools": ["Cup plunger (flat-bottom sink plunger)", "Bucket", "Rubber gloves", "Channel-lock pliers", "Hand drain auger (1/4 in, 15–25 ft)", "Old toothbrush"],
 "materials": ["Wet rag or second sink stopper", "Old towels"],
 "video": "https://www.youtube.com/watch?v=VaCYpv72wzU",
 "intro": "Most kitchen clogs are grease, food scraps and coffee grounds caught in the trap or just past it. Work from the easiest fix to the most involved, and skip chemical drain cleaners: they rarely clear grease clogs, can damage pipes, and make the next steps dangerous if they splash.",
 "safety": "<strong>Safety:</strong> if anyone has already poured a chemical drain cleaner into the sink, don't plunge or open the trap. It can splash caustic water. Flush with plenty of cold water first, or call a plumber. Wear gloves and eye protection. Don't pour boiling water into plastic (PVC) drains: hot tap water is enough.",
 "steps": [
  step("Start with the garbage disposal", "<p>If only the disposal side is backed up, turn the disposal off, then press the red reset button on its underside. If it hums but won't spin, unplug it or switch off its breaker, and turn the hex socket on the bottom with the wrench that came with it to free the jam.</p><p><strong>Done right:</strong> the disposal spins freely and the water starts to drain.</p>"),
  step("Plunge the right way", "<p>With a double sink, seal the other drain with a stopper or a wet rag held down tight. Run 2–3 in of water so the plunger cup is covered. Use a flat-bottomed cup plunger and give 15–20 firm, quick strokes, keeping the seal.</p><p><strong>Done right:</strong> water drains with a gurgle, and the sink empties at normal speed.</p>"),
  step("Clean out the P-trap", "<p>Bail out the standing water first. Put a bucket under the curved pipe beneath the sink. Loosen the two slip nuts by hand (use pliers only if needed), remove the trap, and clean it out with a toothbrush. Check the washers, reassemble hand-tight plus a quarter turn, and run water to check for leaks.</p><p><strong>Done right:</strong> the trap is clear, and nothing drips from the slip nuts with the water running.</p>",
       fig("how-to-unclog-a-kitchen-sink-step-3", "Labeled diagram of a kitchen sink P-trap showing slip nuts, trap, trap arm and a bucket underneath", "Loosen the slip nuts by hand; keep a bucket under the trap.")),
  step("Snake the trap arm", "<p>If the trap was clear, the clog is further in. With the trap off, feed a hand drain auger into the pipe going into the wall. Crank as you push. When you feel resistance, keep cranking to bore through or hook the clog, then pull the cable back and clean it.</p><p><strong>Done right:</strong> the cable passes through without stopping, and water runs freely once the trap is back on.</p>"),
  step("Flush and prevent the next clog", "<p>Run hot tap water for a minute. From now on, scrape grease and coffee grounds into the trash, and run cold water while the disposal is on.</p><p><strong>Done right:</strong> the sink drains quickly with no gurgling.</p>"),
 ],
 "pro": "<strong>Call a plumber if:</strong> several drains back up at once (a main-line clog), water comes up in another fixture when you run the sink, the auger can't get through, or the drain pipes are old galvanized steel.",
 "faq": [
  ("Do baking soda and vinegar unclog a kitchen sink?", "They can freshen a slow drain, but they rarely clear a real grease or food clog. Plunging and cleaning the trap work far better."),
  ("Why shouldn't I use chemical drain cleaner?", "It often doesn't dissolve grease clogs, can damage older pipes, and leaves caustic water in the sink that makes plunging or opening the trap dangerous."),
  ("Why is only one side of my double sink clogged?", "The clog is usually above the point where both sides join, often in the disposal or the trap on that side."),
  ("How do I unclog a sink with standing water?", "Bail most of the water into a bucket first, then plunge with 2–3 in left in the sink, or remove the trap over a bucket."),
 ],
},
{
 "blog": "bathroom", "blog_title": "Bathroom",
 "handle": "how-to-replace-a-showerhead",
 "title": "How to Replace a Showerhead in 15 Minutes",
 "summary": "Swap an old showerhead for a new one: remove it without twisting the pipe, clean the threads, wrap thread tape the right way, and check for leaks.",
 "tags": ["Beginner", "Bathroom", "Plumbing", "Under 30 minutes"],
 "difficulty": "Beginner", "time": "15–30 minutes", "cost": "$20–$150",
 "tools": ["Adjustable wrench", "Slip-joint pliers", "Soft cloth", "Old toothbrush"],
 "materials": ["New showerhead", "Plumber's thread seal tape", "Penetrating oil (for stuck heads)"],
 "video": "https://www.youtube.com/watch?v=vkdnGf5XYWI",
 "intro": "A new showerhead can improve pressure and spray, and cut hot-water use, in about 15 minutes. Most showerheads fit the standard 1/2 in pipe that comes out of the wall (called the shower arm).",
 "safety": "<strong>Safety:</strong> cover the drain so small parts can't fall in. Don't twist the shower arm itself. If it turns in the wall, it can break a fitting behind the tile.",
 "steps": [
  step("Unscrew the old showerhead", "<p>Grip the nut where the head meets the arm and turn it counter-clockwise. If it won't budge, wrap a cloth around the arm and hold it steady with pliers while you turn the head with a wrench. On a stuck head, spray penetrating oil and wait 10 minutes.</p><p><strong>Done right:</strong> the head is off, and the arm didn't move in the wall.</p>"),
  step("Clean the threads", "<p>Remove the old tape and mineral scale from the arm's threads with a toothbrush, and wipe them dry.</p><p><strong>Done right:</strong> the threads are clean and dry.</p>"),
  step("Wrap new thread tape clockwise", "<p>Wrap thread seal tape 3–4 times around the threads, clockwise as you face the end of the arm, so it doesn't unwind when you screw the head on. Skip this if the new head's instructions say not to use tape.</p><p><strong>Done right:</strong> the tape lies flat over the threads, without covering the end of the opening.</p>",
       fig("how-to-replace-a-showerhead-step-3", "Diagram of thread seal tape being wrapped clockwise around a shower arm's threads", "Wrap clockwise so threading the head on tightens the tape.")),
  step("Install the new head", "<p>Check that the head's rubber washer is seated, then screw the head on by hand until snug. Add no more than a quarter turn with a wrench, using a cloth to protect the finish. Overtightening cracks plastic nuts.</p><p><strong>Done right:</strong> the head is snug and points where you want it.</p>"),
  step("Run the water and check for leaks", "<p>Turn the shower on full for a minute and watch the connection. If it drips, tighten a little more, or rewrap the tape.</p><p><strong>Done right:</strong> no drips at the connection with the water at full flow.</p>"),
 ],
 "pro": "<strong>Call a plumber if:</strong> the shower arm turns in the wall, water leaks behind the tile or trim, or the arm itself is cracked or badly corroded.",
 "faq": [
  ("Are all showerheads the same size?", "Almost all U.S. showerheads fit the standard 1/2 in shower arm, so most replacements screw straight on."),
  ("Do I need plumber's tape on a showerhead?", "Usually yes, unless the instructions say the washer alone seals it. Tape helps prevent drips at the threads."),
  ("What flow rate should I choose?", "Federal rules cap showerheads at 2.5 gallons per minute. WaterSense-labeled models use 2.0 gpm or less and still give good pressure."),
  ("Why does my new showerhead have low pressure?", "Check for debris or packing caught in its inlet screen. Also check that a flow restrictor isn't clogged with scale from the old pipe."),
 ],
},
{
 "blog": "flooring", "blog_title": "Flooring",
 "handle": "how-to-fix-squeaky-floors",
 "title": "How to Fix Squeaky Floors From Above",
 "summary": "Stop squeaky floors without tearing anything out: find the joist, then screw the subfloor down through carpet or hardwood and hide the fix.",
 "tags": ["Beginner", "Flooring", "Repair", "Under 2 hours"],
 "difficulty": "Beginner", "time": "30–90 minutes", "cost": "$20–$40",
 "tools": ["Stud finder or hammer (to tap for joists)", "Drill-driver", "Tape measure", "Painter's tape", "Pencil"],
 "materials": ["Squeak-repair kit with breakaway screws (for carpet or hardwood)", "Wood filler crayon matching your floor (hardwood only)"],
 "video": "https://www.youtube.com/watch?v=jfXuuDFNP5U",
 "intro": "Floors squeak when the subfloor or finished boards rub against nails or joists as you walk. The fix is to pull the subfloor tight to the joist so nothing can move. With a breakaway-screw kit, you can do it from above, even through carpet, and the screws end up invisible.",
 "safety": "<strong>Safety:</strong> before drilling, check below the floor (from a basement, if you have one) for pipes, ducts and wires near the squeak. Don't drive screws near floor vents or heat registers.",
 "steps": [
  step("Pinpoint the squeak", "<p>Walk the area slowly and mark each squeak with painter's tape. Have a helper walk while you listen closely at floor level.</p><p><strong>Done right:</strong> every squeaky spot is marked.</p>"),
  step("Find the joist", "<p>Joists usually run perpendicular to hardwood boards and are typically 16 in apart, center to center. Use a stud finder, or tap the floor: it sounds solid over a joist and hollow between joists. Mark the joist line through the squeak.</p><p><strong>Done right:</strong> you know where the joist runs under each squeak.</p>",
       fig("how-to-fix-squeaky-floors-step-2", "Section diagram of a floor showing a screw driven through flooring and subfloor into a joist, with joists 16 inches on center", "The screw pulls the subfloor tight to the joist.")),
  step("Drive breakaway screws through carpet", "<p>Using the kit's depth-control fixture, drive a breakaway screw through the carpet into the joist at the squeak, then snap off the head as the kit directs. The scored screw breaks below the subfloor surface, and the carpet pile closes over it.</p><p><strong>Done right:</strong> the squeak is gone, and you can't feel the screw through the carpet.</p>"),
  step("On hardwood, pre-drill and fill", "<p>Drill a small pilot hole through the board into the joist, drive the kit's screw until it snaps below the surface, and fill the hole with a wood filler crayon that matches the floor.</p><p><strong>Done right:</strong> the squeak is gone, and the hole blends in with the grain.</p>"),
  step("Re-test and add screws as needed", "<p>Walk the area again. Large squeaky areas often need a screw every 6–8 in along the joist.</p><p><strong>Done right:</strong> the floor is quiet everywhere you marked.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the floor feels bouncy or sags, a whole room squeaks (the subfloor may be failing), or there's water damage or soft spots. Those need structural repair, not screws.",
 "faq": [
  ("Why do floors squeak?", "Wood shrinks and swells with humidity, which loosens the connection between subfloor and joists. The boards then rub on nails or on each other as you walk."),
  ("Can you fix squeaky floors without removing carpet?", "Yes. Breakaway-screw kits are designed to go through carpet into the joist and break off below the surface."),
  ("Is it better to fix squeaky floors from below?", "If you can reach the underside (an unfinished basement), gluing shims into gaps or screwing up through the subfloor works well and leaves no trace on top."),
  ("Why do floors squeak more in winter?", "Dry winter air shrinks the wood, opening small gaps that let boards move."),
 ],
},
{
 "blog": "outdoor-garden", "blog_title": "Outdoor & Garden",
 "handle": "how-to-fix-a-sagging-gate",
 "title": "How to Fix a Sagging Fence Gate",
 "summary": "Fix a wooden gate that drags: tighten the hinges, square it back up, and add an anti-sag cable or brace so the latch lines up again.",
 "tags": ["Beginner", "Outdoor", "Fences", "Under 2 hours"],
 "difficulty": "Beginner", "time": "1–2 hours", "cost": "$15–$40",
 "tools": ["Drill-driver", "Level", "Tape measure", "Wood shims or scrap blocks", "Adjustable wrench"],
 "materials": ["Anti-sag gate kit (cable and turnbuckle)", "Exterior screws, longer than the old hinge screws"],
 "video": "https://www.youtube.com/watch?v=IweVBCbXJJw",
 "intro": "Wooden gates sag because gravity pulls the latch corner down until the frame racks out of square, or because hinge screws loosen in soft wood. The fix is to lift the gate back to square and keep it there with a cable in tension or a brace in compression.",
 "safety": "<strong>Safety:</strong> gates are heavier than they look. Support the gate on blocks while you work so it can't swing or drop on your feet.",
 "steps": [
  step("Check the post first", "<p>Hold a level against the hinge post. If the post leans or wobbles, no gate repair will last. The post has to be fixed or reset first.</p><p><strong>Done right:</strong> the hinge post is plumb and solid when you push on it.</p>"),
  step("Tighten or upgrade the hinge screws", "<p>Tighten every hinge screw. Replace any that spin in place with longer exterior screws that reach solid wood in the post and the gate frame.</p><p><strong>Done right:</strong> the hinges don't move at all when you lift the latch end of the gate.</p>"),
  step("Lift the gate back to square", "<p>Close the gate and wedge shims or blocks under the latch corner until the latch lines up and the top rail reads level.</p><p><strong>Done right:</strong> the latch engages easily, and the gate's diagonals measure within about 1/4 in of each other.</p>"),
  step("Install the anti-sag cable", "<p>Fasten one bracket of the anti-sag kit at the top corner on the hinge side, and the other at the bottom corner on the latch side. Connect the cable and turnbuckle, then tighten the turnbuckle until the cable is taut. The cable pulls the low corner up.</p><p><strong>Done right:</strong> when you remove the shims, the gate holds its square position.</p>",
       fig("how-to-fix-a-sagging-gate-step-4", "Diagram of a gate with an anti-sag cable running from the top hinge corner to the bottom latch corner and a wood brace running the opposite way", "A cable pulls from the high hinge corner; a wood brace pushes from the low hinge corner.")),
  step("Fine-tune and maintain", "<p>Swing the gate several times and adjust the turnbuckle a half-turn at a time until it latches without lifting. Check the tension each spring and fall.</p><p><strong>Done right:</strong> the gate swings clear of the ground and latches on its own.</p>"),
 ],
 "pro": "<strong>Call a pro if:</strong> the hinge post is rotted at the ground or leans, the gate wood is soft or split, or the gate is wider than about 5 ft, where a steel frame kit or a rebuild may be the better fix.",
 "faq": [
  ("Which way does an anti-sag cable go?", "From the top corner on the hinge side down to the bottom corner on the latch side. In tension, it pulls the low latch corner up."),
  ("Which way does a wood brace go on a gate?", "The opposite way: from the bottom corner on the hinge side up to the top corner on the latch side, so it pushes the latch corner up."),
  ("Why does my gate keep sagging after I fix it?", "Usually the hinge post is leaning or loose, or the hinge screws are in soft or rotted wood. Fix the post and hinges first."),
  ("Can I fix a sagging gate without a kit?", "Yes. A diagonal 2×4 brace running from the bottom hinge corner to the top latch corner does the same job."),
 ],
},
{
 "blog": "storage", "blog_title": "Storage & Organization",
 "handle": "how-to-find-a-stud-without-a-stud-finder",
 "title": "How to Find a Stud Without a Stud Finder",
 "summary": "Find wall studs with no stud finder: use outlets, trim nails, measuring and a magnet, then confirm with a hidden test nail before you hang anything.",
 "tags": ["Beginner", "Storage", "Walls", "Under 15 minutes"],
 "difficulty": "Beginner", "time": "5–15 minutes", "cost": "$0",
 "tools": ["Tape measure", "Strong magnet", "Flashlight", "Finish nail and hammer", "Painter's tape", "Pencil"],
 "materials": [],
 "video": "https://www.youtube.com/watch?v=SffnRcXVzxg",
 "intro": "You can find studs reliably with what's in a junk drawer, because houses are framed on a predictable pattern. Use two or three of these clues together, then always confirm with a small test hole that your shelf or mount will cover.",
 "safety": "<strong>Safety:</strong> wires and pipes often run along studs and up from outlets and switches. Don't drive test nails directly above or below an outlet or switch.",
 "steps": [
  step("Start at an outlet or switch", "<p>Electrical boxes are usually nailed to one side of a stud. Remove the cover plate, keeping fingers and tools out of the box, and look with a flashlight to see which side of the box is fastened to the framing.</p><p><strong>Done right:</strong> you know which side of the box the stud is on. Mark about 3/4 in past that edge on the wall.</p>"),
  step("Measure on 16 in centers", "<p>From your first stud, measure along the wall in 16 in steps: most U.S. walls have studs 16 in apart, center to center (some are 24 in). Mark each spot lightly on painter's tape.</p><p><strong>Done right:</strong> you have a row of likely stud marks across the wall.</p>",
       fig("how-to-find-a-stud-without-a-stud-finder-step-2", "Wall diagram showing studs at 16 inches on center, an outlet box fastened to one stud, and trim nails marking stud locations", "Outlets, trim nails and the 16 in pattern all point to studs.")),
  step("Find the fasteners with a magnet", "<p>Slide a strong magnet slowly up and down near your marks. It sticks where drywall screws or nails go into the stud. You'll find a vertical line of them on each stud.</p><p><strong>Done right:</strong> the magnet sticks at two or more spots in a vertical line.</p>"),
  step("Read the trim and the light", "<p>Baseboard and crown nails usually go into studs, so look for filled nail holes in the trim. Then shine a flashlight flat across the wall: screw dimples often show as faint dots in a vertical line.</p><p><strong>Done right:</strong> the trim nails and dimples line up with your 16 in marks.</p>"),
  step("Confirm with a hidden test nail", "<p>Where your shelf or bracket will cover the hole, tap in a thin finish nail. Over a stud, it stops hard after about 1/2 in. If it slides through easily, you're between studs: try 3/4 in to either side.</p><p><strong>Done right:</strong> the nail hits solid wood, and you've marked the stud's center.</p>"),
 ],
 "pro": "<strong>Get help if:</strong> the wall is plaster and lath (studs are harder to find and walls crack easily), you're mounting a TV or anything very heavy, or the wall is masonry.",
 "faq": [
  ("How far apart are studs?", "Usually 16 in from center to center in U.S. homes, sometimes 24 in, especially in newer homes and garages."),
  ("Does knocking on the wall work?", "It helps a bit: the wall sounds duller and more solid over a stud. It's unreliable on its own, so combine it with other clues."),
  ("Is there an app that finds studs?", "Phone magnetometer apps can find screws, much like a magnet does. They don't see the wood itself."),
  ("How wide is a stud?", "Standard 2×4 studs are 1-1/2 in wide, so aim for the center to give screws the most wood."),
 ],
},
]

AFFILIATE.update({'how-to-winterize-outdoor-faucets': ['insulated faucet cover'],
 'how-to-install-a-door-sweep': ['screw-on door sweep'],
 'how-to-change-hvac-air-filter': ['replacement filter'],
 'how-to-fix-drywall-nail-pops': ['drywall screw'],
 'gfci-outlet-wont-reset': ['plug-in outlet tester'],
 'how-to-unclog-a-kitchen-sink': ['hand drain auger'],
 'how-to-replace-a-showerhead': ['thread seal tape'],
 'how-to-fix-squeaky-floors': ['breakaway screw', 'wood filler crayon'],
 'how-to-fix-a-sagging-gate': ['anti-sag kit'],
 'how-to-find-a-stud-without-a-stud-finder': ['magnet']})

# ── Doors & Windows: decision guide (affiliate: Renewal by Andersen, link given by the owner 2026-11-01)
GUIDES += [
{
 "blog": "doors-windows", "blog_title": "Doors & Windows",
 "handle": "are-replacement-windows-worth-it",
 "title": "Are Replacement Windows Worth It? Benefits and Costs",
 "summary": "Find out if new windows are worth it for your home: check your old windows, weigh energy, comfort and resale benefits, and compare quotes the smart way.",
 "tags": ["Beginner", "Doors & Windows", "Windows", "Buying guide"],
 "difficulty": "Beginner",
 "time": "1–2 hours to assess",
 "cost": "$450–$2,600 per window installed",
 "tools": ["Tape measure", "Flashlight", "Strip of tissue (draft test)", "Phone camera"],
 "materials": ["Last 12 months of energy bills", "Notepad or a notes app"],
 "video": "https://www.youtube.com/watch?v=RwlKDZwMwwc",
 "intro": "New windows can make a home quieter, more comfortable and cheaper to heat and cool, but they are a big purchase. This guide helps you check whether yours actually need replacing, what you'd gain, and how to get a fair quote.",
 "safety": None,
 "steps": [
  step("Identify what you have now",
   "<p>Walk through the house and note each window's glass and frame. Hold a small flashlight close to the glass at an angle and count the reflected dots: two means single-pane, four means double-pane. Look for a date or manufacturer stamp on the metal spacer between the panes, and note the frame material: wood, aluminum or vinyl.</p>"
   "<p><strong>Done right:</strong> you have a list with every window's room, size, glass type, frame material and rough age.</p>"),
  step("Test for drafts, fog and wear",
   "<p>On a windy day, hold a strip of tissue and move it slowly around the edges of each closed sash. If it flutters, air is getting through. Also look for fog or haze between the panes (a failed seal), soft or rotting wood, sashes that stick or won't stay up, and locks that don't pull the sashes tight.</p>"
   "<p><strong>Done right:</strong> each window on your list is marked fine, repairable (new weatherstripping or a sash lock) or failing.</p>"),
  step("Estimate the energy savings honestly",
   "<p>ENERGY STAR estimates that replacing single-pane windows with certified ones lowers household energy bills by up to 13% on average. Savings from replacing older double-pane windows are much smaller. Multiply your yearly heating and cooling spend by that percentage to get a realistic ceiling, and treat energy as one benefit, not the whole case.</p>"
   "<p><strong>Done right:</strong> you have a yearly savings figure in dollars based on your own bills, not a salesperson's.</p>"),
  step("Weigh the benefits beyond energy",
   "<p>Rank what matters to you. <strong>Comfort:</strong> no cold zone by the sofa in winter or hot glass in summer. <strong>Quiet:</strong> laminated or thicker double-pane glass cuts street noise. <strong>Less fading:</strong> low-E coatings block much of the UV that bleaches floors and furniture. <strong>Less upkeep:</strong> no scraping and painting, and tilt-in sashes you can clean from inside. <strong>Safety:</strong> windows that open easily for escape and lock tightly. <strong>Resale:</strong> national cost-versus-value surveys put the payback on window replacement at roughly two-thirds of its cost.</p>"
   "<p><strong>Done right:</strong> you can name your top two or three reasons for new windows, so you can judge every quote against them.</p>"),
  step("Read the energy label before comparing products",
   "<p>Every certified window carries an energy performance label. <strong>U-factor</strong> measures heat loss: lower is better, and it matters most in cold climates. <strong>Solar heat gain coefficient</strong> measures how much sun heat comes through: choose lower in hot climates. <strong>Visible transmittance</strong> is daylight: higher is brighter. Check ENERGY STAR's climate-zone map so you buy for your region.</p>"
   "<p><strong>Done right:</strong> for each quote you can write down the U-factor and solar heat gain number and confirm the window is ENERGY STAR certified for your zone.</p>",
   fig("are-replacement-windows-worth-it-step-5", "Diagram of a window energy performance label with U-factor, solar heat gain coefficient, visible transmittance and air leakage explained", "Lower U-factor keeps heat in; lower solar heat gain keeps sun heat out.")),
  step("Choose a frame material",
   "<p>Vinyl is the most common and usually the least expensive, but quality varies a lot, so ask about wall thickness and reinforcement. Fiberglass is stiff and stable. Composite frames, such as <strong>Fibrex composite windows</strong> from Renewal by Andersen, blend wood fiber and polymer for a narrow, low-maintenance frame. Wood and clad-wood look the most traditional but cost more and need care. Aluminum is strong and slim but conducts heat unless it has a thermal break.</p>"
   "<p><strong>Done right:</strong> you have one or two frame materials you want quoted, chosen for your climate, budget and style.</p>"),
  step("Get two or three written quotes",
   "<p>Book in-home estimates from at least two companies so you can compare. A good place to start is a <strong>free in-home consultation with Renewal by Andersen</strong>, a full-service company that measures, builds custom windows and installs them with its own installers. Its transferable limited warranty covers glass and Fibrex material for 20 years, other components for 10 years and installation for 2 years. For every quote, ask for the total installed price, the exact window model and its label numbers, who does the installation, and what the warranty covers for labor.</p>"
   "<p><strong>Done right:</strong> you have quotes in writing with matching details, and you never sign the same day under pressure.</p>"),
  step("Check incentives and rebates",
   "<p>The federal tax credit for energy-efficient windows ended for windows installed after December 31, 2025, so don't count on it in 2026, even if older articles still mention it. Some utilities and states still offer rebates, often only for ENERGY STAR Most Efficient windows replacing single-pane glass. Search your utility's website and the DSIRE incentives database before you sign.</p>"
   "<p><strong>Done right:</strong> you know which rebates, if any, apply, and their rules (approved models, pre-inspection, deadlines) are written into your quote.</p>"),
 ],
 "pro": "<strong>Hire a pro for the installation:</strong> replacement windows must be measured and installed precisely to seal and to keep the warranty valid. Use a certified installer, and always if the house was built before 1978 (lead-safe work rules apply), if there is rot in the wall around the window, or for bedroom windows that must meet egress code. Glass near doors, tubs and showers usually must be tempered, and many towns require a permit.",
 "faq": [
  ["Do new windows really lower energy bills?",
   "Yes, most when you replace single-pane glass: ENERGY STAR puts the average bill drop at up to 13%. Replacing decent double-pane windows saves much less, so comfort, noise and upkeep usually matter more in that case."],
  ["Is there a tax credit for replacement windows in 2026?",
   "No. The federal energy-efficient home improvement credit ended for windows installed after December 31, 2025. Check your utility and state for rebates instead."],
  ["Do replacement windows increase home value?",
   "They add value and buyer appeal, but not dollar for dollar. National cost-versus-value surveys show window replacement recovering roughly two-thirds of its cost at resale."],
  ["Is Renewal by Andersen worth it?",
   "It is a premium, full-service option: custom Fibrex composite windows, its own installers and a transferable warranty that covers installation. It often costs more than basic vinyl, so get a comparison quote and decide on value, not price alone."],
  ["Should I replace all my windows at once?",
   "Not necessarily. Replace the failing ones first if budget is tight. Doing the whole house at once often lowers the per-window price and gives a matching look."],
 ],
},
]
AFFILIATE["are-replacement-windows-worth-it"] = [
 ("Fibrex composite windows", "https://www.cont2cart.com/2G26NGLR6/KPPJ8M4/"),
 ("free in-home consultation with Renewal by Andersen", "https://www.cont2cart.com/2G26NGLR6/KPPJ8M4/"),
]

# ── Home Maintenance: roof check (affiliate: Professional Roofing Solutions, link given by the owner 2026-11-01; local to northern Indiana / SW Michigan)
GUIDES += [
{
 "blog": "maintenance", "blog_title": "Home Maintenance",
 "handle": "signs-your-roof-needs-replacement",
 "title": "How to Tell If Your Roof Needs Repair or Replacement",
 "summary": "Check your roof safely from the ground and the attic, spot the signs of a failing roof, handle storm damage, and hire a roofer you can trust.",
 "tags": ["Beginner", "Home Maintenance", "Roofing", "Exterior"],
 "difficulty": "Beginner",
 "time": "1 hour",
 "cost": "Free to check",
 "tools": ["Binoculars", "Flashlight", "Phone camera", "Dust mask (for the attic)"],
 "materials": ["Notepad or a notes app", "Your roof's install date or old receipts, if you have them"],
 "video": "https://www.youtube.com/watch?v=PXCyCK2xUTY",
 "intro": "A roof rarely fails overnight; it sends warning signs for years. This guide shows you how to read them from the ground and the attic, decide between a repair and a new roof, and hire a roofer without getting oversold.",
 "safety": "<strong>Safety:</strong> stay off the roof. Every check here is done from the ground, from a window or from inside the attic. In the attic, step only on joists or boards laid across them (never between, or you'll go through the ceiling), wear a dust mask, watch for roofing nails poking through overhead, and don't touch wiring.",
 "steps": [
  step("Find out how old the roof is",
   "<p>Check your closing papers, home inspection report, old receipts or your town's building permit records for the install year. A standard asphalt shingle roof usually lasts about 20 to 30 years, and less where there's strong sun or frequent hail. A \"30-year\" or \"50-year\" shingle refers to the warranty, not a promise of how long it will last.</p>"
   "<p><strong>Done right:</strong> you know the roof's install year, or at least whether it's older than 20 years.</p>"),
  step("Scan the roof from the ground with binoculars",
   "<p>Walk all the way around the house on a clear day and look at every slope. Look for shingles that are missing, cracked or curling at the edges; dark or bald patches where the gritty surface has worn off; a ridge line that dips or sags; and gaps or rust where metal flashing meets the chimney, walls and vent pipes. Take photos of anything odd.</p>"
   "<p><strong>Done right:</strong> you have photos of each slope and a list of any problems, with where on the roof they are.</p>",
   fig("signs-your-roof-needs-replacement-step-2", "Diagram of a house roof seen from the ground, pointing out curling shingles, a missing shingle, a bald patch of worn granules, a sagging ridge and loose chimney flashing", "What to look for from the ground. Several of these at once usually means a roof near the end of its life.")),
  step("Check the downspouts for shingle granules",
   "<p>Look at the ground where each downspout empties, and at the splash blocks. Coarse, sand-like grit is granules washing off the shingles. A little is normal on a roof less than two years old; a lot on an older roof means the shingles are wearing out.</p>"
   "<p><strong>Done right:</strong> you've checked every downspout and noted whether there's little, some or a lot of grit.</p>"),
  step("Inspect the attic with a flashlight",
   "<p>Go up on a bright day, turn off the attic light and look for daylight coming through the roof boards. Then use the flashlight to look for dark water stains on the underside of the boards and rafters, damp or flattened insulation, mold, and boards that sag between rafters. Going up again during or right after a heavy rain shows active leaks best.</p>"
   "<p><strong>Done right:</strong> you've checked the whole underside of the roof, especially around the chimney and vent pipes, and photographed any stains.</p>"),
  step("Look for leak signs inside the house",
   "<p>Check top-floor ceilings and the tops of exterior walls for brown rings, bubbling paint or soft drywall, especially below the chimney, skylights and roof valleys. A musty smell in an upstairs closet is another clue.</p>"
   "<p><strong>Done right:</strong> any stains are marked on your list and matched to the spot on the roof above them.</p>"),
  step("After a storm, photograph damage and call your insurer first",
   "<p>After hail or high wind, look for dented gutters, downspouts and metal roof vents, shingles in the yard, and dents on outdoor AC units. These are easy clues that the roof was hit too. Photograph everything with the date, then call your insurance company before signing anything with a contractor. Be wary of anyone who knocks on your door right after a storm, pushes you to sign that day, or offers to \"cover\" your deductible.</p>"
   "<p><strong>Done right:</strong> you have dated photos and a claim number, and you haven't signed a contract with a door-to-door crew.</p>"),
  step("Decide between a repair and a new roof",
   "<p>A few missing shingles, a cracked vent boot or one leak on a younger roof is usually a repair. Plan on a new roof when the problems are spread across the whole roof: curling or brittle shingles, heavy granule loss, leaks in several places, or a sagging deck, especially on a roof around 20 years old or more. For scale, the 2025 national average cost of an asphalt shingle roof replacement was about $31,900, and it recovers roughly two-thirds of that at resale.</p>"
   "<p><strong>Done right:</strong> you can say whether your roof has a single problem or widespread wear, and you know which to ask roofers to quote.</p>"),
  step("Hire a local, insured roofer",
   "<p>Get at least two written estimates from roofers with a real local address. Ask each one for a certificate of insurance (liability and workers' comp) sent directly from their insurance agent, not a copy they hand you. The written quote should spell out tear-off or overlay, the shingle brand and line, underlayment, flashing and ventilation, the permit, cleanup, and both the manufacturer and workmanship warranties. Never pay the full price up front. If you live in northern Indiana or southwest Michigan, you can book a <strong>free roof inspection from Professional Roofing Solutions</strong>, a local roofer with offices in Warsaw, Fort Wayne and South Bend, Indiana, and Portage, Michigan. They also handle storm and hail damage and offer financing.</p>"
   "<p><strong>Done right:</strong> you have matching written quotes, insurance certificates you've confirmed with the insurer, and no full payment made before the work is done.</p>"),
 ],
 "pro": "<strong>Leave the roof to a pro:</strong> don't climb onto the roof to inspect, patch or tarp it. A fall from a roof or ladder can cause life-changing injuries, and roofers have the gear and training to work up there safely. Call a roofer for anything on the roof itself, including emergency tarping after storm damage, and call right away if you see sagging, active water coming in, or a tree or limb on the roof.",
 "faq": [
  ["How long does a roof last?",
   "A typical asphalt shingle roof lasts about 20 to 30 years, and less in harsh sun or hail-prone areas. Metal, tile and slate roofs last much longer. The warranty length printed on the shingle bundle is not the same as the roof's real lifespan."],
  ["Can I just replace a few shingles?",
   "Yes, if the damage is limited and the rest of the roof is in good shape. If the shingles are brittle, repairs tend to break the shingles around them, and frequent repairs on an old roof often cost more than they're worth."],
  ["Will homeowners insurance pay for a new roof?",
   "Usually only for sudden damage your policy covers, such as hail or wind, not for normal wear and age. Coverage, deductibles and depreciation rules vary by policy, so call your insurer and read your declarations page."],
  ["How much does a new roof cost?",
   "The 2025 Cost vs. Value report puts the national average for an asphalt shingle roof replacement at about $31,900, but your price depends on roof size, steepness, layers to tear off and local labor costs. Get at least two written quotes."],
  ["Is a free roof inspection really free?",
   "From an established local roofer it usually is, and it's a good way to get a professional opinion. Ask for photos of any problem they find, and get a second opinion before agreeing to a full replacement."],
 ],
},
]
AFFILIATE["signs-your-roof-needs-replacement"] = [
 ("free roof inspection from Professional Roofing Solutions", "https://www.cont2cart.com/2G26NGLR6/KZZ983Q/"),
]

# ── Batch 3 (2026-11-02): one more guide per category
GUIDES += [
{
 "blog": "kitchen", "blog_title": "Kitchen",
 "handle": "garbage-disposal-humming-not-working",
 "title": "How to Fix a Garbage Disposal That Hums but Won't Spin",
 "summary": "A humming disposal is usually jammed, not broken. Cut the power, free the flywheel with a hex wrench, press reset and get it grinding again in minutes.",
 "tags": ["Beginner", "Kitchen", "Repair", "Troubleshooting"],
 "difficulty": "Beginner", "time": "15–30 minutes", "cost": "$0–$15",
 "tools": ["1/4 in hex (Allen) wrench", "Flashlight", "Tongs or long pliers"],
 "materials": ["Cold water", "A few ice cubes (optional, for cleaning)"],
 "video": "https://www.youtube.com/watch?v=J0OByRuoYM0",
 "intro": "When a disposal hums but doesn't grind, the motor is getting power but something has locked the spinning plate. This guide shows you how to free it safely, reset the motor, and tell when the unit is actually worn out.",
 "safety": "<strong>Safety:</strong> never put your hand into a disposal, even with the switch off. Turn the wall switch off and unplug the unit under the sink (or switch off its breaker) before you reach under or into it.",
 "steps": [
  step("Cut the power",
   "<p>Turn off the wall switch, then unplug the disposal's cord under the sink. If it's hardwired, switch off its breaker at the panel. Leaving a humming motor on can burn it out, so don't keep flipping the switch to \"try again.\"</p>"
   "<p><strong>Done right:</strong> you flip the wall switch on and nothing happens at all, not even a hum. Then switch it back off.</p>"),
  step("Remove whatever is jammed inside",
   "<p>Shine a flashlight down the drain opening. Pull out anything you can see, such as a bottle cap, bone, fruit pit or utensil, with tongs or long pliers.</p>"
   "<p><strong>Done right:</strong> you can see the grinding plate and there is nothing hard sitting on it.</p>"),
  step("Free the flywheel from underneath",
   "<p>Find the hex-shaped hole in the center of the disposal's bottom. Insert a 1/4 in hex wrench (many disposals come with a <strong>disposal wrench</strong>) and work it back and forth like a crank. It may take some force at first; keep going until it turns in full circles both ways.</p>"
   "<p><strong>Done right:</strong> the wrench spins smoothly in complete circles in both directions.</p>",
   fig("garbage-disposal-humming-not-working-step-3", "Diagram of the underside of a garbage disposal showing the center hex socket for the wrench and the red reset button", "The hex socket is in the center of the bottom; the reset button is nearby.")),
  step("Press the reset button",
   "<p>Find the small red button on the bottom of the disposal and press it until it clicks and stays in. If it pops back out, the motor's overload protector needs to cool down: wait about 10 minutes and press it again.</p>"
   "<p><strong>Done right:</strong> the button stays pushed in.</p>"),
  step("Restore power and test",
   "<p>Plug the disposal back in (or switch the breaker on). Run cold water, then turn the disposal on. If it jams again, switch it off, unplug it and repeat the hex wrench step. Grind a handful of ice cubes with cold water to help clean the chamber.</p>"
   "<p><strong>Done right:</strong> the disposal spins up with a steady whir and drains the water.</p>"),
  step("Know when the motor is done",
   "<p>If the wrench turns freely but the disposal still only hums, or it's silent and the reset button won't stay in after cooling down, the motor has likely failed. A unit that leaks from its body also needs replacing.</p>"
   "<p><strong>Done right:</strong> you know whether you have a fixed disposal or one that needs replacing.</p>"),
 ],
 "pro": "<strong>Call a plumber if:</strong> water leaks from the bottom or sides of the disposal, you smell burning, or the sink won't drain even with the disposal running. Replacing a disposal is doable for a confident DIYer, but if it's hardwired, the electrical connection must be handled with the breaker off.",
 "faq": [
  ["Where is the reset button on a garbage disposal?", "On most models it's a small red button on the bottom of the unit, under the sink. If it has tripped, it sticks out slightly. Press it until it clicks and stays in."],
  ["Why does my garbage disposal hum but not spin?", "The motor has power but the spinning plate is jammed, usually by a hard object or packed food waste. Freeing it with a 1/4 in hex wrench from below fixes most cases."],
  ["Can I use drain cleaner in a garbage disposal?", "It's best not to. Harsh chemical drain cleaners can damage disposal parts and splash back on you. Free the jam mechanically and clear clogs in the drain pipe instead."],
  ["What if I don't have the disposal wrench?", "Any standard 1/4 in hex (Allen) key fits the socket on most disposals."],
 ],
},
{
 "blog": "bathroom", "blog_title": "Bathroom",
 "handle": "slow-draining-bathroom-sink",
 "title": "How to Fix a Slow-Draining Bathroom Sink",
 "summary": "Most slow bathroom sinks are clogged at the pop-up stopper. Pull it, clean out the hair, clear the trap if needed, and get your sink draining fast again.",
 "tags": ["Beginner", "Bathroom", "Plumbing", "Troubleshooting"],
 "difficulty": "Beginner", "time": "30–60 minutes", "cost": "$0–$20",
 "tools": ["Adjustable pliers", "Flashlight", "Bucket", "Old towel", "Plastic drain-cleaning tool", "Old toothbrush", "Rubber gloves"],
 "materials": ["Dish soap and hot water"],
 "video": "https://www.youtube.com/watch?v=iyiGJ-uwmKU",
 "intro": "A bathroom sink that drains slowly is almost always clogged with hair and soap scum on the pop-up stopper or just below it. This guide shows you how to clear it without harsh chemicals.",
 "safety": "<strong>Safety:</strong> wear rubber gloves. If you already poured a chemical drain cleaner in, also wear eye protection, because the standing water may contain it. Never mix drain cleaners or follow one with another.",
 "steps": [
  step("Clear the cabinet and set up",
   "<p>Empty the cabinet under the sink, lay down a towel, and put a bucket under the drain pipe. Use the flashlight to find the pivot rod: a horizontal rod sticking out of the back of the drain pipe, held by a small nut.</p>"
   "<p><strong>Done right:</strong> you can see and reach the pivot nut behind the drain pipe.</p>",
   fig("slow-draining-bathroom-sink-step-1", "Diagram of a bathroom sink pop-up drain showing the stopper, the pivot rod and nut on the back of the drain pipe, the lift rod strap and the P-trap", "Loosen the pivot nut to release the stopper.")),
  step("Remove the pop-up stopper",
   "<p>Unscrew the pivot nut by hand or with pliers and pull the pivot rod partway out. Now lift the stopper straight out of the drain from above. (Some stoppers just twist and lift out without touching the rod.)</p>"
   "<p><strong>Done right:</strong> the stopper is out of the sink and the pivot rod is still attached to the lift strap.</p>"),
  step("Clean the stopper",
   "<p>Pull off the wad of hair and gunk, then scrub the stopper with an old toothbrush, dish soap and hot water.</p>"
   "<p><strong>Done right:</strong> the stopper is clean down to the metal or plastic, with nothing wrapped around its post.</p>"),
  step("Pull hair from the drain",
   "<p>Push a <strong>plastic drain-cleaning tool</strong> (the barbed strip) down the drain, twist it, and pull it out slowly. Repeat until it comes out clean. Then run hot water for a minute.</p>"
   "<p><strong>Done right:</strong> the tool comes out clean and water runs down the open drain without pooling.</p>"),
  step("Clean the P-trap if it's still slow",
   "<p>With the bucket underneath, loosen the two slip nuts on the U-shaped trap by hand or with pliers and remove the trap. Clean it out, check the pipe going into the wall, then reattach it and hand-tighten the nuts, plus a quarter turn with pliers.</p>"
   "<p><strong>Done right:</strong> the trap is clear and its nuts don't drip when water runs.</p>"),
  step("Put the stopper back and test",
   "<p>Drop the stopper in with its slot or hole facing the pivot rod, push the rod through it, and hand-tighten the pivot nut. Check that the stopper opens and closes with the lift rod. Fill the sink and let it drain.</p>"
   "<p><strong>Done right:</strong> the sink empties quickly, the stopper seals when closed, and nothing drips under the cabinet.</p>"),
 ],
 "pro": "<strong>Call a plumber if:</strong> several drains in the house are slow or gurgle at the same time, which points to a clog further down the main line, or if water backs up into the tub when you drain the sink.",
 "faq": [
  ["Does baking soda and vinegar unclog a sink?", "It can loosen light buildup, but it won't pull out a hair clog. Removing the stopper and using a barbed drain tool works far better."],
  ["Should I use a chemical drain cleaner?", "Try mechanical cleaning first. Chemical cleaners can be hard on old pipes and dangerous if they splash or mix with other products."],
  ["Why does my bathroom sink drain smell?", "Gunk on the stopper and in the trap is the usual cause. Cleaning both, then running hot water, typically clears the smell."],
 ],
},
{
 "blog": "flooring", "blog_title": "Flooring",
 "handle": "how-to-install-floor-transition-strips",
 "title": "How to Install Floor Transition Strips",
 "summary": "Pick the right transition molding for each doorway, leave room for a floating floor to move, and fasten the track so the strip sits flat and stays put.",
 "tags": ["Beginner", "Flooring", "Installation"],
 "difficulty": "Beginner", "time": "30–60 minutes per doorway", "cost": "$15–$40 per strip",
 "tools": ["Tape measure", "Fine-tooth saw or miter saw", "Drill/driver", "Pencil", "Rubber mallet", "Safety glasses"],
 "materials": ["Transition molding (T-molding, reducer, end cap or 3-in-1)", "Metal or plastic track", "Screws (wood subfloor) or construction adhesive (concrete)"],
 "video": "https://www.youtube.com/watch?v=yxp_GvBxcVI",
 "intro": "Transition strips cover the gap where two floors meet, in doorways or between rooms. This guide covers choosing the right profile and installing it so a floating floor can still expand and contract.",
 "safety": "<strong>Safety:</strong> wear safety glasses when cutting, and check for pipes or radiant heat tubing in the floor before drilling into it.",
 "steps": [
  step("Choose the right profile",
   "<p>A <strong>T-molding</strong> joins two floors of the same height. A <strong>reducer</strong> steps down from a thicker floor to a thinner one, such as vinyl plank to sheet vinyl. An <strong>end cap</strong> finishes an edge against a sliding door, fireplace or carpet. Many brands sell a <strong>3-in-1 transition molding</strong> that can be set up as any of these.</p>"
   "<p><strong>Done right:</strong> for each doorway you know which profile you need and how high each floor sits.</p>",
   fig("how-to-install-floor-transition-strips-step-1", "Cross-section diagram of a T-molding between two equal floors, a reducer stepping down to a lower floor, and an end cap at an edge, each with a track fastened to the subfloor", "The track is fastened to the subfloor in the gap, never through the floating floor.")),
  step("Check the expansion gap",
   "<p>A floating floor (vinyl plank or laminate) has to move. Leave the gap your flooring maker specifies between the two floors, often around 1/4 in on each side of where the track goes. The molding covers this gap and must never be screwed or glued down through the floating floor.</p>"
   "<p><strong>Done right:</strong> there's an even gap along the whole doorway, wide enough for the track plus the expansion space.</p>"),
  step("Measure and cut the track and molding",
   "<p>Measure the doorway from jamb to jamb at floor level. Cut the track and the molding to that length with a fine-tooth saw. Test-fit both.</p>"
   "<p><strong>Done right:</strong> the molding fits between the door jambs with no gap at either end.</p>"),
  step("Fasten the track to the subfloor",
   "<p>Center the track in the gap. On a wood subfloor, screw it down through the pre-drilled holes. On concrete, use construction adhesive or the anchors the kit specifies.</p>"
   "<p><strong>Done right:</strong> the track is centered, straight and doesn't move when you push on it.</p>"),
  step("Press the molding into place",
   "<p>Line the molding up over the track and press it down. Lay a scrap of wood on top and tap it with a rubber mallet along its length until it snaps in fully. For a reducer, make sure the low edge rests on the lower floor.</p>"
   "<p><strong>Done right:</strong> the strip sits flat with no rocking, and the door swings over it without catching.</p>"),
 ],
 "pro": "<strong>Get help if:</strong> the floors differ in height by more than your reducer can cover, or the subfloor in the doorway is uneven or soft. A custom-cut threshold or subfloor repair may be needed first.",
 "faq": [
  ["Do I need a transition strip between rooms?", "For floating floors, usually yes at doorways and long runs, because the floor needs expansion gaps. Check your flooring's instructions for the maximum run without a break."],
  ["Can I glue a transition strip to vinyl plank flooring?", "Not to a floating floor. Fasten the track or adhesive to the subfloor in the gap so the floor can still move under the strip."],
  ["What transition goes between vinyl plank and carpet?", "Use an end cap or a carpet-to-hard-surface transition so the carpet edge tucks under or meets it neatly."],
 ],
},
{
 "blog": "painting-walls", "blog_title": "Painting & Walls",
 "handle": "how-to-paint-a-room",
 "title": "How to Paint a Room Like a Pro",
 "summary": "Paint a room with clean edges and even coverage: buy the right amount, prep the walls, cut in, roll in sections, and finish with a smooth second coat.",
 "tags": ["Beginner", "Painting & Walls", "Painting"],
 "difficulty": "Beginner", "time": "1 day", "cost": "$100–$250",
 "tools": ["Roller frame and 3/8 in nap cover", "2–2.5 in angled sash brush", "Paint tray", "Extension pole", "Drop cloths", "Painter's tape", "Putty knife", "Sanding sponge", "Step ladder", "Screwdriver"],
 "materials": ["Interior wall paint", "Primer (if needed)", "Spackle"],
 "video": "https://www.youtube.com/watch?v=8JCoJvYPKBE",
 "intro": "A fresh coat of paint is the cheapest way to change a room. This guide walks you through doing it in a day with sharp edges, no roller marks and no wasted paint.",
 "safety": "<strong>Safety:</strong> if your home was built before 1978, old paint may contain lead. Don't sand, scrape or strip it until it's tested; use a lead test kit or hire a lead-safe certified painter. Keep windows open for ventilation while you work.",
 "steps": [
  step("Measure the walls and buy the right amount",
   "<p>Add up the width of all walls, multiply by the ceiling height, and subtract about 20 sq ft per door and 15 sq ft per window. Most interior paints cover about 350 to 400 sq ft per gallon per coat, so divide by 350 to be safe and multiply by two coats.</p>"
   "<p><strong>Done right:</strong> you know how many gallons you need, rounded up, and you've bought it all at once from the same batch.</p>",
   fig("how-to-paint-a-room-step-1", "Worked example of a paint calculation for a 12 by 12 foot room with 8 foot ceilings, one door and one window, coming to about 2 gallons for two coats", "Divide by 350 sq ft per gallon to be safe, then round up.")),
  step("Clear and protect the room",
   "<p>Move furniture to the middle and cover it. Lay drop cloths along the walls. Remove switch plates and outlet covers and put the screws in a bag.</p>"
   "<p><strong>Done right:</strong> every wall is reachable, the floor is covered along the edges, and no cover plates are left on.</p>"),
  step("Patch, sand and clean the walls",
   "<p>Fill nail holes and dents with spackle, let it dry, and sand it flush. Wipe the walls with a damp cloth to remove dust, and clean greasy spots with a little dish soap.</p>"
   "<p><strong>Done right:</strong> the walls are smooth, clean and dry, with no dust on your fingertips.</p>"),
  step("Tape and prime where needed",
   "<p>Run painter's tape along the trim and ceiling if you want extra insurance. Spot-prime patches and stains, and use a full coat of primer if you're covering a dark color or bare drywall.</p>"
   "<p><strong>Done right:</strong> tape is pressed down firmly along its whole edge, and every patch has primer on it.</p>"),
  step("Cut in the edges with a brush",
   "<p>Load an <strong>angled sash brush</strong> about a third of the way and paint a 2 to 3 in band along the ceiling, corners, trim and around outlets. Work one wall at a time so the cut-in band is still wet when you roll next to it.</p>"
   "<p><strong>Done right:</strong> a neat, even band runs along every edge of the wall you're about to roll.</p>"),
  step("Roll the walls in sections",
   "<p>Load the <strong>roller cover</strong> evenly in the tray, roll a large W about 3 ft wide, then fill it in without lifting the roller. Overlap into the wet paint as you move along, and finish each section with light top-to-bottom strokes.</p>"
   "<p><strong>Done right:</strong> the wall has even color with no thin spots, drips or roller-edge lines when you look at it from an angle.</p>"),
  step("Apply the second coat and clean up",
   "<p>Wait the recoat time on the can, then repeat cutting in and rolling. Pull the tape off at a 45° angle once the final coat is dry to the touch. Reinstall the cover plates when the paint is dry.</p>"
   "<p><strong>Done right:</strong> the color is solid and even, the edges are clean, and no tape or paint is left on the trim.</p>"),
 ],
 "pro": "<strong>Hire a painter if:</strong> you have high ceilings or stairwells that need scaffolding or tall ladders, peeling paint over large areas, or old paint that tests positive for lead.",
 "faq": [
  ["How much paint do I need for a 12x12 room?", "For 8 ft ceilings with one door and one window, plan on about 2 gallons for two coats of wall paint. Measure your own room to be sure."],
  ["Do I need primer before painting?", "Prime patched spots, stains, bare drywall and big color changes. Over clean, previously painted walls in a similar color, a quality paint usually doesn't need separate primer."],
  ["How long should I wait between coats?", "Follow the recoat time on the can. Many latex wall paints list a few hours, but humidity and temperature can make it longer."],
  ["Should I paint the ceiling or the walls first?", "Ceiling first, then walls, then trim. That way drips land on surfaces you haven't painted yet."],
 ],
},
{
 "blog": "plumbing", "blog_title": "Plumbing Basics",
 "handle": "how-to-find-main-water-shut-off-valve",
 "title": "How to Find and Shut Off Your Main Water Valve",
 "summary": "Find your home's main water shut-off before an emergency: where to look, how to tell the valve type, how to test it safely, and what to do if it's stuck.",
 "tags": ["Beginner", "Plumbing Basics", "Emergency", "Maintenance"],
 "difficulty": "Beginner", "time": "15–30 minutes", "cost": "$0",
 "tools": ["Flashlight", "Tag or label and marker"],
 "materials": ["None"],
 "video": "https://www.youtube.com/watch?v=fFMBzVv-5Zs",
 "intro": "When a pipe bursts, every minute counts. Spend 15 minutes now finding and testing your main water shut-off so you can stop a flood in seconds later.",
 "safety": "<strong>Safety:</strong> don't force a valve that won't turn. Old valves can crack or start leaking if you strain them. If it's stuck, stop and call a plumber or your water utility.",
 "steps": [
  step("Look where the water line enters the house",
   "<p>The main line usually comes in on the side of the house facing the street. Check the basement or crawl space wall on that side, the garage, a utility closet, or near the water heater. In warm climates it's often outside, low on an exterior wall near a hose spigot.</p>"
   "<p><strong>Done right:</strong> you've found the pipe where water enters the house, or ruled out the inside spots.</p>"),
  step("Check at the water meter",
   "<p>If the valve isn't inside, find the water meter. It may be in the basement or in a covered box in the ground near the street. Your shut-off is the valve on the house side of the meter. A separate valve on the street side, or the buried curb stop near the sidewalk, belongs to the water utility.</p>"
   "<p><strong>Done right:</strong> you know which valve is yours, the one between the meter and the house.</p>"),
  step("Identify the valve type",
   "<p>A <strong>ball valve</strong> has a lever handle: a quarter turn closes it, and the water is off when the lever sits across the pipe. A <strong>gate or globe valve</strong> has a round wheel: turn it clockwise until it stops to close it.</p>"
   "<p><strong>Done right:</strong> you know which way and how far your valve turns to shut off.</p>",
   fig("how-to-find-main-water-shut-off-valve-step-3", "Diagram comparing a ball valve, off when the lever is across the pipe, and a gate valve, closed by turning the wheel clockwise", "Ball valve: a quarter turn. Gate valve: clockwise until it stops.")),
  step("Test the valve",
   "<p>Close the valve, then open a faucet on the lowest floor. The flow should slow to a stop within a few seconds. If water keeps running, the valve isn't sealing.</p>"
   "<p><strong>Done right:</strong> the faucet stops running with the valve closed.</p>"),
  step("Turn the water back on slowly",
   "<p>Open the valve slowly to avoid a pressure surge. Let the open faucet run until it flows smoothly without sputtering, then close it. Check the valve stem for drips.</p>"
   "<p><strong>Done right:</strong> the water is back on, the faucet runs steadily, and the valve isn't dripping.</p>"),
  step("Label it and show everyone",
   "<p>Hang a bright tag on the valve that says \"MAIN WATER SHUT-OFF\". Show everyone in the house where it is and how to turn it. If your valve is in a meter box, keep a <strong>water meter key</strong> nearby.</p>"
   "<p><strong>Done right:</strong> anyone in the house could find and close the valve without you.</p>"),
 ],
 "pro": "<strong>Call a plumber if:</strong> the valve is stuck, leaks at the stem when you use it, or doesn't stop the water. Replacing a faulty main valve is worth doing before an emergency. If you can't find any valve, your water utility can show you or shut off service at the curb.",
 "faq": [
  ["Where is the main water shut-off valve usually located?", "Usually where the water line enters the house, on the street side: in the basement, crawl space, garage, utility closet or near the water heater. In warm climates it's often outside or in a meter box near the street."],
  ["Can I turn off the water at the curb?", "The curb stop belongs to the water utility. Many utilities ask homeowners not to operate it, so call them first unless it's an emergency and they allow it."],
  ["My main valve drips after I used it. What should I do?", "A small drip at the stem can sometimes be stopped by gently snugging the packing nut just under the handle. If it keeps leaking, have a plumber service or replace the valve."],
 ],
},
{
 "blog": "electrical", "blog_title": "Electrical Basics",
 "handle": "how-to-reset-a-tripped-breaker",
 "title": "How to Reset a Tripped Circuit Breaker Safely",
 "summary": "Lost power in part of the house? Find the tripped breaker, reset it the right way, find the overload, and know when repeated trips need an electrician.",
 "tags": ["Beginner", "Electrical Basics", "Troubleshooting", "Safety"],
 "difficulty": "Beginner", "time": "10–20 minutes", "cost": "$0",
 "tools": ["Flashlight"],
 "materials": ["None"],
 "video": "https://www.youtube.com/watch?v=ls72zWWe0_g",
 "intro": "A tripped breaker is your electrical system doing its job. This guide shows you how to reset it safely and figure out why it tripped, so it doesn't happen again.",
 "safety": "<strong>Safety:</strong> never remove the panel's cover; you only touch the breaker handles. Make sure your hands are dry and you're standing on a dry floor. If you smell burning, see scorch marks, or the panel feels hot or buzzes, don't touch it: call an electrician.",
 "steps": [
  step("Switch off what's on the dead circuit",
   "<p>Turn off or unplug lights and appliances in the rooms that lost power, especially heaters, hair dryers, microwaves and other high-wattage items. This prevents an instant re-trip when you reset.</p>"
   "<p><strong>Done right:</strong> nothing on that circuit will start up the moment power comes back.</p>"),
  step("Find the tripped breaker",
   "<p>Open the panel door and look for a breaker handle that's in the middle position or pointing the opposite way from the others. Some breakers also show an orange or red flag when tripped. Check the labels on the door for the affected rooms.</p>"
   "<p><strong>Done right:</strong> you've found the one breaker that isn't fully on.</p>",
   fig("how-to-reset-a-tripped-breaker-step-2", "Diagram of breaker handles in the ON, tripped (middle) and OFF positions, with the reset motion: push firmly to OFF, then back to ON", "A tripped breaker rests in the middle. Push it to OFF first, then ON.")),
  step("Reset it: off, then on",
   "<p>Push the handle firmly all the way to OFF until it clicks, then push it back to ON. Going straight from the middle position to ON usually won't reset it.</p>"
   "<p><strong>Done right:</strong> the handle stays in the ON position, lined up with the others, and power is back.</p>"),
  step("Check GFCI outlets and special breakers",
   "<p>If power didn't come back to a bathroom, kitchen, garage or outdoor outlet, look for a GFCI outlet with TEST and RESET buttons on that circuit and press RESET. Breakers with a TEST button (AFCI or GFCI breakers) reset the same way as standard ones.</p>"
   "<p><strong>Done right:</strong> every outlet on the circuit has power again.</p>"),
  step("Find the overload",
   "<p>Plug things back in one at a time. If the breaker trips when a particular appliance starts, move it to a different circuit or run fewer big appliances at once on that circuit. A <strong>plug-in outlet tester</strong> helps you check outlets as you go.</p>"
   "<p><strong>Done right:</strong> everything you normally use is running and the breaker stays on.</p>"),
  step("Stop if it trips with nothing plugged in",
   "<p>If the breaker trips again immediately, even with everything unplugged, there may be a short circuit or ground fault in the wiring. Leave it OFF and call a licensed electrician.</p>"
   "<p><strong>Done right:</strong> you've either fixed an overload or left a faulty circuit off for a pro.</p>"),
 ],
 "pro": "<strong>Call a licensed electrician if:</strong> a breaker trips repeatedly, trips immediately with nothing connected, won't stay on, feels hot, or you notice burning smells, flickering lights or scorch marks on outlets. Don't replace breakers or open the panel yourself.",
 "faq": [
  ["Why does my breaker keep tripping?", "Usually too many high-wattage appliances on one circuit. If it trips with only light use, or immediately after reset, a short or ground fault is likely, which needs an electrician."],
  ["Is it dangerous to keep resetting a breaker?", "Yes. A breaker that keeps tripping is warning you of a problem. Resetting it over and over can overheat wiring. Find the cause or call a pro."],
  ["What does an AFCI breaker tripping mean?", "AFCI breakers trip when they detect arcing, which can come from damaged cords, loose connections or some appliances. If it keeps happening, have an electrician check the circuit."],
 ],
},
{
 "blog": "doors-windows", "blog_title": "Doors & Windows",
 "handle": "how-to-fix-a-door-that-sticks",
 "title": "How to Fix a Door That Sticks or Rubs",
 "summary": "Fix a sticking door without taking it off: find where it rubs, tighten and lengthen hinge screws, repair stripped holes, and only plane as a last resort.",
 "tags": ["Beginner", "Doors & Windows", "Doors", "Repair"],
 "difficulty": "Beginner", "time": "30–60 minutes", "cost": "$5–$15",
 "tools": ["Screwdriver", "Drill/driver", "Pencil", "Utility knife", "Sanding block or block plane", "Paintbrush"],
 "materials": ["3-inch wood screws to match your hinges", "Wood glue and wooden toothpicks or golf tees", "Primer or paint for bare edges"],
 "video": "https://www.youtube.com/watch?v=yhS0-WJN19Q",
 "intro": "Most sticking doors aren't warped, they're sagging on loose hinges. This guide shows you how to pull the door back into line, step by step, before you ever reach for a plane.",
 "safety": None,
 "steps": [
  step("Find where it rubs",
   "<p>Close the door slowly and watch the gap around it. Look for shiny, worn paint on the door edge or frame, or slide a sheet of paper around the closed door to find tight spots. A door that rubs at the top on the latch side is usually sagging from the top hinge.</p>"
   "<p><strong>Done right:</strong> you've marked exactly where the door rubs with a light pencil line.</p>"),
  step("Tighten every hinge screw",
   "<p>Open the door and tighten all the screws in each hinge, on both the door and the frame. Test the door.</p>"
   "<p><strong>Done right:</strong> no screw turns any further, and you've tested the door again.</p>"),
  step("Drive a long screw into the top hinge",
   "<p>Remove one of the short screws from the top hinge on the frame side, ideally the one closest to the doorstop, and replace it with a <strong>3-inch wood screw</strong>. It reaches the wall framing and pulls the hinge, and the door, up and back toward the frame.</p>"
   "<p><strong>Done right:</strong> the gap at the top of the latch side has opened up and the door closes without rubbing.</p>",
   fig("how-to-fix-a-door-that-sticks-step-3", "Diagram of a sagging door with a long screw driven through the top hinge into the wall framing, pulling the door back into square", "A long screw in the top hinge reaches the framing and pulls the door back up.")),
  step("Repair stripped screw holes",
   "<p>If a screw just spins, remove it, fill the hole with wood glue and a few wooden toothpicks or a golf tee, let the glue set, and trim the wood flush with a utility knife. Drive the screw back in.</p>"
   "<p><strong>Done right:</strong> every hinge screw tightens firmly and holds.</p>"),
  step("Sand or plane only what's left",
   "<p>If the door still rubs, and especially if it only sticks in humid weather, sand or plane just the marked spot, a little at a time, testing often. For the top or bottom edge, take the door off its hinges first.</p>"
   "<p><strong>Done right:</strong> the door closes and latches smoothly with an even gap around it.</p>"),
  step("Seal any bare wood",
   "<p>Prime and paint, or seal, any edge you sanded or planed. Bare wood soaks up moisture, swells, and the door will stick again.</p>"
   "<p><strong>Done right:</strong> no bare wood is showing on any edge of the door.</p>"),
 ],
 "pro": "<strong>Get it checked if:</strong> several doors start sticking at once, or you see new diagonal cracks in the drywall above door frames. That can mean the house is settling, which a contractor or structural engineer should look at.",
 "faq": [
  ["Why does my door stick in summer but not in winter?", "Wood absorbs moisture in humid weather and swells. Sealing every edge of the door, including the top and bottom, reduces seasonal sticking."],
  ["How do I fix a door that won't latch?", "First tighten the hinges and add a long screw to the top hinge. If the latch still misses, file the strike plate opening slightly or move the strike plate."],
  ["Can I plane a door without taking it off?", "You can lightly sand or plane the latch-side edge in place. Take the door off its hinges to work on the top or bottom edge."],
 ],
},
{
 "blog": "outdoor-garden", "blog_title": "Outdoor & Garden",
 "handle": "how-to-install-low-voltage-path-lights",
 "title": "How to Install Low-Voltage Path Lights",
 "summary": "Light a walkway safely with a plug-in low-voltage system: plan the layout, size the transformer, connect fixtures, test at dusk, then bury the cable.",
 "tags": ["Beginner", "Outdoor & Garden", "Lighting", "Installation"],
 "difficulty": "Beginner", "time": "2–4 hours", "cost": "$150–$400",
 "tools": ["Flat shovel or edging spade", "Tape measure", "Screwdriver", "Wire stripper (if your connectors need it)"],
 "materials": ["Plug-in low-voltage transformer with photocell or timer", "Low-voltage landscape cable", "Path light fixtures", "Wire connectors rated for outdoor burial"],
 "video": "https://www.youtube.com/watch?v=Pn2Bh6dNP_w",
 "intro": "Low-voltage path lights are brighter and more reliable than most solar stakes, and the system plugs into an outdoor outlet, so there's no wiring into your house. This guide takes you from plan to lit path in an afternoon.",
 "safety": "<strong>Safety:</strong> plug the transformer only into an outdoor GFCI outlet with a weatherproof in-use cover, and unplug it whenever you make or change connections. Call 811 a few days before you dig so buried utility lines are marked. Never connect landscape cable to household 120-volt wiring.",
 "steps": [
  step("Plan the layout and the load",
   "<p>Sketch the path and mark a light every 8 to 10 ft, staggering them on alternate sides for an even look. Add up the wattage of all fixtures and choose a transformer rated well above that total, keeping the load to about 80% of its rating.</p>"
   "<p><strong>Done right:</strong> you have a sketch with fixture spots, a total wattage, and a transformer size that covers it with room to spare.</p>",
   fig("how-to-install-low-voltage-path-lights-step-1", "Plan view of a garden path with staggered path lights about 8 to 10 feet apart, cable running along the edge of the path, and a plug-in transformer at an outdoor GFCI outlet", "Stagger lights 8–10 ft apart and run the cable along the path edge.")),
  step("Call 811 before you dig",
   "<p>Call 811 or use your state's online request a few days before you start. Utilities mark their buried lines for free, so you know where it's safe to dig a shallow trench.</p>"
   "<p><strong>Done right:</strong> the utility marks are in your yard, or you've been told it's clear to dig.</p>"),
  step("Mount the transformer",
   "<p>Mount the <strong>low-voltage transformer</strong> on a wall or post next to the outdoor GFCI outlet, at the height its instructions call for (often at least 12 in above the ground). Don't plug it in yet.</p>"
   "<p><strong>Done right:</strong> the transformer is firmly mounted within cord reach of the outlet, and still unplugged.</p>"),
  step("Lay the cable and connect the fixtures",
   "<p>Run the cable from the transformer along the edge of the path, past each fixture spot. Connect the cable to the transformer's terminals, then attach each fixture with the connectors from your <strong>path light kit</strong>, following its instructions.</p>"
   "<p><strong>Done right:</strong> every fixture is connected and the cable lies loosely along the path, with a little slack at each light.</p>"),
  step("Test at dusk before burying",
   "<p>Plug in the transformer and switch it on (or cover the photocell). Walk the path at dusk and move fixtures to fix dark gaps or glare.</p>"
   "<p><strong>Done right:</strong> every light works and the path is evenly lit with no dark stretches.</p>"),
  step("Bury the cable and set the timer",
   "<p>Unplug the transformer. Cut a slot about 6 in deep along the path edge with a flat shovel, tuck the cable in, and press the soil back. Push the fixture stakes in firmly. Set the photocell or timer so the lights run when you want them.</p>"
   "<p><strong>Done right:</strong> no cable is visible, the fixtures stand straight, and the lights come on by themselves at dusk.</p>"),
 ],
 "pro": "<strong>Hire an electrician if:</strong> you don't have an outdoor GFCI outlet with a weatherproof cover where the transformer goes. Adding or upgrading an outdoor outlet is electrical work for a licensed pro.",
 "faq": [
  ["Are low-voltage path lights better than solar?", "Usually brighter and more consistent, especially in shady spots or winter, because they don't depend on a full day of sun. Solar is simpler to install but dimmer."],
  ["How deep should low-voltage landscape cable be buried?", "A shallow trench about 6 in deep along the path edge is common. Follow your kit's instructions and your local rules."],
  ["How many lights can one transformer run?", "Add up the fixture wattages and keep the total to about 80% of the transformer's rating."],
 ],
},
{
 "blog": "storage", "blog_title": "Storage & Organization",
 "handle": "how-to-choose-and-install-drywall-anchors",
 "title": "How to Choose and Install the Right Drywall Anchor",
 "summary": "Match the anchor to the weight: when to find a stud, which anchor type to use for light, medium and heavy items, and how to install it so it holds.",
 "tags": ["Beginner", "Storage & Organization", "Wall mounting"],
 "difficulty": "Beginner", "time": "15–30 minutes", "cost": "$5–$20",
 "tools": ["Stud finder", "Drill and bits", "Screwdriver", "Level", "Tape measure", "Pencil"],
 "materials": ["Drywall anchors rated for your item", "Screws (usually included)"],
 "video": "https://www.youtube.com/watch?v=LnZm1cMklMM",
 "intro": "The right anchor turns a hollow wall into a solid hanging spot. This guide helps you pick the right type for what you're hanging and install it so it stays put.",
 "safety": "<strong>Safety:</strong> wires and pipes often run straight up and down from outlets and switches, so don't drill directly above or below them. If you're unsure, check with a stud finder that detects live wires.",
 "steps": [
  step("Weigh the item and look for a stud",
   "<p>Weigh what you're hanging. For anything heavy, and always for TV mounts, screw into a wall stud: run a stud finder across the wall and mark the edges. Use anchors when the spot you need falls between studs.</p>"
   "<p><strong>Done right:</strong> you know the item's weight and whether a stud is where you need to hang it.</p>"),
  step("Choose the anchor type",
   "<p><strong>Plastic expansion anchors</strong> suit light items like small frames. <strong>Self-drilling threaded anchors</strong> handle medium loads such as shelves with light items. <strong>Toggle bolts</strong>, including <strong>snap toggle anchors</strong>, spread the load behind the drywall and are best for heavy items. Use the weight rating on the package, and stay well under it.</p>"
   "<p><strong>Done right:</strong> you've picked an anchor rated comfortably above your item's weight, and you have enough for at least two hanging points.</p>",
   fig("how-to-choose-and-install-drywall-anchors-step-2", "Diagram comparing a plastic expansion anchor for light loads, a self-drilling threaded anchor for medium loads and a toggle bolt for heavy loads, each shown in a cross-section of drywall", "Heavier loads need anchors that spread out behind the drywall.")),
  step("Mark and drill",
   "<p>Mark the spots with a level so they line up. Drill a hole with the bit size printed on the anchor package. Self-drilling anchors screw straight in without a pilot hole.</p>"
   "<p><strong>Done right:</strong> the holes are level, clean and the exact size the package calls for.</p>"),
  step("Set the anchor",
   "<p>Tap a plastic anchor in until it's flush, or screw a threaded anchor in until its head sits flat against the wall. For a toggle, fold the wings or channel, push it through the hole, and let it open behind the wall before tightening.</p>"
   "<p><strong>Done right:</strong> the anchor is flush with the wall and doesn't spin in the hole.</p>"),
  step("Attach the item and test",
   "<p>Drive the screw through your bracket into the anchor until it's snug, without over-tightening, which can crush the drywall. Pull down gently on the item before letting go.</p>"
   "<p><strong>Done right:</strong> the item hangs level and doesn't shift when you tug on it.</p>"),
 ],
 "pro": "<strong>Get help for:</strong> very heavy or valuable items such as large mirrors, wall cabinets or TVs, plaster or masonry walls, and ceilings. These often need studs, special anchors or blocking behind the wall.",
 "faq": [
  ["How much weight can a drywall anchor hold?", "It depends on the type and size. Check the rating on the package and stay well under it, since ratings are measured in ideal conditions."],
  ["Can I use drywall anchors in the ceiling?", "Only anchors rated for ceilings, and only for light items. For anything heavy, like a ceiling fan or a hanging plant, attach to a joist or approved box."],
  ["What's the strongest drywall anchor?", "Toggle-style anchors, which open up behind the drywall, generally hold the most. A screw into a stud is stronger still."],
 ],
},
{
 "blog": "maintenance", "blog_title": "Home Maintenance",
 "handle": "how-to-test-and-replace-smoke-alarms",
 "title": "How to Test and Replace Smoke Alarms",
 "summary": "Make sure your smoke alarms will wake you: where they belong, how to test them monthly, when to change batteries, and how to tell when an alarm is too old.",
 "tags": ["Beginner", "Home Maintenance", "Safety"],
 "difficulty": "Beginner", "time": "30–60 minutes", "cost": "$20–$40 per alarm",
 "tools": ["Step ladder", "Vacuum with a soft brush attachment", "Screwdriver"],
 "materials": ["Batteries listed in your alarm's manual", "New smoke alarms with a testing-lab label (if replacing)"],
 "video": "https://www.youtube.com/watch?v=zi1G291Fohc",
 "intro": "Working smoke alarms give you the time you need to get out in a fire. This guide covers placement, monthly testing, batteries and the 10-year replacement rule, in about an hour.",
 "safety": "<strong>Safety:</strong> use a stable step ladder and have someone steady it. For hardwired alarms, switch off the circuit at the breaker before you disconnect one.",
 "steps": [
  step("Check you have alarms in the right places",
   "<p>NFPA recommends a smoke alarm inside every bedroom, outside each sleeping area, and on every level of the home, including the basement. Keep alarms at least 10 ft from cooking appliances to cut down on false alarms. Interconnected alarms, which all sound when one does, are best.</p>"
   "<p><strong>Done right:</strong> you have a list of every spot that needs an alarm and which ones are missing.</p>",
   fig("how-to-test-and-replace-smoke-alarms-step-1", "Floor plan diagram showing smoke alarms in each bedroom, in the hallway outside the bedrooms, and on each level, kept at least 10 feet from the kitchen stove", "Every bedroom, outside sleeping areas, every level.")),
  step("Test every alarm",
   "<p>Press and hold the test button on each alarm until it sounds. Have someone listen from the bedrooms to make sure it would wake a sleeper with the doors closed. Test monthly.</p>"
   "<p><strong>Done right:</strong> every alarm sounds loudly when tested.</p>"),
  step("Check each alarm's age",
   "<p>Take each alarm down and look for the manufacture date on the back. Replace any alarm that is 10 years old or older, even if it still beeps when you test it.</p>"
   "<p><strong>Done right:</strong> you've written down the date of every alarm and marked the ones to replace.</p>"),
  step("Replace batteries where needed",
   "<p>For alarms with replaceable batteries, put in fresh ones from the type listed in the manual at least once a year, or right away if it chirps. Alarms with a sealed 10-year battery don't take new batteries: replace the whole alarm when it chirps or reaches its end-of-life warning.</p>"
   "<p><strong>Done right:</strong> every alarm has fresh batteries or a sealed battery that's still in date, and none of them chirp.</p>"),
  step("Clean the alarms",
   "<p>Gently vacuum the vents with a soft brush attachment to remove dust and cobwebs, following the manufacturer's cleaning instructions. Never paint over an alarm.</p>"
   "<p><strong>Done right:</strong> the vents are clear and the alarm passes the test again.</p>"),
  step("Replace old or missing alarms",
   "<p>For a battery alarm, screw the new mounting plate up and twist the alarm on. A <strong>10-year sealed battery smoke alarm</strong> saves you yearly battery changes. For a hardwired alarm, switch off the breaker, twist the old alarm off, and unplug its connector; a same-brand replacement often plugs into the existing connector or comes with an adapter. Test every new alarm.</p>"
   "<p><strong>Done right:</strong> every location on your list has a working alarm that passes the test.</p>"),
 ],
 "pro": "<strong>Call an electrician if:</strong> a hardwired alarm's wiring is damaged, there's no plug-in connector, or you want to add new hardwired or interconnected alarms where none exist.",
 "faq": [
  ["How often should I test my smoke alarms?", "At least once a month, using the test button."],
  ["How often do smoke alarms need to be replaced?", "Every 10 years from the date of manufacture printed on the back, even if they still test fine."],
  ["Why is my smoke alarm chirping?", "Usually a low battery. Replace the battery, or the whole unit if it has a sealed 10-year battery. Some alarms also chirp when they reach end of life."],
  ["When should I change smoke alarm batteries?", "At least once a year for replaceable batteries, or as soon as the alarm chirps. Many people do it when the clocks change."],
 ],
},
]
AFFILIATE.update({
 "garbage-disposal-humming-not-working": ["disposal wrench"],
 "slow-draining-bathroom-sink": ["plastic drain-cleaning tool"],
 "how-to-install-floor-transition-strips": ["3-in-1 transition molding"],
 "how-to-paint-a-room": ["angled sash brush", "roller cover"],
 "how-to-find-main-water-shut-off-valve": ["water meter key"],
 "how-to-reset-a-tripped-breaker": ["plug-in outlet tester"],
 "how-to-fix-a-door-that-sticks": ["3-inch wood screw"],
 "how-to-install-low-voltage-path-lights": ["low-voltage transformer", "path light kit"],
 "how-to-choose-and-install-drywall-anchors": ["snap toggle anchors"],
 "how-to-test-and-replace-smoke-alarms": ["10-year sealed battery smoke alarm"],
})

# Batch 4 (5 more guides per category), one file per sub-batch
from guides_b4a import GUIDES_B4A, AFFILIATE_B4A  # noqa: E402
GUIDES += GUIDES_B4A
AFFILIATE.update(AFFILIATE_B4A)
from guides_b4b import GUIDES_B4B, AFFILIATE_B4B  # noqa: E402
GUIDES += GUIDES_B4B
AFFILIATE.update(AFFILIATE_B4B)
from guides_b4c import GUIDES_B4C, AFFILIATE_B4C  # noqa: E402
GUIDES += GUIDES_B4C
AFFILIATE.update(AFFILIATE_B4C)
from guides_b4d import GUIDES_B4D, AFFILIATE_B4D  # noqa: E402
GUIDES += GUIDES_B4D
AFFILIATE.update(AFFILIATE_B4D)
from guides_b4e import GUIDES_B4E, AFFILIATE_B4E  # noqa: E402
GUIDES += GUIDES_B4E
AFFILIATE.update(AFFILIATE_B4E)
from guides_b5 import GUIDES_B5, AFFILIATE_B5  # noqa: E402
GUIDES += GUIDES_B5
AFFILIATE.update(AFFILIATE_B5)
from guides_b6 import GUIDES_B6, AFFILIATE_B6  # noqa: E402
GUIDES += GUIDES_B6
AFFILIATE.update(AFFILIATE_B6)
from guides_b7 import GUIDES_B7, AFFILIATE_B7  # noqa: E402
GUIDES += GUIDES_B7
AFFILIATE.update(AFFILIATE_B7)

from guides_b8 import GUIDES_B8, AFFILIATE_B8  # noqa: E402
GUIDES += GUIDES_B8
AFFILIATE.update(AFFILIATE_B8)

from guides_b9 import GUIDES_B9, AFFILIATE_B9  # noqa: E402
GUIDES += GUIDES_B9
AFFILIATE.update(AFFILIATE_B9)

from guides_b10 import GUIDES_B10, AFFILIATE_B10  # noqa: E402
GUIDES += GUIDES_B10
AFFILIATE.update(AFFILIATE_B10)

from guides_b11 import GUIDES_B11, AFFILIATE_B11  # noqa: E402
GUIDES += GUIDES_B11
AFFILIATE.update(AFFILIATE_B11)

from guides_b12 import GUIDES_B12, AFFILIATE_B12  # noqa: E402
GUIDES += GUIDES_B12
AFFILIATE.update(AFFILIATE_B12)
