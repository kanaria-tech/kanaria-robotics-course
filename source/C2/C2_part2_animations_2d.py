"""2D animations of C2, part 2.   .venv/bin/python C2/C2_part2_animations_2d.py search | two | news | push | fit | other | many | adapt | wear | rt
All curves are calculated with the model of the cart in C2_part2_cart.py. For the settings of the exercise it gives the same times
as the test world in Webots, to a hundredth of a second (C2_part2_exercise_results.json)."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
from canvas2d import *
from C2_part2_cart import *

do = do_(sys.argv[1:])
LO = PARCELS
W_, H_ = 1240, 640


def cart(c, x, y, s, kg, col, crash=False, a=1):
    w = 0.2 * s
    c.rrect(x - w / 2, y - 20, w, 14, 4, fill=col, a=a)
    [c.circ(x + q * w * 0.30, y - 5, 5, fill=INK, a=a) for q in (-1, 1)]
    h = 3 + 7.2 * kg
    if kg > 0:
        c.rrect(x - w * 0.36, y - 20 - h, w * 0.72, h, 3, fill=ACT if crash else AMB, a=a)


def rail(c, x0, y, s):
    c.line([(x0 - 14, y), (x0 + SHELF * s + 0.1 * s, y)], GRY, 3)
    c.line([(x0 + GOAL * s, y - 46), (x0 + GOAL * s, y)], GRN, 3, 0.8, [6, 6])
    xs = x0 + SHELF * s + 0.1 * s
    c.line([(xs, y - 52), (xs, y)], INK, 7)


def tick(c, x, y, ok):
    if ok:
        c.line([(x - 11, y), (x - 3, y + 9), (x + 12, y - 11)], GRN, 6)
    else:
        c.line([(x - 9, y - 9), (x + 9, y + 9)], ACT, 6)
        c.line([(x - 9, y + 9), (x + 9, y - 9)], ACT, 6)


traj = lambda *w: (lambda q: (q[0], q[2], q[3]))(drive(*w))
real = lambda g: [(k, traj(*g, *w)) for k, w in zip(LO, TEST)]


def scene(fn, left, lt, right, rt, T=1.7, every=2, hold=26):
    """left and right: list of (kg, (positions, time, step of the crash))"""
    fr = []
    for f in range(int(T / DT / every) + 1):
        k = f * every
        c = Cv(W_, H_)
        panel(c, 0, 452, H_, lt, '', SENSE)
        panel(c, 462, 778, H_, rt, '', ACT)
        m = len(left)
        for i, (kg, (o, t, dead)) in enumerate(left):
            if m > 6:
                s, x0, y = 88, 34 + (i % 2) * 212, 150 + (i // 2) * (H_ - 160) / (m // 2)
            else:
                s, x0, y = 205, 48, 330
            rail(c, x0, y, s)
            cr = dead > 0 and k >= dead
            cart(c, x0 + min(o[min(k, 500)], SHELF) * s, y, s if m <= 6 else s * 1.25, kg, SENSE, cr)
            if cr:
                tick(c, x0 + SHELF * s - 60 * (s / 205), y - 60, False)
            elif t < 5 and k * DT >= t:
                tick(c, x0 + 30, y - 32, True)
        if m == 1 and left[0][1][1] < 5:
            c.text(48, 430, f'arrives after {left[0][1][1]:.2f} s' if k * DT >= left[0][1][1] else ' ', 33, GRN, True)
        for i, (kg, (o, t, dead)) in enumerate(right):
            s, x0, y = 250, 520, 132 + i * 92
            rail(c, x0, y, s)
            cr = dead > 0 and k >= dead
            cart(c, x0 + min(o[min(k, 500)], SHELF) * s, y, s, kg, SENSE, cr)
            c.text(1004, y - 14, f'{kg} kg', 30, INK)
            if cr:
                tick(c, 1100, y - 24, False)
                c.text(1124, y - 14, 'crash', 30, ACT, True)
            elif t < 5 and k * DT >= t:
                tick(c, 1100, y - 24, True)
                c.text(1124, y - 14, f'{t:.2f} s', 30, GRN, True)
        c.text(1216, 46, f'{k*DT:.1f} s', 35, INK, True, 'r')
        fr.append(c.arr())
    fr = [fr[-1]] * 10 + fr  # the result first: the still picture of a printed slide shows it
    write_gif(fr, GIF + fn, 14, 64, dither='none', hold_last=hold)


# FIGURE C2_part2_topic3_search.gif
#        C2, part 2, "Training: 300 tries, keep the fastest" | topic C2.3
if do('search'):
    b, g, G, m, _, _ = tries((2, 2), (1, 1), (0, 0))
    X = lambda v: 110 + (math.log(v) - 1.6) / 4.4 * 640
    Y = lambda v: 540 - (math.log(v) - 0.7) / 3.9 * 450
    col = [GRN if q < 5 else ACT if q == 9 else GRY for q in m]

    def frame(n):
        c = Cv(W_, H_)
        c.rrect(1, 1, 798, H_ - 2, 18, fill=LT)
        for v in (5, 20, 100, 400):
            c.line([(X(v), 90), (X(v), 540)], LINE, 2)
            c.text(X(v), 574, str(v), 26, GRY, False, 'c')
        for v in (2, 10, 50):
            c.line([(110, Y(v)), (750, Y(v))], LINE, 2)
            c.text(98, Y(v) + 9, str(v), 26, GRY, False, 'r')
        c.text(24, 46, 'brake number', 31, INK, True)
        c.text(750, 618, 'pull number', 31, INK, True, 'r')
        for k in range(n):
            c.circ(X(G[k][0]), Y(G[k][1]), 7, fill=col[k], a=0.75)
        k = int(np.argmin(m[:n]))
        c.circ(X(G[k][0]), Y(G[k][1]), 17, stroke=INK, w=5)
        c.rrect(820, 1, 419, H_ - 2, 18, fill=LT)
        c.text(844, 50, 'tries', 30, GRY)
        c.text(844, 112, f'{n} of 300', 54, INK, True)
        c.text(844, 180, 'fastest so far', 30, GRY)
        c.text(844, 242, f'{m[:n].min():.2f} s' if m[:n].min() < 5 else 'none', 54, INK, True)
        for i, (t, cc, q) in enumerate((('arrives', GRN, (m[:n] < 5).sum()), ('hits the shelf', ACT, (m[:n] == 9).sum()), ('is too late', GRY, (m[:n] == 6).sum()))):
            y = 330 + 76 * i
            c.circ(858, y - 11, 12, fill=cc)
            c.text(884, y, t, 31, INK)
            c.text(1214, y, str(q), 34, cc, True, 'r')
        c.circ(858, 330 + 3 * 76 - 11, 15, stroke=INK, w=5)
        c.text(884, 330 + 3 * 76, 'the fastest pair', 31, INK)
        return c.arr()

    print('best', b, g, 'arrive', (m < 5).sum(), 'shelf', (m == 9).sum(), 'late', (m == 6).sum())
    fr = [frame(300)] * 14 + [frame(n) for n in list(range(1, 21)) + list(range(25, 301, 5))]
    write_gif(fr, GIF + 'C2_part2_topic3_search.gif', 12, 64, dither='none', hold_last=20)

# FIGURE C2_part2_topic3_two.gif
#        C2, part 2, "Result: none of the six parcels arrives" | topic C2.3
if do('two'):
    b, g, *_ = tries((2, 2), (1, 1), (0, 0))
    R = real(g)
    print('guessed', b, g, [r[1][1] for r in R])
    scene('C2_part2_topic3_two.gif', [(0, traj(*g, *PRACTICE))], 'Practice world', R, 'Test world, six parcels', T=1.3)

# FIGURE C2_part2_topic3_many.gif
#        C2, part 2, "Result: all six parcels arrive" | topic C2.3
if do('many'):
    b, g, G, m, W, A = tries((2, 8), (2, 2), (0.05, 0.05))
    R = real(g)
    print('varied', b, g, [r[1][1] for r in R])
    scene('C2_part2_topic3_many.gif', [(w[0] - 2, traj(*g, *w, 1.0)) for w in W[:12]], '12 of 20 practice worlds', R, 'Test world, six parcels', T=2.1)

# FIGURE C2_part2_topic3_old_news.gif
#        C2, part 2, "Why is a delay so bad?" | topic C2.3
if do('news'):
    b, g, *_ = tries((2, 2), (1, 1), (0, 0))
    X_, U, t, dead, far, V = drive(*g, *TEST[0], stop=False)
    n = next(i for i in range(500) if X_[i] > SHELF)
    gap = np.array([X_[i] - X_[max(0, i - 5)] for i in range(n + 1)]) * 100
    print('largest distance', gap.max(), 'cm, top speed', V.max(), 'at the goal', V[next(i for i in range(500) if X_[i] > GOAL)])
    S = 640
    x0 = 70

    def frame(k):
        c = Cv(W_, H_)
        c.rrect(1, 1, 1238, 372, 18, fill=LT)
        y = 270
        c.line([(x0 - 20, y), (x0 + (SHELF + 0.1) * S + 4, y)], GRY, 4)
        c.line([(x0 + GOAL * S, 130), (x0 + GOAL * S, y)], GRN, 4, 0.9, [8, 8])
        c.text(x0 + GOAL * S, 116, 'goal', 30, GRN, True, 'c')
        c.rrect(x0 + (SHELF + 0.1) * S, 100, 26, 170, 4, fill=INK)
        c.text(x0 + (SHELF + 0.1) * S + 26, 88, 'shelf', 30, INK, True, 'r')
        a, b_ = X_[max(0, k - 5)], min(X_[k], SHELF)
        c.rrect(x0 + a * S - 64, y - 76, 128, 52, 8, fill=THINK, a=0.35)
        c.rrect(x0 + b_ * S - 64, y - 76, 128, 52, 8, fill=SENSE)
        [c.circ(x0 + b_ * S + q * 38, y - 14, 14, fill=INK) for q in (-1, 1)]
        yy = 316
        if (b_ - a) * S > 24:
            c.line([(x0 + a * S, yy - 8), (x0 + a * S, yy + 8)], ACT, 4)
            c.line([(x0 + b_ * S, yy - 8), (x0 + b_ * S, yy + 8)], ACT, 4)
            c.line([(x0 + a * S, yy), (x0 + b_ * S, yy)], ACT, 5)
        c.text(x0 + (a + b_) / 2 * S, yy + 42, f'{gap[k]:.0f} cm', 34, ACT, True, 'c')
        c.rrect(24, 22, 34, 24, 5, fill=SENSE)
        c.text(70, 46, 'where the cart is', 30, INK)
        c.rrect(354, 22, 34, 24, 5, fill=THINK, a=0.35)
        c.text(400, 46, 'where it was when the force was chosen', 30, INK)
        c.rrect(1, 388, 1238, 250, 18, fill=LT)
        c.text(24, 430, 'distance between the two', 30, INK, True)
        P = lambda i: (110 + i / n * 1080, 606 - gap[i] / 25 * 150)
        for v in (0, 10, 20):
            c.line([(110, 606 - v * 6), (1190, 606 - v * 6)], LINE, 2)
            c.text(98, 615 - v * 6, str(v), 25, GRY, False, 'r')
        c.text(1214, 430, f'{k*DT:.2f} s', 32, INK, True, 'r')
        c.line([P(i) for i in range(k + 1)], ACT, 6) if k else None
        c.circ(*P(k), 9, fill=ACT)
        c.text(24, 470, 'cm', 26, GRY)
        return c.arr()

    fr = [frame(n - 6)] * 10
    for k in range(0, n + 1):
        fr += [frame(k)] * 2
    write_gif(fr, GIF + 'C2_part2_topic3_old_news.gif', 14, 64, dither='none', hold_last=18)


def speeds(u, fr, delay, motor, mass=2.0):
    n = delay / DT
    i = np.arange(len(u))
    v, o = 0.0, []
    for f in np.interp(i - n, i, u, left=0.0):
        v += DT * (f * motor - fr * max(-1, min(1, v / 0.02))) / mass
        o.append(v)
    return np.array(o)


# FIGURE C2_part2_topic3_push.gif
#        C2, part 2, "Way 1: measure with one push" | topic C2.3
if do('push'):
    n = 100
    u = np.r_[np.full(50, 12.0), np.zeros(50)]
    v = speeds(u, 2.0, 0.05, 0.85)
    x = np.cumsum(v) * DT
    X = lambda k: 90 + k / n * 1100
    Y = lambda q: 590 - q / 2.2 * 290

    def frame(k):
        c = Cv(W_, H_)
        c.rrect(1, 1, 1238, 214, 18, fill=LT)
        c.line([(40, 180), (1200, 180)], GRY, 4)
        px = 180 + x[min(k, n - 1)] * 700
        c.rrect(px - 60, 110, 120, 48, 8, fill=SENSE)
        [c.circ(px + q * 36, 166, 13, fill=INK) for q in (-1, 1)]
        if k < 50:
            c.arrow(px - 160, 134, px - 68, 134, THINK, 8, 24)
            c.text(px - 164, 100, '12 N', 32, THINK, True)
        c.text(24, 46, 'The program orders a push of 12 N for half a second. Then nothing.', 32, INK, True)
        c.rrect(1, 226, 1238, 412, 18, fill=LT)
        c.text(24, 268, 'speed in m/s', 30, INK, True)
        for q in (0, 1, 2):
            c.line([(X(0), Y(q)), (X(n), Y(q))], LINE, 2)
            c.text(X(0) - 12, Y(q) + 9, str(q), 26, GRY, False, 'r')
        for q in (0, 0.25, 0.5, 0.75, 1.0):
            c.text(X(q * 100), 626, f'{q:g}', 26, GRY, False, 'c')
        c.text(1214, 626, 's', 26, GRY, False, 'r')
        c.line([(X(0), Y(0) + 0), (X(50), Y(0))], THINK, 10, 0.6)
        for i in range(0, k, 2):
            c.circ(X(i + 1), Y(v[i]), 6, fill=INK, a=0.7)
        if k >= 8:
            c.text(X(13), Y(0) - 14, '50 ms late', 28, ACT, True)
        if k >= 48:
            c.text(X(26) - 20, Y(1.35), '+4.1 m/s in each second', 32, SENSE, True, 'r')
            c.line([(X(6), Y(v[5])), (X(54), Y(v[53]))], SENSE, 5)
        if k >= 98:
            c.text(X(80), Y(2.1), '−1.0 m/s in each second', 32, THINK, True, 'c')
            c.line([(X(56), Y(v[55])), (X(99), Y(v[98]))], THINK, 5)
        return c.arr()

    print('speeding up', (v[45] - v[15]) / 0.3, 'slowing down', (v[60] - v[90]) / 0.3, 'way', x[-1])
    fr = [frame(100)] * 14 + [frame(k) for k in range(0, 101, 2)]
    write_gif(fr, GIF + 'C2_part2_topic3_push.gif', 12, 64, dither='none', hold_last=26)

# FIGURE C2_part2_topic3_fit.gif
#        C2, part 2, "The computer turns the three knobs" | topic C2.3 | data: C2_part2_numbers_adaptation.py
if do('fit'):
    d = np.load(ROOT + '/C2/intermediate/ident.npz')
    u, meas = d['u'], d['meas']
    p = np.array([0.3, 0.005, 1.15])
    P = [p]
    h = np.array([0.02, 0.001, 0.005])
    lam = 0.4
    for it in range(12):
        e = speeds(u, *p) - meas
        J = np.stack([(speeds(u, *(p + h * np.eye(3)[i])) - speeds(u, *(p - h * np.eye(3)[i]))) / (2 * h[i]) for i in range(3)], 1)
        p = p + np.linalg.solve(J.T @ J + lam * np.diag(np.diag(J.T @ J)), -J.T @ e)
        lam *= 0.6
        P.append(p)
    P = P[:9] + [d['p1']]
    print('identified', P[-1], 'rms', np.sqrt(np.mean((speeds(u, *P[-1]) - meas) ** 2)))
    X = lambda t: 70 + t / 2.2 * 690
    Y = lambda v: 320 - v * 105
    seq = [P[-1]] * 12 + [P[0]] * 8
    for a, b in zip(P[:-1], P[1:]):
        seq += [a + (b - a) * k / 6 for k in range(1, 7)]
    t = np.arange(len(u)) * DT
    fr = []
    for p in seq:
        c = Cv(W_, H_)
        c.rrect(1, 1, 798, H_ - 2, 18, fill=LT)
        c.text(24, 46, 'Speed of the cart', 35, INK, True)
        for v in (-1, 0, 1, 2):
            c.line([(X(0), Y(v)), (X(2.2), Y(v))], LINE, 2)
            c.text(60, Y(v) + 9, mi(v), 26, GRY, False, 'r')
        c.text(24, 84, 'm/s', 26, GRY)
        c.line([(X(0), 590), (X(2.2), 590)], LINE, 2)
        c.line([(X(0), 590)] + [q for i in range(len(u)) for q in ((X(t[i]), 585 - u[i] * 2.5), (X(t[i] + DT), 585 - u[i] * 2.5))], THINK, 4, 0.8)
        c.text(X(0), 508, 'the forces that were ordered', 28, THINK)
        for i in range(0, len(u), 3):
            c.circ(X(t[i]), Y(meas[i]), 7, fill=INK, a=0.55)
        o = speeds(u, *p)
        e = np.sqrt(np.mean((o - meas) ** 2))
        inside = [i for i in range(len(u)) if Y(o[i]) > 100]
        for part in np.split(inside, np.where(np.diff(inside) > 1)[0] + 1):  # the curve is cut at the upper edge of the chart
            c.line([(X(t[i]), Y(o[i])) for i in part], ACT, 7)
        c.circ(X(1.42), 36, 8, fill=INK, a=0.6)
        c.text(X(1.42) + 20, 46, 'measured', 28, INK)
        c.text(X(1.42) + 165, 46, 'model', 28, ACT, True)
        c.rrect(820, 1, 419, H_ - 2, 18, fill=LT)
        y = 50
        for l, val, q in (('friction', f'{p[0]:.2f} N', p[0] / 3), ('delay', f'{p[1]*1000:.0f} ms', p[1] / 0.08), ('strength of the motor', f'{p[2]*100:.0f}%', p[2] / 1.3)):
            c.text(844, y, l, 30, GRY)
            c.text(844, y + 56, val, 54, INK, True)
            c.rrect(844, y + 74, 370, 12, 6, fill=LINE)
            c.rrect(844, y + 74, max(12, 370 * min(1, max(0, q))), 12, 6, fill=SENSE)
            y += 150
        c.line([(844, y - 24), (1214, y - 24)], LINE, 2)
        c.text(844, y + 18, 'remaining error', 30, GRY)
        c.text(844, y + 76, f'{e:.2f} m/s', 54, ACT if e > 0.06 else GRN, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C2_part2_topic3_fit.gif', 14, 64, dither='none', hold_last=30)

# FIGURE C2_part2_topic3_other_movement.png
#        C2, part 2, "Test the model on another movement" | topic C2.3 | data: C2_part2_deeper_numbers.py residual
if do('other'):
    d = np.load(ROOT + '/C2/intermediate/C2_part2_deeper_residual.npz')
    n_ = 'friction of another form '
    c = Cv(W_, H_)
    for x, t1, y_, q, lo in ((0, 'Same movement as in the fit', d[n_ + 'y'], d[n_ + 'fit'], 0), (630, 'Another movement', d[n_ + 'z'], d[n_ + 'pred'], 0)):
        e = np.sqrt(np.mean((y_ - q) ** 2))
        print(t1, 'remaining error', e)
        panel(c, x, 610, H_, t1, '', SENSE if not x else ACT)
        X = lambda k: x + 70 + k / 220 * 510
        Y = lambda v: 322 - v * 78
        for v in (-2, -1, 0, 1, 2):
            c.line([(X(0), Y(v)), (X(220), Y(v))], LINE, 2)
            c.text(X(0) - 10, Y(v) + 9, mi(v), 26, GRY, False, 'r')
        c.text(x + 24, 92, 'speed in m/s', 26, GRY)
        [c.circ(X(k), Y(y_[k]), 6, fill=INK, a=0.5) for k in range(0, 220, 4)]
        c.line([(X(k), Y(q[k])) for k in range(220)], ACT, 6)
        c.text(x + 24, 610, f'remaining error {e:.2f} m/s', 34, GRN if e < 0.06 else ACT, True)
        for v in (0, 1, 2):
            c.text(X(v * 100), 556, f'{v} s', 26, GRY, False, 'c')
    c.circ(640 + 330, 86, 8, fill=INK, a=0.6)
    c.text(640 + 346, 94, 'measured', 27, INK)
    c.text(640 + 486, 94, 'model', 27, ACT, True)
    cv2.imwrite(AS + 'C2_part2_topic3_other_movement.png', c.arr()[..., ::-1])


@njit(cache=True)
def adap(kps, kds, ms, mass, fr, delay, motor):
    x = v = 0.0
    arr = 0.0
    n = int(round(delay / DT))
    buf = np.zeros(n + 1)
    est = 8.0
    h = np.zeros(500)
    tr = np.zeros(501)
    for i in range(500):
        if i == 16:
            est = max(2.0, min(8.0, (12 * motor - fr) / ((h[14] - h[8]) / 0.06)))
        kp = np.interp(est, ms, kps)
        kd = np.interp(est, ms, kds)
        f = 12.0 if i < 16 else kp * (GOAL - x) - kd * v
        f = max(-LIMIT, min(LIMIT, f))
        buf[i % (n + 1)] = f
        f = buf[(i - n) % (n + 1)] if i >= n else 0.0
        v += DT * (f * motor - fr * max(-1.0, min(1.0, v / 0.02))) / mass
        x += DT * v
        h[i] = v
        tr[i + 1] = x
        if abs(x - GOAL) > 0.05:
            arr = (i + 1) * DT
    return tr, arr, est


# FIGURE C2_part2_topic3_adapt.gif
#        C2, part 2, "Result: feeling the parcel saves time" | topic C2.3
if do('adapt'):
    import io, contextlib

    with contextlib.redirect_stdout(io.StringIO()):
        import C2_part2_numbers_adaptation as q
    rb = [traj(q.robust[1], q.robust[2], *w) for w in q.real]
    ad = [adap(q.kps, q.kds, q.grid, *w) for w in q.real]
    print('one pair', [a[1] for a in rb], np.mean([a[1] for a in rb]), 'feels first', [a[1] for a in ad], np.mean([a[1] for a in ad]), 'mass', [round(a[2], 1) for a in ad])
    fr = []
    for f in range(93):
        k = 2 * f
        c = Cv(W_, H_)
        panel(c, 0, 612, H_, 'One pair of numbers for all', '', THINK)
        panel(c, 628, 612, H_, 'First feel, then drive', '', SENSE)
        c.text(1216, 46, f'{k*DT:.1f} s', 35, INK, True, 'r')
        for i, kg in enumerate(LO):
            y = 132 + i * 92
            for x0, (o, t, z), col in ((46, rb[i], THINK), (674, ad[i], SENSE)):
                s = 212
                rail(c, x0, y, s)
                cart(c, x0 + min(o[min(k, 500)], SHELF) * s, y, s, kg, col)
                if k * DT >= t:
                    tick(c, x0 + 430, y - 24, True)
                    c.text(x0 + 452, y - 14, f'{t:.2f} s', 30, GRN, True)
                elif col == SENSE and k >= 16:
                    c.text(x0 + 414, y - 14, f'feels {z:.0f} kg', 28, INK, True)
        fr.append(c.arr())
    fr = [fr[-1]] * 10 + fr
    write_gif(fr, GIF + 'C2_part2_topic3_adapt.gif', 14, 64, dither='none', hold_last=30)
# ---- a twin that notices wear (calculated example)

# FIGURE C2_part2_slide28_topic6_wear.gif
#        C2, part 2, "A copy that notices wear" | topic C2.6
#        only this one: python3 C2/C2_part2_animations_2d.py wear
if do('wear'):
    r = np.random.default_rng(6)
    wk = np.arange(0, 53)
    truth = 2.0 + 0.05 * np.sin(wk / 5) + np.where(wk > 14, 1.55 * ((wk - 14) / 26) ** 2.0, 0)
    m = truth + r.normal(0, 0.07, 53)
    LIM = 3.5
    W, H = 1240, 640
    fr = []
    X = lambda w: 80 + w / 52 * 730
    Y = lambda v: 560 - (v - 1.5) / 2.5 * 440
    found = None
    pred = None
    seq = []
    rep = 34
    for w in range(2, rep + 1):
        a = m[max(0, w - 9) : w + 1]
        b = wk[max(0, w - 9) : w + 1]
        sl, ic = np.polyfit(b, a, 1)
        if w > 10 and found is None and a[-3:].mean() > 2.0 + 0.25:
            found = w
        # quadratic look ahead once found
        if found is not None:
            t0 = min(found - 9, 14)
            q = np.polyfit((wk[t0 : w + 1] - t0), m[t0 : w + 1], 2)
            zz = [ww for ww in np.arange(w, 60, 0.1) if np.polyval(q, ww - t0) > LIM]
            pred = zz[0] if zz else None
        else:
            q = None
            t0 = 0
        seq.append((w, q, t0, pred, found))
    print(
        'found in week',
        found,
        'predicted limit',
        [(s[0], None if s[3] is None else round(s[3], 1)) for s in seq if s[4]],
        'true limit week',
        next(w for w in np.arange(14, 60, 0.1) if 2 + 0.05 * s_(w / 5) + 1.55 * ((w - 14) / 26) ** 2 > LIM),
    )
    for w, q, t0, pr, fd in seq:
        c = Cv(W, H)
        c.rrect(1, 1, 838, H - 2, 18, fill=LT)
        c.text(24, 46, 'Friction in the gear, estimated every week', 35, INK, True)
        for v in (2, 3):
            c.line([(X(0), Y(v)), (X(52), Y(v))], LINE, 2)
            c.text(70, Y(v) + 9, str(v), 26, GRY, False, 'r')
        c.text(24, 84, 'N m', 26, GRY)
        c.line([(X(0), Y(LIM)), (X(52), Y(LIM))], ACT, 4, 1, [12, 9])
        c.text(X(0) + 6, Y(LIM) - 14, 'here the gear must be changed', 28, ACT, True)
        for v in (0, 10, 20, 30, 40, 50):
            c.text(X(v), 600, str(v), 26, GRY, False, 'c')
        c.text(X(52), 628, 'week', 26, GRY, False, 'r')
        for i in range(w + 1):
            c.circ(X(wk[i]), Y(m[i]), 8, fill=INK if (fd is None or i < fd - 2) else ACT, a=0.75)
        if q is not None:
            e = min(52, (pr or 52))
            xs = np.linspace(t0, e, 60)
            c.line([(X(z), Y(min(4, np.polyval(q, z - t0)))) for z in xs], THINK, 6, 1, [14, 10])
            if pr and pr < 52:
                c.line([(X(pr), Y(LIM)), (X(pr), 560)], THINK, 3, 1, [6, 6])
        c.rrect(860, 1, 379, H - 2, 18, fill=LT)
        c.text(884, 50, 'today', 30, GRY)
        c.text(884, 116, f'week {w}', 60, INK, True)
        c.text(884, 190, 'the copy says', 30, GRY)
        if fd is None:
            c.text(884, 244, 'all normal', 48, GRN, True)
        else:
            c.text(884, 244, 'friction grows', 48, ACT, True)
            c.text(884, 310, 'limit reached about', 30, GRY)
            c.text(884, 376, f'week {pr:.0f}' if pr else '…', 60, THINK, True)
        if w >= rep:
            c.text(884, 470, 'new gear ordered,', 33, GRN, True)
            c.text(884, 510, 'changed on Sunday', 33, GRN, True)
        fr += [c.arr()] * 3
    write_gif(fr, GIF + 'C2_part2_slide28_topic6_wear.gif', 12, 64, dither='none', hold_last=30)
# ---- real time: three schedules

# FIGURE C2_part2_slide31_topic6_rt.gif
#        C2, part 2, "The robot does not wait for the computer" | topic C2.6
#        only this one: python3 C2/C2_part2_animations_2d.py rt
if do('rt'):
    W, H = 1240, 640
    fr = []
    r = np.random.default_rng(4)
    S = 2.0
    rows = [
        ('Fast enough, always', GRN, np.clip(r.normal(0.55, 0.08, 10), 0.4, 0.75)),
        ('Fast enough on average', AMB, np.array([0.5, 0.45, 0.6, 0.5, 1.85, 0.5, 0.55, 0.5, 0.45, 0.5])),
        ('Too slow', ACT, np.full(10, 1.35)),
    ]
    X = lambda t: 44 + t * 114.0
    N = 100
    for f in range(N):
        t = f / (N - 1) * 10.0
        c = Cv(W, H)
        for i, (l, col, d) in enumerate(rows):
            y = i * 214
            c.rrect(1, y + 1, 1238, 204, 18, fill=LT)
            c.text(24, y + 44, l, 35, INK, True)
            for k in range(11):
                c.line([(X(k), y + 78), (X(k), y + 168)], GRY, 3, 0.7)
            st = 0.0
            late = 0
            lt = 0.0
            for k in range(10):
                a = max(k, st)
                e = a + d[k]
                st = e
                over_ = k + 1
                if e > over_ + 1e-6 and t >= over_:  # the deadline has passed and the result is not there, even if the calculation has not begun
                    late += 1
                if a >= t:
                    continue
                ee = min(e, t)
                c.rrect(X(a) + 3, y + 98, max(4, (min(ee, over_) - a) * 114.0 - 4) if ee > a and a < over_ else 4, 50, 6, fill=SENSE) if a < over_ else None
                if ee > over_:
                    z = max(a, over_)
                    c.rrect(X(z) + 3, y + 98, max(4, (ee - z) * 114.0 - 4), 50, 6, fill=ACT)
            c.text(
                1216,
                y + 44,
                ('no value came too late' if late == 0 else f'{late} value{"s" if late>1 else ""} came too late'),
                31,
                GRN if late == 0 else ACT,
                True,
                'r',
            )
            c.line([(X(t), y + 70), (X(t), y + 176)], INK, 4)
            if i == 0:
                c.text(X(0), y + 196, 'one step of real time', 24, GRY)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C2_part2_slide31_topic6_rt.gif', 14, 64, dither='none', hold_last=28)
