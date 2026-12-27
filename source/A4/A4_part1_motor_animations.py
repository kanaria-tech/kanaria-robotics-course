import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from A4_shared_gear_shapes import *

do = do_(sys.argv[1:])
NC = (0.85, 0.33, 0.25)
SC = (0.30, 0.42, 0.62)


def cond(c, x, y, r, cur, col):
    """wire seen from its end: dot = towards us, cross = away"""
    c.circ(x, y, r, fill=col if abs(cur) > 0.05 else (0.72, 0.76, 0.80))
    if cur > 0.05:
        c.circ(x, y, r * 0.32, fill=WHITE)
    elif cur < -0.05:
        q = r * 0.45
        c.line([(x - q, y - q), (x + q, y + q)], WHITE, r * 0.28)
        c.line([(x - q, y + q), (x + q, y - q)], WHITE, r * 0.28)


def sector(c, o, r0, r1, a0, a1, col, al=1.0):
    k = c.c
    k.new_path()
    k.arc(o[0], o[1], r1, -a1, -a0)
    k.arc_negative(o[0], o[1], r0, -a0, -a1)
    k.close_path()
    c.col(col, al)
    k.fill()


# ---- brushed motor

# FIGURE A4_part1_slide06_topic1_brush.gif
#        A4, part 1, slide 11 "The brushes turn the current round" | A4.1 Motors
#        only this one: python3 A4/A4_part1_motor_animations.py brush
if do('brush'):
    W, H = 1240, 640
    N = 120
    fr = []
    o = (300, 345)
    tq1 = lambda a: abs(c_(a))
    for k in range(N):
        th = 2 * pi * k / N
        c = Cv(W, H)
        panel(c, 0, 600, H, 'Seen from the front', 'red and blue: magnets that do not move')
        sector(c, o, 205, 262, pi - 1.05, pi + 1.05, NC)
        sector(c, o, 205, 262, -1.05, 1.05, SC)
        c.text(o[0] - 233, o[1] + 14, 'N', 44, WHITE, True, 'c')
        c.text(o[0] + 233, o[1] + 14, 'S', 44, WHITE, True, 'c')
        for y in (-110, -37, 37, 110):
            c.line([(o[0] - 190, o[1] + y), (o[0] + 190, o[1] + y)], LINE, 3)
        c.circ(*o, 150, fill=(0.86, 0.89, 0.92))
        n = 3
        for i in range(n):
            a = th + pi * i / n
            on = 1 if c_(a) > 0 else -1
            for sg in (1, -1):
                aa = a + (0 if sg > 0 else pi)
                x, y = o[0] + 122 * c_(aa), o[1] - 122 * s_(aa)
                up = 1 if c_(aa) > 0 else -1
                cond(c, x, y, 24, up, COP)
                f = 52 * 1.0
                c.arrow(x + (34 if up > 0 else -34), y + (20 if up < 0 else -20) * 0, x + (34 if up > 0 else -34), y - up * f, ACT, 7, 20)
        # The gap between two copper segments passes a brush at the moment when a loop stands upright (30, 90, 150 degrees ...).
        # So the segments are turned by 30 degrees against the loops: this is where cond() above changes the current.
        for i in range(6):
            sector(c, o, 30, 58, th + pi / 6 + pi * i / 3 + 0.06, th + pi / 6 + pi * (i + 1) / 3 - 0.06, COP)
        c.circ(*o, 16, fill=INK)
        c.rrect(o[0] - 92, o[1] - 13, 34, 26, 4, fill=INK)
        c.rrect(o[0] + 58, o[1] - 13, 34, 26, 4, fill=INK)
        panel(c, 620, 620, H, 'Torque during one turn', '')
        X = lambda a: 650 + 560 * a / (2 * pi)
        Y = lambda v: 520 - v * 105
        c.line([(650, 520), (1210, 520)], LINE, 3)
        A = np.linspace(0, 2 * pi, 220)
        t1 = [tq1(a) for a in A]
        t3 = [sum(abs(c_(a + pi * i / 3)) for i in range(3)) for a in A]
        c.line([(X(a), Y(v)) for a, v in zip(A, t1)], GRY, 4, 1, [12, 10])
        c.line([(X(a), Y(v)) for a, v in zip(A, t3)], ACT, 6)
        c.circ(X(th), Y(sum(abs(c_(th + pi * i / 3)) for i in range(3))), 12, fill=ACT)
        c.circ(X(th), Y(tq1(th)), 9, fill=GRY)
        c.text(650, 170, 'three loops: almost constant', 32, ACT, True)
        c.text(650, 378, 'one loop: jerky, sometimes zero', 32, GRY, True)
        c.text(644, 600, 'copper segments switch the current', 32, INK, True)
        fr.append(c.arr())
    fr = fr[: N // 1]
    write_gif(fr, GIF + 'A4_part1_slide06_topic1_brush.gif', 20, 80, dither='none')
# ---- brushless
PH = [(ACT, 'A'), (SENSE, 'B'), (THINK, 'C')]


def stator(c, o, R, cur, scale=1.0):
    c.circ(*o, R, fill=(0.62, 0.68, 0.73))
    c.circ(*o, R * 0.90, fill=LT)
    for i in range(6):
        a = pi * i / 3 + pi / 2
        col, nm = PH[(i * 2) % 3]
        sg = 1 if i < 3 else -1
        ph = [0, 2, 1][i % 3]
        col, nm = PH[ph]
        val = cur[ph] * (1 if i in (0, 2, 4) else -1)
        u = (c_(a), -s_(a))
        v = (-u[1], u[0])
        q = lambda r, w: (o[0] + u[0] * r + v[0] * w, o[1] + u[1] * r + v[1] * w)
        poly(c, [q(R * 0.92, -R * 0.10), q(R * 0.92, R * 0.10), q(R * 0.55, R * 0.10), q(R * 0.55, -R * 0.10)], (0.62, 0.68, 0.73))
        poly(c, [q(R * 0.56, -R * 0.19), q(R * 0.56, R * 0.19), q(R * 0.51, R * 0.19), q(R * 0.51, -R * 0.19)], (0.62, 0.68, 0.73))
        al = 0.18 + 0.82 * abs(cur[ph])
        poly(c, [q(R * 0.84, -R * 0.19), q(R * 0.84, R * 0.19), q(R * 0.61, R * 0.19), q(R * 0.61, -R * 0.19)], WHITE)
        poly(c, [q(R * 0.84, -R * 0.19), q(R * 0.84, R * 0.19), q(R * 0.61, R * 0.19), q(R * 0.61, -R * 0.19)], col, al)
        p = q(R * 0.725, 0)
        c.text(p[0], p[1] + 12, nm if i in (0, 2, 4) else nm, 30, WHITE if al > 0.5 else INK, True, 'c')


def rotor(c, o, r, a):
    sector(c, o, 0, r, a - pi / 2, a + pi / 2, NC)
    sector(c, o, 0, r, a + pi / 2, a + 1.5 * pi, SC)
    c.circ(*o, r * 0.22, fill=INK)
    [c.text(o[0] + sg * r * 0.62 * c_(a), o[1] - sg * r * 0.62 * s_(a) + 12, t, 34, WHITE, True, 'c') for sg, t in ((1, 'N'), (-1, 'S'))]


AX = [pi / 2, pi / 2 + 2 * pi / 3, pi / 2 + 4 * pi / 3]

# FIGURE A4_part1_slide10_topic1_bldc.gif
#        A4, part 1, slide 17 "The field runs ahead of the magnet" | A4.1 Motors
#        only this one: python3 A4/A4_part1_motor_animations.py bldc
if do('bldc'):
    W, H = 1240, 640
    N = 120
    fr = []
    o = (300, 366)
    for k in range(N):
        f = pi / 2 + 2 * pi * k / N
        cur = [c_(f - a) for a in AX]
        c = Cv(W, H)
        panel(c, 0, 600, H, 'Coils outside, magnet inside', 'strong colour: much current')
        stator(c, o, 242, cur)
        rot_ = f - pi / 2
        rotor(c, o, 112, rot_)
        c.arrow(o[0] - 0 * c_(f), o[1], o[0] + 215 * c_(f) * 0.62, o[1] - 215 * s_(f) * 0.62, AMB, 12, 34)
        panel(c, 620, 620, H, 'Three currents, one third apart', '')
        X = lambda a: 650 + 560 * a / (2 * pi)
        Y = lambda v: 320 - v * 130
        c.line([(650, 320), (1210, 320)], LINE, 3)
        A = np.linspace(0, 2 * pi, 160)
        [c.line([(X(a), Y(c_(a + pi / 2 - AX[i]))) for a in A], PH[i][0], 6) for i in range(3)]
        c.line([(X(2 * pi * k / N), 160), (X(2 * pi * k / N), 480)], INK, 3)
        [c.circ(X(2 * pi * k / N), Y(cur[i]), 11, fill=PH[i][0]) for i in range(3)]
        [c.text(660 + i * 90, 136, PH[i][1], 38, PH[i][0], True) for i in range(3)]
        c.text(644, 556, 'yellow: the field of the coils', 32, INK, True)
        c.text(644, 598, 'always a quarter turn ahead of the magnet', 32, INK, True)
        fr.append(c.arr())
    write_gif(fr[14:] + fr[:14], GIF + 'A4_part1_slide10_topic1_bldc.gif', 20, 96, dither='none')
# ---- stepper: simulation of the rotor in a periodic field

# FIGURE A4_part1_slide11_topic1_step.gif
#        A4, part 1, slide 18 "The stepper counts its steps" | A4.1 Motors
#        only this one: python3 A4/A4_part1_motor_animations.py step
if do('step'):
    Nr = 6
    J, B, TM = 1.0e-4, 3.2e-3, 0.12
    dt = 2e-4
    T = 6.4
    st = math.radians(15)
    per = 0.4
    th = w = 0.0
    TH = []
    CM = []
    for i in range(int(T / dt)):
        t = i * dt
        n = min(int(t / per), 15)
        cmd = n * st
        load = 0.0 if t < 2.6 or t > 3.9 else 0.108
        tau = TM * s_(Nr * (cmd - th)) - B * w
        fr_ = min(load, abs(tau)) if abs(w) < 0.05 else load
        tau -= fr_ * (np.sign(w) if abs(w) >= 0.05 else np.sign(tau))
        w += dt * tau / J
        th += dt * w
        TH.append(th)
        CM.append(cmd)
    TH, CM = np.array(TH), np.array(CM)
    print('stepper end: ordered', math.degrees(CM[-1]), 'real', math.degrees(TH[-1]).__round__(1))
    W, H = 1240, 640
    fr = []
    o = (300, 372)
    N = 128
    for f in range(N):
        i = min(int(f / N * T / dt), len(TH) - 1)
        t = i * dt
        n = min(int(t / per), 15)
        c = Cv(W, H)
        panel(c, 0, 600, H, 'Coils pull the teeth into place', 'yellow: the pair that is switched on')
        c.circ(*o, 250, fill=(0.62, 0.68, 0.73))
        c.circ(*o, 222, fill=LT)
        on = (-n) % 4
        on = [j for j in range(4) if abs(((n * st * 1.0) * Nr / (2 * pi) * 1.0 - 0) % 1 * 0 + ((j * pi / 4) * 1.0)) >= 0]
        # pole j at angle j*45deg; energised so that a rotor tooth (60deg pitch) at angle cmd+60m points to the pole
        for j in range(8):
            a = j * pi / 4
            hot = min(abs(((a - n * st) / (pi / 3)) % 1), 1 - abs(((a - n * st) / (pi / 3)) % 1)) < 1e-6
            u = (c_(a), -s_(a))
            v = (-u[1], u[0])
            q = lambda r, wd: (o[0] + u[0] * r + v[0] * wd, o[1] + u[1] * r + v[1] * wd)
            poly(c, [q(240, -26), q(240, 26), q(146, 26), q(146, -26)], (0.62, 0.68, 0.73))
            poly(c, [q(218, -46), q(218, 46), q(166, 46), q(166, -46)], AMB if hot else (0.78, 0.82, 0.85))
        c.circ(*o, 96, fill=INK)
        for m in range(6):
            a = TH[i] + m * pi / 3
            u = (c_(a), -s_(a))
            v = (-u[1], u[0])
            q = lambda r, wd: (o[0] + u[0] * r + v[0] * wd, o[1] + u[1] * r + v[1] * wd)
            poly(c, [q(80, -24), q(80, 24), q(140, 24), q(140, -24)], INK if m else ACT)
        c.circ(*o, 24, fill=LT)
        panel(c, 620, 620, H, 'Ordered angle and real angle', '')
        X = lambda s: 664 + 540 * s / T
        Y = lambda a: 540 - math.degrees(a) * 1.75
        c.line([(664, 120), (664, 540), (1204, 540)], LINE, 3)
        j = np.arange(0, i + 1, 40)
        if 2.6 < t:
            c.rrect(X(2.6), 130, X(min(t, 3.9)) - X(2.6) + 1, 408, 1, fill=(0.97, 0.88, 0.80))
            c.text(X(3.25), 168, 'too heavy', 30, ACT, True, 'c')
        if len(j) > 1:
            c.line([(X(m * dt), Y(CM[m])) for m in j], GRY, 5, 1, [4, 10])
            c.line([(X(m * dt), Y(TH[m])) for m in j], ACT, 6)
        c.text(644, 600, f'ordered {math.degrees(CM[i]):.0f}°', 34, GRY, True)
        c.text(900, 600, mi(f'real {math.degrees(TH[i]):.0f}°'), 34, ACT, True)
        fr.append(c.arr())
    write_gif([fr[-1]] * 26 + fr, GIF + 'A4_part1_slide11_topic1_step.gif', 18, 64, dither='none')
# ---- H bridge

# FIGURE A4_part1_slide16_topic2_hb.gif
#        A4, part 1, slide 23 "Four switches turn the current round" | A4.2 Drivers
#        only this one: python3 A4/A4_part1_motor_animations.py hb
if do('hb'):
    W, H = 1240, 640
    fr = []
    modes = [('Forwards', (1, 0, 0, 1), ACT), ('Backwards', (0, 1, 1, 0), THINK), ('Brake', (0, 0, 1, 1), SENSE), ('Never!', (1, 0, 1, 0), (0.85, 0.15, 0.12))]
    n = 34
    L, Rr = 330, 820
    yt, ym, yb = 100, 330, 560
    ang = 0.0
    w = 0.0
    way = 0.0  # how far the dots of the current have moved
    for m, (nm, sw, col) in enumerate(modes):
        for k in range(n):
            w += 0.25 * ({0: 0.22, 1: -0.22, 2: 0, 3: 0}[m] - w)
            ang += w
            # braking: the current comes from the back-EMF, so it is as large as the speed and ends with it
            way += {0: 9, 1: 9, 2: 9 * min(1, abs(w) / 0.17), 3: 22}[m]
            c = Cv(W, H)
            c.rrect(1, 1, 1238, H - 2, 18, fill=LT)
            wi = lambda p, al=1: c.line(p, INK, 6, al)
            wi([(150, yt), (Rr, yt)])
            wi([(150, yb), (Rr, yb)])
            wi([(L, yt), (L, yb)])
            wi([(Rr, yt), (Rr, yb)])
            wi([(L, ym), (Rr, ym)])
            wi([(150, yt), (150, ym - 26)])
            wi([(150, ym + 26), (150, yb)])
            c.line([(104, ym - 26), (196, ym - 26)], INK, 10)
            c.line([(126, ym + 26), (174, ym + 26)], INK, 10)
            c.text(84, ym - 34, '+', 44, INK, True, 'r')
            c.text(84, ym + 50, '−', 44, INK, True, 'r')
            c.text(24, 46, '24 V', 36, INK, True)
            P = [(L, (yt + ym) / 2), (Rr, (yt + ym) / 2), (L, (yb + ym) / 2), (Rr, (yb + ym) / 2)]
            for i, (x, y) in enumerate(P):
                c.rrect(x - 30, y - 52, 60, 104, 1, fill=LT)
                on = sw[i]
                c.circ(x, y - 46, 10, fill=INK)
                c.circ(x, y + 46, 10, fill=INK)
                c.line([(x, y + 46), (x, y - 46) if on else (x + 44, y - 34)], col if on else GRY, 11)
                c.text(x - 52, y + 14, str(i + 1), 40, col if on else GRY, True, 'r')
            path = {
                0: [(150, ym - 26), (150, yt), (L, yt), (L, ym), (Rr, ym), (Rr, yb), (150, yb), (150, ym + 26)],
                1: [(150, ym - 26), (150, yt), (Rr, yt), (Rr, ym), (L, ym), (L, yb), (150, yb), (150, ym + 26)],
                2: [(L, ym), (Rr, ym), (Rr, yb), (L, yb), (L, ym)],  # behind "backwards": I = -K w / R flows from left to right
                3: [(150, ym - 26), (150, yt), (L, yt), (L, yb), (150, yb), (150, ym + 26)],
            }[m]
            seg = np.array(path, float)
            d = np.hypot(*np.diff(seg, axis=0).T)
            cum = np.r_[0, np.cumsum(d)]
            if not (m == 2 and abs(w) < 0.004):
                for q in range(int(cum[-1] // 58)):
                    s = (q * 58 + way) % cum[-1]
                    j = np.searchsorted(cum, s, 'right') - 1
                    j = min(j, len(d) - 1)
                    p = seg[j] + (seg[j + 1] - seg[j]) * (s - cum[j]) / d[j]
                    c.circ(*p, 9 if m < 3 else 13, fill=col)
            mo = ((L + Rr) / 2, ym)
            c.circ(*mo, 74, fill=WHITE, stroke=INK, w=8)
            c.line([mo, (mo[0] + 56 * c_(ang), mo[1] - 56 * s_(ang))], col, 12)
            c.circ(*mo, 12, fill=INK)
            if m < 3 and not (m == 2 and abs(w) < 0.004):  # the direction of the current through the motor, for the still picture, too
                q = {0: 1, 1: -1, 2: 1}[m]
                c.arrow(mo[0] - 62 * q, ym - 104, mo[0] + 62 * q, ym - 104, col, 9, 28)
            c.text(930, 150, nm, 52, col, True)
            T = {
                0: ['switches 1 and 4', 'current from left', 'to right'],
                1: ['switches 2 and 3', 'current from right', 'to left'],
                2: ['switches 3 and 4', 'the motor is now', 'a generator, its', 'current turns', 'round and brakes'],
                3: ['switches 1 and 3', 'short circuit, the', 'switches burn in', 'an instant'],
            }[m]
            [c.text(930, 214 + i * 42, t, 33, INK) for i, t in enumerate(T)]
            fr.append(c.arr())
    write_gif(fr[20:] + fr[:20], GIF + 'A4_part1_slide16_topic2_hb.gif', 14, 48, dither='none')
# ---- PWM : simulated R-L circuit

# FIGURE A4_part1_slide17_topic2_pwm.gif
#        A4, part 1, slides 24, 78 "Short pulses act like a lower voltage" | A4.2 Drivers
#        only this one: python3 A4/A4_part1_motor_animations.py pwm
if do('pwm'):
    W, H = 1240, 640
    R_, Lm = 1.2, 0.0012
    f = 1000.0
    dt = 1e-6
    T = 0.012
    n = int(T / dt)
    t = np.arange(n) * dt
    duty = np.where(t < 0.004, 0.25, np.where(t < 0.008, 0.75, 0.5))
    v = 24.0 * ((t * f) % 1 < duty)
    i = np.zeros(n)
    Eb = 0
    for k in range(1, n):
        i[k] = i[k - 1] + dt * (v[k] - R_ * i[k - 1] - 0) / Lm
    print(
        'pwm mean current',
        [i[(t > a + 0.002) & (t < a + 0.004)].mean().round(2) for a in (0, 0.004, 0.008)],
        'ripple',
        [np.ptp(i[(t > a + 0.003) & (t < a + 0.004)]).round(2) for a in (0, 0.004, 0.008)],
    )
    fr = []
    N = 110
    for k in range(N):
        e = int((k + 1) / N * n) - 1
        c = Cv(W, H)
        c.rrect(1, 1, 1238, 306, 18, fill=LT)
        c.rrect(1, 327, 1238, 312, 18, fill=LT)
        c.text(24, 46, 'Voltage: only on or off', 34, ACT, True)
        c.text(24, 374, 'Current: the coil makes it smooth', 34, SENSE, True)
        X = lambda s: 44 + 1160 * s / T
        Y1 = lambda q: 276 - q * 7.4
        Y2 = lambda q: 560 - q * 9.4
        c.line([(44, 276), (1204, 276)], LINE, 3)
        c.line([(44, 560), (1204, 560)], LINE, 3)
        ed = np.r_[0, np.where(np.diff(v[: e + 1]) != 0)[0] + 1, e]
        p = []
        for a_, b_ in zip(ed[:-1], ed[1:]):
            p += [(X(t[a_]), Y1(v[a_])), (X(t[b_]), Y1(v[a_]))]
        c.line(p, ACT, 5) if len(p) > 1 else None
        j = np.arange(0, e + 1, 12)
        for a_, d_, nm in ((0, 0.25, '25% on'), (0.004, 0.75, '75% on'), (0.008, 0.5, '50% on')):
            if t[e] > a_:
                c.line([(X(a_), Y2(24 * d_ / 1.2)), (X(min(t[e], a_ + 0.004)), Y2(24 * d_ / 1.2))], GRY, 4, 1, [4, 10])
                c.text(X(a_) + 16, 84 + 2, nm, 32, INK, True)
                c.text(X(a_ + 0.002), 598, f'settles at {24*d_/1.2:.0f} A', 30, GRY, True, 'c') if t[e] > a_ + 0.0035 else None
        c.line([(X(t[q]), Y2(i[q])) for q in j], SENSE, 6) if len(j) > 1 else None
        fr.append(c.arr())
    write_gif([fr[-1]] * 24 + fr, GIF + 'A4_part1_slide17_topic2_pwm.gif', 16, 48, dither='none')
# ---- FOC: rotating currents become two calm numbers

# FIGURE A4_part1_slide20_topic2_foc.gif
#        A4, part 1, slide 27 "FOC: look from the magnet" | A4.2 Drivers
#        only this one: python3 A4/A4_part1_motor_animations.py foc
if do('foc'):
    W, H = 1240, 640
    N = 120
    fr = []
    for k in range(N):
        f = 2 * pi * k / N
        amp = 0.55 if k < N * 0.5 else 1.0
        amp = 0.55 + 0.45 * ease((k - N * 0.5) / 8) - 0.45 * ease((k - N * 0.97) / 3)
        th = f * 2
        fd = th + pi / 2
        cur = [amp * c_(fd - a) for a in AX]
        c = Cv(W, H)
        panel(c, 0, 400, H, 'Seen from outside', 'three currents, never at rest')
        panel(c, 420, 400, H, 'The magnet turns', 'and its axes with it')
        panel(c, 840, 400, H, 'Seen from the magnet', 'two calm numbers')
        hist = [(k - j) for j in range(60)]
        for i in range(3):
            y = 222 + i * 150
            c.line([(30, y), (370, y)], LINE, 2)
            pts = []
            for j in range(0, 70):
                kk = k - 69 + j
                ff = 2 * pi * 2 * kk / N + pi / 2
                kq = kk % N
                am = 0.55 + 0.45 * ease((kq - N * 0.5) / 8) - 0.45 * ease((kq - N * 0.97) / 3)
                pts.append((30 + 340 * j / 69, y - 52 * am * c_(ff - AX[i])))
            c.line(pts, PH[i][0], 6)
            c.circ(*pts[-1], 9, fill=PH[i][0])
            c.text(30, y - 60, PH[i][1], 32, PH[i][0], True)
        o = (620, 350)
        c.circ(*o, 150, stroke=LINE, w=3)
        rotor(c, o, 74, th)
        c.arrow(o[0] + 74 * c_(th), o[1] - 74 * s_(th), o[0] + 168 * c_(th), o[1] - 168 * s_(th), GRY, 5, 18)
        c.text(o[0] + 182 * c_(th), o[1] - 182 * s_(th) + 12, 'd', 36, GRY, True, 'c')
        L = amp * 150
        c.arrow(*o, o[0] + L * c_(fd), o[1] - L * s_(fd), AMB, 12, 32)
        c.text(o[0] + 182 * c_(fd), o[1] - 182 * s_(fd) + 12, 'q', 36, (0.75, 0.50, 0.10), True, 'c')
        for nm, v, col, x in (('d', 0.0, GRY, 930), ('q', amp, AMB, 1090)):
            c.line([(x - 55, 500), (x + 55, 500)], LINE, 4)
            c.rrect(x - 36, 500 - 300 * v, 72, max(4, 300 * v), 6, fill=col)
            c.text(x, 548, nm, 38, INK, True, 'c')
        c.text(1040, 600, 'q makes the torque', 32, INK, True, 'c')
        fr.append(c.arr())
    write_gif(fr[40:] + fr[:40], GIF + 'A4_part1_slide20_topic2_foc.gif', 18, 96, dither='none')
