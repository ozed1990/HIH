"""Shorts for new guides (v2 design). Every claim comes from the guide at `path`.
Render: python3 videos4.py render [slug]   Stills: python3 videos4.py stills [slug]   Metadata: python3 videos4.py meta"""
import json
import os
import sys

from hih_icons3 import icon
from hih_video2 import render, still
from videos3 import hook, step, tip, cta, meta

VIDEOS = [
    dict(slug="hih28_faucet_no_shutoff", path="/blogs/plumbing/winterize-outdoor-faucet-without-shut-off-valve",
         yt_title="Outdoor Faucet With No Shut-Off Valve? Protect It Before a Freeze",
         keywords=["winterize outdoor faucet without shut off valve", "outdoor faucet no shut off", "frost free faucet", "faucet cover"],
         summary="No indoor shut-off for your outdoor faucet? Remove the hose, check if it's frost-free, add an insulated cover and pipe insulation, and drain the line from the main before hard freezes.",
         hashtags="#winterprep #plumbingtips",
         scenes=[hook("freeze", "NO SHUT-OFF VALVE?", "Save your outdoor faucet"),
                 step(1, "hose", "Take the hose off", "A hose left on traps water, even on a frost-free faucet."),
                 step(2, "cover", "Cover it tight", "An insulated cover helps in short, mild freezes."),
                 step(3, "pipe_insul", "Insulate inside", "Foam on the pipe in the cold basement or crawl space."),
                 step(4, "valve", "Drain from the main", "Below about 20°F: main off, open the faucet, keep it off."),
                 tip("hairdryer", "Never use a flame", "Thaw a frozen faucet with a hair dryer, never a torch."),
                 cta()]),
    dict(slug="hih30_softener_not_regen", path="/blogs/maintenance/water-softener-not-regenerating",
         yt_title="Water Softener Not Regenerating? Check These 5 Things",
         keywords=["water softener not regenerating", "water softener won't regenerate", "manual regeneration", "salt bridge", "softener injector"],
         summary="Water softener not regenerating? Run a manual regeneration and listen for the motor, reset the clock after a power outage, break up a salt bridge, clean the injector screen and check the drain line.",
         hashtags="#watersoftener #homemaintenance",
         scenes=[hook("brine", "NOT REGENERATING?", "Check your water softener"),
                 step(1, "brine", "Run a manual regen", "Listen for the motor and watch the brine level drop."),
                 step(2, "power_off", "Reset the clock", "A power outage can reset it to the wrong hour."),
                 step(3, "salt_bridge", "Break the salt bridge", "Push a broom handle down through the salt."),
                 step(4, "injector", "Clean the injector", "Brine never drops? Rinse the injector screen."),
                 tip("drain", "Check the drain line", "No kinks, no ice, no clog at the end.", label="ALSO"),
                 cta()]),
    dict(slug="hih31_valve_open_closed", path="/blogs/plumbing/is-water-valve-open-or-closed",
         yt_title="Is Your Water Valve Open or Closed? How to Tell in Seconds",
         keywords=["is water valve open or closed", "water valve open or closed", "ball valve open position", "gate valve", "shut off valve"],
         summary="A ball valve is open when the lever runs along the pipe and closed when it crosses it. Gate and stop valves look the same either way: turn gently clockwise to close, then confirm at a faucet.",
         hashtags="#plumbingtips #homeowner",
         scenes=[hook("ball_valve", "OPEN OR CLOSED?", "Read any water valve"),
                 step(1, "ball_valve", "Lever along the pipe", "Ball valve: in line = open, across = closed."),
                 step(2, "gate_turn", "Wheel handle? Turn it", "Gate valves look the same open or closed."),
                 step(3, "valve", "Clockwise closes", "Turn gently until it stops."),
                 step(4, "faucet_drip", "Test at a faucet", "A short burst, then nothing = closed."),
                 tip("stop", "Never force it", "Turn a stuck valve gently or call a plumber."),
                 cta()]),
]

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "meta"
    want = set(sys.argv[2:])
    if cmd == "render":
        for v in VIDEOS:
            if not want or v["slug"] in want:
                print(render(v["slug"], v["scenes"], icon, "out4"))
    elif cmd == "stills":
        from PIL import Image
        os.makedirs("/tmp/st4", exist_ok=True)
        for v in VIDEOS:
            steps = [s for s in v["scenes"] if s["kind"] == "step"]
            ims = []
            for i, sc in enumerate(v["scenes"]):
                pr = (steps.index(sc), len(steps)) if sc in steps else None
                p = f"/tmp/st4/{v['slug']}_{i}.png"
                still(sc, icon, 0.0 if sc["kind"] == "hook" else 2.0, p, pr)
                ims.append(Image.open(p).resize((360, 640)))
            sheet = Image.new("RGB", (len(ims) * 370, 640), "white")
            for i, im in enumerate(ims):
                sheet.paste(im, (i * 370, 0))
            sheet.save(f"/tmp/st4/{v['slug']}_sheet.jpg", quality=85)
        print("ok")
    else:
        os.makedirs("out4", exist_ok=True)
        for v in VIDEOS:
            assert len(v["yt_title"]) <= 100 and sum(s["dur"] for s in v["scenes"]) <= 24, v["slug"]
        json.dump([meta(v) for v in VIDEOS], open("out4/metadata.json", "w"), indent=2, ensure_ascii=False)
        print("ok", len(VIDEOS))
