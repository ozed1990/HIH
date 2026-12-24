"""Build SEO/GEO/AEO metadata and the publish schedule for the new YouTube channel
(@thehomeimprovementhub101, UCqWTDJhqWwhEL703Noc15Sw).

Input:  pairs.json (new draft id -> old video title/type/views/tags), ../content/answers.py (quick answers).
Output: plan.json, one entry per draft, in publish order, with title, description, tags, publishAt (UTC).

Schedule: 3 videos a day (1 long + 2 Shorts while long videos last, then 3 Shorts),
best performers first. Slots in US Eastern time: 9:00 Short, 12:00 long, 18:00 Short
(EST = UTC-5 until March 8, 2027).
"""
import datetime as dt
import json
import re
import sys

sys.path.insert(0, "../content")
from answers import ANSWERS  # noqa: E402

SITE = "https://homeimprovementhub101.com/blogs"
BLOG = json.load(open("blogs.json"))  # handle -> blog handle

# keyword (in lowercase title) -> guide handle, first match wins
RULES = [
    ("no shut-off valve", "winterize-outdoor-faucet-without-shut-off-valve"),
    ("winterize", "how-to-winterize-outdoor-faucets"),
    ("tank water level", "how-to-fix-a-running-toilet"),
    ("running", "how-to-fix-a-running-toilet"),
    ("fill valve", "how-to-replace-a-toilet-fill-valve"),
    ("without a plunger", "unclog-a-toilet-without-a-plunger"),
    ("p-trap", "how-to-replace-a-p-trap"),
    ("kitchen sink", "how-to-unclog-a-kitchen-sink"),
    ("kitchen faucet", "how-to-replace-a-kitchen-faucet"),
    ("faucet", "how-to-fix-a-leaky-faucet"),
    ("showerhead", "how-to-replace-a-showerhead"),
    ("shower arm", "how-to-replace-a-showerhead"),
    ("4 easy diy plumbing", "how-to-fix-a-running-toilet"),
    ("not using salt", "water-softener-not-using-salt"),
    ("not regenerating", "water-softener-not-regenerating"),
    ("softener", "water-softener-maintenance"),
    ("open or closed", "is-water-valve-open-or-closed"),
    ("shut-off valve", "how-to-find-main-water-shut-off-valve"),
    ("pipes from freezing", "how-to-keep-pipes-from-freezing"),
    ("water heater", "how-to-flush-a-water-heater"),
    ("undercut", "how-to-undercut-a-door-jamb"),
    ("trim", "how-to-install-quarter-round"),
    ("vinyl plank", "how-to-install-vinyl-plank-flooring"),
    ("drywall anchor", "how-to-choose-and-install-drywall-anchors"),
    ("stud", "how-to-choose-and-install-drywall-anchors"),
    ("shelf on drywall", "how-to-choose-and-install-drywall-anchors"),
    ("drill into a wall", "how-to-choose-and-install-drywall-anchors"),
    ("drywall", "how-to-patch-a-hole-in-drywall"),
    ("paint sheen", "paint-sheen-guide"),
    ("painting mistakes", "how-to-paint-a-room"),
    ("breaker", "how-to-reset-a-tripped-breaker"),
    ("light switch", "how-to-replace-a-light-switch"),
    ("gfci", "gfci-outlet-wont-reset"),
    ("weatherstrip", "how-to-weatherstrip-a-door"),
    ("door sweep", "how-to-install-a-door-sweep"),
    ("caulk exterior windows", "how-to-caulk-exterior-windows"),
    ("replacement windows", "are-replacement-windows-worth-it"),
    ("refrigerator coils", "how-to-clean-refrigerator-coils"),
    ("gutters", "how-to-clean-gutters"),
    ("dryer vent", "how-to-clean-a-dryer-vent"),
    ("hvac air filter", "how-to-change-hvac-air-filter"),
    ("garbage disposal", "garbage-disposal-humming-not-working"),
    ("before winter", "fall-home-maintenance-checklist"),
    ("roof", "signs-your-roof-needs-replacement"),
]

CATEGORY_TAGS = {
    "plumbing": ["plumbing", "diy plumbing"], "bathroom": ["bathroom", "bathroom repair"],
    "kitchen": ["kitchen", "kitchen repair"], "flooring": ["flooring", "flooring diy"],
    "painting-walls": ["drywall", "painting"], "electrical": ["electrical", "diy electrical"],
    "doors-windows": ["doors and windows", "weatherproofing"], "maintenance": ["home maintenance"],
    "storage": ["wall mounting", "storage"], "outdoor-garden": ["outdoor"],
}
HASHTAG = {"plumbing": "#plumbing", "bathroom": "#bathroom", "kitchen": "#kitchen", "flooring": "#flooring",
           "painting-walls": "#drywall", "electrical": "#electrical", "doors-windows": "#weatherproofing",
           "maintenance": "#homemaintenance", "storage": "#diyhome", "outdoor-garden": "#outdoor"}
SAFETY = {"electrical": "Safety: turn off the breaker and confirm with a non-contact voltage tester before touching wires. "
                        "If you are unsure, hire a licensed electrician.",
          "plumbing": "Shut off the water supply before you start, and keep a bucket and towel under the work area."}


def handle_for(title):
    t = title.lower()
    for k, h in RULES:
        if k in t:
            return h
    raise SystemExit(f"no guide for: {title}")


def clean_title(title, is_short):
    t = title.replace(" #shorts", "").strip()
    if is_short and len(t) + 8 <= 100:
        t += " #shorts"
    return t[:100]


def description(p, handle, blog):
    url = f"{SITE}/{blog}/{handle}"
    answer = ANSWERS[handle]
    base = p["title"].replace(" #shorts", "")
    lines = [
        answer,  # AEO/GEO: a self-contained answer in the first lines
        "",
        f"📖 Full step-by-step guide with tools, materials, safety notes and FAQ: {url}",
        "",
        f"In this video: {base}.",
    ]
    if blog in SAFETY:
        lines += ["", SAFETY[blog]]
    lines += [
        "",
        "Home Improvement Hub shows U.S. homeowners how to fix, maintain and upgrade their homes, "
        "one simple project at a time. Subscribe for weekly DIY repairs and home maintenance tips.",
        "",
        f"#homeimprovement #diy {HASHTAG[blog]}",
    ]
    return "\n".join(lines)[:5000]


STOP = {"how", "to", "a", "the", "and", "your", "in", "it", "of", "for", "you", "do", "is", "or", "with", "this", "at", "on", "be", "not", "an"}


def tags_for(p, blog, handle):
    title = re.sub(r"#shorts|[^a-z0-9 -]", "", p["title"].lower()).strip()
    words = {w for w in re.split(r"[ -]", title) if w not in STOP and len(w) > 2}
    guide = handle.replace("-", " ")
    own = [t for t in p["tags"] if len(t) <= 30 and words & set(re.split(r"[ -]", t.lower()))]
    base = [re.sub(r"\s+", " ", title)[:60], guide] + own
    extra = ["home improvement", "diy home repair", "home improvement hub"] + CATEGORY_TAGS[blog]
    out, total = [], 0
    for t in base + extra:
        if t.lower() not in {x.lower() for x in out} and total + len(t) + 1 <= 480:
            out.append(t)
            total += len(t) + 1
    return out


pairs = json.load(open("pairs.json"))
longs = sorted([p for p in pairs if p["type"] == "long"], key=lambda p: -p["views"])
shorts = sorted([p for p in pairs if p["type"] == "short"], key=lambda p: -p["views"])

start = dt.date.fromisoformat(sys.argv[1]) if len(sys.argv) > 1 else dt.date(2026, 12, 25)
SLOTS = [(14, 0, "short"), (17, 0, "long"), (23, 0, "short")]  # UTC = 9:00, 12:00, 18:00 EST
plan, day = [], 0
while longs or shorts:
    d = start + dt.timedelta(days=day)
    for h, m, kind in SLOTS:
        src = longs if (kind == "long" and longs) else shorts if shorts else longs
        if not src:
            continue
        p = src.pop(0)
        handle = handle_for(p["title"])
        blog = BLOG[handle]
        is_short = p["type"] == "short"
        plan.append({
            "videoId": p["new"], "oldId": p["old"], "type": p["type"], "guide": handle,
            "title": clean_title(p["title"], is_short),
            "description": description(p, handle, blog),
            "tags": tags_for(p, blog, handle),
            "publishAt": dt.datetime(d.year, d.month, d.day, h, m).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "status": "pending",
        })
    day += 1

json.dump(plan, open("plan.json", "w"), indent=1, ensure_ascii=False)
print(len(plan), "videos,", plan[0]["publishAt"], "to", plan[-1]["publishAt"])
