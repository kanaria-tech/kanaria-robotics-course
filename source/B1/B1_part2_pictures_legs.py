"""New pictures and animations of B1, part 2: opening, topic B1.3 and Go deeper B1.G11, B1.G12, B1.G13.

    .venv/bin/python B1/B1_part2_pictures_legs.py [five ground support zmp wheel map phases]
"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from B1_part1_drawing_robots_from_above import *
from B1_part2_animations_walking import human, leg, ik, centre_of_mass as com
from B1_part2_numbers import rimless

do = do_(sys.argv[1:] if __name__ == '__main__' else ['none'])
SEA, SEA2, SAND = (0.78, 0.90, 0.92), (0.62, 0.82, 0.85), (0.86, 0.80, 0.68)
EARTH = (0.70, 0.74, 0.77)
NIGHT = tuple(v / 255 for v in DKB)


def save(c, name):
    cv2.imwrite(AS + name, c.arr()[..., ::-1])
    print(name)


def dog(c, x, y, sc, feet, col=SENSE, pit=0.0):
    """robot dog from the side. x, y: middle of the body (px); feet: [(hip offset m, foot x m, foot z m, near)] in px of the scene"""
    far = tuple(0.5 * np.array(col) + 0.5 * np.array(LT))
    for hx, fx, fy, near in sorted(feet, key=lambda q: q[3]):
        hp = (x + hx * sc, y - hx * sc * s_(pit) + 8)
        leg(c, hp, (fx, fy), 0.20 * sc, 0.205 * sc, 1, col if near else far, 13)
    with At(c, (x, y), pit):
        c.rrect(-0.255 * sc, -0.075 * sc, 0.51 * sc, 0.15 * sc, 20, fill=col)
        c.rrect(0.215 * sc, -0.12 * sc, 0.15 * sc, 0.11 * sc, 12, fill=col)
        c.circ(0.33 * sc, -0.075 * sc, 5, fill=AMB)


# FIGURE B1_part2_opening_five.png | slide "Every body answers two questions" | opening
if do('five'):
    from B1_part2_pictures_air import drone_side

    W, H = 2140, 700
    c = Cv(W, H)
    w, gap = 408, 25
    T = [('Leg', 'pushes on the ground', ACT), ('Propeller', 'throws air down', SENSE), ('Boat', 'pushes water away', THINK), ('Submarine', 'weighs nothing in water', GRN), ('Spacecraft', 'falls around the Earth', INK)]
    for i, (t, sub, col) in enumerate(T):
        x0 = i * (w + gap)
        c.rrect(x0 + 1, 1, w - 2, H - 2, 18, fill=LT if i < 2 else SEA if i < 4 else NIGHT)
        c.rrect(x0 + 1, 1, w - 2, 110, 18, fill=LT)
        c.text(x0 + 24, 48, t, 38, col, True)
        c.text(x0 + 24, 90, sub, 31, GRY)
        clipbox(c, x0 + 3, 112, w - 6, H - 115)
        cx = x0 + w / 2
        if i == 0:
            c.rrect(x0, 600, w, 100, 0, fill=EARTH)
            human(c, cx, 598, 282, 0.0, 0.10, -0.24, 0.06, 0.05, SENSE, THINK, armsw=0.5)
            c.arrow(cx + 54, 690, cx + 54, 612, ACT, 10, 28)
        elif i == 1:
            drone_side(c, (cx, 300), 0, 1.3)
            for x in (-120, 120):
                for q in (-34, 0, 34):
                    c.arrow(cx + x + q, 330, cx + x + q * 0.7, 560, SEA2, 7, 22)
            c.arrow(cx, 262, cx, 160, ACT, 10, 28)
        elif i == 2:
            c.rrect(x0, 112, w, 300, 0, fill=LT)
            c.line([(x, 412 + 6 * s_(x / 26)) for x in range(int(x0), int(x0 + w), 6)], WHITE, 6)
            poly(c, [(cx - 130, 340), (cx + 130, 340), (cx + 92, 482), (cx - 92, 482)], THINK)
            c.rrect(cx - 50, 268, 90, 72, 8, fill=INK)
            c.circ(cx + 20, 300, 9, fill=AMB)
            for x in (-70, 0, 70):
                c.arrow(cx + x, 610, cx + x, 498, GRN, 9, 26)
        elif i == 3:
            c.rrect(cx - 110, 300, 220, 60, 26, fill=AMB)
            c.rrect(cx - 95, 352, 190, 78, 30, fill=INK)
            c.circ(cx + 58, 391, 20, fill=(0.80, 0.90, 0.92))
            c.arrow(cx - 40, 296, cx - 40, 180, GRN, 10, 28)
            c.arrow(cx + 20, 434, cx + 20, 550, THINK, 10, 28)
            [c.circ(x0 + 60 + j * 70, 230 + (j * 137) % 380, 5 + j % 3 * 2, stroke=WHITE, w=3) for j in range(5)]
        else:
            [c.circ(x0 + 20 + (j * 83) % 380, 130 + (j * 157) % 540, 2 + j % 2, fill=WHITE, a=0.7) for j in range(26)]
            c.circ(cx, 800, 300, fill=(0.18, 0.44, 0.66))
            arc(c, (cx, 800), 440, 2.35, 0.79, GRY, 4)
            with At(c, (cx - 60, 800 - 436), 0.14):
                c.rrect(-34, -30, 68, 60, 8, fill=(0.80, 0.84, 0.87))
                for s in (-1, 1):
                    c.rrect(s * 78 - 40, -16, 80, 32, 3, fill=(0.35, 0.47, 0.86))
            c.arrow(cx + 5, 356, cx + 120, 378, AMB, 9, 26)
            c.arrow(cx - 58, 402, cx - 52, 484, THINK, 9, 26)
        c.c.restore()
    save(c, 'B1_part2_opening_five.png')

# FIGURE B1_part2_topic3_ground.gif | slide "A wheel needs a road, a foot needs a spot" | B1.3
if do('ground'):
    W, H = 1240, 640
    sc = 340.0
    blocks = [(-2, 0.55, 0.0), (0.78, 1.18, 0.0), (1.18, 1.50, 0.13), (1.50, 1.80, 0.0), (1.80, 2.12, 0.18), (2.12, 6, 0.0)]

    def height(x):
        for a, b, h in blocks:
            if a <= x < b:
                return h
        return -0.3

    def spot(x):
        """the nearest place to x where a foot of 5 cm finds the ground on both sides"""
        best = None
        for d in np.arange(0, 0.4, 0.01):
            for q in (x + d, x - d):
                if height(q - 0.05) == height(q + 0.05) == height(q) >= 0:
                    return q
        return best

    S = 0.40
    N = 96
    v = 2.75 / N
    legs = [(0.20, 0.0, True), (-0.20, 0.5, True), (0.20, 0.5, False), (-0.20, 0.0, False)]

    def foot(hx, ph, x):
        """position of a foot when the body is at x: half of the time on the ground"""
        u = x / S + ph
        n = math.floor(u)
        f = u - n
        mid = lambda k: spot((k - ph + 0.25) * S + hx)
        a, b = mid(n), mid(n + 1)
        if f < 0.5:
            return a, height(a)
        t = (f - 0.5) / 0.5
        lift = max(height(a), height(b), 0) + 0.07
        x_ = a + (b - a) * ease(t)
        z = height(a) + (height(b) - height(a)) * ease(t) + (lift - 0.5 * (height(a) + height(b))) * 4 * t * (1 - t)
        return x_, z

    fr = []
    for k in range(N + 1):
        c = Cv(W, H)
        for i, (t, sub, col) in enumerate((('A wheel uses all of the ground', 'the gap stops it', ACT), ('A leg uses only a few places', 'it chooses them', GRN))):
            y0 = i * 325
            c.rrect(1, y0 + 1, W - 2, 313, 18, fill=LT)
            clipbox(c, 3, y0 + 3, W - 6, 309)
            G0 = y0 + 272
            X = lambda x: 150 + x * sc
            for a, b, h in blocks:
                c.rrect(X(a), G0 - h * sc, (b - a) * sc, 200, 0, fill=EARTH)
            if i == 0:
                r = 0.13
                x = min(k * v * 1.3, 0.665)
                z = r - (r - math.sqrt(max(0, r * r - max(0, x - 0.55) ** 2)))
                z = min(r, z) if x > 0.55 else r
                c.line([(X(-0.4), G0 - 2), (X(min(x, 0.55)), G0 - 2)], ACT, 9)
                p = (X(x), G0 - z * sc)
                c.circ(*p, r * sc, fill=INK)
                c.circ(*p, r * sc * 0.55, fill=EARTH)
                a0 = x / r
                [c.line([p, (p[0] + r * sc * 0.9 * c_(a0 + j * pi / 3), p[1] + r * sc * 0.9 * s_(a0 + j * pi / 3))], INK, 7) for j in range(6)]
                c.rrect(p[0] - 120, p[1] - 78, 140, 36, 12, fill=SENSE)
                c.line([(p[0] - 12, p[1] - 50), p], SENSE, 11)
                c.circ(p[0] + 4, p[1] - 60, 5, fill=AMB)
                if x >= 0.665:
                    c.text(W - 40, y0 + 130, 'stuck', 46, ACT, True, 'r')
            else:
                x = k * v
                body = (X(x), G0 - 0.355 * sc - 0.45 * sc * np.mean([height(spot(x + d)) for d in (-0.2, 0, 0.2)]))
                F = []
                for hx, ph, near in legs:
                    fx, fz = foot(hx, ph, x)
                    F.append((hx, X(fx), G0 - fz * sc - 6, near))
                    for n in range(-1, 8):
                        q = spot((n - ph + 0.25) * S + hx)
                        if near and -0.45 < q <= x + hx + 0.1:
                            c.rrect(X(q) - 16, G0 - height(q) * sc - 5, 32, 9, 4, fill=GRN)
                dog(c, *body, sc, F)
            c.c.restore()
            c.text(24, y0 + 44, t, 35, col, True)
            c.text(24, y0 + 80, sub, 29, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_topic3_ground.gif', 16, 64, dither='none', hold_last=16)

# FIGURE B1_part2_topic3_support.png | slide "Above the feet: standing is easy" | B1.3
if do('support'):
    W, H = 1240, 600
    c = Cv(W, H)
    L = [('Four feet', 'the area between them', GRN), ('Two feet', 'the soles and all between', GRN), ('One foot', 'one sole', ACT)]
    for i, (t, sub, col) in enumerate(L):
        x0 = i * 420
        panel(c, x0, 400, H, t, '', col)
        o = (x0 + 200, 330)
        foot_ = lambda x, y: c.rrect(o[0] + x - 34, o[1] + y - 92, 68, 184, 32, fill=INK)
        if i == 0:
            P = [(o[0] + a * 120, o[1] + b * 150) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
            poly(c, P, GRN, 0.25)
            c.line(P, GRN, 5, 1, close=True)
            [c.circ(*p, 20, fill=INK) for p in P]
            com(c, o[0] + 20, o[1] - 20, 17)
        elif i == 1:
            P = [(o[0] - 110, o[1] - 92), (o[0] + 110, o[1] - 92), (o[0] + 110, o[1] + 92), (o[0] - 110, o[1] + 92)]
            foot_(-76, 0), foot_(76, 0)
            poly(c, P, GRN, 0.25)
            c.line(P, GRN, 5, 1, close=True)
            com(c, o[0], o[1] - 10, 17)
        else:
            foot_(0, 0)
            c.rrect(o[0] - 34, o[1] - 92, 68, 184, 32, fill=GRN, stroke=GRN, lw=5, a=0.35)
            com(c, o[0] + 4, o[1] - 10, 17)
        c.text(x0 + 24, 568, sub, 30, INK)
    save(c, 'B1_part2_topic3_support.png')

# FIGURE B1_part2_G11_pressure.png | slide "Where the ground pushes back" | B1.G11
if do('zmp'):
    W, H = 1240, 660
    c = Cv(W, H)
    c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
    sc = 470.0
    for i, (a, t, col) in enumerate(((0.0, 'not accelerating', GRN), (0.9, 'accelerating to the right', ACT))):
        cx, yg = 300 + i * 620, 560
        c.line([(cx - 260, yg + 5), (cx + 260, yg + 5)], GRY, 5)
        c.rrect(cx - 0.10 * sc, yg - 16, 0.24 * sc, 20, 8, fill=INK)
        b = (cx + 0.03 * sc, yg - 0.9 * sc)
        p = (b[0] - 0.9 / 9.81 * a * sc * 1.0, yg)
        c.line([(cx, yg - 14), b], EARTH, 12)
        c.circ(*b, 34, fill=SENSE)
        com(c, *b, 16)
        c.arrow(b[0], b[1] + 38, b[0], b[1] + 190, THINK, 9, 26)
        c.text(b[0] + 22, b[1] + 170, 'weight', 30, THINK, True)
        if a:
            c.arrow(b[0] + 42, b[1], b[0] + 170, b[1], ACT, 9, 26)
            c.text(b[0] + 60, b[1] - 20, 'a', 38, ACT, True)
        q = (b[0] - p[0], b[1] - p[1])
        n = math.hypot(*q)
        c.line([p, b], AMB, 4, 1, [4, 12])
        c.arrow(p[0], p[1] - 2, p[0] + q[0] / n * 170, p[1] + q[1] / n * 170, AMB, 10, 28)
        c.circ(p[0], p[1] - 4, 12, fill=AMB, stroke=INK, w=3)
        c.text(cx, 630, 'p', 38, (0.72, 0.47, 0.05), True, 'c') if 0 else None
        c.text(cx - 250, 50, t, 35, col, True)
        c.text(p[0] - 14, yg + 62, 'p', 40, (0.72, 0.47, 0.05), True, 'r')
    c.text(p[0] - 230, 470, 'force of', 30, (0.72, 0.47, 0.05), True)
    c.text(p[0] - 230, 504, 'the ground', 30, (0.72, 0.47, 0.05), True)
    save(c, 'B1_part2_G11_pressure.png')

# FIGURE B1_part2_G12_wheel.gif | slide "A wheel without a rim walks" | B1.G12
if do('wheel'):
    al, ga = math.radians(15), math.radians(4)
    W, H = 1240, 620
    l = 1.0
    sc = 190.0
    dt = 1 / 18
    # speed after an impact in the steady gait
    c2 = math.cos(2 * al)
    w = math.sqrt(c2**2 * 4 * 9.81 / l * math.sin(al) * math.sin(ga) / (1 - c2**2))
    fr = []
    th, om = ga - al, 1.05  # angle of the standing spoke from the vertical; starts slower than the steady gait
    foot, sp = 0.0, 0
    log = []
    flash = 0
    t = 0.0
    while t < 7.0:
        for _ in range(20):
            om += 9.81 / l * math.sin(th) * dt / 20
            th += om * dt / 20
            t += dt / 20
            if th >= ga + al:
                foot += 2 * l * math.sin(al)
                th -= 2 * al
                om *= c2
                sp += 1
                flash = 3
            log.append((t, om))
        c = Cv(W, H)
        c.rrect(1, 1, W - 2, 392, 18, fill=LT)
        clipbox(c, 3, 3, W - 6, 388)
        hub = (foot + l * math.sin(th) * 1.0 / 1.0, l * math.cos(th))
        # draw in the frame of the slope: x along the slope
        s0 = foot + l * math.sin(th - ga)
        h0 = l * math.cos(th - ga)
        o = (860, 330)
        T_ = lambda q: (o[0] + (q[0] * c_(ga) + q[1] * s_(ga)) * sc, o[1] + (q[0] * s_(ga) - q[1] * c_(ga)) * sc)
        c.line([T_((-5, 0)), T_((4, 0))], GRY, 6)
        for j in range(-10, 8):
            xx = j * 2 * math.sin(al) - (s0 % (2 * math.sin(al)))
            c.line([T_((xx, -0.02)), T_((xx - 0.07, -0.09))], LINE, 4)
        base = foot - s0
        hb = (0, h0)
        for j in range(12):
            a = th - ga - j * 2 * al
            e = (hb[0] - l * math.sin(a), hb[1] - l * math.cos(a))
            c.line([T_(hb), T_(e)], ACT if j == 0 else INK, 13 if j == 0 else 8)
        c.circ(*T_(hb), 26, fill=SENSE)
        c.circ(*T_(hb), 9, fill=AMB)
        c.c.restore()
        c.text(24, 46, 'A wheel without a rim, on a slope of 4°', 35, INK, True)
        c.text(W - 24, 46, 'impact' if flash > 0 else '', 35, ACT, True, 'r')
        flash -= 1
        c.rrect(1, 404, W - 2, 214, 18, fill=LT)
        c.text(24, 440, 'turning rate', 29, GRY)
        X = lambda q: 40 + q / 7.0 * 1160
        Y = lambda q: 604 - (q - 0.4) / 1.6 * 150
        c.line([(X(0), Y(w)), (X(7), Y(w))], GRN, 3, 1, [4, 12])
        c.line([(X(a), Y(b)) for a, b in log[::4]], ACT, 5)
        c.circ(X(log[-1][0]), Y(log[-1][1]), 10, fill=ACT, stroke=WHITE, w=3)
        c.text(W - 24, 440, 'green: after each impact, in the steady gait', 29, GRN, True, 'r')
        fr.append(c.arr())
    print('steps', sp, 'steady', w)
    write_gif(fr, GIF + 'B1_part2_G12_wheel.gif', 18, 64, dither='none', hold_last=20)

# FIGURE B1_part2_G13_phases.png | slide "A gait in five numbers" | B1.G13
if do('phases'):
    W, H = 1240, 560
    c = Cv(W, H)
    G = [('Walk', 0.75, (0, 0.25, 0.5, 0.75), SENSE), ('Trot', 0.5, (0, 0.5, 0.5, 0), THINK), ('Gallop', 0.27, (0, 0.48, 0.12, 0.60), ACT)]
    nm = ['left hind', 'left front', 'right hind', 'right front']
    for i, (t, d, ph, col) in enumerate(G):
        x0 = i * 420
        panel(c, x0, 400, H, t, f'duty factor {d}', col)
        for j in range(4):
            y = 118 + j * 84
            c.text(x0 + 24, y + 26, nm[j], 28, GRY)
            c.rrect(x0 + 24, y + 36, 352, 34, 5, fill=WHITE)
            for q in (-1, 0, 1):
                a, b = max(0, ph[j] + q), min(1, ph[j] + d + q)
                if b > a:
                    c.rrect(x0 + 24 + a * 352, y + 39, (b - a) * 352, 28, 4, fill=col)
        c.line([(x0 + 24, 470), (x0 + 376, 470)], GRY, 3)
        [c.line([(x0 + 24 + q * 88, 464), (x0 + 24 + q * 88, 476)], GRY, 3) for q in range(5)]
        [c.text(x0 + 24 + q * 176, 508, f'{q / 2:g}', 28, GRY, False, 'lcr'[q]) for q in range(3)]
        c.text(x0 + 200, 542, 'part of one cycle', 28, GRY, False, 'c')
    save(c, 'B1_part2_G13_phases.png')
