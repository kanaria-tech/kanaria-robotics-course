import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from B1_part1_drawing_robots_from_above import *

do = do_(sys.argv[1:]) if __name__ == "__main__" else (lambda n: False)


def ik(hip, foot, l1, l2, bend=1):
    """two-link leg, screen coordinates (y down). returns knee"""
    dx, dy = foot[0] - hip[0], foot[1] - hip[1]
    r = min(math.hypot(dx, dy), l1 + l2 - 1e-3)
    a = math.atan2(dy, dx)
    q = math.acos(max(-1, min(1, (l1 * l1 + r * r - l2 * l2) / (2 * l1 * r))))
    return (hip[0] + l1 * c_(a + bend * q), hip[1] + l1 * s_(a + bend * q))


def leg(c, hip, foot, l1, l2, bend, col, w, al=1, sole=True):
    k = ik(hip, foot, l1, l2, bend)
    c.line([hip, k, foot], col, w, al)
    c.circ(*k, w * 0.62, fill=col, a=al)
    c.circ(*foot, w * 0.62, fill=col, a=al)


def centre_of_mass(c, x, y, r=15):
    """black and white disc, as in A5 and B4"""
    k = c.c
    c.circ(x, y, r, fill=WHITE)
    for a in (0, pi):
        k.move_to(x, y)
        k.arc(x, y, r, a, a + pi / 2)
        k.close_path()
        c.col(INK)
        k.fill()
    c.circ(x, y, r, stroke=INK, w=3)


def human(c, x, yg, sc, com, footA, footB, liftB=0, tilt=0, col=SENSE, colB=THINK, al=1.0, pushed=False, armsw=0):
    """biped from the side; com height .9 m; feet in metres (x); yg = ground (px)"""
    X = lambda px, pz: (x + px * sc, yg - pz * sc)
    hip = X(com, 0.86)
    for f, l, cl in ((footB, liftB, colB), (footA, 0, col)):
        leg(c, hip, (X(f, l + 0.035)), 0.43 * sc, 0.43 * sc, -1, cl, 13, al)
        q = X(f, l + 0.012)
        c.rrect(q[0] - 9, q[1] - 9, 40, 13, 5, fill=cl, a=al)
    top = (hip[0] + s_(tilt) * 0.50 * sc, hip[1] - c_(tilt) * 0.50 * sc)
    sh = (hip[0] + s_(tilt) * 0.45 * sc, hip[1] - c_(tilt) * 0.45 * sc)
    for s, cl in ((-1, colB), (1, col)):
        h = (sh[0] + s * armsw * 0.30 * sc + 10, sh[1] + 0.42 * sc)
        e = ik(sh, h, 0.23 * sc, 0.22 * sc, 1)
        c.line([sh, e, h], cl, 9, al)
    TO = (0.27, 0.35, 0.42)
    c.line([hip, top], TO, 34, al)
    c.circ(top[0] + s_(tilt) * 0.15 * sc + 3, top[1] - 0.15 * sc, 0.105 * sc, fill=TO, a=al)
    c.circ(top[0] + s_(tilt) * 0.15 * sc + 0.06 * sc, top[1] - 0.16 * sc, 5, fill=AMB, a=al)
    centre_of_mass(c, hip[0], hip[1], 13)


# FIGURE B1_part2_slide06_topic3_tri.gif
#        B1, part 2, slide 6 "The safe way: always three feet" | topic B1.3 Legs and humanoids | book: Figure 11.2 (page 161)
#        only this one: python3 B1/B1_part2_animations_walking.py tri
if do('tri'):
    # crawl gait: always three feet on the ground; the body moves so that its centre stays inside the triangle
    W, H = 1240, 620
    hip = np.array([(0.30, 0.17), (0.30, -0.17), (-0.30, 0.17), (-0.30, -0.17)])
    order = [2, 0, 3, 1]
    S = 0.26
    sc = 640.0
    F = 60  # frames per leg
    F = 26
    feet = hip.copy()
    feet[2] += (-S * 0.375 + S * 0, 0)
    # start offsets so that the cycle is periodic
    off = {2: -0.375, 0: -0.125, 3: 0.125, 1: 0.375}
    for i in range(4):
        feet[i] = hip[i] + np.array([S * (-off[i]) * 0 + S * (off[i]), 0])

    def closest(p, T, mg):
        # point nearest to p inside triangle T with margin mg (projected gradient, simple)
        c0 = T.mean(0)
        q = p.copy()
        for _ in range(200):
            worst = None
            for a in range(3):
                A, B = T[a], T[(a + 1) % 3]
                n = np.array([-(B - A)[1], (B - A)[0]])
                n = n / np.linalg.norm(n)
                n = n if (c0 - A) @ n > 0 else -n
                d = (q - A) @ n
                if worst is None or d < worst[0]:
                    worst = (d, n)
            if worst[0] >= mg - 1e-6:
                break
            q = q + worst[1] * (mg - worst[0])
        return q, worst[0]

    def margin(q, T):
        c0 = T.mean(0)
        m = 9
        for a in range(3):
            A, B = T[a], T[(a + 1) % 3]
            n = np.array([-(B - A)[1], (B - A)[0]])
            n = n / np.linalg.norm(n)
            n = n if (c0 - A) @ n > 0 else -n
            m = min(m, (q - A) @ n)
        return m

    seqs = []
    bx = 0.0
    for ph in range(12):
        i = order[ph % 4]
        T = np.array([feet[j] for j in range(4) if j != i])
        nom = np.array([S * (ph + 0.5) / 4 - S / 8 * 0 - S * 0.0, 0])
        tgt, _ = closest(nom, T, 0.045)
        seqs.append((i, feet.copy(), T.copy(), tgt))
        feet = feet.copy()
        feet[i] = feet[i] + (S, 0)
    fr = []
    mins = []
    for ph in range(4, 8):
        i, ft, T, tgt = seqs[ph]
        prev = seqs[ph - 1][3]
        for k in range(F):
            u = k / F
            a = ease(min(1, u / 0.42))
            com = prev + (tgt - prev) * a
            sw = max(0, min(1, (u - 0.42) / 0.58))
            f = ft.copy()
            f[i] = ft[i] + np.array([S * ease(sw), 0])
            air = 0 < sw < 1
            cam = S * (ph + u) / 4 + 0.02
            c = Cv(W, H)
            c.rrect(1, 1, 858, H - 2, 18, fill=LT)
            X = lambda p: (430 + (p[0] - cam) * sc, H / 2 + 16 - p[1] * sc)
            clipbox(c, 3, 3, 854, H - 6)
            grid(c, 3, 3, 854, H - 6, 0.13 * sc, -cam * sc, 16)
            P = [X(p) for p in (T if air else ft[[0, 1, 3, 2]])]
            poly(c, P, GRN, 0.22)
            c.line(P, GRN, 5, 0.9, close=True)
            m = margin(com, T) if air else None
            mins.append(m) if air else None
            o = X(com)
            for j in range(4):
                h = X(com + hip[j] * np.array([0.86, 0.62]))
                c.line([h, X(f[j])], INK, 15, 0.85)
            c.rrect(o[0] - 0.33 * sc, o[1] - 0.115 * sc, 0.66 * sc, 0.23 * sc, 26, fill=SENSE, a=0.55)
            c.rrect(o[0] + 0.30 * sc, o[1] - 0.06 * sc, 0.09 * sc, 0.12 * sc, 10, fill=SENSE, a=0.75)
            for j in range(4):
                up = air and j == i
                c.circ(*X(f[j]), 22 if up else 18, fill=ACT if up else INK, stroke=WHITE, w=3)
            centre_of_mass(c, *o, 19)
            c.c.restore()
            c.text(24, 46, 'Four legs, seen from above', 35, INK, True)
            c.rrect(879, 1, 360, H - 2, 18, fill=LT)
            c.text(903, 60, 'feet on the ground', 30, GRY)
            c.text(903, 130, '3' if air else '4', 64, GRN if air else INK, True)
            c.text(903, 220, 'centre of mass to the', 30, GRY)
            c.text(903, 256, 'edge of the triangle', 30, GRY)
            c.text(903, 322, f'{100*m:.1f} cm' if air else '…', 58, INK, True)
            c.text(903, 420, 'orange:', 30, ACT, True)
            c.text(1012, 420, 'foot in the air', 30, GRY)
            c.text(903, 464, 'green:', 30, GRN, True)
            c.text(990, 464, 'support', 30, GRY)
            centre_of_mass(c, 919, 498, 15)
            c.text(946, 508, 'centre of mass', 30, GRY)
            fr.append(c.arr())
    print('min margin cm', 100 * min(mins))
    fr = fr[18:] + fr[:18]
    write_gif(fr, GIF + 'B1_part2_slide06_topic3_tri.gif', 18, 64, dither='none')

# FIGURE B1_part2_slide07_topic3_walk.gif
#        B1, part 2, slide 7 "The fast way: fall, and catch yourself" | topic B1.3 Legs and humanoids | book: Figure 11.3 (page 161)
#        only this one: python3 B1/B1_part2_animations_walking.py walk
if do('walk'):
    # linear inverted pendulum, periodic walking: step .55 m every .5 s, h=.9 m
    h = 0.9
    T0 = math.sqrt(h / 9.81)
    Ts = 0.5
    L = 0.55
    v0 = L / 2 / (T0 * math.sinh(Ts / 2 / T0)) * math.cosh(Ts / 2 / T0)
    W, H = 1240, 620
    sc = 212.0
    fr = []
    N = 20
    yg = 412
    vv = lambda t: (-L / 2 / T0) * math.sinh(t / T0) + v0 * math.cosh(t / T0)
    xx = lambda t: -L / 2 * math.cosh(t / T0) + v0 * T0 * math.sinh(t / T0)
    print('v min max', vv(Ts / 2), v0, 'mean', L / Ts)
    for s in range(4):
        for k in range(N):
            t = k / N * Ts
            foot = s * L
            com = foot + xx(t)
            u = k / N
            sw = foot - L + 2 * L * ease(u)
            lf = 0.09 * s_(pi * u)
            cam = (s + u) * L - L / 2 + 0.35
            c = Cv(W, H)
            c.rrect(1, 1, W - 2, H - 2, 18, fill=LT)
            clipbox(c, 3, 3, W - 6, yg + 60)
            X = lambda x: 500 + (x - cam) * sc
            for i in range(-6, 14):
                c.line([(X(i * L / 2 + 0.12), yg + 22), (X(i * L / 2 + 0.12) - 22, yg + 44)], LINE, 4)
            c.line([(0, yg + 6), (W, yg + 6)], GRY, 4)
            [c.rrect(X(i * L) - 6, yg + 8, 40, 9, 4, fill=(SENSE if (i % 2 == 0) else THINK), a=0.55) for i in range(s - 2, s + 1)]
            odd = s % 2 == 1
            A_ = (SENSE, THINK) if not odd else (THINK, SENSE)
            c.line([(X(foot), yg), (X(com), yg - 0.86 * sc)], AMB, 4, 1, [4, 12])
            human(c, 500 - cam * sc, yg, sc, com, foot, sw, lf, 0.05, A_[0], A_[1], armsw=(-0.8 + 1.6 * u) * 0.6)
            tx = 'braking: the foot is in front' if com < foot - 0.02 else 'falling: the foot is behind' if com > foot + 0.02 else 'exactly above the foot'
            c.text(760, 70, 'the body is …', 30, GRY)
            c.text(760, 112, tx, 36, GRN if com < foot - 0.02 else ACT if com > foot + 0.02 else INK, True)
            c.text(760, 170, 'speed of the body', 30, GRY)
            c.text(760, 226, f'{vv(t):.2f} m/s', 50, INK, True)
            c.c.restore()
            c.text(24, 46, 'Every step is a small fall', 35, INK, True)
            y0, y1 = 590, 478
            c.line([(40, y0), (1200, y0)], GRY, 3)
            Y = lambda v: y0 - (v - 0.6) / (1.8 - 0.6) * (y0 - y1)
            pts = []
            for q in range(0, 1161, 6):
                tt = (q / 1160) * 4 * Ts
                pts.append((40 + q, Y(vv(tt % Ts))))
            c.line(pts, (0.72, 0.77, 0.81), 6)
            nq = int((s * Ts + t) / (4 * Ts) * 1160 / 6)
            c.line(pts[: nq + 1], ACT, 7) if nq > 1 else None
            c.circ(40 + (s * Ts + t) / (4 * Ts) * 1160, Y(vv(t)), 12, fill=ACT, stroke=WHITE, w=3)
            c.text(44, 468, 'speed', 28, GRY)
            [c.line([(40 + i * 290, y0), (40 + i * 290, y1 - 6)], LINE, 2) for i in range(1, 5)]
            fr.append(c.arr())
    fr = fr[34:] + fr[:34]
    write_gif(fr, GIF + 'B1_part2_slide07_topic3_walk.gif', 20, 64, dither='none')

# FIGURE B1_part2_slide08_topic3_cap.gif
#        B1, part 2, slide 8 "Where do I put my foot?" | topic B1.3 Legs and humanoids | book: Figure 11.4 (page 162)
#        only this one: python3 B1/B1_part2_animations_walking.py cap
if do('cap'):
    h = 0.9
    T0 = math.sqrt(h / 9.81)
    v = 0.5
    P = [
        (0.08, 'Step too short', '8 cm', 'falls forwards', ACT),
        (v * T0, 'Exactly right', '15 cm', 'stands still', GRN),
        (0.23, 'Step too long', '23 cm', 'falls backwards', THINK),
    ]
    W, H = 1240, 600
    sc = 238.0
    yg = 500
    fr = []
    dt = 0.02
    n0 = 16
    n1 = 52
    print('capture', v * T0)
    sim = []
    for p, *_ in P:
        x = 0.0
        vx = v
        o = [(0.5 * T0 * math.sinh(-(n0 - k) * dt / T0), 0, 0) for k in range(n0)]
        ang = None
        for k in range(n1):
            o.append((x, 1, 0) if ang is None else (x, 2, ang))
            if ang is None:
                for _ in range(10):
                    a = (x - p) / T0**2
                    vx += a * dt / 10
                    x += vx * dt / 10
                if abs(x - p) > 0.32:
                    ang = 0.0
                    w = vx / h
            else:
                for _ in range(10):
                    w += 9.81 / h * s_(ang + math.copysign(0.34, x - p)) * dt / 10
                    ang += w * dt / 10
                ang = max(-0.95, min(0.95, ang))
        sim.append(o)
    for k in range(n0 + n1):
        c = Cv(W, H)
        for i, ((p, t, st, res, col), o) in enumerate(zip(P, sim)):
            x0 = i * 420
            panel(c, x0, 400, H, t, 'body: 0.5 m/s, step: ' + st, col)
            clipbox(c, x0 + 3, 90, 394, H - 93)
            com, ph, an = o[k]
            ox = x0 + (40, 150, 290)[i]
            c.line([(x0 + 3, yg + 6), (x0 + 397, yg + 6)], GRY, 4)
            c.line([(ox, yg + 22), (ox + v * T0 * sc, yg + 22)], AMB, 8)
            c.line([(ox + v * T0 * sc, yg + 30), (ox + v * T0 * sc, yg - 14)], AMB, 4, 1, [2, 8])
            if ph == 0:
                u = (k + 1) / n0
                human(c, ox, yg, sc, com, 0, -0.35 + (p + 0.35) * ease(u), 0.08 * s_(pi * u), 0.04, SENSE, THINK)
            else:
                kk = c.c
                kk.save()
                if ph == 2:
                    q = (ox + p * sc, yg)
                    kk.translate(*q)
                    kk.rotate(an)
                    kk.translate(-q[0], -q[1])
                u = min(1, (k - n0) / 14)
                fb = (p - 0.05) * ease(u) if i == 1 else p - 0.06 if ph == 2 else 0
                human(c, ox, yg, sc, com, p, fb, 0.05 * s_(pi * u) if i == 1 else 0, 0.04, THINK, SENSE)
                kk.restore()
            c.c.restore()
            done = (ph == 2) or (i == 1 and k > n0 + 24)
            c.text(x0 + 24, 572, res if done else '', 35, col, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide08_topic3_cap.gif', 18, 64, dither='none', hold_last=26)

# FIGURE B1_part2_slide09_topic3_gait.gif
#        B1, part 2, slide 9 "Walk, trot, gallop" | topic B1.3 Legs and humanoids | book: Figure 11.5 (page 163)
#        only this one: python3 B1/B1_part2_animations_walking.py gait
if do('gait'):
    G = [
        ('Walk', 'slow, 3 feet on the ground', dict(LH=0, LF=0.25, RH=0.5, RF=0.75), 0.75, SENSE, 1.0, 0.22),
        ('Trot', 'two legs, diagonal', dict(LH=0, RF=0, RH=0.5, LF=0.5), 0.5, THINK, 1.6, 0.24),
        ('Gallop', 'fast, sometimes no foot', dict(LH=0, RH=0.12, LF=0.48, RF=0.6), 0.27, ACT, 2.2, 0.26),
    ]
    W, H = 1240, 640
    N = 72
    fr = []
    sc = 330.0
    yg = 330
    nm = ['LF', 'RF', 'LH', 'RH']
    full = dict(LF='left front', RF='right front', LH='left hind', RH='right hind')
    for k in range(N):
        c = Cv(W, H)
        for i, (t, sub, of, duty, col, cyc, st) in enumerate(G):
            x0 = i * 420
            panel(c, x0, 400, H, t, sub, col)
            C_ = (2, 3, 4)[i]
            ph = C_ * k / N
            bz = 0.0 if i == 0 else 0.012 * c_(4 * pi * ph) if i == 1 else 0.035 * c_(2 * pi * (ph - 0.80))
            pit = 0 if i < 2 else 0.13 * s_(2 * pi * (ph - 0.80))
            o = (x0 + 190, yg - (0.31 + bz) * sc)
            clipbox(c, x0 + 3, 92, 394, H - 95)
            sp = st / duty
            gx = ph * sp * sc
            [c.line([(x0 + 400 - ((gx + j * 66) % 462), yg + 18), (x0 + 400 - ((gx + j * 66) % 462) - 16, yg + 34)], LINE, 4) for j in range(7)]
            c.line([(x0 + 3, yg + 5), (x0 + 397, yg + 5)], GRY, 4)
            down = 0
            for j, q in sorted(enumerate(nm), key=lambda z: z[1][0] == 'L'):
                f = (ph - of[q]) % 1
                front = q[1] == 'F'
                near = q[0] == 'L'
                hx = 0.20 if front else -0.20
                hp = (o[0] + (hx * c_(pit)) * sc, o[1] - (hx * s_(pit)) * sc + 8)
                if f < duty:
                    fx = hx + st / 2 - st * f / duty
                    fz = 0
                    down += 1
                else:
                    u = (f - duty) / (1 - duty)
                    fx = hx - st / 2 + st * ease(u)
                    fz = (0.07 if i < 2 else 0.10) * s_(pi * u)
                cl = col if near else tuple(0.5 * np.array(col) + 0.5 * np.array(LT))
                leg(c, hp, (x0 + 190 + (fx) * sc, yg - 5 - fz * sc), 0.18 * sc, 0.185 * sc, 1 if front else 1, cl, 13)
                if j == 1 or j == 3:
                    pass
            with At(c, o, pit):
                c.rrect(-0.255 * sc, -0.075 * sc, 0.51 * sc, 0.15 * sc, 20, fill=col)
                c.rrect(0.215 * sc, -0.12 * sc, 0.15 * sc, 0.11 * sc, 12, fill=col)
                c.circ(0.33 * sc, -0.075 * sc, 5, fill=AMB)
            for j, q in enumerate(nm):
                y = 390 + j * 44
                c.text(x0 + 24, y + 26, full[q], 27, GRY)
                bx = x0 + 150
                bw = 232
                c.rrect(bx, y, bw, 32, 5, fill=WHITE)
                for cy in range(-2, 4):
                    a, b = of[q] + cy, of[q] + cy + duty
                    s0 = (a - (ph % 1) + 0.5) / 1.5
                    s1 = (b - (ph % 1) + 0.5) / 1.5
                    s0, s1 = max(0, s0), min(1, s1)
                    if s1 > s0:
                        c.rrect(bx + s0 * bw, y + 3, max(2, (s1 - s0) * bw), 26, 3, fill=col)
            c.line([(x0 + 150 + 232 / 3, 382), (x0 + 150 + 232 / 3, 562)], INK, 4)
            c.c.restore()
            c.text(x0 + 24, 612, f'feet on the ground: {down}', 31, INK, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'B1_part2_slide09_topic3_gait.gif', 18, 64, dither='none')
