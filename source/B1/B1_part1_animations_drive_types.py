import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B1_part1_drawing_robots_from_above import *

do = do_(sys.argv[1:])

# FIGURE B1_part1_slide03_opening_wheel.gif
#        B1, part 1, slide 3 "Two things a wheel does, and one it refuses" | Opening | book: Figure 10.1 (page 144)
#        only this one: python3 B1/B1_part1_animations_drive_types.py wheel
if do('wheel'):
    W, H = 1240, 600
    fr = []
    N = 90
    for k in range(N):
        c = Cv(W, H)
        u = k / N
        q = s_(2 * pi * u)
        for i, (t, s, col) in enumerate(
            (('It rolls', 'forwards and backwards', GRN), ('It turns', 'on the spot', GRN), ('It resists', 'a push from the side', ACT))
        ):
            x = i * 420
            panel(c, x, 400, H, t, s, col)
            clipbox(c, x + 3, 100, 394, 400)
            grid(c, x + 3, 100, 394, 400, 66, 0, 0)
            c.c.restore()
            o = (x + 200, 310)
            if i == 0:
                p = (o[0], o[1])
                y = o[1] - 110 * q
                tread(c, o[0], -y, pi / 2, 150, 56, 110 * q)
                c.arrow(x + 320, 310, x + 320, 170, GRN, 8, 26)
                c.arrow(x + 320, 310, x + 320, 450, GRN, 8, 26)
            elif i == 1:
                tread(c, o[0], -o[1], pi / 2 + 1.1 * q, 150, 56, 0)
                arc(c, o, 120, 0.5, 1.6, GRN, 8)
                c.arrow(o[0] + 120 * c_(1.55), o[1] - 120 * s_(1.55), o[0] + 120 * c_(1.75), o[1] - 120 * s_(1.75), GRN, 8, 26)
            else:
                g_ = abs(q) * 30
                d = g_ * (1 if q > 0 else -1)
                [
                    c.line([(o[0] - 60 + j * 30 + 0 * d, o[1] + 88 + 6 * (j % 2)), (o[0] - 60 + j * 30 + d * 0.8, o[1] + 88 + 6 * (j % 2))], ACT, 5, 0.7)
                    for j in range(5)
                ]
                tread(c, o[0] + d * 0.35, -o[1], pi / 2, 150, 56, 0)
                s1 = 1 if q > 0 else -1
                c.arrow(o[0] - s1 * 150, 310, o[0] - s1 * 56, 310, ACT, 10, 30)
                c.line([(o[0] + s1 * 62, 235), (o[0] + s1 * 62, 385)], INK, 8)
            c.text(x + 24, 560, ('speed along the wheel', 'angle of the wheel', 'speed to the side = 0')[i], 31, INK, True)
        fr.append(c.arr())
    fr = fr[20:] + fr[:20]
    write_gif(fr, GIF + 'B1_part1_slide03_opening_wheel.gif', 18, 48, dither='none')

# FIGURE B1_part1_slide05_topic1_diff.gif
#        B1, part 1, slide 5 "Two motors are enough: differential drive" | topic B1.1 Wheeled bases
#        only this one: python3 B1/B1_part1_animations_drive_types.py diff
if do('diff'):
    W, H = 1240, 640
    b = 0.32
    sc = 230
    seq = [(1, 1, 'straight on'), (0.55, 1, 'curve to the left'), (1, 0, 'turning about one wheel'), (-0.7, 0.7, 'turning on the spot')]
    fr = []
    n = 36
    for s, (vl, vr, t) in enumerate(seq):
        x, y, a = 0, 0, pi / 2
        tr = []
        pl = pr = 0
        for k in range(n):
            dt = 0.045
            v = (vl + vr) / 2
            w = (vr - vl) / b
            x += v * c_(a + w * dt / 2) * dt
            y += v * s_(a + w * dt / 2) * dt
            a += w * dt
            pl += vl * dt * sc
            pr += vr * dt * sc
            tr.append((x, y))
            c = Cv(W, H)
            panel(c, 0, 430, H, t, 'speeds of the two wheels')
            c.rrect(451, 1, 788, H - 2, 18, fill=LT)
            clipbox(c, 453, 3, 784, 634)
            grid(c, 453, 3, 784, 634, 78)
            o = (845, 430 if s != 2 else 360)
            X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
            if abs(w) > 1e-6:
                R = v / w
                ic = (x - R * s_(a), y + R * c_(a))
                c.circ(*X(ic), max(3, abs(R) * sc), stroke=THINK, w=3, a=0.55) if abs(R) > 0.01 else None
                q = X(ic)
                c.line([(q[0] - 15, q[1] - 15), (q[0] + 15, q[1] + 15)], THINK, 7)
                c.line([(q[0] - 15, q[1] + 15), (q[0] + 15, q[1] - 15)], THINK, 7)
            c.line([X(p) for p in tr], ACT, 7) if len(tr) > 1 else None
            diffbot(c, X((x, y)), a, pl, pr, 0.95)
            c.c.restore()
            for j, (nm, vv) in enumerate((('left', vl), ('right', vr))):
                xx = 90 + j * 170
                c.line([(xx - 40, 380), (xx + 80, 380)], GRY, 3)
                h = vv * 190
                c.rrect(xx - 20, 380 - max(h, 0), 80, abs(h), 6, fill=ACT if vv >= 0 else THINK) if abs(h) > 2 else None
                c.text(xx + 20, 612 if 0 else 560, nm, 32, INK, True, 'c')
                c.text(xx + 20, 600, mi(f'{vv:.2f} m/s'), 29, GRY, False, 'c')
            c.text(478, 612, 'violet cross: the point about which everything turns' if abs(w) > 1e-6 else 'both wheels equally fast: no turning point', 29, GRY)
            fr.append(c.arr())
        fr += [fr[-1]] * 8
    j = 2 * (n + 8) - 1
    fr = fr[j - 7 :] + fr[: j - 7]
    write_gif(fr, GIF + 'B1_part1_slide05_topic1_diff.gif', 18, 48, dither='none')

# FIGURE B1_part1_slide06_topic1_ack.gif
#        B1, part 1, slide 6 "The car: four wheels, one turning point" | topic B1.1 Wheeled bases
#        only this one: python3 B1/B1_part1_animations_drive_types.py ack
if do('ack'):
    W, H = 1240, 640
    L, Tw = 2.7, 1.55
    sc = 62.0
    fr = []
    N = 100
    for k in range(N):
        d = math.radians(22 + 13 * c_(2 * pi * k / N))
        R = L / math.tan(d)
        di = math.atan(L / (R - Tw / 2))
        do_a = math.atan(L / (R + Tw / 2))
        c = Cv(W, H)
        c.rrect(1, 1, 860, H - 2, 18, fill=LT)
        clipbox(c, 3, 3, 856, 634)
        grid(c, 3, 3, 856, 634, 62)
        o = (640, 560)
        a = pi / 2
        P = lambda x, y: (o[0] - y * sc, o[1] - x * sc)
        ic = P(0, R)
        for x, y in ((0, Tw / 2), (0, -Tw / 2), (L, Tw / 2), (L, -Tw / 2)):
            c.line([P(x, y), ic], THINK, 3, 0.8, [8, 10])
        for x, y, s, ph in ((0, Tw / 2, 0, 0), (0, -Tw / 2, 0, 0), (L, Tw / 2, di, 0), (L, -Tw / 2, do_a, 0)):
            q = P(x, y)
            tread(c, q[0], -q[1], pi / 2 + s, 54, 20, k * 4)
        q = P(L / 2, 0)
        c.rrect(q[0] - 0.62 * sc, q[1] - (L / 2 + 0.75) * sc, 1.24 * sc, (L + 1.5) * sc, 22, fill=SENSE)
        c.rrect(q[0] - 0.5 * sc, q[1] - 0.75 * sc, 1.0 * sc, 0.55 * sc, 6, fill=(0.80, 0.90, 0.92))
        c.circ(*ic, 14, fill=THINK)
        c.c.restore()
        c.text(24, 48, 'All four wheels turn about one point', 34, INK, True)
        panel(c, 880, 360, H, 'Steering')
        c.text(904, 130, 'middle', 29, GRY)
        c.text(904, 176, f'{math.degrees(d):.0f}°', 46, INK, True)
        c.text(904, 240, 'inner wheel', 29, GRY)
        c.text(904, 286, f'{math.degrees(di):.0f}°', 46, ACT, True)
        c.text(904, 350, 'outer wheel', 29, GRY)
        c.text(904, 396, f'{math.degrees(do_a):.0f}°', 46, SENSE, True)
        c.text(904, 480, 'radius of the curve', 29, GRY)
        c.text(904, 540, f'{R:.1f} m', 60, THINK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide06_topic1_ack.gif', 18, 48, dither='none')
    for dd in (35,):
        R = 2.7 / math.tan(math.radians(dd))
        print('ack 35deg R', R, 'inner', math.degrees(math.atan(2.7 / (R - 0.775))), 'outer', math.degrees(math.atan(2.7 / (R + 0.775))))

# FIGURE B1_part1_slide07_topic1_park.gif
#        B1, part 1, slide 7 "You can go everywhere, but not directly" | topic B1.1 Wheeled bases
#        only this one: python3 B1/B1_part1_animations_drive_types.py park
if do('park'):
    W, H = 1240, 560
    L = 2.7
    sc = 66.0
    dmax = math.radians(33)
    R = L / math.tan(dmax)
    gap = 2.05
    th = math.acos(1 - gap / (2 * R))
    # reverse into the gap: first arc steering one way, then the other. simulate rear axle
    st = 0.06
    seg = [(1, 0.0, 34), (-1, -dmax, int(R * th / st)), (-1, dmax, int(R * th / st)), (1, 0.0, 9)]
    x, y, a = 0, 0, 0.0
    poses = []
    for dr, de, n in seg:
        for _ in range(n):
            a_ = a + dr * st * math.tan(de) / L / 2
            x += dr * st * c_(a_)
            y += dr * st * s_(a_)
            a += dr * st * math.tan(de) / L
            poses.append((x, y, a, de))
    poses = np.array(poses)
    fx, fy = poses[-1, 0], poses[-1, 1]
    print('park end', poses[-1], 'R', R, 'n', len(poses))
    idx = list(range(0, len(poses), 2))
    fr = []
    o = (475, 180)
    X = lambda p: (o[0] + p[0] * sc, o[1] - p[1] * sc)
    for j, i in enumerate(idx):
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        c.rrect(2, o[1] + gap * sc + 72, 1236, 80, 0, fill=(0.80, 0.84, 0.87))
        y0 = fy
        for xx in (fx - 5.9, fx + 5.9):
            q = X((xx + L / 2 - 0.0, y0))
            c.rrect(q[0] - 2.15 * sc, q[1] - 0.88 * sc, 4.3 * sc, 1.76 * sc, 20, fill=GRY)
        c.line([X(p) for p in poses[: i + 1, :2]], ACT, 6) if i > 1 else None
        p = poses[i]
        car(c, X(p[:2]), p[2], p[3], 1.65, 0, L=108, B=62)
        u = (
            ['drive past the gap', 'reverse, steer to the right', 'reverse, steer to the left', 'straighten up'][
                int(np.searchsorted(np.cumsum([s[2] for s in seg]), i, side='right'))
            ]
            if i < len(poses) - 1
            else 'parked'
        )
        c.text(24, 520, u if 0 else u, 36, INK, True)
        c.text(1216, 520, f'moved to the side: {abs(p[1]):.2f} m', 34, ACT, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part1_slide07_topic1_park.gif', 18, 48, dither='none', hold_last=26, hold_first=4)
