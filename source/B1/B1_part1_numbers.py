"""Every number of B1, part 1 (slides, notes, chapter), calculated again.

    .venv/bin/python B1/B1_part1_numbers.py            prints them topic by topic
"""
import json
import math
import os
import sys

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
from B1_part1_odometry_simulation import B, SIGMA, cloud, covariance, improve, jump, slip_turn, square, two_positions, umbmark

deg, rad, pi = math.degrees, math.radians, math.pi


def head(t):
    print('\n== ' + t)


def wheels():
    head('B1.1 two driven wheels, b = 0.16 m')
    vl, vr = 0.10, 0.20
    v, w = (vl + vr) / 2, (vr - vl) / B
    print(f'v {v:.3f} m/s, omega {w:.3f} rad/s = {deg(w):.1f} deg/s, radius {v / w:.3f} m, inner wheel {v / w - B / 2:.3f}, outer wheel {v / w + B / 2:.3f}')
    head('limit of the wheels 0.22 m/s, order v = 0.20, omega = 1.5')
    vl, vr = 0.20 - 1.5 * B / 2, 0.20 + 1.5 * B / 2
    k = 0.22 / vr
    print(f'ordered: {vl:.3f} {vr:.3f} radius {0.2 / 1.5:.3f}')
    for n, (a, b) in {'cut': (vl, 0.22), 'scaled': (k * vl, 0.22)}.items():
        v, w = (a + b) / 2, (b - a) / B
        print(f'{n}: {a:.3f} {b:.3f} v {v:.4f} omega {w:.3f} radius {v / w:.3f} ({100 * (v / w / (0.2 / 1.5) - 1):+.0f} %)')
    head('car, wheelbase 2.7 m, track 1.55 m')
    for d in (35, 33):
        R = 2.7 / math.tan(rad(d))
        print(f'{d} deg: R {R:.2f} m, inner {deg(math.atan(2.7 / (R - 0.775))):.1f}, outer {deg(math.atan(2.7 / (R + 0.775))):.1f}, circle between kerbs (outer front wheel) {2 * math.hypot(R + 0.775, 2.7):.1f} m')
    print(f'check yourself 2: {2.5 / math.tan(rad(30)):.2f} m')
    head('three omni wheels at 90, 210, 330 degrees')
    for v in ((1, 0), (0, 1)):
        print(v, [round(-math.sin(rad(a)) * v[0] + math.cos(rad(a)) * v[1], 2) for a in (90, 210, 330)])


def equations():
    head('G1, G2: constraint matrices. Columns: vx, vy, omega in the frame of the robot')

    def roll(al, be, l):
        """fixed or steered wheel at angle al, distance l; its axle points along al + be (0: axle through the centre)"""
        return [math.sin(al + be), -math.cos(al + be), -l * math.cos(be)], [math.cos(al + be), math.sin(al + be), l * math.sin(be)]

    def show(name, wheels, steered=()):
        C = np.array([roll(*w)[1] for w in wheels])
        Cs = np.array([roll(*wheels[i])[1] for i in steered]) if steered else np.zeros((1, 3))
        m, s = 3 - np.linalg.matrix_rank(C, 1e-9), np.linalg.matrix_rank(Cs, 1e-9)
        null = np.linalg.svd(C)[2][np.linalg.matrix_rank(C, 1e-9) :]
        print(f'{name}: rank {np.linalg.matrix_rank(C, 1e-9)}, mobility {m}, steerability {s}, manoeuvrability {m + s}, allowed {null.round(2).tolist()}')

    b, L = 0.16, 2.7
    show('two fixed wheels on one axle', [(pi / 2, 0, b / 2), (-pi / 2, 0, b / 2)])
    show('bicycle, front wheel straight', [(0, pi / 2, 0.0), (0, pi / 2, L)], [1])
    show('bicycle, front wheel 20 deg', [(0, pi / 2, 0.0), (0, pi / 2 + rad(20), L)], [1])
    show('two steered wheels', [(0, pi / 2 + rad(20), 0.4), (pi, pi / 2 + rad(-30), 0.4)], [0, 1])
    show('one steered wheel, two free ones (castors)', [(0, pi / 2 + rad(20), 0.4)], [0])
    # differential drive, rolling and sliding together
    r = 0.033
    al = (pi / 2, -pi / 2)
    A = np.array([[1, 0, -b / 2], [1, 0, b / 2], [0, 1, 0]])
    print('robot speeds from wheel speeds (left, right), r = 33 mm, b = 160 mm:\n', (np.linalg.inv(A) @ np.diag([r, r, 1])).round(4))
    w = np.linalg.solve(A, [0.10, 0.20, 0])
    print('check 0.10 / 0.20 m/s:', w)
    head('G2: four moves with two wheels: forwards a, turn, back a, turn back')
    for a, t in ((0.5, 10), (0.5, 20), (0.1, 5)):
        print(f'a = {a} m, {t} deg: sideways {100 * a * math.sin(rad(t)):.1f} cm, along {100 * a * (1 - math.cos(rad(t))):.1f} cm; product {100 * a * rad(t):.1f}')
    print(f'parking: radius {2.7 / math.tan(rad(33)):.2f} m, 2.05 m to the side needs two arcs of {deg(math.acos(1 - 2.05 / 2 / (2.7 / math.tan(rad(33))))):.0f} degrees')
    head('G3: omni and mecanum')
    M = np.array([[1, -1, -1], [1, 1, 1], [1, 1, -1], [1, -1, 1.0]])  # FL FR RL RR, k = 1
    print('mecanum rank', np.linalg.matrix_rank(M), 'without wheel FL', np.linalg.matrix_rank(M[1:]))
    print('pseudo-inverse\n', np.linalg.pinv(M))
    n = np.array([1, 1, -1, -1.0])
    print('wheel speeds that only fight each other:', np.linalg.svd(M.T)[2][3].round(2), 'M^T n =', M.T @ n, ' (FL, FR, RL, RR) = (1, 1, -1, -1)')
    v = np.linalg.solve(M[1:], (M @ [0, 1, 0])[1:])
    print('three driven wheels ordered as for sideways:', v, '-> speed that the free wheel takes', M[0] @ v)
    # wheel FL blocked: its row must give 0; the motions that are left
    print('front left blocked: allowed motions (vx, vy, k omega)', np.linalg.svd(M[:1])[2][1:].round(2).tolist(), 'sideways gives', M[0] @ [0, 1, 0])
    O = np.array([[-math.sin(rad(a)), math.cos(rad(a)), 0.15] for a in (90, 210, 330)])
    print('omni inverse (d = 0.15 m)\n', np.linalg.inv(O).round(3))


def odometry():
    head('B1.2 one step by hand')
    c = 2 * pi * 0.033 / 4096
    L, R = 1000 * c, 1200 * c
    d, w = (L + R) / 2, (R - L) / B
    m = rad(30) + w / 2
    print(f'one turn {1000 * 2 * pi * 0.033:.1f} mm, one count {1000 * c:.4f} mm, left {1000 * L:.1f}, right {1000 * R:.1f}, way {1000 * d:.1f} mm, turn {w:.4f} rad = {deg(w):.2f} deg')
    print(f'x {1 + d * math.cos(m):.3f}, y {2 + d * math.sin(m):.3f}, angle {30 + deg(w):.1f}, middle {deg(m):.1f}')
    head('steps on a circle, v = 0.5, omega = 0.8')
    for hz in (2, 10, 50):
        dt, rr = 1 / hz, 0.5 / 0.8
        n = int(round(2 * pi / 0.8 / dt))
        for name, f in (('old direction', 0), ('middle', 0.5)):
            x = y = a = 0
            off = 0
            for _ in range(n):
                x += 0.5 * math.cos(a + f * 0.8 * dt) * dt
                y += 0.5 * math.sin(a + f * 0.8 * dt) * dt
                a += 0.8 * dt
                off = max(off, abs(math.hypot(x, y - rr) - rr))
            print(f'{hz} per second, {name}: up to {100 * off:.2f} cm off the circle')
    print('exact arc instead of the middle direction: chord / arc =', [round(math.sin(t / 2) / (t / 2), 5) for t in (0.0633, 0.4, 1.0)])
    head('squares, side 2 m')
    for t, kw in (('right wheel 1 % larger', dict(eR=1.01)), ('wheels 3 % farther apart', dict(eb=1.03))):
        for side in (1, -1):
            e = square(side, **kw)[-1]
            print(f'{t}, {"left" if side > 0 else "right"}: end {e[:2].round(2)}, {100 * math.hypot(*e[:2]):.0f} cm, direction {deg(e[2]) - side * 360:+.1f} deg')
    e = square(1, eR=1.01, eb=1 / 0.92)[-1], square(-1, eR=1.01, eb=1 / 0.92)[-1]
    print('two faults that hide each other to the left (wheel +1 %, distance +8.7 %):', [f'{100 * math.hypot(*q[:2]):.0f} cm' for q in e])
    head('cloud: 400 robots, 8 m')
    Q = cloud(400)
    e = Q[-1]
    print(f'random error of a wheel {1000 * SIGMA:.1f} mm after the first metre')
    print(f'side {100 * e[:, 1].std():.0f} cm, along {100 * e[:, 0].std():.1f} cm, direction {deg(e[:, 2].std()):.1f} deg')
    P = covariance()[-1][1]
    print(f'formula (first order): side {100 * math.sqrt(P[1, 1]):.1f}, along {100 * math.sqrt(P[0, 0]):.1f}, direction {deg(math.sqrt(P[2, 2])):.1f}')
    q = SIGMA * math.sqrt(2) / B
    for s in (1, 2, 4, 8, 16):
        i = int(s / 0.05)
        print(f'  after {s} m: direction {deg(q * math.sqrt(s)):.1f} deg, side {100 * q * s**1.5 / math.sqrt(3):.1f} cm', f'(simulated {100 * Q[i][:, 1].std():.1f})' if s <= 8 else '')
    for d_, a in ((10, 2), (100, 1), (30, 1)):
        print(f'{a} deg over {d_} m: {d_ * rad(a):.2f} m')
    head('60 m with curves, 300 robots')
    o = improve()
    print('largest root mean square error (m): wheels %.1f, with gyroscope %.1f, with landmarks %.2f' % tuple(o[:, 1:].max(0)), ' at the end', o[-2].round(2))
    print('worst single robot (m): wheels %.1f, with gyroscope %.1f, with landmarks %.1f' % tuple(improve(over=np.max, every=1)[:, 1:].max(0)), '(every step counted)')
    head('odom and map, one robot')
    t, od, mp, mk = two_positions(every=4.0, seed=13, size=1.003)
    eo, em = np.hypot(*(od - t)[:, :2].T), np.hypot(*(mp - t)[:, :2].T)
    print(f'way {len(t) / 100:.0f} m, odom error at the end {100 * eo[-1]:.0f} cm, largest {100 * eo.max():.0f}, map largest {100 * em.max():.0f}, jumps', [round(100 * jump(od, mp, i)) for i in mk])
    a, w, g = slip_turn()
    print(f'slip: wheels {w[-1]:.0f} deg, gyroscope {g[-1]:.0f} deg')


def calibration():
    head('G5: UMBmark with a robot: right wheel 1 % larger, wheels 3 % farther apart, 5 squares each way')
    for side, sigma in ((2, 0), (2, SIGMA), (4, 0)):
        r = np.random.default_rng(7)
        kw = dict(eR=1.01, eb=1.03, side=side, sigma=sigma, rng=r)
        E = {d: [square(d, **kw)[-1, :2] for _ in range(5)] for d in (1, -1)}
        u = umbmark(E[-1], E[1], side)
        c = dict(cR=u['cR'], cL=u['cL'], cb=u['Eb'])
        F = {d: [square(d, **kw, **c)[-1, :2] for _ in range(5)] for d in (1, -1)}
        m = lambda E: 100 * max(np.hypot(*np.mean(E[d], 0)) for d in E)
        print(
            f"side {side} m, random {1000 * sigma:.1f} mm: cw {u['cw'].round(3)}, ccw {u['ccw'].round(3)}, alpha {deg(u['alpha']):.2f}, beta {deg(u['beta']):.2f}, R {u['R']:.1f} m, "
            f"Ed {u['Ed']:.4f}, Eb {u['Eb']:.4f}, cL {u['cL']:.4f}, cR {u['cR']:.4f}; {m(E):.0f} cm -> {m(F):.0f} cm"
        )
        if sigma:
            print('   scatter of the end points', [np.std(E[d], 0).round(2).tolist() for d in E])


def slip():
    head('G6: slip')
    vw, v = 0.30, 0.10
    print(f'spinning wheel: {vw} at the rim, {v} over the ground: slip ratio {(vw - v) / vw:.2f}')
    print('tracks: wheels say 90, true 60 degrees: the base acts as if it were', 90 / 60, 'times as wide')
    x = np.linspace(0, 1, 1001)
    for n, (Bm, Cm, D) in {'dry asphalt': (10, 1.9, 1.0), 'ice-like': (4, 2.0, 0.1)}.items():
        y = D * np.sin(Cm * np.arctan(Bm * x))
        print(f'example curve {n}: largest {y.max():.2f} at slip {x[y.argmax()]:.2f}, at slip 1: {y[-1]:.2f}')
    ww, wg = 45.0, 0.26 * 45
    print(f'gyroscope test: wheels {ww} deg/s, gyroscope {wg:.0f} deg/s, difference {ww - wg:.0f}, noise 1 deg/s')


def path_following():
    from B1_part1_pure_pursuit_simulation import run

    SIM = dict(delay=0.15, lag=0.05)
    head('B1.7 one formula')
    print(f'50 cm away, 10 cm left: {2 * 0.1 / 0.25:.2f} 1/m, radius {0.25 / 0.2:.2f} m, at 0.4 m/s {deg(0.4 * 0.8):.0f} deg/s;  80 cm, 20 cm right: {-2 * 0.2 / 0.64:.3f} 1/m, radius {0.64 / 0.4:.2f}')
    print('the robot sees the past: ', [f'{v} m/s x 0.15 s = {15 * v:.0f} cm' for v in (0.4, 1.0)])
    head('lookahead, simplified simulation (position 0.15 s old, limited motors)')
    for l in (0.10, 0.30, 0.80):
        o, ok = run(L=l, V=0.4, lost=9, T=60, **SIM)
        print(f'L {l}: average {100 * np.abs(o[:, 4]).mean():.1f}, largest {100 * np.abs(o[:, 4]).max():.0f} cm; in the 24.5 s of the animation {100 * np.abs(o[:2450, 4]).max():.0f} cm')
    for V in (0.4, 0.6, 0.8):
        r = []
        for l in np.arange(0.10, 0.81, 0.01):
            o, ok = run(L=l, V=V, lost=0.30, T=200, **SIM)
            if ok:
                r.append((np.abs(o[:, 4]).mean() * 100, l))
        e, l = min(r)
        near = [q for a, q in r if a < e * 1.1]
        print(f'{V} m/s: best {l:.2f} m = {l / V:.2f} s, average error {e:.1f} cm; within 10 %: {near[0]:.2f} to {near[-1]:.2f} m = {near[0] / V:.2f} to {near[-1] / V:.2f} s')
    head('speed in a bend, 0.5 m/s^2 to the side')
    for R in (0.1, 0.3, 1.0):
        print(f'radius {R} m: {math.sqrt(0.5 * R):.2f} m/s')
    print(f'radius 8 m, 2 m/s^2: {math.sqrt(16):.1f} m/s = {math.sqrt(16) * 3.6:.0f} km/h')
    J = json.load(open(ROOT + '/B1/B1_part1_chart_data.json'))
    print('time of the plan', J['prof'].get('time'))
    head('Stanley')
    print([f'{v} m/s: {deg(math.atan(2.5 / v)):.0f} deg' for v in (5, 25)], f'132 miles = {132 * 1.609344:.0f} km, 7.4 miles = {7.4 * 1.609344:.1f} km, 142 miles = {142 * 1.609344:.0f} km, mean speed {132 / (6 + 53 / 60):.1f} mph = {132 * 1.609344 / (6 + 53 / 60):.0f} km/h')
    head('MPPI: three futures')
    S, u = np.array([1.0, 2.0, 5.0]), np.array([0.12, 0.45, -0.35])
    for lam in (0.3, 1.0, 5.0):
        w = np.exp(-(S - S.min()) / lam)
        w /= w.sum()
        print(f'lambda {lam}: weights {w.round(2)}, order {w @ u:+.2f} rad/s, futures that count {1 / (w**2).sum():.1f}')
    print('56 steps of 0.05 s =', 56 * 0.05, 's')


def stability():
    head('G7: pure pursuit on a straight line with a delay')
    w = math.sqrt(2 + 2 * math.sqrt(2))
    T = math.atan(w) / w
    print(f'critical v tau / L = {T:.4f}, so L > {1 / T:.3f} v tau; undamped frequency sqrt(2) v / L, damping {1 / math.sqrt(2):.3f}')

    def line(ratio, v=0.4, tau=0.2, T=12, dt=0.001):
        L = ratio * v * tau
        e, p, D = 0.05, 0.0, int(tau / dt)
        h = [(e, p)] * (D + 1)
        for _ in range(int(T / dt)):
            a, b = h[-1 - D]
            e += v * p * dt
            p += -2 * v * (a + L * b) / L**2 * dt
            h.append((e, p))
        return np.array(h)[:, 0]

    for r in (1.8, 1.92, 2.0, 2.5, 3.0):
        o = np.abs(line(r))
        print(f'L = {r} v tau: size of the swing in the last 2 s / in seconds 2 to 4: {o[-2000:].max() / o[2000:4000].max():.3f}')
    for v, L in ((0.4, 0.10), (0.4, 0.30), (0.8, 0.30), (1.0, 0.30), (1.0, 0.45)):
        print(f'exercise v = {v}, L = {L}: L / (v tau) = {L / v / 0.20:.2f} with tau = 0.15 + 0.05 s')
    head('G8: Stanley, distance of the front wheel from a straight line, start 3 m')
    for v in (3, 6, 20):
        e, dt, t, o = 3.0, 0.001, 0, []
        while t < 6:
            e -= v * math.sin(math.atan(2.5 * e / v)) * dt
            t += dt
            o.append(e)
        print(f'v = {v}: after 1 s {o[999]:.2f} m, 2 s {o[1999]:.3f} m; pure exponential {3 * math.exp(-2.5):.2f}, {3 * math.exp(-5):.3f}')


def deeper():
    """Numbers that stand only on Go deeper slides."""
    head('G1: four mecanum wheels measured, the least-squares movement')
    k = 0.3
    A = np.array([[1, -1, -k], [1, 1, k], [1, 1, -k], [1, -1, k]])  # FL, FR, RL, RR
    for w in ([1.0, 1.0, 1.0, 1.0], [1.0, 1.0, 1.0, 0.8]):
        xi, *_ = np.linalg.lstsq(A, np.array(w), rcond=None)
        print(w, 'movement', xi.round(3), 'rest', (np.array(w) - A @ xi).round(3))
    head('G2: four moves, a = 0.5 m, sizes of the angle')
    for g in (20, 10, 5):
        print(g, 'degrees:', round(50 * math.sin(math.radians(g)), 1), 'cm to the side,', round(2 * 50), 'cm driven')
    head('G9: speed plan along the path of the exercise, from the exact lines and arcs, points every millimetre')
    pieces = ((2.6, 0), (0.4, 90), (0.5, 0), (0.3, 90), (0.9, 0), (0.3, 90), (0.6, 0), (0.25, 90), (0.35, 0), (0.25, 90), (0.25, 90), (0.35, 0), (0.35, 90), (0.95, 0))
    ds, kap = [], []
    for q, a in pieces:  # length of a line, or radius of a quarter circle
        way = q if a == 0 else q * math.pi / 2
        m = round(way / 0.001)
        ds += [way / m] * m
        kap += [0 if a == 0 else 1 / q] * m
    ds, kap = np.array(ds), np.array(kap)
    kap = np.maximum(np.r_[0, kap], np.r_[kap, 0])  # at the points between the pieces the tighter one counts

    def plan(vmax, side, gas, brake):
        v = np.minimum(vmax, np.sqrt(side / np.maximum(kap, 1e-9)))
        v[0] = min(0.1, v[0])
        for i in range(1, len(v)):
            v[i] = min(v[i], math.sqrt(v[i - 1] ** 2 + 2 * gas * ds[i - 1]))
        for i in range(len(v) - 2, -1, -1):
            v[i] = min(v[i], math.sqrt(v[i + 1] ** 2 + 2 * brake * ds[i]))
        return float((2 * ds / (v[1:] + v[:-1])).sum()), float(v[1:].min()), float(v.max()), float((v * v * kap).max())

    print(f'length {ds.sum():.2f} m. Columns: time, lowest speed, highest speed, largest push to the side')
    for a in ((1.0, 0.5, 0.6, 0.6), (2.0, 0.5, 0.6, 0.6), (1.0, 0.5, 1.2, 1.2), (1.0, 1.0, 0.6, 0.6), (1.0, 1.0, 1.2, 1.2)):
        print(a, [round(q, 2) for q in plan(*a)])
    head('G8: Stanley with a late pose (distance and direction late), k = 2.5 /s, wheelbase 2.7 m')
    for v in (3, 6, 20):
        a, b = v / 2.7, 2.5
        w = math.sqrt(((a + b) ** 2 + math.sqrt((a + b) ** 4 + 4 * (a * b) ** 2)) / 2)
        print(f'{v} m/s: stable only for a delay below {math.atan((a + b) * w / (a * b)) / w:.2f} s; if only the distance is late: {math.pi / 2 / b:.2f} s')


if __name__ == '__main__':
    for f in (wheels, equations, odometry, calibration, slip, path_following, stability, deeper):
        f()
