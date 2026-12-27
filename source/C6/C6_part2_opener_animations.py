import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C6']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *
import random

do = do_(sys.argv[1:])
DW = (0.80, 0.86, 0.90)
MUT = (0.36, 0.45, 0.53)
S = 760


def mix(a, b, u):
    return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))


def glow(c, x, y, r, col, k=3):
    [c.circ(x, y, r * (1 + 0.55 * i), fill=col, a=0.13) for i in range(k, 0, -1)]
    c.circ(x, y, r, fill=col)


# FIGURE C6_part2_slide04_topic4_opener.gif
#        C6, part 2, slide 4 "How do the big ones do it?" | topic C6.4 Warehouse robot and self-driving car
#        only this one: python3 C6/C6_part2_opener_animations.py o4
if do('o4'):
    # a car at night: fan of possible ways, other road users, everything loops
    N = 72
    fr = []
    for k in range(N):
        c = Cv(S, S, DK)
        u = k / N
        k_ = c.c
        c.rrect(200, 0, 360, S, 0.1, fill=(0.16, 0.22, 0.28))
        [c.line([(380, y), (380, y + 60)], MUT, 5) for y in np.arange(-120 + u * 240, S + 60, 120)]
        ps = [((205 - 60, (u * 760 * 1 + q) % 900 - 70), r) for q, r in ((100, 0), (560, 1))]
        cx, cy = 470, 600
        sw = 0.10 * s_(2 * pi * u)
        for j in range(-5, 6):
            a = j * 0.085
            pts = [(cx + (a * 2.2 + sw * 0.5) * 400 * (q / 14) ** 2 * 0.9, cy - 60 - q * 36) for q in range(15)]
            hot = j == round(3 * s_(2 * pi * u) * 0.7) - 1
            c.line(pts, (0.25, 0.80, 0.55) if hot else (0.95, 0.80, 0.45), 7 if hot else 3, 1 if hot else 0.28)
        for q in range(3):
            c.line(
                [(cx - 22, cy - 60), (cx - 22 - 60 - q * 20, cy - 420), (cx + 22 + 60 + q * 20, cy - 420), (cx + 22, cy - 60)],
                DK,
                0.1,
                0.06,
                close=True,
                fill=(1, 0.95, 0.7),
            )
        c.rrect(cx - 34, cy - 62, 68, 128, 20, fill=DW)
        c.rrect(cx - 24, cy - 30, 48, 26, 6, fill=INK)
        c.rrect(cx - 22, cy + 40, 44, 16, 5, fill=INK)
        [glow(c, cx + sd * 22, cy - 58, 6, (1, 0.96, 0.8)) for sd in (-1, 1)]
        [c.circ(cx + sd * 22, cy + 62, 6, fill=ACT) for sd in (-1, 1)]
        y2 = ((u * 2) % 1) * 1100 - 170
        c.rrect(256, y2, 64, 120, 18, fill=(0.35, 0.32, 0.55))
        [glow(c, 288 + sd * 20, y2 + 118, 6, (1, 0.96, 0.8)) for sd in (-1, 1)]
        for i, (x, ph) in enumerate(((630, 0.0), (690, 0.5), (110, 0.3))):
            y = ((u + ph) % 1) * 980 - 110
            c.circ(x + 6 * s_(2 * pi * (3 * u + ph)), y, 17, fill=AMB)
            c.circ(x + 6 * s_(2 * pi * (3 * u + ph)), y, 9, fill=INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C6_part2_slide04_topic4_opener.gif', 16, 96, dither='none')

# FIGURE C6_part2_slide17_topic5_opener.gif
#        C6, part 2, slide 17 "Can a robot find the steps itself?" | topic C6.5 Task planning
#        only this one: python3 C6/C6_part2_opener_animations.py o5
if do('o5'):
    r = random.Random(11)
    nodes = [(90, 380, None)]
    lay = [[0]]
    for d in range(1, 7):
        L = []
        for p in lay[-1]:
            for q in range(r.choice((1, 2, 2, 3)) if len(lay[-1]) < 14 else r.choice((0, 1, 1, 2))):
                L.append(p)
        n = len(L)
        ids = []
        for i, p in enumerate(L):
            nodes.append((90 + d * 98, 380 + (i - (n - 1) / 2) * min(74, 640 / max(1, n - 1)), p))
            ids.append(len(nodes) - 1)
        lay.append(ids)
    g = lay[-1][len(lay[-1]) // 3]
    path = [g]
    while nodes[path[-1]][2] is not None:
        path.append(nodes[path[-1]][2])
    path = path[::-1]
    order = [i for l in lay for i in l]
    fr = []

    def draw(n, p, fade=1.0):
        c = Cv(S, S, DK)
        for i in order[:n]:
            x, y, q = nodes[i]
            if q is not None:
                c.line([nodes[q][:2], (x, y)], MUT, 3, 0.8 * fade)
        for i in order[:n]:
            c.circ(*nodes[i][:2], 10, fill=mix(DK, DW, 0.75 * fade))
        if n >= len(order):
            c.circ(*nodes[g][:2], 22, stroke=mix(DK, (0.25, 0.78, 0.5), fade), w=6)
        for i in range(min(p, len(path) - 1)):
            c.line([nodes[path[i]][:2], nodes[path[i + 1]][:2]], mix(DK, (0.60, 0.55, 0.95), fade), 9)
        if p:
            [
                (
                    glow(c, *nodes[i][:2], 14, mix(DK, (0.66, 0.62, 0.97), fade))
                    if fade > 0.9
                    else c.circ(*nodes[i][:2], 14, fill=mix(DK, (0.66, 0.62, 0.97), fade))
                )
                for i in path[: p + 1]
            ]
        return c.arr()

    print(len(order), 'nodes')
    st = max(1, len(order) // 40)
    fr = [draw(n, 0) for n in range(1, len(order) + 1, st)] + [draw(len(order), 0)] * 3
    for p in range(1, len(path)):
        fr += [draw(len(order), p)] * 3
    fr += [fr[-1]] * 14 + [draw(len(order), len(path), 1 - k / 7) for k in range(1, 7)]
    e = len(fr) - 18
    fr = fr[e:] + fr[:e]
    write_gif(fr, GIF + 'C6_part2_slide17_topic5_opener.gif', 14, 96, dither='none')

# FIGURE C6_part2_slide26_topic6_opener.gif
#        C6, part 2, slide 26 "May a language model be the boss?" | topic C6.6 Language models as planners
#        only this one: python3 C6/C6_part2_opener_animations.py o6
if do('o6'):
    W1 = [('bring', 0), ('me', 9), ('some', 9), ('tea', 1), ('please', 9)]
    AC = ['go to the kitchen', 'find the cup', 'take it', 'bring it here']
    pos = []
    x = 70
    m = Cv(10, 10)
    ws = [m.text(0, 0, w, 58, DK, True) for w, _ in W1]
    fr = []
    L1 = [(70, 190), (70 + ws[0] + 20, 190), (70 + ws[0] + ws[1] + 40, 190), (70, 280), (70 + ws[3] + 22, 280)]

    def draw(k):
        c = Cv(S, S, DK)
        a = min(1, k / 14)
        out = max(0, min(1, (92 - k) / 8))
        for i, ((w, t), p) in enumerate(zip(W1, L1)):
            on = k > i * 3
            hot = 20 < k
            c.text(p[0], p[1], w, 58, mix(DK, DW if t == 9 or not hot else (1, 0.85, 0.5), (1 if t != 9 or not hot else 0.45) * out * (1 if on else 0)), True)
        for i, t in enumerate(AC):
            u = max(0, min(1, (k - 24 - i * 9) / 8))
            u = u * u * (3 - 2 * u)
            if u <= 0:
                continue
            y = 360 + i * 92
            x = 90 - 60 * (1 - u)
            now = 60 + i * 7 <= k
            col = mix(DK, (0.25, 0.72, 0.45) if now else THINK, u * out)
            c.rrect(x, y, 470, 70, 14, fill=col)
            c.text(x + 26, y + 47, t, 40, mix(DK, (1, 1, 1), u * out), True)
            if i:
                c.line([(66, y - 56), (66, y + 34)], mix(DK, MUT, u * out), 5)
            c.circ(66, y + 35, 11, fill=mix(DK, DW, u * out))
        return c.arr()

    write_gif([draw((k + 78) % 100) for k in range(100)], GIF + 'C6_part2_slide26_topic6_opener.gif', 14, 96, dither='none', hold_first=0)
