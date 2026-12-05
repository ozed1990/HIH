"""HIH long-form: Why your toilet keeps running (cutaway tank, ~3.6 min). Reuses toilet_sample drawing."""
import math, subprocess, sys
import cairo
import toilet_sample as ts
from toilet_sample import (W, H, FPS, NAVY, NAVY2, CREAM, PAPER, AMBER, BODY, RED, GREEN, WATER,
                           WATER_D, INTERIOR, PORC, TX, TY, TW, TH, FULL, EMPTY, HOLE, HINGE, PIVOT,
                           ARM_LEN, ATTACH, clamp, ease, back, prog, rrect, text, text_w, pop, label,
                           check, brand)

DUR = 216.9
DYE = (0.42, 0.36, 0.78)
HIGH = TY + 104          # level at the top of the overflow tube
ONE_IN = TY + 150        # correct level (~1 in below the overflow)

# section starts (from the voice-over)
S = dict(hook=0.0, tank=22.4, dye=65.0, level=87.7, chain=107.9, flap=122.3, fill=172.6, pro=190.2, out=204.1)


def win(t, a, b, c, d):
    """0 -> 1 between a,b; 1 -> 0 between c,d."""
    return prog(t, a, b) * (1 - prog(t, c, d))


def mix(a, b, k):
    return tuple(a[i] * (1 - k) + b[i] * k for i in range(3))


# ---------------------------------------------------------------- state over time
def state(t):
    s = {}
    # flushes: (handle down, flapper closes)
    f = 0.0
    for a, b in [(44.0, 48.6), (140.0, 143.8), (214.5, 230.0)]:
        f = max(f, prog(t, a, a + 0.7) * (1 - prog(t, b, b + 0.6)))
    s["flush"] = f
    # level
    lvl = FULL
    lvl += (EMPTY - FULL) * prog(t, 44.6, 47.8)      # tank demo flush
    lvl -= (EMPTY - FULL) * prog(t, 49.4, 55.6)
    lvl += 46 * win(t, 75.0, 79.0, 83.0, 85.0)       # dye leak dip
    lvl -= (FULL - HIGH) * win(t, 88.0, 90.0, 99.0, 101.5)   # too high, then adjusted
    lvl += 46 * win(t, 125.0, 129.0, 136.0, 138.0)  # worn flapper leak dip
    lvl += (EMPTY - FULL) * prog(t, 140.6, 143.6)    # drain for flapper swap
    lvl -= (EMPTY - FULL) * prog(t, 157.0, 163.0)    # refill after swap
    lvl -= (FULL - HIGH) * win(t, 174.0, 175.5, 184.0, 185.5)  # bad fill valve overfills
    s["level"] = lvl
    s["spray"] = (49.4 < t < 55.8) or (76.0 < t < 84.4) or (89.0 < t < 99.0) or (126.0 < t < 137.0) \
        or (157.0 < t < 163.2) or (173.5 < t < 184.0)
    s["drain"] = win(t, 44.6, 45.0, 48.0, 48.6) + win(t, 140.6, 141.0, 143.4, 144.0)
    s["spill"] = win(t, 89.6, 90.4, 98.8, 99.6) + win(t, 175.2, 176.0, 183.6, 184.4)
    s["dye"] = win(t, 67.6, 70.0, 85.0, 86.2)
    s["dyeleak"] = win(t, 73.0, 74.0, 84.6, 85.2)
    s["warp"] = prog(t, 124.0, 125.0) * (1 - prog(t, 149.6, 150.2))
    s["leak"] = win(t, 125.4, 126.2, 137.0, 137.8)
    s["swap"] = prog(t, 149.4, 150.4) if t < 165 else 1.0
    s["new"] = prog(t, 150.2, 151.0) if t < 165 else 1.0
    if t > 164.9:
        s["swap"] = s["new"] = 0.0
        s["warp"] = 0.0
    s["xray"] = prog(t, 22.8, 25.4)
    # chain: tight (0 sag) during chain section, slack fixed at ~113
    tight = win(t, 109.0, 110.4, 113.4, 114.8)
    s["sag"] = 40 * (1 - tight)
    s["held"] = tight
    s["fvglow"] = win(t, 176.5, 177.2, 186.8, 187.6)
    s["fvnew"] = prog(t, 181.2, 182.2)
    s["dim"] = win(t, 190.4, 191.4, 203.4, 204.6)
    # camera windows: (a, b, c, d, focus_x, focus_y, scale)
    cams = [
        (108.0, 109.2, 119.6, 120.8, TX + 330, TY + 300, 1.9, 900),
        (122.4, 123.8, 155.8, 157.2, HINGE[0] - 70, HINGE[1] - 40, 2.5, 900),
        (172.8, 174.2, 187.2, 188.6, TX + 200, TY + 330, 1.25, 860),
    ]
    z, fx, fy, sc, scx = 0.0, W / 2, H / 2, 1.0, 900
    for a, b, c_, d, x, y, k, cx in cams:
        w = win(t, a, b, c_, d)
        if w > z:
            z, fx, fy, sc, scx = w, x, y, k, cx
    s["zoom"], s["focus"], s["zscale"], s["scx"] = z, (fx, fy), sc, scx
    return s


# ---------------------------------------------------------------- patched parts
def flapper_angle(st):
    ang = math.radians(72) * st["flush"]
    ang += math.radians(4.5) * st["warp"] * (1 - st["swap"])
    ang += math.radians(6) * st.get("held", 0)
    return ang


ts.flapper_angle = flapper_angle


def water_col(st):
    k = st["dye"]
    return mix(WATER, DYE, k * 0.85), mix(WATER_D, DYE, k)


def draw_interior(c, t, st):
    lvl = st["level"]
    wc, wd = water_col(st)
    c.set_source_rgb(*INTERIOR)
    c.rectangle(TX, TY, TW, TH)
    c.fill()
    c.move_to(TX, TY + TH)
    for i in range(0, TW + 1, 16):
        c.line_to(TX + i, lvl + 4 * math.sin(i / 52 + t * 2.4))
    c.line_to(TX + TW, TY + TH)
    c.close_path()
    g = cairo.LinearGradient(0, lvl, 0, TY + TH)
    g.add_color_stop_rgba(0, *wc, 0.95)
    g.add_color_stop_rgba(1, *wd, 0.95)
    c.set_source(g)
    c.fill()
    c.set_source_rgba(1, 1, 1, 0.55)
    c.set_line_width(4)
    for i in range(0, TW + 1, 16):
        y = lvl + 4 * math.sin(i / 52 + t * 2.4)
        c.line_to(TX + i, y) if i else c.move_to(TX + i, y)
    c.stroke()
    # dye drops falling in
    if 67.0 < t < 71.0:
        for k in range(5):
            ph = (t - 67.0 - k * 0.45)
            if 0 < ph < 1.2:
                y = TY - 40 + ph * (lvl - TY + 40) / 1.2
                c.set_source_rgb(*DYE)
                c.arc(TX + 260 + k * 34, y, 9, 0, 2 * math.pi)
                c.fill()


def draw_seat_and_drain(c, t, st):
    x0, x1 = HOLE
    c.set_source_rgb(*INTERIOR)
    c.rectangle(x0 + 6, TY + TH, x1 - x0 - 12, H - TY - TH)
    c.fill()
    a = clamp(st["drain"])
    if a > 0:
        c.set_source_rgba(*WATER_D, 0.95 * a)
        c.rectangle(x0 + 6, TY + TH - 6, x1 - x0 - 12, H)
        c.fill()
        c.set_source_rgba(1, 1, 1, 0.5 * a)
        c.set_line_width(5)
        for k in range(5):
            y = TY + TH + ((t * 260 + k * 60) % 300)
            c.move_to(x0 + 30 + k * 14, y)
            c.line_to(x0 + 30 + k * 14, y + 36)
            c.stroke()
        c.set_source_rgba(1, 1, 1, 0.45 * a)
        c.set_line_width(4)
        for k in range(3):
            c.arc((x0 + x1) / 2, TY + TH - 30, 30 + k * 22, t * 5 + k, t * 5 + k + 2.2)
            c.stroke()
    lk = max(st["leak"], st["dyeleak"])
    if lk > 0:
        col = DYE if st["dyeleak"] > st["leak"] else WATER_D
        c.set_source_rgba(*col, 0.95 * lk)
        c.set_line_width(5)
        c.move_to(x0 + 10, TY + TH - 6)
        for k in range(0, 200, 8):
            c.line_to(x0 + 14 + 3 * math.sin(k / 9 + t * 8), TY + TH - 6 + k)
        c.stroke()
        for k in range(4):
            y = TY + TH + 200 + ((t * 150 + k * 40) % 160)
            c.arc(x0 + 15, y, 5, 0, 2 * math.pi)
            c.fill()
    c.set_source_rgb(*NAVY)
    c.set_line_width(6)
    for x in (x0 + 6, x1 - 6):
        c.move_to(x, TY + TH + 8)
        c.line_to(x, H)
        c.stroke()
    c.set_source_rgb(*NAVY2)
    c.rectangle(x0 - 10, TY + TH - 8, 22, 14)
    c.rectangle(x1 - 12, TY + TH - 8, 22, 14)
    c.fill()


def draw_overflow_spill(c, t, st):
    a = clamp(st["spill"])
    if a <= 0:
        return
    x0 = TX + 470
    _, wd = water_col(st)
    c.set_source_rgba(*wd, 0.9 * a)
    c.rectangle(x0 + 7, TY + 112, 20, TH - 118)
    c.fill()
    c.set_source_rgba(1, 1, 1, 0.6 * a)
    c.set_line_width(3)
    for k in range(4):
        y = TY + 120 + ((t * 300 + k * 90) % (TH - 140))
        c.move_to(x0 + 17, y)
        c.line_to(x0 + 17, y + 30)
        c.stroke()
    # continues down the drain
    c.set_source_rgba(*wd, 0.8 * a)
    c.set_line_width(5)
    c.move_to(HOLE[1] - 20, TY + TH)
    c.line_to(HOLE[1] - 20, H)
    c.stroke()


def draw_fill_valve(c, t, st):
    ftop = ts.draw_fill_valve(c, t, st)
    x0 = TX + 70
    g = st["fvglow"]
    if g > 0:
        c.set_source_rgba(*RED, 0.9 * g * (1 - st["fvnew"]))
        c.set_line_width(5)
        c.set_dash([14, 9], t * 30)
        rrect(c, x0 - 34, TY + 62, 98, TH - 50, 20)
        c.stroke()
        c.set_dash([])
        n = st["fvnew"]
        if n > 0:
            c.set_source_rgba(*GREEN, 0.9 * n)
            c.set_line_width(6)
            rrect(c, x0 - 34, TY + 62, 98, TH - 50, 20)
            c.stroke()
    return ftop


def draw_chain_arm(c, t, st):
    f = st["flush"]
    arm_a = -math.radians(10) * f - math.radians(3) * st["held"]
    ex = PIVOT[0] + ARM_LEN * math.cos(arm_a)
    ey = PIVOT[1] + ARM_LEN * math.sin(arm_a)
    ax, ay = ts.attach_point(st)
    if st["swap"] > 0 and st["new"] < 1:
        ax, ay = HINGE[0] - ATTACH, HINGE[1] - 11
    sag = st["sag"] * (1 - f)
    c.set_line_width(3)
    for i in range(41):
        u = i / 40
        x = ex + (ax - ex) * u + sag * math.sin(math.pi * u)
        y = ey + (ay - ey) * u
        col = RED if st["held"] > 0.5 else BODY
        c.set_source_rgb(*col)
        c.save()
        c.translate(x, y)
        c.scale(1, 1.6)
        c.arc(0, 0, 4.2, 0, 2 * math.pi)
        c.restore()
        c.stroke()
    c.set_source_rgb(*NAVY2)
    c.set_line_width(12)
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(*PIVOT)
    c.line_to(ex, ey)
    c.stroke()
    c.set_line_cap(cairo.LINE_CAP_BUTT)
    return (ex, ey), (ax, ay)


# ---------------------------------------------------------------- overlays
def chip(c, t, t0, x, y, big, small, bg=NAVY, fg=CREAM, accent=AMBER, t1=999):
    a = pop(t, t0) * (1 - prog(t, t1, t1 + 0.3))
    if a <= 0.001:
        return
    al = clamp(a)
    wb = text_w(c, big, "black", 60)
    ws = text_w(c, small, "semi", 28)
    w = max(wb, ws) + 64
    hgt = 146
    c.save()
    c.translate(x, y + hgt / 2)
    c.scale(a, a)
    rrect(c, 0, -hgt / 2, w, hgt, 26)
    c.set_source_rgba(*bg, al)
    c.fill()
    text(c, big, 32, -4, "black", 60, accent, al)
    text(c, small, 32, 42, "semi", 28, fg, al)
    c.restore()


def step(c, t, t0, t1, x, y, n, s):
    a = pop(t, t0) * (1 - prog(t, t1, t1 + 0.3))
    if a <= 0.001:
        return
    al = clamp(a)
    w = text_w(c, s, "xbold", 40) + 130
    c.save()
    c.translate(x, y)
    c.scale(a, a)
    rrect(c, 0, 0, w, 84, 42)
    c.set_source_rgba(1, 1, 1, al)
    c.fill_preserve()
    c.set_source_rgba(*NAVY, al)
    c.set_line_width(3)
    c.stroke()
    c.set_source_rgba(*AMBER, al)
    c.arc(42, 42, 28, 0, 2 * math.pi)
    c.fill()
    text(c, str(n), 42, 56, "black", 36, NAVY, al, align="center")
    text(c, s, 90, 56, "xbold", 40, NAVY, al)
    c.restore()


SCENES = [
    (S["hook"], "TOILET KEEPS RUNNING?", "Here's why, and the fix"),
    (S["tank"], "INSIDE THE TANK", "How a toilet tank works"),
    (S["dye"], "TEST 1 · DYE TEST", "Is the flapper leaking?"),
    (S["level"], "CAUSE 1 · WATER LEVEL", "Too high = overflow"),
    (S["chain"], "CAUSE 2 · THE CHAIN", "Too tight holds it open"),
    (S["flap"], "CAUSE 3 · WORN FLAPPER", "The #1 reason"),
    (S["fill"], "CAUSE 4 · FILL VALVE", "Still hissing?"),
    (S["pro"], "WHEN TO STOP", "Call a plumber if…"),
    (S["out"], "FIXED", "Quiet tank, lower bill"),
]


def headline(c, t):
    idx = max(i for i, s in enumerate(SCENES) if s[0] <= t)
    t0, kick, head = SCENES[idx]
    a = clamp((t - t0) / 0.35)
    off = 24 * (1 - ease(a))
    size = 62
    w = max(text_w(c, head, "xbold", size), text_w(c, kick, "semi", 26), 26 * len(SCENES)) + 80
    rrect(c, 60, 52, w, 168, 28)
    c.set_source_rgba(*CREAM, 0.96)
    c.fill()
    text(c, kick, 100, 108 + off, "semi", 26, AMBER, a)
    text(c, head, 100, 178 + off, "xbold", size, NAVY, a)
    for i in range(len(SCENES)):
        c.set_source_rgba(*(AMBER if i == idx else NAVY), 1 if i == idx else 0.18)
        c.arc(100 + i * 26, 252, 7, 0, 2 * math.pi)
        c.fill()


def footer(c, t, t0):
    a = pop(t, t0)
    if a <= 0:
        return
    s1 = "Full step-by-step guide"
    s2 = "homeimprovementhub101.com"
    w = max(text_w(c, s1, "semi", 28), text_w(c, s2, "xbold", 40)) + 70
    c.save()
    c.translate(1130 + w / 2, 900)
    c.scale(a, a)
    rrect(c, -w / 2, -62, w, 124, 30)
    c.set_source_rgb(*AMBER)
    c.fill()
    text(c, s1, -w / 2 + 35, -12, "semi", 28, NAVY)
    text(c, s2, -w / 2 + 35, 36, "xbold", 40, NAVY)
    c.restore()


def ruler(c, t, a):
    """Water-level marker next to the overflow tube."""
    if a <= 0.001:
        return
    x = TX + TW - 60
    c.set_source_rgba(*GREEN, a)
    c.set_line_width(4)
    c.set_dash([10, 8])
    c.move_to(TX + 10, ONE_IN)
    c.line_to(TX + TW - 10, ONE_IN)
    c.stroke()
    c.set_dash([])
    c.set_source_rgba(*NAVY, a)
    c.set_line_width(3)
    for y in (HIGH, ONE_IN):
        c.move_to(x - 12, y)
        c.line_to(x + 12, y)
        c.stroke()
    c.move_to(x, HIGH)
    c.line_to(x, ONE_IN)
    c.stroke()
    text(c, "1 in", x - 18, (HIGH + ONE_IN) / 2 + 12, "xbold", 30, NAVY, a, align="right")


# ---------------------------------------------------------------- frame
def frame(c, t):
    st = state(t)
    c.set_source_rgb(*CREAM)
    c.paint()
    c.set_source_rgb(*PAPER)
    c.arc(TX + TW / 2, TY + TH / 2 + 30, 560, 0, 2 * math.pi)
    c.fill()

    z = st["zoom"]
    k = st["zscale"]
    s = 1 + (k - 1) * z
    fx = W / 2 + (st["focus"][0] - W / 2) * z
    fy = H / 2 + (st["focus"][1] - H / 2) * z
    sx = W / 2 + (st["scx"] - W / 2) * z
    sy = H / 2 + (620 - H / 2) * z
    push = 1 + 0.03 * prog(t, 0, 20)
    push = push if t < 22.4 else 1 + 0.03 * (1 - prog(t, 22.4, 23.4))
    c.save()
    c.translate(sx, sy)
    c.scale(s * push, s * push)
    c.translate(-fx, -fy)

    draw_interior(c, t, st)
    ts.draw_overflow(c)
    draw_overflow_spill(c, t, st)
    ftop = draw_fill_valve(c, t, st)
    draw_seat_and_drain(c, t, st)
    ts.draw_flapper(c, t, st)
    arm_end, att = draw_chain_arm(c, t, st)
    ts.draw_walls(c, t, st)

    # hook: running sound waves
    if t < 22.6:
        a = prog(t, 0.3, 0.8) * (1 - prog(t, 22.0, 22.6))
        for kk in range(3):
            ph = (t * 1.2 + kk / 3) % 1
            c.set_source_rgba(*WATER_D, a * (1 - ph))
            c.set_line_width(6)
            c.arc(TX + TW + 20, TY + 120, 40 + 90 * ph, -1.0, 1.0)
            c.stroke()
        text(c, "sssss…", TX + TW + 150, TY + 135, "xbold", 48, WATER_D, a)

    # tank tour labels
    label(c, t, 26.2, 61.6, "Fill valve", (TX + 66, TY + 300), (300, 430), side="left")
    label(c, t, 30.0, 61.6, "Float", (TX + 54, ftop + 33), (300, 600), side="left")
    label(c, t, 33.6, 61.6, "Overflow tube", (TX + 487, TY + 160), (1130, 360))
    label(c, t, 37.2, 61.6, "Flapper", (att[0] - 20, att[1] + 6), (1130, 760))
    label(c, t, 40.4, 61.6, "Chain", ((arm_end[0] + att[0]) / 2 + 20, (arm_end[1] + att[1]) / 2), (1130, 560))
    if 56.4 < t < 62.0:
        check(c, t, 56.4, TX + 85, TY + 40, 34)

    # dye section
    if 73.6 < t < 85.2:
        label(c, t, 74.2, 84.8, "Color leaks through", (HOLE[0] + 14, TY + TH + 140), (1130, 830))

    # level section
    ruler(c, t, win(t, 96.0, 96.8, 105.0, 105.8))
    if 89.0 < t < 99.6:
        a = pop(t, 89.6) * (1 - prog(t, 99.0, 99.6))
        c.set_source_rgba(*RED, clamp(a))
        c.set_line_width(5)
        c.set_dash([14, 9], t * 30)
        c.arc(TX + 487, TY + 112, 60 * a, 0, 2 * math.pi)
        c.stroke()
        c.set_dash([])
    if 98.0 < t < 105.8:
        # adjust screw arrow on fill valve cap
        a = pop(t, 98.0) * (1 - prog(t, 105.0, 105.6))
        cx, cy = TX + 85, TY + 89
        c.set_source_rgba(*AMBER, clamp(a))
        c.set_line_width(6)
        c.arc(cx, cy, 52, -math.pi * 0.9 + t * 3, -math.pi * 0.2 + t * 3)
        c.stroke()

    # flapper zoom ring
    if z > 0.01 and 122.0 < t < 157.0:
        a = pop(t, 125.0) * (1 - prog(t, 137.0, 137.5))
        if a > 0:
            c.set_source_rgba(*RED, clamp(a))
            c.set_line_width(5)
            c.set_dash([14, 9], t * 30)
            c.arc(HINGE[0] - 72, HINGE[1] + 2, 95 * a, 0, 2 * math.pi)
            c.stroke()
            c.set_dash([])
    if 151.2 < t < 157.0:
        check(c, t, 151.2, HINGE[0] - 72, HINGE[1] - 90, 36)
    if 167.2 < t < 172.0:
        check(c, t, 167.2, TX + TW - 90, TY + 60, 40)
    if 185.0 < t < 189.0:
        check(c, t, 185.0, TX + 85, TY + 40, 34)
    c.restore()

    # dim for "call a plumber"
    if st["dim"] > 0:
        c.set_source_rgba(*CREAM, 0.72 * st["dim"])
        c.paint()

    # ---- screen-space chips per section
    R = 1190
    chip(c, t, 3.0, R, 330, "Up to 200 gal", "of water wasted a day", t1=21.6)
    chip(c, t, 11.0, R, 510, "Usually ~$5–$25", "and a 15-minute fix", bg=PAPER, fg=NAVY, accent=NAVY, t1=21.6)

    chip(c, t, 44.2, R, 880, "1 · Flush", "chain lifts the flapper", t1=61.6) if t < 49.4 else None
    chip(c, t, 49.4, R, 880, "2 · Refill", "float shuts the valve off", t1=61.6)

    chip(c, t, 66.4, R, 300, "Few drops", "of food coloring in the tank", t1=84.8)
    chip(c, t, 71.4, R, 480, "Wait 15–30 min", "don't flush", bg=PAPER, fg=NAVY, accent=NAVY, t1=84.8)
    chip(c, t, 79.0, R, 620, "Color in bowl?", "the flapper is leaking", bg=RED, accent=CREAM, t1=84.8) if t < 84.8 else None

    chip(c, t, 90.6, R, 520, "Spilling in", "water runs down the overflow", bg=RED, accent=CREAM, t1=98.6)
    chip(c, t, 99.8, R, 520, "Lower the float", "level ~1 in below the tube", t1=105.4)

    chip(c, t, 110.8, 1300, 300, "Too tight", "flapper can't close", bg=RED, accent=CREAM, t1=114.0)
    chip(c, t, 114.6, 1300, 300, "½ in of slack", "a little sag is right", t1=119.6)

    chip(c, t, 126.6, 1300, 300, "Warped rubber", "gap = slow leak", bg=RED, accent=CREAM, t1=137.4)
    step(c, t, 138.0, 155.4, 1290, 300, 1, "Shut off the water")
    step(c, t, 139.6, 155.4, 1290, 404, 2, "Flush to drain")
    step(c, t, 145.4, 155.4, 1290, 508, 3, "Unhook old flapper")
    step(c, t, 148.6, 155.4, 1290, 612, 4, "Clip on the new one")
    chip(c, t, 157.6, R, 300, "2 in or 3 in?", "match your flush valve size", t1=171.6)
    chip(c, t, 162.0, R, 480, "Dye test again", "clear bowl = fixed", bg=PAPER, fg=NAVY, accent=NAVY, t1=171.6)

    chip(c, t, 175.0, 1190, 300, "Hiss won't stop", "the fill valve is worn", bg=RED, accent=CREAM, t1=181.0)
    chip(c, t, 181.6, 1190, 300, "Replace it", "~$10–$25 · about 30 min", t1=188.4)

    step(c, t, 191.6, 202.8, 1110, 330, 1, "Cracked tank or bowl")
    step(c, t, 193.8, 202.8, 1110, 434, 2, "Leak at the base")
    step(c, t, 196.0, 202.8, 1110, 538, 3, "Shut-off valve won't turn")
    chip(c, t, 198.4, 1110, 660, "Call a plumber", "these aren't a 15-min fix", t1=202.8)

    chip(c, t, 205.0, R, 360, "Dye test first", "then level, chain, flapper", t1=999)
    footer(c, t, 207.0)
    if t > 205.6:
        check(c, t, 205.6, TX + TW - 90, TY + 60, 44)

    headline(c, t)
    brand(c, t)


def render(a, b, out, stills=None):
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    c.set_antialias(cairo.ANTIALIAS_GOOD)
    if stills:
        for t in stills:
            frame(c, t)
            surf.write_to_png(f"/home/claude/social/toilet/still_{t:06.1f}.png")
        return
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgra",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset",
                          "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    for i in range(int(a * FPS), int(b * FPS)):
        frame(c, i / FPS)
        surf.flush()
        p.stdin.write(surf.get_data())
    p.stdin.close()
    sys.exit(p.wait())


if __name__ == "__main__":
    if sys.argv[1] == "stills":
        render(0, 0, None, stills=[float(x) for x in sys.argv[2:]])
    else:
        render(float(sys.argv[1]), float(sys.argv[2]), sys.argv[3])
