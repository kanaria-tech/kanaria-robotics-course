import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from canvas2d import *

do = do_(sys.argv[1:])


# ---- quadrature encoder
def disc(c, o, R, th, n=16, bg=LT, fg=INK):
    c.circ(*o, R, fill=fg)
    k = c.c
    for i in range(n):
        a = th + 2 * pi * i / n
        k.new_sub_path()
        k.arc(o[0], o[1], R * 0.93, -a - pi / n / 2 * 1.0, -a + pi / n / 2 * 1.0)
        k.arc_negative(o[0], o[1], R * 0.66, -a + pi / n / 2, -a - pi / n / 2)
        k.close_path()
        c.col(bg)
        k.fill()
    c.circ(*o, R * 0.16, fill=bg)
    c.circ(*o, R * 0.07, fill=GRY)


def gate(a, n=16):
    return ((a * n / (2 * pi) + 0.25) % 1) < 0.5


# FIGURE A3_part1_slide07_topic1_enc.gif
#        A3, part 1, "An encoder counts slots" | topic A3.1 Sensing the robot itself
#        only this one: python3 A3/A3_part1_animations_2d.py enc
if do('enc'):
    W, H = 1240, 620
    fr = []
    n = 16
    o = (250, 325)
    R = 215
    Aa = 0.0
    Ab = 2 * pi / n * 2.25
    T = 170
    th = []
    x = 2 * pi / n / 8  # start between two changes of the signals
    for f in range(T):
        w = 0.030 * (1 if 1 <= f < 77 else -1 if 92 <= f < 168 else 0)  # as far back as forth, so that the loop closes
        x += w
        th.append(x)
    th = np.array(th)
    # the counter sees only the two signals: state 2 A + B, and one step for each change (the table of A3.G1)
    X_ = None
    STEP = [0, -1, +1, X_, +1, 0, X_, -1, -1, X_, 0, +1, X_, +1, -1, 0]
    st = [2 * int(gate(v - Aa)) + int(gate(v - Ab)) for v in th]
    cnt = np.cumsum([0] + [STEP[4 * a + b] for a, b in zip(st, st[1:])])
    print('enc: largest count', cnt.max(), 'last count', cnt[-1], 'angle says', math.floor(th.max() * n / (2 * pi) * 4))
    for f in range(T):
        c = Cv(W, H)
        c.rrect(1, 1, 520, H - 2, 18, fill=LT)
        c.rrect(541, 1, 698, H - 2, 18, fill=LT)
        disc(c, o, R, -th[f] if 0 else th[f])
        for a, l, col in ((Aa, 'A', SENSE), (Ab, 'B', ACT)):
            on = gate(th[f] - a)
            p = (o[0] + R * 0.80 * c_(a), o[1] - R * 0.80 * s_(a))
            c.circ(*p, 17, fill=col if on else WHITE, stroke=col, w=5)
            q = (o[0] + R * 1.17 * c_(a), o[1] - R * 1.17 * s_(a))
            c.text(q[0], q[1] + 14, l, 42, col, True, 'c')
        d = 0 if f == 0 else th[f] - th[f - 1]
        c.text(24, 48, 'turning left' if d > 1e-6 else 'turning right' if d < -1e-6 else 'standing still', 34, INK, True)
        x0, x1 = 600, 1210
        N = 95
        for l, a, yy, col in (('A', Aa, 150, SENSE), ('B', Ab, 290, ACT)):
            c.text(560, yy + 12, l, 42, col, True)
            pts = []
            prev = None
            for j in range(N):
                k = f - (N - 1) + j
                if k < 0:
                    continue
                v = gate(th[k] - a)
                X = x0 + 10 + (x1 - x0 - 20) * j / (N - 1)
                Y = yy - 42 if v else yy + 42
                if prev is not None and prev != Y:
                    pts.append((X, prev))
                pts.append((X, Y))
                prev = Y
            if len(pts) > 1:
                c.line(pts, col, 5)
        c.text(560, 400, 'count', 30, GRY)
        c.text(560, 470, mi(cnt[f]), 76, INK, True)
        c.text(760, 440, 'one slot = 4 counts', 30, GRY)
        c.text(760, 478, '16 slots = 64 counts per turn', 30, GRY)
        c.text(560, 560, 'A changes first: left.' if d > 1e-6 else 'B changes first: right.' if d < -1e-6 else 'No change: no counts.', 34, INK, True)
        fr.append(c.arr())
    fr = fr[60:] + fr[:60]
    write_gif(fr, GIF + 'A3_part1_slide07_topic1_enc.gif', 20, 64, dither='none')
# ---- odometry on a square

# FIGURE A3_part1_slide10_topic1_odo.gif
#        A3, part 1, "One per cent on one wheel, 70 centimetres in the end" | topic A3.1 Sensing the robot itself
#        only this one: python3 A3/A3_part1_animations_2d.py odo
if do('odo'):
    W, H = 1240, 640
    b = 0.16
    dt = 0.05
    v = 0.4
    L = 2.0
    turn = pi / 2
    seq = []
    for s in range(4):
        seq += [(v, 0)] * int(L / v / dt) + [(0, 1.2)] * int(round(turn / 1.2 / dt))
    P = [(0.0, 0.0, 0.0)]
    O = [(0.0, 0.0, 0.0)]
    r = np.random.default_rng(2)
    for i, (vv, w) in enumerate(seq):
        w_ = turn / int(round(turn / 1.2 / dt)) / dt if w else 0
        vl, vr = vv - w_ * b / 2, vv + w_ * b / 2
        el, er = 1.0, 1.010  # right wheel 1% larger than believed
        x, y, t = P[-1]
        vL, vR = vl * el, vr * er
        vm, wm = (vL + vR) / 2, (vR - vL) / b
        P.append((x + vm * c_(t) * dt, y + vm * s_(t) * dt, t + wm * dt))
        x, y, t = O[-1]
        O.append((x + vv * c_(t) * dt, y + vv * s_(t) * dt, t + w_ * dt))
    P, O = np.array(P), np.array(O)
    print('odometry closing error m', np.hypot(*P[-1, :2]).round(2), 'heading', np.degrees(P[-1, 2] - O[-1, 2]).round(1))
    X = lambda p: (235 + p[0] * 195, 530 - p[1] * 195)
    fr = []
    mv = lambda t: -t
    for f in list(range(0, len(P), 4)):
        c = Cv(W, H)
        c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
        for q in range(-1, 4):
            c.line([X((q, -0.3)), X((q, 2.65))], LINE, 1.5)
        for q in range(0, 3):
            c.line([X((-1, q)), X((3.0, q))], LINE, 1.5)
        if f > 3:
            c.line([X(p) for p in O[: f + 1 : 3]], SENSE, 6, 0.9, [4, 13])
            c.line([X(p) for p in P[: f + 1 : 3]], ACT, 7)
        c.bot(*X(O[f]), -O[f, 2], 26, a=0.35)
        c.bot(*X(P[f]), -P[f, 2], 28)
        x0 = 850
        c.text(x0, 64, 'Where the robot', 38, SENSE, True)
        c.text(x0, 106, 'believes it is', 38, SENSE, True)
        c.text(x0, 146, 'counted from the wheels', 29, GRY)
        c.text(x0, 226, 'Where it really is', 38, ACT, True)
        c.text(x0, 266, 'right wheel 1% larger', 29, GRY)
        c.text(x0, 302, 'than the program thinks', 29, GRY)
        e = np.hypot(*(P[f, :2] - O[f, :2]))
        c.text(x0, 420, 'error now', 30, GRY)
        c.text(x0, 484, f'{e*100:.0f} cm', 66, ACT if e > 0.1 else INK, True)
        c.text(x0, 560, f'driven: {min(f*dt*v*1.0,99) if 0 else np.hypot(*np.diff(O[:f+1,:2],axis=0).T).sum():.1f} m', 34, GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_slide10_topic1_odo.gif', 20, 64, dither='none', hold_last=30)
# ---- accelerometer : mass on springs

# FIGURE A3_part1_slide11_topic1_acc.gif
#        A3, part 1, "An accelerometer is a weight on springs" | topic A3.1 Sensing the robot itself
#        only this one: python3 A3/A3_part1_animations_2d.py acc
if do('acc'):
    W, H = 1240, 640
    fr = []

    def box(c, o, S, ang, dx, dy, lab, val, sub, col):
        """box tilted by ang, mass displaced dx,dy in box axes (px), y up"""
        k = c.c
        k.save()
        k.translate(*o)
        k.rotate(-ang)
        c.rrect(-S, -S, 2 * S, 2 * S, 20, fill=WHITE, stroke=INK, lw=7)
        m = (dx, -dy)

        def spr(a, b, n=7):
            v = np.array(b, float) - a
            L = np.hypot(*v)
            u = v / L
            p = np.array([-u[1], u[0]])
            pts = [a] + [tuple(np.array(a) + v * (0.12 + 0.76 * i / (2 * n)) + p * (9 if i % 2 else -9)) for i in range(2 * n + 1)] + [b]
            c.line(pts, GRY, 4)

        R = 36
        spr((-S, 0), (m[0] - R, m[1]))
        spr((S, 0), (m[0] + R, m[1]))
        spr((0, -S), (m[0], m[1] - R))
        spr((0, S), (m[0], m[1] + R))
        c.circ(*m, R, fill=col)
        k.restore()

    N = 150
    for f in range(N):
        u = f / N
        c = Cv(W, H)
        # 1 standing, tilting slowly
        a = math.radians(28) * max(0, s_(2 * pi * u))
        g = 52
        panel(c, 0, 400, H, 'Standing, then tilted', 'the mass sags', INK)
        box(c, (200, 300), 118, a, -g * s_(a) * 1, -g * c_(a), '', 0, '', AMB)
        ax_, az_ = s_(a), c_(a)
        c.text(24, 520, f'along the floor {ax_:.2f} g', 31, INK, True)
        c.text(24, 566, f'upwards {az_:.2f} g', 31, INK, True)
        c.text(24, 612, f'tilt {math.degrees(a):.0f}°', 31, SENSE, True)
        # 2 accelerating sideways
        ac = 0.6 * s_(2 * pi * u)
        X = 200 + 70 * (-s_(2 * pi * u))
        panel(c, 420, 400, H, 'Pushed to the side', 'the mass stays behind', INK)
        box(c, (420 + X, 300), 118 * 0.86, 0, -g * ac, -g, '', 0, '', AMB)
        c.text(444, 520, mi(f'along the floor {ac:.2f} g').replace('−0.00', '0.00'), 31, INK, True)
        c.text(444, 566, 'upwards 1.00 g', 31, INK, True)
        c.text(444, 612, 'or is it tilted?', 31, ACT, True)
        # 3 free fall
        uu = (u * 2) % 1
        fall = 0.15 < uu < 0.62
        t = (uu - 0.15) / 0.47 if fall else 0
        Y = 190 + (230 * t * t if fall else (0 if uu <= 0.15 else 230 * (1 - ease((uu - 0.62) / 0.38))))
        panel(c, 840, 400, H, 'Falling', 'the mass floats', INK)
        s = 0 if fall and t > 0.12 else g * (1 - min(1, t / 0.12)) if fall else g
        box(c, (1040, min(Y + 20, 372)), 84, 0, 0, -s, '', 0, '', AMB)
        c.text(864, 566, f'upwards {0 if s<3 else s/g:.2f} g', 31, INK, True)
        c.text(864, 612, 'falling' if fall else 'held by a hand', 31, SENSE if fall else GRY, True)
        fr.append(c.arr())
    fr = fr[38:] + fr[:38]
    write_gif(fr, GIF + 'A3_part1_slide11_topic1_acc.gif', 20, 64, dither='none')
# ---- collision seen in the motor torque

# FIGURE A3_part1_slide15_topic1_coll.gif
#        A3, part 1, "A motor can feel, too" | topic A3.1 Sensing the robot itself
#        only this one: python3 A3/A3_part1_animations_2d.py coll
if do('coll'):
    W, H = 1240, 640
    I, B, TG = 0.128, 0.1, 3.5316
    dt = 0.0005
    T = 3.2
    q = w = 0.0
    q = math.radians(-60)
    Q = []
    U = []
    M = []
    stop = None
    A0, A1 = math.radians(-60), math.radians(50)
    Tm = 2.2
    wall = math.radians(18)
    r = np.random.default_rng(0)
    hold = None
    Fm = []
    for k in range(int(T / dt)):
        t = k * dt
        s = min(1, max(0, (t - 0.4) / Tm))
        p = 10 * s**3 - 15 * s**4 + 6 * s**5
        pd = (30 * s**2 - 60 * s**3 + 30 * s**4) / Tm * (0 < s < 1)
        pa = (60 * s - 180 * s * s + 120 * s**3) / Tm**2 * (0 < s < 1)
        rq, rv, ra = A0 + (A1 - A0) * p, (A1 - A0) * pd, (A1 - A0) * pa
        if hold is not None:
            rq, rv, ra = hold, 0, 0
        mod = I * ra + B * rv + TG * c_(rq)
        tau = mod + 60 * (rq - q) + 5 * (rv - w)
        seen = tau + r.normal() * 0.05  # what the program measures
        fc = 0
        if q > wall and stop is None or (stop is not None and q > wall):
            fc = -(260 * (q - wall))
        if stop is None and abs(seen - mod) > 1.5 and t > 0.5:
            stop = t
            hold = q - math.radians(9)
        w += dt * (tau + fc - B * w - TG * c_(q)) / I
        q += dt * w
        Q.append(q)
        U.append(seen)
        M.append(mod)
        Fm.append(-fc / 0.4)
    Q, U, M = map(np.array, (Q, U, M))
    touch, turn, n_ = (np.where(Q > wall)[0][0] + 1) * dt, (int(np.argmax(Q)) + 1) * dt, int(stop / dt)  # Q[k] is the angle after step k
    print(f'touch {touch:.4f} s, alarm {stop:.4f} s, {(stop - touch) * 1000:.1f} ms later; it turns round {(turn - stop) * 1000:.1f} ms after the alarm, {(turn - touch) * 1000:.1f} ms after the touch')
    print(f'push on the hand at the alarm {Fm[n_]:.1f} N, largest push {max(Fm):.1f} N, hand pushed away {(Q.max() - wall) * 400:.1f} mm, measured torque {U.min():.1f} to {U.max():.1f} Nm')
    fr = []
    for f in range(int(T * 20) + 1):
        k = min(int(f / 20 / dt), len(Q) - 1)
        t = k * dt
        c = Cv(W, H)
        panel(c, 0, 560, H, 'The arm meets a hand', 'no force sensor anywhere')
        panel(c, 580, 660, H, 'Torque of the motor', 'measured through its current')
        o = (110, 372)
        S = 262
        cr = c.c  # the hand touches the upper edge of the arm (34 thick) at the angle where the simulated force begins, 0.4 m = S from the joint
        cr.save()
        cr.translate(*o)
        cr.rotate(-max(wall, Q[k]))
        c.rrect(S - 22, -17 - 54, 150, 54, 24, fill=(0.93, 0.72, 0.58))
        [c.rrect(S - 60, -17 - 11 - 13 * j, 60, 11, 5, fill=(0.93, 0.72, 0.58)) for j in range(4)]
        cr.restore()
        e = (o[0] + S * c_(Q[k]), o[1] - S * s_(Q[k]))
        c.line([o, e], ACT if stop is None or t < stop else SENSE, 34)
        c.circ(*o, 28, fill=INK)
        c.circ(*o, 10, fill=WHITE)
        x0, y0, pw, ph = 640, 150, 560, 330
        Xx = lambda s: x0 + pw * s / T
        Y = lambda v: y0 + ph * (8 - v) / 20  # from -12 to 8 Nm: the motor also pulls backwards
        c.line([(x0, y0), (x0, y0 + ph)], LINE, 3)
        c.line([(x0, Y(0)), (x0 + pw, Y(0))], LINE, 3)
        [c.text(x0 - 10, Y(v) + 9, str(v).replace('-', '−'), 26, GRY, False, 'r') for v in (5, 0, -5, -10)]
        c.text(x0 + 14, y0 + 8, 'Nm', 26, GRY)
        j = [i for i in range(0, k + 1, 2) if i % 30 == 0 or 0 < i * dt - touch < 0.1]  # every 15 ms, and every 1 ms around the collision: the pull backwards is short
        if len(j) > 2:
            c.line([(Xx(i * dt), Y(M[i])) for i in j], GRY, 5, 1, [4, 9])
            c.line([(Xx(i * dt), Y(U[i])) for i in j], ACT, 5)
        c.line([(660, 542), (700, 542)], ACT, 6)
        c.text(712, 552, 'measured', 30, INK)
        c.line([(900, 542), (940, 542)], GRY, 6, 1, [4, 9])
        c.text(952, 552, 'expected (model)', 30, INK)
        c.text(604, 612, 'Difference too large: go back!' if stop and t >= stop else 'Both agree: carry on.', 36, ACT if stop and t >= stop else GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_slide15_topic1_coll.gif', 20, 80, dither='none', hold_first=6, hold_last=30)


# ---- stereo
def cube(c, X, p, s, col):
    f = [(p[0] - s, p[1]), (p[0] + s, p[1]), (p[0] + s, p[1] + 2 * s), (p[0] - s, p[1] + 2 * s)]
    poly(c, [X(q) for q in f], col)


# FIGURE A3_part1_topic2_two_cameras.gif
#        A3, part 1, "Two cameras measure distance" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_animations_2d.py stereo
if do('stereo'):
    W, H = 1240, 640
    fr = []
    f_ = 700.0
    b = 0.12
    N = 120
    for k in range(N):
        Z = 1.35 + 0.85 * c_(2 * pi * k / N)
        xo = 0.05
        d = f_ * b / Z
        c = Cv(W, H)
        panel(c, 0, 500, H, 'Seen from above', '12 cm apart (drawn wider)')
        X = lambda p: (240 + p[0] * 330, 560 - p[1] * 185)
        for sx, col in ((-1, SENSE), (1, THINK)):
            o = X((sx * b * 1.0, 0))
            t = X((xo, Z))
            c.line([o, t], col, 4, 0.8)
            c.rrect(o[0] - 26, o[1] - 8, 52, 34, 8, fill=INK)
            c.circ(o[0], o[1] - 10, 13, fill=col)
        t = X((xo, Z))
        c.rrect(t[0] - 26, t[1] - 26, 52, 52, 8, fill=AMB)
        c.arrow(440, 555, 440, t[1], GRY, 3, 14)
        c.text(428, (555 + t[1]) / 2 + 10, f'{Z:.2f} m', 32, INK, True, 'r')
        xs = []
        for i, (sx, nm, col) in enumerate(((-1, 'left camera', SENSE), (1, 'right camera', THINK))):
            y = 12 + i * 206
            c.rrect(520, y, 480, 194, 14, fill=(0.80, 0.85, 0.88))
            poly(c, [(520, y + 130), (1000, y + 130), (1000, y + 194), (520, y + 194)], (0.62, 0.67, 0.71))
            u = (xo - sx * b / 2) / Z * f_
            ux = 760 + u * 0.62
            xs.append(ux)
            h = 0.085 / Z * f_ * 0.62
            c.rrect(ux - h, y + 118 - h, 2 * h, 2 * h, 6, fill=AMB)
            c.text(534, y + 34, nm, 29, INK, True)
            c.line([(760, y + 4), (760, y + 190)], WHITE, 2, 0.8)
        y = 424
        c.rrect(520, y, 480, 204, 14, fill=LT)
        c.line([(xs[0], y + 40), (xs[0], y + 92)], SENSE, 6)
        c.line([(xs[1], y + 40), (xs[1], y + 92)], THINK, 6)
        c.arrow((xs[0] + xs[1]) / 2, y + 66, xs[0] - 3, y + 66, ACT, 4, 14)
        c.arrow((xs[0] + xs[1]) / 2, y + 66, xs[1] + 3, y + 66, ACT, 4, 14)
        c.text(760, y + 140, f'shift {d:.0f} pixels', 40, ACT, True, 'c')
        c.text(760, y + 180, 'between the two pictures', 29, GRY, False, 'c')
        c.rrect(1020, 12, 218, 616, 14, fill=LT)
        c.text(1040, 60, 'near:', 34, INK, True)
        c.text(1040, 98, 'large shift', 30, GRY)
        c.text(1040, 160, 'far:', 34, INK, True)
        c.text(1040, 198, 'small shift', 30, GRY)
        c.text(1040, 300, 'distance', 30, GRY)
        c.text(1040, 338, '= f × b / shift', 30, INK, True)
        c.text(1040, 396, '700 × 0.12', 30, GRY)
        c.text(1040, 432, f'/ {d:.0f}', 30, GRY)
        c.text(1040, 494, f'= {f_*b/round(d):.2f} m', 40, ACT, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_topic2_two_cameras.gif', 20, 96, dither='none')
# ---- ultrasonic

# FIGURE A3_part1_slide28_topic2_sonar.gif
#        A3, part 1, "Ultrasonic: send a sound, wait for the echo" | topic A3.2 Sensing the world
#        only this one: python3 A3/A3_part1_animations_2d.py sonar
if do('sonar'):
    W, H = 1240, 640
    fr = []
    N = 96

    def wave(c, o, ax, t, refl, col, ap=0.26):
        pass

    for k in range(N):
        c = Cv(W, H)
        L = 300
        sp = 9.0
        for i, (t1, t2, col, ang) in enumerate(
            (
                ('Straight wall', 'the echo comes back', GRN, 0),
                ('Turned wall', 'the echo goes elsewhere', ACT, math.radians(33)),
                ('Curtain or foam', 'the echo is swallowed', ACT, 0),
            )
        ):
            x = i * 420
            panel(c, x, 400, H, t1, t2, INK)
            o = np.array((x + 62, 340))
            wx = x + 345
            k_ = c.c
            k_.save()
            k_.rectangle(x + 4, 100, 392, 440)
            k_.clip()
            wc = np.array((wx, 340.0))
            wd = np.array((s_(ang), -c_(ang))) if ang else np.array((0, -1.0))
            wn = np.array((-c_(ang), -s_(ang))) if ang else np.array((-1.0, 0))
            for ph in range(3):
                r = k * sp - ph * 20
                ap = 0.27
                if r <= 2 or r > 950:
                    continue
                for sg in (1, 0):
                    pts = []
                    al = 1
                    for a in np.linspace(-ap, ap, 22):
                        d = np.array((c_(a), s_(a)))
                        den = d @ wn
                        hit = ((wc - o) @ wn) / den if abs(den) > 1e-6 else 1e9
                        p = o + d * min(r, hit)
                        if r > hit and hit > 0:
                            if i == 2:
                                continue
                            dr = d - 2 * (d @ wn) * wn
                            p = p + dr * (r - hit)
                            if sg == 0:
                                pts.append(p)
                        elif sg == 1:
                            pts.append(p)
                    if len(pts) > 1:
                        c.line([tuple(p) for p in pts], SENSE if sg else THINK, 5, max(0.12, 1 - r / 900))
            if i == 2:
                for j in range(14):
                    yy = 130 + j * 30
                    c.line([(wx + 10 * s_(j * 1.0), yy), (wx + 10 * s_((j + 1) * 1.0), yy + 30)], GRY, 16)
            else:
                a, b = wc - wd * 185, wc + wd * 185
                c.line([tuple(a), tuple(b)], INK, 16)
            k_.restore()
            c.rrect(x + 16, 306, 46, 68, 10, fill=INK)
            c.circ(x + 62, 324, 11, fill=SENSE)
            c.circ(x + 62, 356, 11, fill=THINK)
            back = (2 * (wx - x - 62)) / sp
            got = k > back + 2 and i == 0
            c.text(
                x + 24,
                588,
                'echo after 5.8 ms' if got else 'waiting …' if k < 72 or i == 0 else 'no echo',
                36,
                GRN if got else GRY if k < 72 or i == 0 else ACT,
                True,
            )
            c.text(x + 24, 624, 'distance 1.00 m' if got else '' if k < 72 or i == 0 else '“the way is free”', 30, INK)
        fr.append(c.arr())
    write_gif(fr, GIF + 'A3_part1_slide28_topic2_sonar.gif', 18, 80, dither='none', hold_last=26)
