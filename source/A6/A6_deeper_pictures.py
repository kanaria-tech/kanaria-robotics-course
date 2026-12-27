"""Pictures of the Go deeper part of A6. First run A6/A6_maps.py and A6/A6_more_numbers.py.

    .venv/bin/python A6/A6_deeper_pictures.py            all
    .venv/bin/python A6/A6_deeper_pictures.py poles      one"""

import sys

from A6_draw import *
from A6_more_numbers import geared
from A6_numbers import loop, margins

which = sys.argv[1:]
do = lambda n: not which or n in which
Z = np.load(ROOT + '/A6/intermediate/A6_more.npz')
GT, RT = (0.08, 0.38, 0.22), (0.62, 0.17, 0.07)

# FIGURE A6_G1_line.png   the weight over the angle and the straight line that replaces it near 45 degrees
if do('line'):
    c = Cv(W, 620)
    c.rrect(0, 0, W, 620, 18, fill=LT)
    X, Y = scale(90, 70, 1110, 450, 0, 90, 0, 9)
    P1 = float(pull(1.0))
    a = np.linspace(0, 90, 181)
    axes(c, 90, 70, 1110, 450)
    tan = lambda d: P1 * math.cos(rad(45)) - P1 * math.sin(rad(45)) * rad(d - 45)
    c.rrect(X(35), 70, X(55) - X(35), 450, 1, fill=(0.80, 0.91, 0.84))
    c.line([(X(d), Y(P1 * math.cos(rad(d)))) for d in a], INK, 7)
    c.line([(X(d), Y(tan(d))) for d in (8, 90)], THINK, 6, 1, [16, 11])
    c.circ(X(45), Y(P1 * math.cos(rad(45))), 14, fill=GRN, stroke=WHITE, w=3)
    c.text(X(2), Y(6.55), 'weight', 36, INK, True)
    c.text(X(20), Y(8.1), 'its straight line at 45°', 36, THINK, True)
    c.text(X(45), Y(0.45), 'good here', 32, GT, True, 'c')
    for v in (0, 45, 90):
        c.text(X(v), 562, f'{v}°', 30, INK, False, 'c')
    for v in (0, 4, 8):
        c.text(80, Y(v) + 10, str(v), 30, INK, False, 'r')
    c.text(X(90), 604, 'angle of the arm', 30, INK, False, 'r')
    c.text(90, 46, 'torque of the weight with 1 kg, in Nm', 32, INK, True)
    save(c, 'A6_G1_line.png')

# FIGURE A6_G1_cart.png   the cart with its pole and the four numbers of its state
if do('cart'):
    c = Cv(W, 560)
    c.rrect(0, 0, W, 560, 18, fill=LT)
    c.line([(80, 440), (1160, 440)], LINE, 8)
    c.rrect(500, 350, 240, 70, 14, fill=THINK)
    for x in (550, 690):
        c.circ(x, 424, 18, fill=INK)
    p0, th = (620, 352), rad(17)
    p1 = (p0[0] + 250 * math.sin(th), p0[1] - 250 * math.cos(th))
    c.line([p0, (p0[0], 70)], GRN, 4, 1, [4, 11])
    c.line([p0, p1], AMB, 18)
    c.circ(*p1, 28, fill=INK)
    c.circ(*p0, 10, fill=WHITE)
    c.arrow(740, 385, 900, 385, ACT, 9, 30)
    c.text(912, 396, 'u: force in N', 36, ACT, True)
    c.text(646, 150, 'θ', 42, INK, True)
    c.text(p1[0] + 48, p1[1] + 12, 'm = 0.2 kg', 34, INK)
    c.text(p0[0] + 60, 285, 'l = 0.5 m', 34, INK)
    c.text(482, 396, 'M = 1 kg', 34, INK, False, 'r')
    c.arrow(300, 500, 620, 500, SENSE, 6, 24)
    c.text(280, 512, 'x', 42, SENSE, True, 'r')
    save(c, 'A6_G1_cart.png')

# FIGURE A6_G2_pole_map.png   what the place of a pole says: small curves in the plane
if do('polemap'):
    c = Cv(W, 640)
    c.rrect(0, 0, W, 640, 18, fill=LT)
    x0, y0 = 790, 465
    c.rrect(40, 60, x0 - 40, 490, 1, fill=(0.80, 0.91, 0.84))
    c.rrect(x0, 60, 410, 490, 1, fill=ONE_H)
    c.line([(40, y0), (1200, y0)], INK, 3)
    c.line([(x0, 60), (x0, 550)], INK, 4)
    t = np.linspace(0, 1, 160)
    for px, py, rate, turns in ((190, y0, -5, 0), (550, y0, -1.2, 0), (1030, y0, 1.2, 0), (190, 270, -5, 1.6), (550, 270, -1.2, 1.6), (x0, 270, 0, 1.6), (1030, 270, 1.2, 1.6), (550, 130, -1.2, 4), (x0, 130, 0, 4), (1030, 130, 1.2, 4)):
        v = np.exp(rate * t) * np.cos(2 * math.pi * turns * t)
        v = v / max(1.0, abs(v).max())
        c.rrect(px - 76, py - 58, 152, 116, 10, fill=WHITE)
        c.line([(px - 62 + 124 * a, py - 45 * b) for a, b in zip(t, v)], GRN if rate < 0 else ACT if rate > 0 else AMB, 5)
    c.text(x0 - 16, 46, 'calms down', 36, GT, True, 'r')
    c.text(x0 + 16, 46, 'grows', 36, RT, True)
    c.arrow(370, 596, 130, 596, INK, 5, 20)
    c.text(390, 606, 'further left: faster to rest', 32, INK)
    c.arrow(75, 330, 75, 100, INK, 5, 20)
    c.text(104, 128, 'further up:', 32, INK)
    c.text(104, 166, 'swings faster', 32, INK)
    c.text(1200, 606, 'real part', 32, INK, False, 'r')
    save(c, 'A6_G2_pole_map.png')

# FIGURE A6_G2_poles_arm.png   poles of the three arms (P, I, D times the strength, fresh data) for strengths 0.05 to 3
if do('poles'):
    c = Cv(W, 640)
    c.rrect(0, 0, W, 640, 18, fill=LT)
    X, Y = scale(60, 60, 1140, 480, -17, 2, -8.3, 8.3)
    c.rrect(X(0), 60, X(2) - X(0), 480, 1, fill=ONE_H)
    c.line([(X(-17), Y(0)), (X(2), Y(0))], LINE, 3)
    c.line([(X(0), 60), (X(0), 540)], INK, 4)
    for i, m in enumerate(LOADS):
        J = float(inertia(m))
        for S in np.geomspace(0.05, 3, 340):
            for q in np.roots([J, KD * S + FRICTION, KP * S, KI * S]):
                if -17 < q.real < 2 and abs(q.imag) < 8.2:
                    c.circ(X(q.real), Y(q.imag), 2.4, fill=COL[i], a=0.5)
        for q in np.roots([J, KD + FRICTION, KP, KI]):
            if q.real > -17:
                c.circ(X(q.real), Y(q.imag), 15, fill=COL[i], stroke=WHITE, w=3)
    for i in range(3):
        c.circ(X(-16.4), 108 + 46 * i, 12, fill=COL[i])
        c.text(X(-16.4) + 26, 119 + 46 * i, NAME[i], 34, COL[i], True)
    c.text(X(-16.6), 510, 'large dots: strength 1', 32, INK)
    c.text(X(1), 100, 'grows', 32, RT, True, 'c')
    for v in (-15, -10, -5, 0):
        c.text(X(v), 582, mi(str(v)), 30, INK, False, 'c')
    for v in (-5, 5):
        c.text(X(0) + 14, Y(v) + 10, mi(str(v)), 30, INK)
    c.text(X(2), 620, 'real part, per second', 30, INK, False, 'r')
    save(c, 'A6_G2_poles_arm.png')

# FIGURE A6_G3_open_loop.png   the open loop of the empty hand: strength and lateness over the rhythm, with both margins
if do('bode'):
    c = Cv(W, 700)
    c.rrect(0, 0, W, 700, 18, fill=LT)
    f = np.geomspace(0.3, 20, 400)
    l = loop(2 * math.pi * f, 0.0, 1.0, 0.02)
    g, ph = abs(l), np.degrees(np.unwrap(np.angle(l)))
    ph -= 360 * round((ph[np.argmin(abs(f - 3.79))] + 134) / 360)
    m = margins(0.0, 1.0, 0.02)
    f1 = m['wc'] / 2 / math.pi
    k180 = np.where((ph[:-1] > -180) & (ph[1:] <= -180))[0][-1]
    f2, g2 = f[k180], g[k180]
    X = lambda v: 120 + 1080 * math.log(v / 0.3) / math.log(20 / 0.3)
    Y1 = lambda v: 70 + 230 * (1 - (math.log10(v) + 1) / 3)
    Y2 = lambda v: 385 + 230 * (1 - (v + 270) / 180)
    for top, name in ((70, 'how strongly the correction answers (open loop)'), (385, 'how late the answer is, as an angle')):
        axes(c, 120, top, 1080, 230)
        c.text(120, top - 20, name, 32, INK, True)
    c.line([(120, Y1(1)), (1200, Y1(1))], GRY, 3, 1, [4, 11])
    c.line([(120, Y2(-180)), (1200, Y2(-180))], GRY, 3, 1, [4, 11])
    c.line([(X(a), Y1(b)) for a, b in zip(f, g) if 0.1 < b < 100], SENSE, 7)
    c.line([(X(a), Y2(b)) for a, b in zip(f, ph) if -270 < b < -90], SENSE, 7)
    c.line([(X(f1), Y1(1)), (X(f1), Y2(-180))], INK, 3, 1, [4, 11])
    c.line([(X(f2), Y1(1)), (X(f2), Y2(-180))], INK, 3, 1, [4, 11])
    c.line([(X(f1), Y2(-180)), (X(f1), Y2(-180 + m['pm']))], ACT, 11)
    c.line([(X(f2), Y1(1)), (X(f2), Y1(g2))], ACT, 11)
    c.text(X(f1) - 16, Y2(-180 + m['pm'] / 2) + 6, f'phase margin {math.floor(m["pm"])}°', 32, ACT, True, 'r')
    c.text(1200, Y1(1) - 20, f'gain margin {math.floor(10 * m["up"]) / 10:.1f} times', 32, ACT, True, 'r')
    for v in (1, 10):
        c.text(110, Y1(v) + 10, str(v), 30, INK, False, 'r')
    for v in (-90, -180, -270):
        c.text(110, Y2(v) + 10, mi(f'{v}°'), 30, INK, False, 'r')
    for v in (0.3, 1, 3, 10, 20):
        c.text(X(v), 655, f'{v:g}', 30, INK, False, 'c')
    c.text(1200, 690, 'swings per second', 30, INK, False, 'r')
    print('bode: crossover', round(f1, 2), 'Hz, -180 at', round(float(f2), 2), 'Hz, gain there', round(float(g2), 3), '-> 1/', round(1 / float(g2), 2))
    save(c, 'A6_G3_open_loop.png')

# FIGURE A6_G3_distance.png   the open loop as a curve in the plane, and its distance from the point -1
if do('nyquist'):
    c = Cv(W, 640)
    for i, S in enumerate((1.0, 2.5)):
        x = i * 630
        panel(c, x, 0, 610, 640, f'Strength {S:g}', '', INK)
        X = lambda v: x + 330 + 118 * v
        Y = lambda v: 335 - 118 * v
        w = np.geomspace(4, 500, 4000)
        l = loop(w, 0.0, S, 0.02)
        d = abs(1 + l)
        k = int(d.argmin())
        c.circ(X(-1), Y(0), 118 * d[k], fill=ONE_H)
        c.line([(x + 30, Y(0)), (x + 580, Y(0))], LINE, 3)
        c.line([(X(0), 80), (X(0), 610)], LINE, 3)
        c.line([(X(v.real), Y(v.imag)) for v in l if x + 22 < X(v.real) < x + 590 and 84 < Y(v.imag) < 618], SENSE, 7)
        c.line([(X(-1), Y(0)), (X(l[k].real), Y(l[k].imag))], ACT, 6)
        c.circ(X(-1), Y(0), 13, fill=ACT, stroke=WHITE, w=3)
        c.text(X(-1) - 18, Y(0) + 46, '−1', 38, ACT, True, 'c')
        c.text(x + 588, 600, f'distance {math.floor(100 * d[k]) / 100:.2f}', 36, ACT, True, 'r')
        print('distance', S, round(float(d[k]), 3), 'at', round(float(w[k] / 2 / math.pi), 2), 'Hz')
    save(c, 'A6_G3_distance.png')

# FIGURE A6_G4_two_poles.png   two poles of the same and of different length on one cart
if do('twopoles'):
    c = Cv(W, 560)
    for i, (l2, t1, t2, col) in enumerate(((0.5, 'Equal poles', 'rank 2 of 4: no push helps both', ACT), (0.25, 'One pole half as long', 'rank 4 of 4: possible', GRN))):
        x = i * 630
        panel(c, x, 0, 610, 560, t1, t2, col)
        c.line([(x + 40, 500), (x + 570, 500)], LINE, 7)
        c.rrect(x + 175, 420, 260, 60, 12, fill=THINK)
        for k in (225, 385):
            c.circ(x + k, 484, 16, fill=INK)
        for k, (px, l_, a_) in enumerate(((245, 0.5, -13), (365, l2, 13))):
            p0 = (x + px, 420)
            p1 = (p0[0] + 560 * l_ * math.sin(rad(a_)), p0[1] - 560 * l_ * math.cos(rad(a_)))
            c.line([p0, (p0[0], p0[1] - 560 * l_ - 20)], GRY, 3, 0.8, [4, 10])
            c.line([p0, p1], AMB, 16)
            c.circ(*p1, 20, fill=INK)
            c.text(p1[0] + (-34 if a_ < 0 else 34), p1[1] + 34, f'{l_:g} m', 32, INK, False, 'r' if a_ < 0 else 'l')
    save(c, 'A6_G4_two_poles.png')

# FIGURE A6_G5_bowl_with_rim.png   the landscape that a motor of 7 Nm builds for the arm with 1 kg at 45 degrees
if do('rim'):
    q, p = Z['G5_q'], Z['G5_pot']
    k = (q >= -60) & (q <= 100)
    q, p = q[k][::20], p[k][::20]
    C0 = float(Z['G5_c'])
    c = Cv(W, 620)
    c.rrect(0, 0, W, 620, 18, fill=LT)
    X, Y = scale(60, 80, 1140, 420, -60, 100, -0.35, 1.0)
    pts = [(X(a), Y(b)) for a, b in zip(q, p) if b < 1.0]
    c.line(pts + [(pts[-1][0], 540), (pts[0][0], 540)], (0.80, 0.85, 0.88), 1, 1, None, True, (0.80, 0.85, 0.88))
    c.line(pts, GRY, 6)
    lv = [(X(a), Y(C0)) for a, b in zip(q, p) if a > 23.8 and b < C0]
    c.line([lv[0], lv[-1]], GRN, 5, 1, [14, 10])
    c.circ(X(45), Y(0) - 24, 24, fill=GRN, stroke=WHITE, w=3)
    c.circ(X(23.8), Y(C0) - 24, 24, stroke=ACT, w=6)
    c.circ(X(-12), Y(float(np.interp(-12, q, p))) - 25, 24, fill=ACT, stroke=WHITE, w=3)
    c.arrow(X(-12) - 34, Y(float(np.interp(-12, q, p))) - 30, X(-32), Y(float(np.interp(-32, q, p))) - 34, ACT, 6, 24)
    c.text(X(23.8), Y(C0) - 72, 'rim at 24°', 36, ACT, True, 'c')
    c.text(X(66), Y(0.30), 'safe: below the rim', 32, GT, True)
    c.text(X(45), Y(0) + 48, 'target 45°', 32, GT, True, 'c')
    for v in (-45, 0, 45, 90):
        c.text(X(v), 582, mi(f'{v}°'), 30, INK, False, 'c')
    c.text(60, 50, 'energy that the weight and a motor of 7 Nm build together', 32, INK, True)
    save(c, 'A6_G5_bowl_with_rim.png')

# FIGURE A6_G5_safe_and_true.png   the starts that the energy guarantees, inside the starts that come back in the simulation
if do('safe'):
    A, V, R, I = Z['G5_A'], Z['G5_W'], Z['G5_R'], Z['G5_inside']
    ka, kv = (A >= 0) & (A <= 100), abs(V) <= 300
    c = Cv(W, 620)
    c.rrect(0, 0, W, 620, 18, fill=LT)
    x, y, w, h = 130, 70, 1070, 440
    X, Y = scale(x, y, w, h, 0, 100, -300, 300)
    r, i_ = R[np.ix_(kv, ka)], I[np.ix_(kv, ka)]
    field(c, x, y, w, h, regions([(~r, ONE_H), (r, ALL), (i_, (0.13, 0.55, 0.33))], w, h))
    axes(c, x, y, w, h)
    c.circ(X(45), Y(0), 12, fill=WHITE)
    c.text(X(57), Y(-48), 'guaranteed by the energy', 34, GT, True)
    c.line([(X(56.5), Y(-40)), (X(50), Y(-16))], GT, 3)
    c.text(X(57), Y(165), 'comes back in the simulation', 34, GT, True)
    c.text(X(2), Y(-60), 'lost', 38, RT, True)
    for v in (0, 25, 50, 75, 100):
        c.text(X(v), y + h + 40, f'{v}°', 30, INK, False, 'c')
    for v in (-200, 0, 200):
        c.text(x - 12, Y(v) + 10, mi(v), 30, INK, False, 'r')
    c.text(x + w, 600, 'angle at the start', 30, INK, False, 'r')
    c.text(x - 90, 46, 'speed at the start in degrees per second', 30, INK)
    save(c, 'A6_G5_safe_and_true.png')

# FIGURE A6_G6_caught.png   cart and pole: starts that the gentle and the hurried controller catch
if do('caught'):
    A, V = Z['G6_A'], Z['G6_W']
    c = Cv(W, 640)
    for i, (n, t1, col) in enumerate((('gentle', 'Force is expensive', SENSE), ('hurried', 'Force is cheap', ACT))):
        x = i * 630
        ok = Z[f'G6_{n}']
        panel(c, x, 0, 610, 640, t1, f'{100 * ok.mean():.0f}% of these starts are caught', col)
        X, Y = scale(x + 80, 120, 500, 400, -70, 70, -6, 6)
        field(c, x + 80, 120, 500, 400, regions([(~ok, ONE_H), (ok, ALL)], 500, 400))
        c.line([(X(-70), Y(0)), (X(70), Y(0))], WHITE, 2)
        c.line([(X(0), Y(-6)), (X(0), Y(6))], WHITE, 2)
        for v in (-60, -30, 0, 30, 60):
            c.text(X(v), 560, mi(f'{v}°'), 30, INK, False, 'c')
        for v in (-4, 0, 4):
            c.text(x + 68, Y(v) + 10, mi(v), 30, INK, False, 'r')
        c.text(x + 580, 612, 'tilt at the start', 30, INK, False, 'r')
        if i == 0:
            c.text(x + 26, 612, 'up: rad/s', 30, INK)
    save(c, 'A6_G6_caught.png')

# FIGURE A6_G9_gear_play.png   two teeth with play: the weight holds them together, or not
if do('teeth'):
    c = Cv(W, 560)
    for i, (t1, t2, col) in enumerate((('Arm held out', 'the weight presses the teeth together', GRN), ('Arm straight up', 'no weight on the teeth: they knock', ACT))):
        x = i * 630
        panel(c, x, 0, 610, 560, t1, t2, col)
        o_ = (x + 190, 420)
        # motor tooth between two teeth of the arm
        g_ = 26 if i == 0 else 0
        c.rrect(x + 462 - 38, 230, 76, 150, 10, fill=AMB)
        c.text(x + 462, 420, 'motor', 32, (0.63, 0.40, 0.05), True, 'c')
        for s_ in (-1, 1):
            c.rrect(x + 462 + s_ * (38 + 26 + 30) - 30 - g_, 170, 60, 170, 10, fill=ACT)
        c.rrect(x + 462 - 124 - g_, 130, 248, 56, 10, fill=ACT)
        c.text(x + 462 - g_, 168, 'arm', 32, WHITE, True, 'c')
        if i == 0:
            arm(c, (x + 70, 330), 180, 0, 0.5, post=150)
        else:
            arm(c, (x + 110, 380), 180, 90, 0.0, post=110)
            for s_ in (-1, 1):
                c.arrow(x + 462 + s_ * 46, 480, x + 462 + s_ * 120, 480, ACT, 7, 24)
    save(c, 'A6_G9_gear_play.png')
