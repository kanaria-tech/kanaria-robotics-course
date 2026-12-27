import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B1_part1_drawing_robots_from_above import *

do = do_(sys.argv[1:]) if __name__ == '__main__' else (lambda n: False)
SEA = (0.78, 0.90, 0.92)
SEA2 = (0.62, 0.82, 0.85)
SAND = (0.86, 0.80, 0.68)


def tank(c, o, a, k=1.0, phl=0, phr=0):
    with At(c, o, a, k):
        for s, ph in ((1, phl), (-1, phr)):
            y = -s * 78
            kk = c.c
            kk.save()
            c.rrect(-120, y - 26, 240, 52, 20, fill=INK)
            c.rrect(-120, y - 26, 240, 52, 20, fill=None)
            kk.new_sub_path()
            kk.rectangle(-116, y - 26, 232, 52)
            kk.clip()
            [c.line([(-140 + i * 20 + (ph % 20), y - 24), (-140 + i * 20 + (ph % 20), y + 24)], (0.42, 0.49, 0.55), 5) for i in range(15)]
            kk.restore()
        c.rrect(-96, -54, 192, 108, 14, fill=SENSE)
        c.circ(70, 0, 11, fill=AMB)


# FIGURE B1_part2_slide28_topic5_skid.gif
#        B1, part 2, slide 28 "Every curve is a fight" | topic B1.5 Tracks, boats, submarines
#        only this one: python3 B1/B1_part2_animations_ground_and_water.py skid
if do('skid'):
    # tracked robot turning on the spot: v at every point of the track = omega x r - tread speed. What remains is sideways.
    W, H = 1240, 620
    fr = []
    N = 72
    for k in range(N):
        a = 2 * pi * k / N / 2 * 1.0
        c = Cv(W, H)
        for i, (t, sub, col) in enumerate(
            (
                ('Tracks: turning on the spot', 'red: the track scrapes sideways', ACT),
                ('Two wheels: turning on the spot', 'both wheels roll, nothing scrapes', GRN),
            )
        ):
            x0 = i * 630
            panel(c, x0, 610, H, t, sub, col)
            clipbox(c, x0 + 3, 98, 604, H - 101)
            o = (x0 + 305, 356)
            [c.circ(*o, r, stroke=LINE, w=2) for r in (80, 160, 240)]
            if i == 0:
                tank(c, o, a, 1.0, -a * 78, a * 78)
                with At(c, o, a, 1.0):
                    for s in (1, -1):
                        for x in (-104, -70, -35, 35, 70, 104):
                            L_ = 0.95 * x
                            y = -s * 78
                            c.arrow(x, y, x, y - L_, (0.85, 0.16, 0.12), 7, 18)
            else:
                diffbot(c, o, a, -a * 44 * 2.2, a * 44 * 2.2, 2.2)
                with At(c, o, a, 1.0):
                    for s in (1, -1):
                        c.arrow(0, -s * 97, -s * 78, -s * 97, GRN, 8, 22)
            c.c.restore()
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide28_topic5_skid.gif', 16, 64, dither='none')

# FIGURE B1_part2_slide29_topic5_boat.gif
#        B1, part 2, slide 29 "A boat does not go where it looks" | topic B1.5 Tracks, boats, submarines | book: Figure 11.9 (page 168)
#        only this one: python3 B1/B1_part2_animations_ground_and_water.py boat
if do('boat'):
    # river flows down (screen) with u, boat speed 1. left: always points at the goal; right: aims upstream so that the course is straight
    W, H = 1240, 640
    u = 0.6
    D = 3.0
    dt = 0.05
    R = []
    for law in (0, 1):
        x, y = 0.0, 0.0
        o = []
        for n in range(200):
            for _ in range(50):  # small steps, so that the arrival is exact
                dx, dy = D - x, 0 - y
                r = math.hypot(dx, dy)
                if r < 0.004:
                    break
                h = math.atan2(dy, dx) if law == 0 else math.asin(u)
                x += (c_(h)) * dt / 50
                y += (s_(h) - u) * dt / 50
            o.append((x, y, h))
            if r < 0.004:
                break
        R.append(o)
        print(law, len(o) * dt, min(q[1] for q in o))
    N = max(len(q) for q in R)
    fr = []

    def boat(c, p, h, col):
        with At(c, p, h, 1.0):
            poly(c, [(-46, -19), (18, -19), (50, 0), (18, 19), (-46, 19)], col)
            c.rrect(-28, -10, 30, 20, 5, fill=WHITE)
            c.circ(26, 0, 5, fill=AMB)

    for k in list(range(0, N, 1)) + [N - 1]:
        c = Cv(W, H)
        for i, (t, sub, col) in enumerate((('Always point at the goal', 'it is carried away', ACT), ('Aim against the current', 'a straight course', GRN))):
            x0 = i * 630
            c.rrect(x0 + 1, 1, 608, H - 2, 18, fill=SEA)
            c.rrect(x0 + 1, 1, 608, 96, 18, fill=LT)
            c.text(x0 + 24, 47, t, 35, col, True)
            c.text(x0 + 24, 84, sub, 29, GRY)
            clipbox(c, x0 + 3, 98, 604, H - 100)
            c.rrect(x0 - 20, 90, 70, H, 0, fill=SAND)
            c.rrect(x0 + 562, 90, 70, H, 0, fill=SAND)
            for a_ in range(5):
                for b_ in range(5):
                    yy = 98 + ((b_ * 120 + k * u * dt * 165 + a_ * 47) % 560)
                    xx = x0 + 105 + a_ * 103
                    c.arrow(xx, yy, xx, yy + 38, SEA2, 5, 14)
            sc = 165.0
            X = lambda p: (x0 + 56 + p[0] * sc, 250 - p[1] * sc)
            c.line([X((0, 0)), X((D, 0))], GRY, 3, 1, [4, 12])
            c.circ(*X((D, 0)), 15, fill=WHITE, stroke=GRN, w=7)
            o = R[i]
            j = min(k, len(o) - 1)
            c.line([X((0, 0))] + [X(q) for q in o[: j + 1]], col, 6)
            p = X(o[j])
            h = o[j][2]
            if k < len(o):
                c.arrow(p[0] + 52 * c_(h), p[1] - 52 * s_(h), p[0] + 118 * c_(h), p[1] - 118 * s_(h), INK, 5, 18)
                vx, vy = c_(h), s_(h) - u
                r = math.hypot(vx, vy)
                c.arrow(p[0], p[1], p[0] + 130 * vx, p[1] - 130 * vy, THINK, 8, 24)
            boat(c, p, h, SENSE)
            c.c.restore()
            tm = min((k + 1) * dt, (D / (1 - u * u), D / math.sqrt(1 - u * u))[i])  # the exact time of the arrival
            c.text(x0 + 584, 47, f'{tm:.2f} s', 35, INK, True, 'r')
            if i == 0:
                c.text(x0 + 64, 600, 'black: where the nose points', 28, INK)
                c.text(x0 + 64, 566, 'violet: where it goes', 28, THINK, True)
        fr.append(c.arr())
    fr = fr[::2] + [fr[-1]]
    write_gif(fr, GIF + 'B1_part2_slide29_topic5_boat.gif', 16, 96, dither='none', hold_last=22)

# FIGURE B1_part2_slide30_topic5_buoy.gif
#        B1, part 2, slide 30 "Under water: weigh nothing, stand upright" | topic B1.5 Tracks, boats, submarines | book: Figure 11.10 (page 169)
#        only this one: python3 B1/B1_part2_animations_ground_and_water.py buoy
if do('buoy'):
    # hull with buoyancy centre above / below the centre of mass. I a'' = -m g d sin a - c a'
    W, H = 1240, 600
    dt = 0.004
    L = [('Floats above, battery below', 0.06, 'comes back by itself', GRN), ('Battery above, floats below', -0.06, 'turns over', ACT)]
    O = []
    for t, d, *_ in L:
        a, w = 0.0, 0.0
        o = []
        for n in range(int(5.2 / dt)):
            tm = n * dt
            push = 9.0 if 0.5 < tm < 0.8 else 0
            al = (-12 * 9.81 * d * s_(a) * (1.0) + push - 1.35 * w) / 0.62
            w += al * dt
            a += w * dt
            o.append((tm, a, push))
        O.append(o)
        print(t, 'max', math.degrees(max(q[1] for q in o)), 'end', math.degrees(o[-1][1]))
    fr = []
    for n in range(0, len(O[0]), 14):
        c = Cv(W, H)
        for i, ((t, d, res, col), o) in enumerate(zip(L, O)):
            x0 = i * 630
            panel(c, x0, 610, H, t, '', col)
            clipbox(c, x0 + 3, 66, 604, H - 69)
            c.c.set_source_rgb(*SEA)
            c.c.rectangle(x0 + 3, 66, 604, H - 69)
            c.c.fill()
            [
                c.line(
                    [
                        (x0 + 12 + j * 85 + 18 * s_(n * 0.004 + j), 90 + q * 110 + 6 * s_(n * 0.006 + q * 2 + j)),
                        (x0 + 50 + j * 85 + 18 * s_(n * 0.004 + j), 90 + q * 110 + 6 * s_(n * 0.006 + q * 2 + j)),
                    ],
                    SEA2,
                    4,
                )
                for j in range(7)
                for q in range(5)
            ]
            tm, a, pu = o[n]
            O_ = (x0 + 305, 320)
            with At(c, O_, -a, 1.0):
                top = AMB if d > 0 else INK
                f = -1 if d > 0 else 1
                for s in (-1, 1):
                    c.rrect(s * 108 - 26, f * 78 - 32, 52, 64, 24, fill=(0.96, 0.75, 0.38))
                    c.line([(s * 108, f * -50), (s * 108, f * 52)], GRY, 10)
                c.rrect(-140, -10, 280, 20, 8, fill=GRY)
                c.line([(118, 0), (118, -150)], ACT, 7)
                poly(c, [(118, -150), (118, -112), (66, -131)], ACT)
                c.rrect(-86, -f * 70 - 34, 172, 68, 30, fill=INK)
                c.rrect(-76, -34, 152, 68, 30, fill=SENSE)
                c.circ(76 * 0, 0, 17, fill=(0.80, 0.90, 0.92))
                m = (0, -f * 46)
                b_ = (0, f * 58)
            R_ = lambda p: (O_[0] + p[0] * c_(a) - p[1] * s_(a), O_[1] + p[0] * s_(a) + p[1] * c_(a))
            pm, pb = R_(m), R_(b_)
            c.arrow(pm[0], pm[1], pm[0], pm[1] + 128, THINK, 9, 26)
            c.arrow(pb[0], pb[1], pb[0], pb[1] - 128, GRN, 9, 26)
            c.circ(*pm, 11, fill=THINK, stroke=WHITE, w=3)
            c.circ(*pb, 11, fill=GRN, stroke=WHITE, w=3)
            if pu:
                q = R_((-150, f * 78 if d > 0 else f * -70))
                c.arrow(x0 + 20, O_[1] - 70, x0 + 120, O_[1] - 70, ACT, 12, 32)
            c.c.restore()
            c.rrect(x0 + 20, H - 66, 300, 48, 10, fill=LT)
            c.text(
                x0 + 36, H - 31, (res if tm > 2.6 else 'a push' if 0.45 < tm < 1.2 else 'what now?' if tm > 0.8 else 'calm'), 32, col if tm > 2.6 else INK, True
            )
            if i == 0:
                c.text(x0 + 590, H - 66, 'green: buoyancy', 28, GRN, True, 'r')
                c.text(x0 + 590, H - 32, 'violet: weight', 28, THINK, True, 'r')
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide30_topic5_buoy.gif', 18, 96, dither='none', hold_last=16)

# FIGURE B1_part2_slide32_topic5_glide.gif
#        B1, part 2, slide 32 "Three ways to dive" | topic B1.5 Tracks, boats, submarines
#        only this one: python3 B1/B1_part2_animations_ground_and_water.py glide
if do('glide'):
    # underwater glider: pump oil out (up) / in (down). constant slope 26 deg
    W, H = 1240, 620
    N = 120
    fr = []
    Z = lambda u: (1 - abs(2 * (u % 1) - 1))
    for k in range(N):
        u = k / N
        c = Cv(W, H)
        kk = c.c
        c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
        clipbox(c, 3, 90, W - 6, H - 93)
        for q in range(26):
            f = q / 25
            c.c.set_source_rgb(*(np.array([0.80, 0.92, 0.94]) * (1 - f) + np.array([0.16, 0.36, 0.45]) * f))
            c.c.rectangle(0, 90 + q * 21, W, 22)
            c.c.fill()
        wv = [(x, 112 + 7 * s_(x / 60 + 2 * pi * u * 3)) for x in range(0, W + 10, 10)]
        poly(c, wv + [(W, 80), (0, 80)], LT)
        c.line(wv, WHITE, 5)
        dn = u < 0.5
        cam = u * 1000
        path = lambda v: (420 + (v - u) * 1000, 150 + Z(v) * 360)
        c.line([path(v / 200) for v in range(-100, int(u * 200) + 1)], WHITE, 5, 0.75)
        c.line([path(v / 200) for v in range(int(u * 200), 400)], WHITE, 4, 0.45, [4, 14])
        p = path(u)
        tr = min(1, min(abs(u - 0.5), u, 1 - u) / 0.03)
        sg = 1 if dn else -1
        a = -sg * 0.47 * tr
        with At(c, p, a, 1.05):
            c.line([(-20, 0), (-58, -6 if 0 else 0)], INK, 5)
            poly(c, [(-10, -9), (-62, -70), (-40, -70), (26, -9)], (0.93, 0.60, 0.20))
            poly(c, [(-10, 9), (-62, 70), (-40, 70), (26, 9)], (0.93, 0.60, 0.20), 0.55)
            c.rrect(-96, -20, 196, 40, 20, fill=AMB)
            poly(c, [(-88, -8), (-128, -44), (-108, -44), (-66, -8)], (0.93, 0.60, 0.20))
            c.circ(80, 0, 7, fill=INK)
            z = -22 if dn else 22
            bx = 34 + (16 if dn else -16) * tr
            c.rrect(bx - 20, -9, 40, 18, 5, fill=INK)
            c.circ(-52, 0, 8 + (0 if dn else 7), fill=THINK)
        if u < 0.02 or u > 0.98:
            pass
        c.arrow(p[0] - 10, p[1] + (60 if dn else -60), p[0] - 10, p[1] + (150 if dn else -150), THINK if dn else GRN, 10, 30)
        c.c.restore()
        c.text(24, 56, 'down: a little heavier than water' if dn else 'up: a little lighter than water', 38, THINK if dn else GRN, True)
        c.text(1216, 56, f'depth {1000*Z(u):.0f} m', 36, INK, True, 'r')
        fr.append(c.arr())
    fr = fr[24:] + fr[:24]
    write_gif(fr, GIF + 'B1_part2_slide32_topic5_glide.gif', 18, 128, dither='none')

# FIGURE B1_part2_slide26_topic5_opener.gif
#        B1, part 2, slide 26 "Mud, waves, deep water" | topic B1.5 Tracks, boats, submarines
#        only this one: python3 B1/B1_part2_animations_ground_and_water.py o5
if do('o5'):
    S = 900
    N = 96
    fr = []
    r = np.random.default_rng(3)
    pt = r.uniform(0, 1, (70, 4))
    T1 = (0.27, 0.78, 0.80)
    yy, xx = np.mgrid[0:S, 0:S].astype(np.float32)
    BG = np.array(DKB, np.float32)
    for k in range(N):
        u = k / N
        P0 = (470 + 70 * s_(2 * pi * u), 360 + 46 * s_(4 * pi * u))
        a = 0.10 * c_(2 * pi * u)
        # light cone from the front lamp
        L = (P0[0] - 150 * c_(a), P0[1] + 36 + 150 * s_(a) * 0)
        dx, dy = xx - L[0], yy - L[1]
        rr = np.hypot(dx, dy) + 1
        ang = np.arctan2(dy, -dx)
        g_ = np.exp(-(((ang - 0.42) / 0.26) ** 4)) * np.clip(1 - rr / 520, 0, 1) ** 1.2 * np.clip(rr / 30, 0, 1)
        im = BG + g_[..., None] * np.array([70, 92, 86], np.float32)
        im = np.clip(im, 0, 255).astype(np.uint8)
        edge = np.clip(np.minimum(np.minimum(xx, S - 1 - xx), np.minimum(yy, S - 1 - yy)) / 60, 0, 1)[..., None]
        im = (im * edge + BG * (1 - edge)).astype(np.uint8)
        c = from_arr(im)
        for x, y, z, w in pt:
            yy_ = (y * S + (20 + 30 * z) * s_(2 * pi * (u + w))) % S
            xx_ = x * S + 40 * s_(2 * pi * (u + w) + 1)
            c.circ(60 + xx_ * 0.86, 60 + yy_ * 0.86, 1.6 + 2.4 * z, fill=(0.55, 0.72, 0.76), a=0.25 + 0.35 * z)
        sf = [(x, 790 + 16 * s_(x / 90) + 9 * s_(x / 37 + 1)) for x in range(70, 840, 10)]
        c.line(sf, (0.45, 0.55, 0.60), 6)
        # tether
        c.line(
            [
                (P0[0] + 60 + v * (300 - (P0[0] - 470) * 0.0) * 1.0, P0[1] - 70 - v * 230 - 46 * s_(pi * v) + 16 * s_(6 * v + 2 * pi * u))
                for v in np.linspace(0, 1, 30)
            ],
            AMB,
            5,
            0.9,
        )
        with At(c, P0, a, 1.25):
            c.rrect(-120, -78, 240, 58, 22, fill=AMB)
            c.rrect(-112, -20, 224, 16, 5, fill=(0.36, 0.45, 0.52))
            for s in (-1, 1):
                c.rrect(s * 96 - 9, -20, 18, 96, 5, fill=(0.36, 0.45, 0.52))
            c.rrect(-74, -2, 150, 50, 24, fill=T1)
            c.circ(-50, 23, 20, fill=(0.80, 0.92, 0.94))
            c.circ(-50, 23, 9, fill=INK)
            c.rrect(-118, 68, 236, 12, 5, fill=(0.36, 0.45, 0.52))
            for x in (20,):
                c.circ(x + 44, 23, 30, stroke=(0.55, 0.64, 0.70), w=6)
                th = k * 0.9
                [c.line([(x + 44, 23), (x + 44 + 26 * c_(th + j * pi * 2 / 3), 23 + 26 * s_(th + j * pi * 2 / 3))], (0.62, 0.57, 0.95), 8) for j in range(3)]
            c.circ(-112, 28, 11, fill=(1, 0.95, 0.75))
        for j in range(9):
            v = (u * 2 + j / 9) % 1
            c.circ(
                P0[0] + 150 + 20 * s_(6 * v + j) + v * 30,
                P0[1] + 30 - v * 330,
                (3 + j % 3 * 2) * (1 + v * 0.6),
                stroke=(0.75, 0.88, 0.90),
                w=2.5,
                a=0.8 * (1 - v),
            )
        # fish
        for j, (fy, sp, of, sz) in enumerate(((620, 1, 0.0, 1.0), (665, 1, 0.10, 0.8), (580, 1, 0.2, 0.7))):
            v = (u * sp + of) % 1
            x = 980 - v * 1080
            y = fy + 14 * s_(2 * pi * v * 3)
            fade = np.clip(min(x - 60, 840 - x) / 70, 0, 1)
            if fade > 0:
                w = s_(2 * pi * u * 14 + j)
                poly(c, [(x - 26 * sz, y), (x, y - 13 * sz), (x + 24 * sz, y), (x, y + 13 * sz)], ACT, fade)
                poly(c, [(x + 20 * sz, y), (x + 42 * sz, y - 13 * sz + 6 * w), (x + 42 * sz, y + 13 * sz + 6 * w)], ACT, fade)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide26_topic5_opener.gif', 16, 128, dither='none')
