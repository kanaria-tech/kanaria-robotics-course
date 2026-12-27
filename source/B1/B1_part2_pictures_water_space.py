"""New pictures and animations of B1, part 2: topic B1.5 and Go deeper B1.G18, B1.G19.

    .venv/bin/python B1/B1_part2_pictures_water_space.py [float aim neutral thrusters pressure orbit space ship glide arm]
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from B1_part1_drawing_robots_from_above import *
from B1_part2_pictures_legs import save, com, SEA, SEA2, NIGHT, EARTH

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])
STEEL, PANEL = (0.80, 0.84, 0.87), (0.35, 0.47, 0.86)

# FIGURE B1_part2_topic5_float.gif | slide "What holds a boat up?" | B1.5
if do('float'):
    W, H = 1240, 640
    fr = []
    loads = [20, 40, 60]  # kg in total: boat 20 kg, then two boxes of 20 kg
    n = 30
    draft = 20.0
    A = 0.5  # m2 water line: 60 kg need 60 litres, 12 cm
    v = 0.0
    for s, m in enumerate(loads):
        for k in range(n):
            for _ in range(14):  # heave with damping, only for the picture
                f = (m - draft) * 9.81 - 900 * v
                v += f / (m * 2) / 160
                draft += v * A * 1000 / 160
            c = Cv(W, H)
            c.rrect(1, 1, 800, H - 2, 18, fill=LT)
            clipbox(c, 3, 3, 796, H - 6)
            y0 = 330
            c.rrect(0, y0, 810, 400, 0, fill=SEA)
            px = 3.0  # px per kg of water
            cx, w, h = 400, 420, 230
            bot = y0 + draft * px
            top = bot - h
            k_ = c.c
            c.c.save()
            c.rrect(cx - w / 2, top, w, h, 14, fill=THINK)
            c.rrect(cx - w / 2 + 16, top - 4, w - 32, 34, 6, fill=(0.25, 0.21, 0.55))
            c.c.restore()
            for j in range(s):
                drop = 120 * (1 - ease(min(1, k / 7))) if j == s - 1 else 0
                c.rrect(cx - 130 + j * 150, top - 84 - drop, 110, 84, 6, fill=AMB)
                c.text(cx - 75 + j * 150, top - 32 - drop, '20 kg', 30, INK, True, 'c')
            c.line([(0, y0), (cx - w / 2 - 6, y0)], WHITE, 6)
            c.line([(cx + w / 2 + 6, y0), (800, y0)], WHITE, 6)
            c.rrect(cx - w / 2, y0, w, max(0, bot - y0), 0, fill=GRN, a=0.55)
            for x in (-130, 0, 130):
                c.arrow(cx + x, bot + 14 + draft * 1.6, cx + x, bot + 8, GRN, 9, 26)
            c.c.restore()
            c.text(24, 48, 'The boat sinks in until the water carries it', 35, INK, True)
            c.rrect(821, 1, 418, H - 2, 18, fill=LT)
            c.text(845, 60, 'boat and load', 31, GRY)
            c.text(845, 122, f'{m} kg', 58, INK, True)
            c.text(845, 230, 'water pushed away', 31, GRY)
            c.text(845, 292, f'{draft:.0f} litres', 58, GRN, True)
            c.text(845, 400, 'weight of this water', 31, GRY)
            c.text(845, 462, f'{draft:.0f} kg', 58, GRN, True)
            c.text(845, 570, 'equal: it floats' if abs(draft - m) < 0.6 else 'too little: it sinks in' if draft < m else 'too much: it rises', 32, GRN if abs(draft - m) < 0.6 else ACT, True)
            fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_topic5_float.gif', 12, 64, dither='none', hold_last=14)

# FIGURE B1_part2_topic5_aim.png | slide "How far against the current?" | B1.5
if do('aim'):
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=SEA)
    clipbox(c, 3, 3, W - 6, H - 6)
    for i in range(9):
        for j in range(4):
            x, y = 90 + 140 * i, 40 + 170 * j + 60 * (i % 2)
            c.arrow(x, y, x, y + 50, SEA2, 6, 18)
    c.c.restore()
    sc = 620.0
    o = (250, 470)
    a = math.asin(0.6)
    e = (o[0] + sc * c_(a), o[1] - sc * s_(a))
    q = (e[0], o[1])
    c.line([o, (o[0] + sc * 0.8 + 260, o[1])], GRY, 4, 1, [4, 14])
    with At(c, o, a, 1.0):
        c.line([(-74, -26), (30, -26), (74, 0), (30, 26), (-74, 26)], INK, 2, close=True, fill=SENSE)
        c.rrect(-46, -12, 44, 24, 5, fill=WHITE)
    c.arrow(*o, *e, SENSE, 12, 34)
    c.arrow(*e, q[0], q[1] - 6, THINK, 12, 34)
    c.arrow(*o, q[0] - 6, q[1], GRN, 12, 34)
    arc(c, o, 190, 0, a, ACT, 6)
    c.text(o[0] + 204, o[1] - 34, '37°', 40, ACT, True)
    c.rrect(24, 24, 420, 104, 14, fill=SEA)
    c.text(44, 64, 'speed through the water', 33, SENSE, True)
    c.text(44, 110, '1.0 m/s', 38, SENSE, True)
    c.text(e[0] + 24, (e[1] + q[1]) / 2 - 10, 'current', 33, THINK, True)
    c.text(e[0] + 24, (e[1] + q[1]) / 2 + 32, '0.6 m/s', 38, THINK, True)
    c.text((o[0] + q[0]) / 2, o[1] + 48, 'what is left, straight across:', 33, GRN, True, 'c')
    c.text((o[0] + q[0]) / 2, o[1] + 92, '0.8 m/s', 38, GRN, True, 'c')
    save(c, 'B1_part2_topic5_aim.png')

# FIGURE B1_part2_topic5_neutral.gif | slide "Under water: weigh nothing" | B1.5
if do('neutral'):
    W, H = 1240, 600
    N = 60
    fr = []
    L = [(11.8, 'sinks', ACT), (12.0, 'stays', GRN), (12.2, 'rises', THINK)]
    for k in range(N):
        c = Cv(W, H)
        t = k / (N - 1) * 4.0
        for i, (V, res, col) in enumerate(L):
            x0 = i * 420
            panel(c, x0, 400, H, f'{V:.1f} litres', '12 kg', col)
            clipbox(c, x0 + 3, 100, 394, H - 103)
            c.rrect(x0, 100, 400, H, 0, fill=SEA)
            # a = (m - V) g / (m + V / 2), no drag: only a slow start is shown
            a = (12 - V) * 9.81 / (12 + V / 2)
            y = 342 + 0.5 * a * t * t * 95
            r = 62 * (V / 12) ** (1 / 3)
            c.rrect(x0 + 200 - 1.5 * r, y - r * 0.85, 3 * r, 1.7 * r, r * 0.8, fill=AMB)
            c.circ(x0 + 200 + r * 0.85, y, 17, fill=(0.80, 0.90, 0.92))
            c.arrow(x0 + 200, y - r * 0.85 - 4, x0 + 200, y - r * 0.85 - 4 - 84 * (V / 12) ** 12, GRN, 9, 26)
            c.arrow(x0 + 200, y + r * 0.85 + 4, x0 + 200, y + r * 0.85 + 88, THINK, 9, 26)
            c.c.restore()
            c.rrect(x0 + 20, H - 66, 150, 48, 10, fill=LT)
            c.text(x0 + 36, H - 31, res, 34, col, True)
        c.text(400 - 24, 150, 'buoyancy', 28, GRN, True, 'r')
        c.text(400 - 24, H - 32, 'weight', 28, THINK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_topic5_neutral.gif', 14, 64, dither='none', hold_last=16)

# FIGURE B1_part2_topic5_thrusters.gif | slide "Six propellers, every direction" | B1.5
if do('thrusters'):
    W, H = 1240, 640
    # corner thrusters, x forwards, y left; direction of the push for order +1
    P = [(118, 92), (118, -92), (-118, 92), (-118, -92)]
    q = 1 / math.sqrt(2)
    Dv = [(q, -q), (q, q), (q, q), (q, -q)]
    L = [('forwards', (1, 1, 1, 1), 0, (1, 0), 0), ('to the left', (-1, 1, 1, -1), 0, (0, 1), 0), ('turning left', (-1, 1, -1, 1), 0, (0, 0), 1), ('up', (0, 0, 0, 0), 1, (0, 0), 0)]
    for t, m, up, _, _ in L:
        F = sum(np.array(d) * a for d, a in zip(Dv, m))
        T = sum(a * (p[0] * d[1] - p[1] * d[0]) for p, d, a in zip(P, Dv, m))
        print(t, 'force', F.round(2), 'torque', round(T))
    fr = []
    n = 34
    for t, m, up, mv, tr in L:
        for k in range(n):
            u = ease(min(1, k / 8)) * (1 - ease(max(0, (k - 27) / 6)))
            c = Cv(W, H)
            c.rrect(1, 1, 800, H - 2, 18, fill=SEA)
            clipbox(c, 3, 3, 796, H - 6)
            grid(c, 3, 3, 796, H - 6, 70, col=SEA2)
            o = (400 - 80 * mv[1] * u, 340 - 70 * mv[0] * u)
            with At(c, o, pi / 2 + 0.5 * tr * u, 1.25 + 0.12 * up * u):
                for y in (-1, 1):
                    c.rrect(-140, y * 62 - 34, 280, 68, 30, fill=AMB)
                c.rrect(-96, -30, 192, 60, 24, fill=INK)
                c.circ(84, 0, 13, fill=(0.80, 0.90, 0.92))
                for y in (-1, 1):
                    c.circ(0, y * 62, 27, fill=WHITE, stroke=INK, w=4)
                    a = k * (0.9 if up else 0.0)
                    [c.line([(0, y * 62), (22 * c_(a + j * 2.09), y * 62 + 22 * s_(a + j * 2.09))], ACT if up and u > 0.1 else GRY, 7) for j in range(3)]
                for p, d, a in zip(P, Dv, m):
                    with At(c, (p[0], -p[1]), math.atan2(d[1], d[0]), 1):
                        c.rrect(-26, -13, 52, 26, 8, fill=INK)
                    if a and u > 0.05:
                        e = (p[0] + d[0] * a * 92 * u, -(p[1] + d[1] * a * 92 * u))
                        c.arrow(p[0], -p[1], *e, ACT, 10, 26)
            c.c.restore()
            c.rrect(1, 1, 300, 62, 18, fill=LT)
            c.text(24, 46, t, 37, INK, True)
            c.text(776, 46, 'from above, front is up', 28, INK, False, 'r')
            c.rrect(821, 1, 418, H - 2, 18, fill=LT)
            c.text(845, 48, 'Orders to the propellers', 32, INK, True)
            nm = ['front left', 'front right', 'rear left', 'rear right', 'two vertical ones']
            for j in range(5):
                a = (m[j] if j < 4 else up) * u
                y = 118 + j * 104
                c.text(845, y, nm[j], 29, GRY)
                c.rrect(845, y + 14, 370, 34, 5, fill=WHITE)
                if abs(a) > 0.03:
                    c.rrect(1030 if a > 0 else 1030 + 170 * a, y + 17, 170 * abs(a), 28, 4, fill=ACT if a > 0 else THINK)
                c.line([(1030, y + 10), (1030, y + 52)], GRY, 3)
            c.text(845, 624, 'backwards', 27, THINK, True)
            c.text(1215, 624, 'forwards', 27, ACT, True, 'r')
            fr.append(c.arr())
    fr = fr[n + 18 :] + fr[: n + 18]
    write_gif(fr, GIF + 'B1_part2_topic5_thrusters.gif', 15, 64, dither='none')

# FIGURE B1_part2_topic5_pressure.png | slide "Every ten metres add one atmosphere" | B1.5
if do('pressure'):
    W, H = 1240, 700
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    clipbox(c, 3, 3, W - 6, H - 6)
    for q_ in range(60):
        f = q_ / 59
        c.c.set_source_rgb(*(np.array([0.80, 0.92, 0.94]) * (1 - f) + np.array([0.16, 0.36, 0.45]) * f))
        c.c.rectangle(0, 90 + q_ * 10.2, 700, 11)
        c.c.fill()
    c.line([(x, 90 + 5 * s_(x / 30)) for x in range(0, 702, 6)], WHITE, 6)
    Y = lambda d: 90 + d * 5.3
    for d, t, p in ((0, 'surface', '1 bar'), (10, '10 m', '2 bar'), (40, '40 m, the foot of a dam', '5 bar'), (100, '100 m', '11 bar')):
        col = INK if d < 60 else WHITE
        y = Y(d)
        c.line([(0, y), (90, y)], WHITE, 5) if d else None
        c.text(108, y + 11 if d else 62, t, 33, col, True)
        c.text(676, y + 11 if d else 62, p, 38, col, True, 'r')
    c.c.restore()
    c.text(740, 58, 'A window of 10 cm', 35, INK, True)
    c.text(740, 100, 'like a saucer, at 100 m depth', 30, GRY)
    o = (985, 300)
    c.circ(*o, 74, fill=(0.80, 0.90, 0.92), stroke=INK, w=9)
    for a in range(0, 360, 45):
        q_ = math.radians(a + 22.5)
        c.arrow(o[0] + 172 * c_(q_), o[1] + 172 * s_(q_), o[0] + 92 * c_(q_), o[1] + 92 * s_(q_), ACT, 9, 26)
    c.text(740, 560, 'The water presses with the weight of', 30, GRY)
    c.text(740, 630, 'about 800 kg', 58, ACT, True)
    c.text(740, 676, 'more than the air inside', 30, GRY)
    save(c, 'B1_part2_topic5_pressure.png')

# FIGURE B1_part2_topic5_orbit.gif | slide "In space it falls, and misses the Earth" | B1.5
if do('orbit'):
    W, H = 1240, 640
    # units: radius of the Earth 1, gravity at the surface 1. Start at the height 0.25, thrown to the right
    shots = [(0.55, ACT, 'too slow: it lands'), (0.75, THINK, 'faster: it lands later'), (1 / math.sqrt(1.25), GRN, 'fast enough: it falls all the way around')]
    fr = []
    R = 200
    o = (400, 350)
    X = lambda p: (o[0] + p[0] * R, o[1] - p[1] * R)
    old = []
    for v, col, t in shots:
        p, w = np.array([0.0, 1.25]), np.array([v, 0.0])
        path = [p.copy()]
        dt = 0.004
        for i in range(3000):
            w = w - dt * p / np.linalg.norm(p) ** 3
            p = p + dt * w
            path.append(p.copy())
            if np.linalg.norm(p) < 1 or (i > 1200 and p[0] > 0 and path[-2][0] <= 0):
                break
        print(v, len(path), np.linalg.norm(p))
        step = 45
        idx = list(range(0, len(path), step)) + [len(path) - 1] * 6
        for j in idx:
            c = Cv(W, H)
            c.rrect(1, 1, 800, H - 2, 18, fill=NIGHT)
            clipbox(c, 3, 3, 796, H - 6)
            [c.circ((q * 83) % 800, (q * 157) % 640, 1.5 + q % 2, fill=WHITE, a=0.6) for q in range(60)]
            c.circ(*o, R, fill=(0.18, 0.44, 0.66))
            [c.circ(o[0] + a, o[1] + b, r_, fill=(0.25, 0.55, 0.48)) for a, b, r_ in ((-70, -60, 58), (60, 40, 66), (-40, 90, 36), (90, -80, 30))]
            c.line([X((0, 1)), X((0, 1.25))], STEEL, 9)
            for pp, cc in old:
                c.line([X(q) for q in pp[::12]], cc, 4, 0.7)
            c.line([X(q) for q in path[: j + 1 : 6]] + [X(path[j])], col, 6)
            q = path[j]
            c.circ(*X(q), 13, fill=AMB, stroke=WHITE, w=3)
            n_ = np.linalg.norm(q)
            if j < len(path) - 1 or v > 0.8:
                c.arrow(*X(q), *X(q * (1 - 0.42 / n_)), WHITE, 5, 18)
            c.c.restore()
            c.rrect(821, 1, 418, H - 2, 18, fill=LT)
            c.text(845, 50, 'Thrown from a high tower', 32, INK, True)
            c.text(845, 90, 'without air', 29, GRY)
            for i, (v2, c2, t2) in enumerate(shots):
                on = v2 <= v + 1e-9
                y = 190 + i * 150
                a, b = t2.split(': ')
                c.text(845, y, a, 36, c2 if on else LINE, True)
                b1 = b if len(b) < 24 else 'it falls all the way'
                c.text(845, y + 42, b1, 30, GRY if on else LINE)
                c.text(845, y + 78, 'around', 30, GRY if on else LINE) if len(b) >= 24 else None
            fr.append(c.arr())
        old.append((path, col))
    write_gif(fr, GIF + 'B1_part2_topic5_orbit.gif', 14, 96, dither='none', hold_last=16)


def sat(c, o, a, k=1.0, wheel=None):
    with At(c, o, a, k):
        for s in (-1, 1):
            c.rrect(s * 122 - 62, -28, 124, 56, 4, fill=PANEL)
            [c.line([(s * 122 - 62 + j * 31, -28), (s * 122 - 62 + j * 31, 28)], NIGHT, 3) for j in range(1, 4)]
        c.rrect(-62, -62, 124, 124, 14, fill=STEEL)
        c.circ(0, -48, 7, fill=AMB)
        if wheel is not None:
            c.circ(0, 0, 38, fill=INK)
            [c.line([(0, 0), (32 * c_(wheel - a * 0 + j * 2.0944), -32 * s_(wheel + j * 2.0944))], ACT, 9) for j in range(3)]
            c.circ(0, 0, 9, fill=WHITE)


# FIGURE B1_part2_topic5_space.gif | slide "Moving without a floor and without air" | B1.5
if do('space'):
    W, H = 1240, 640
    N = 96
    fr = []
    r = np.random.default_rng(2)
    puff = [(r.uniform(-0.25, 0.25), r.uniform(0.7, 1.3), r.uniform(0, 1)) for _ in range(26)]
    ang, wh = 0.0, 0.0
    for k in range(N):
        c = Cv(W, H)
        for i, (t, sub, col) in enumerate((('Throw something away', 'gas to the left, the robot to the right', ACT), ('Turn a wheel inside', 'wheel to the right, body to the left', THINK))):
            x0 = i * 630
            c.rrect(x0 + 1, 1, 608, H - 2, 18, fill=NIGHT)
            c.rrect(x0 + 1, 1, 608, 98, 18, fill=LT)
            c.text(x0 + 24, 47, t, 35, col, True)
            c.text(x0 + 24, 84, sub, 29, GRY)
            clipbox(c, x0 + 3, 100, 604, H - 103)
            [c.circ(x0 + (q * 83) % 608, 100 + (q * 157) % 540, 1.5 + q % 2, fill=WHITE, a=0.6) for q in range(36)]
            u = k / N
            if i == 0:
                burn = 0.12 < u < 0.42
                tb = max(0, min(0.30, u - 0.12))
                x = x0 + 150 + 900 * (0.5 * tb * tb + tb * max(0, u - 0.42)) * 1.35
                p = (x, 350)
                c.line([(x0 + 150, 480), (x0 + 150, 510)], GRY, 4)
                c.arrow(x0 + 150, 495, p[0] + 1, 495, GRN, 7, 22) if p[0] - x0 > 185 else None
                if burn:
                    for a, sp, ph in puff:
                        f = (ph + k * 0.13) % 1
                        c.circ(p[0] - 190 * 0 - 74 - f * 180 * sp, p[1] + a * f * 170, 4 + 9 * f, fill=AMB, a=0.8 * (1 - f))
                with At(c, p, 0, 0.92):
                    poly(c, [(-62, -12), (-84, -22), (-84, 22), (-62, 12)], GRY)
                    c.rrect(-62, -62, 124, 124, 14, fill=STEEL)
                    c.circ(48, 0, 8, fill=AMB)
                    for s in (-1, 1):
                        c.rrect(-28, s * 118 - 52, 56, 104, 4, fill=PANEL)
                c.text(x0 + 24, 606, 'gas flows' if burn else 'no gas: it glides on' if u >= 0.42 else 'at rest', 32, AMB if burn else WHITE, True)
            else:
                on = 0.12 < u < 0.72
                rate = ease(min(1, max(0, (u - 0.12) / 0.10))) * (1 - ease(min(1, max(0, (u - 0.62) / 0.10))))
                ang += rate * (pi / 2) / (0.5 * N)
                wh -= rate * 0.62
                p = (x0 + 305, 350)
                sat(c, p, ang, 1.05, wh - ang)
                arc(c, p, 210, pi / 2, pi / 2 + ang, THINK, 9) if ang > 0.03 else None
                c.text(x0 + 24, 606, f'body turned by {math.degrees(ang):.0f}°', 32, WHITE, True)
                c.text(x0 + 586, 606, 'wheel turns' if rate > 0.03 else 'wheel stands', 32, AMB if rate > 0.03 else WHITE, True, 'r')
            c.c.restore()
        fr.append(c.arr())
    print('final angle', math.degrees(ang))
    write_gif(fr, GIF + 'B1_part2_topic5_space.gif', 13, 96, dither='none', hold_last=14)

# FIGURE B1_part2_G18_ship.png | slide "Why a wide boat does not tip" | B1.G18
if do('ship'):
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    clipbox(c, 3, 3, W - 6, H - 6)
    B, T, KG = 0.30, 0.10, 0.10
    sc = 1000.0
    y0 = 330
    c.rrect(0, y0, W, 400, 0, fill=SEA)
    a = math.radians(12)
    for i, th in enumerate((0.0, a)):
        o = (320 + 600 * i, y0)  # middle of the water line
        loc = lambda x, z: (o[0] + (x * c_(th) + z * s_(th)) * sc, o[1] - (-x * s_(th) + z * c_(th)) * sc)
        poly(c, [loc(-B / 2, -T), loc(B / 2, -T), loc(B / 2, 0.09), loc(-B / 2, 0.09)], THINK, 0.55)
        # centre of buoyancy of the box in body coordinates: small angle formula, x = BM tan, z = -T/2 + BM tan^2 / 2
        BM = B * B / 12 / T
        xb, zb = BM * math.tan(th), -T / 2 + BM * math.tan(th) ** 2 / 2
        pb, pg = loc(xb, zb), loc(0, KG - T)
        M = loc(0, -T / 2 + BM)
        c.arrow(*pb, pb[0], pb[1] - 190, GRN, 9, 26)
        c.arrow(*pg, pg[0], pg[1] + 190, INK, 9, 26)
        c.circ(*pb, 11, fill=GRN, stroke=WHITE, w=3)
        com(c, *pg, 14)
        if i:
            c.line([loc(0, -T), loc(0, 0.16)], GRY, 3, 1, [4, 10])
            c.circ(*M, 10, fill=ACT, stroke=WHITE, w=3)
            c.text(M[0] - 20, M[1] + 2, 'M', 34, ACT, True, 'r')
            print('M', M, 'upward line at x', pb[0])
            c.text(pb[0] + 16, pb[1] + 26, 'B', 34, GRN, True)
            c.text(pg[0] - 20, pg[1] + 34, 'G', 34, INK, True, 'r')
        else:
            c.text(pb[0] + 18, pb[1] + 26, 'B', 34, GRN, True)
            c.text(pg[0] - 20, pg[1] + 4, 'G', 34, INK, True, 'r')
    c.line([(0, y0), (W, y0)], WHITE, 5)
    c.c.restore()
    c.text(24, 48, 'upright', 35, INK, True)
    c.text(644, 48, 'tilted by 12°', 35, INK, True)
    c.text(24, 596, 'green: buoyancy, black: weight', 30, INK)
    c.text(W - 24, 596, 'M is above G: it turns back', 30, INK, True, 'r')
    save(c, 'B1_part2_G18_ship.png')

# FIGURE B1_part2_G18_glide.png | slide "How a glider moves forwards" | B1.G18
if do('glide'):
    W, H = 1240, 620
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=SEA)
    g_ = math.radians(26)
    o = (420, 330)
    with At(c, o, -g_ + 0.06, 1.5):
        c.rrect(-96, -20, 196, 40, 20, fill=AMB)
        poly(c, [(-88, -8), (-128, -44), (-108, -44), (-66, -8)], (0.93, 0.60, 0.20))
        c.rrect(-46, -5, 70, 10, 5, fill=(0.75, 0.45, 0.12))
        c.circ(80, 0, 7, fill=INK)
    d = (c_(g_), s_(g_))
    c.line([(o[0] - 330 * d[0], o[1] - 330 * d[1]), (o[0] + 300 * d[0], o[1] + 300 * d[1])], WHITE, 5, 1, [4, 14])
    c.arrow(o[0] + 175 * d[0], o[1] + 175 * d[1], o[0] + 310 * d[0], o[1] + 310 * d[1], INK, 9, 26)
    c.text(o[0] + 300, o[1] + 110, 'its way', 32, INK, True)
    L_, D_ = 210 * c_(g_), 210 * s_(g_)
    c.arrow(*o, o[0], o[1] + 210, THINK, 10, 28)
    up = (s_(g_), -c_(g_))
    c.arrow(*o, o[0] + L_ * up[0], o[1] + L_ * up[1], GRN, 10, 28)
    c.arrow(*o, o[0] - D_ * d[0] * 1.0, o[1] - D_ * d[1], ACT, 10, 28)
    c.text(o[0] + 20, o[1] + 214, 'weight minus buoyancy', 32, THINK, True)
    c.text(o[0] + L_ * up[0] + 20, o[1] + L_ * up[1] + 16, 'lift', 34, GRN, True)
    c.text(o[0] - D_ * d[0] + 6, o[1] - D_ * d[1] - 46, 'drag', 34, ACT, True)
    c.line([(o[0] + 400, o[1] - 160), (o[0] + 640, o[1] - 160)], GRY, 4)
    q = (o[0] + 400, o[1] - 160)
    c.line([q, (q[0] + 240 * d[0], q[1] + 240 * d[1])], GRY, 4)
    arc(c, q, 120, 0, -g_, INK, 5)
    c.text(q[0] + 134, q[1] + 38, 'γ = 26°', 34, INK, True)
    save(c, 'B1_part2_G18_glide.png')

# FIGURE B1_part2_G19_arm.gif | slide "The base moves when the arm moves" | B1.G19
if do('arm'):
    # planar: base m0, I0 with two links (uniform rods), no outside force, everything at rest at the beginning
    m = [20.0, 4.0, 3.0]
    I = [20.0 * 0.5**2 / 6, 4.0 * 0.6**2 / 12, 3.0 * 0.5**2 / 12]
    l = [0.25, 0.6, 0.5]  # shoulder at the edge of the base

    def pos(q0, q1, q2):
        a = [q0, q0 + q1, q0 + q1 + q2]
        P0 = np.zeros(2)
        S = l[0] * np.array([c_(a[0]), s_(a[0])])
        E = S + l[1] * np.array([c_(a[1]), s_(a[1])])
        T = E + l[2] * np.array([c_(a[2]), s_(a[2])])
        C_ = [P0, (S + E) / 2, (E + T) / 2]
        G_ = sum(mi_ * p for mi_, p in zip(m, C_)) / sum(m)
        return a, [p - G_ for p in (P0, S, E, T)], [p - G_ for p in C_]

    def rate0(q, dq):
        """turning rate of the base from: total angular momentum = 0"""
        h = 1e-5

        def mom(d0):
            A0, _, C0 = pos(q[0] - d0 * h, q[1] - dq[0] * h, q[2] - dq[1] * h)
            A1, _, C1 = pos(q[0] + d0 * h, q[1] + dq[0] * h, q[2] + dq[1] * h)
            v = [(b - a) / (2 * h) for a, b in zip(C0, C1)]
            _, _, C_ = pos(*q)
            return sum(I[i] * (A1[i] - A0[i]) / (2 * h) + m[i] * (C_[i][0] * v[i][1] - C_[i][1] * v[i][0]) for i in range(3))

        b = mom(0.0)
        return -b / (mom(1.0) - b)

    N = 120
    fr = []
    q0 = 0.0
    # a closed loop in the space of the two joints: out, bend, back, stretch
    way = [(0.35, 0.4), (1.75, 0.4), (1.75, 2.1), (0.35, 2.1), (0.35, 0.4)]

    def joints(u):
        s = u * 4
        i = min(3, int(s))
        f = ease(s - i)
        return tuple(way[i][j] + (way[i + 1][j] - way[i][j]) * f for j in (0, 1))

    H0 = []
    for k in range(N + 1):
        a, P, C_ = pos(q0, *joints(k / N))
        H0.append(math.degrees(q0))
        c = Cv(W := 1240, H := 640)
        c.rrect(1, 1, 800, H - 2, 18, fill=NIGHT)
        clipbox(c, 3, 3, 796, H - 6)
        [c.circ((q * 83) % 800, (q * 157) % 640, 1.5 + q % 2, fill=WHITE, a=0.6) for q in range(50)]
        sc = 330
        X = lambda p: (330 + p[0] * sc, 400 - p[1] * sc)
        with At(c, X(P[0]), q0):
            c.rrect(-82, -82, 164, 164, 16, fill=STEEL)
            for s in (-1, 1):
                c.rrect(-34, s * 160 - 74, 68, 148, 4, fill=PANEL)
        c.line([X(P[1]), X(P[2])], SENSE, 26)
        c.line([X(P[2]), X(P[3])], ACT, 22)
        [c.circ(*X(p), 15, fill=WHITE) for p in P[1:3]]
        c.circ(*X(P[3]), 13, fill=AMB)
        c.line([(330 - 16, 400), (330 + 16, 400)], WHITE, 4)
        c.line([(330, 400 - 16), (330, 400 + 16)], WHITE, 4)
        c.c.restore()
        c.text(24, 46, 'white cross: common centre of mass, at rest', 29, WHITE)
        c.rrect(821, 1, 418, H - 2, 18, fill=LT)
        c.text(845, 50, 'Angle of the base', 34, INK, True)
        c.text(845, 126, mi(f'{math.degrees(q0):.0f}') + '°', 62, ACT, True)
        x1, y1 = 845, 350
        XX = lambda i: x1 + i / N * 370
        YY = lambda v: y1 - v * 2.6
        c.line([(x1, y1), (x1 + 370, y1)], GRY, 3)
        c.line([(XX(i), YY(v)) for i, v in enumerate(H0)], ACT, 6) if k else None
        c.text(845, 560, 'The arm is back where it' if k > N - 3 else 'The arm goes round one loop', 30, INK)
        c.text(845, 598, 'started. The base is not.' if k > N - 3 else 'of its two joint angles.', 30, INK)
        fr.append(c.arr())
        if k < N:
            M_ = 8
            for j in range(M_):
                u0, u1 = (k + j / M_) / N, (k + (j + 1) / M_) / N
                a0, a1 = joints(u0), joints(u1)
                dq = [(a1[i] - a0[i]) for i in (0, 1)]
                qm = [(a1[i] + a0[i]) / 2 for i in (0, 1)]
                q0 += rate0((q0, *qm), dq)
    print('largest', max(H0), min(H0), 'end', H0[-1])
    write_gif(fr, GIF + 'B1_part2_G19_arm.gif', 15, 96, dither='none', hold_last=16)
