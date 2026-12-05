"""Extra Short icons (week 2: water valves, softener injector). Falls back to hih_icons2."""
import math
from hih_icons2 import icon as icon_v2
from hih_icons import COPPER, COPPER_D, RED, GREEN, WATER, STEEL, STEEL_D, valve, arrow, label, ease, CREAM


def _lever(d, cx, cy, length, width, ang, col):
    ca, sa = math.cos(ang), math.sin(ang)
    px, py = -sa * width / 2, ca * width / 2
    x1, y1 = cx + ca * length, cy + sa * length
    d.polygon([(cx + px, cy + py), (x1 + px, y1 + py), (x1 - px, y1 - py), (cx - px, cy - py)], fill=col)
    d.ellipse((cx - width * .8, cy - width * .8, cx + width * .8, cy + width * .8), fill=COPPER_D)


def icon(name, d, cx, cy, s, t):
    if name == "ball_valve":
        # top view: lever along the pipe = open, across = closed
        k = ease((t - 1.3) / 0.6) if t < 99 else 0.0
        d.rectangle((cx - s * 1.4, cy - s * .12, cx + s * 1.4, cy + s * .12), fill=COPPER)
        d.rounded_rectangle((cx - s * .32, cy - s * .26, cx + s * .32, cy + s * .26), radius=12, fill=COPPER_D)
        ang = -math.pi / 2 * k
        _lever(d, cx, cy, s * 1.0, s * .2, ang, RED)
        if k < .5:
            label(d, cx, cy + s * .45, "OPEN", 46, GREEN)
        else:
            label(d, cx, cy + s * .45, "CLOSED", 46, RED)
        return
    if name == "gate_turn":
        hx, hy, r = valve(d, cx, cy + s * .35, s, angle=t * 70)
        a0, a1 = -2.6, -0.5
        for i in range(14):
            a = a0 + (a1 - a0) * i / 13
            x, y = hx + (r + 34) * math.cos(a), hy + (r + 34) * math.sin(a)
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(242, 179, 92))
        ex, ey = hx + (r + 34) * math.cos(a1), hy + (r + 34) * math.sin(a1)
        arrow(d, ex - 20, ey - 14, ex + 2, ey + 4, (242, 179, 92), 10)
        label(d, cx, cy + s * .62, "turn to check", 40)
        return
    if name == "injector":
        # injector screen being rinsed
        x0, x1, y0, y1 = cx - s * .45, cx + s * .45, cy - s * .55, cy + s * .55
        d.rounded_rectangle((x0, y0, x1, y1), radius=18, fill=STEEL)
        for i in range(1, 8):
            y = y0 + (y1 - y0) * i / 8
            d.line((x0 + 8, y, x1 - 8, y), fill=STEEL_D, width=4)
        for i in range(1, 5):
            x = x0 + (x1 - x0) * i / 5
            d.line((x, y0 + 8, x, y1 - 8), fill=STEEL_D, width=4)
        clean = ease((t - .5) / 1.6) if t < 99 else 1.0
        for j in range(9):  # debris washing off
            if (j / 9) > clean:
                dx = ((j * 53) % 70) - 35
                dy = ((j * 97) % int(s)) - s * .45
                d.ellipse((cx + dx - 9, cy + dy - 9, cx + dx + 9, cy + dy + 9), fill=(150, 130, 100))
        for j in range(6):  # water stream
            ph = (t * 1.4 + j / 6) % 1
            y = cy - s * 1.1 + ph * s * 1.9
            d.ellipse((cx - s * .7 - 8, y - 8, cx - s * .7 + 8, y + 8), fill=WATER)
            d.ellipse((cx + s * .7 - 8, y - 8, cx + s * .7 + 8, y + 8), fill=WATER)
        label(d, cx, cy + s * .7, "rinse the screen", 38)
        return
    icon_v2(name, d, cx, cy, s, t)
