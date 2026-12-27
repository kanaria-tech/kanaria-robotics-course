"""Simulated robots with two driven wheels, for the odometry part of B1, part 1 (figures, charts, numbers).

One robot for the whole lecture: wheels 160 mm apart, wheel radius 33 mm, 4096 counts per turn (as on the TurtleBot3).
Random error of a wheel: standard deviation 5.5 mm after the first metre, growing with the square root of the distance.
"""
import math
import numpy as np

B = 0.16  # distance between the wheels in m
SIGMA = 0.0055  # random error of one wheel: m per square root of a metre


def step(p, d, w):
    """one step of odometry with the direction in the middle. p: array (..., 3)"""
    p[..., 0] += d * np.cos(p[..., 2] + w / 2)
    p[..., 1] += d * np.sin(p[..., 2] + w / 2)
    p[..., 2] += w


def square(turn, eR=1.0, eb=1.0, side=2.0, b=B, sigma=0.0, rng=None, cR=1.0, cL=1.0, cb=1.0):
    """The true way of a robot that is told to drive a square and trusts its odometry.
    turn: +1 to the left, -1 to the right. eR: true right wheel / left wheel. eb: true distance of the wheels / believed one.
    cR, cL, cb: corrections in the program. Returns the true poses; the program always believes that it ended at (0, 0)."""
    p = np.zeros(3)
    out = [p.copy()]
    rng = rng or np.random.default_rng(0)
    for _ in range(4):
        for legs in ('straight', 'turn'):
            n = 100
            if legs == 'straight':
                bl = br = side / n
            else:
                br = turn * math.pi / 2 * b * cb / 2 / n
                bl = -br
            for _ in range(n):  # what the wheels really roll, if the program believes bl and br
                tl, tr = bl / cL * 2 / (1 + eR), br / cR * 2 * eR / (1 + eR)
                tl += rng.normal() * sigma * math.sqrt(abs(tl))
                tr += rng.normal() * sigma * math.sqrt(abs(tr))
                step(p, (tl + tr) / 2, (tr - tl) / (b * eb))
                out.append(p.copy())
    return np.array(out)


def cloud(n, length=8.0, sigma=SIGMA, b=B, seed=0, bend=0.0, ds=0.05):
    """n robots get the same command. bend: size of a slow left-right curvature (1/m). Returns the poses every ds."""
    r = np.random.default_rng(seed)
    p = np.zeros((n, 3))
    out = [p.copy()]
    for i in range(int(round(length / ds))):
        k = bend * math.sin(i * ds)
        dl = ds * (1 - k * b / 2) + r.normal(size=n) * sigma * math.sqrt(ds)
        dr = ds * (1 + k * b / 2) + r.normal(size=n) * sigma * math.sqrt(ds)
        step(p, (dl + dr) / 2, (dr - dl) / b)
        out.append(p.copy())
    return np.array(out)


def covariance(length=8.0, sigma=SIGMA, b=B, bend=0.0, ds=0.05):
    """The same with a formula: P <- F P F' + G Q G'. Returns mean poses and covariances every ds."""
    p = np.zeros(3)
    P = np.zeros((3, 3))
    out = [(p.copy(), P.copy())]
    for i in range(int(round(length / ds))):
        k = bend * math.sin(i * ds)
        dl, dr = ds * (1 - k * b / 2), ds * (1 + k * b / 2)
        d, w = (dl + dr) / 2, (dr - dl) / b
        m = p[2] + w / 2
        F = np.array([[1, 0, -d * math.sin(m)], [0, 1, d * math.cos(m)], [0, 0, 1]])
        G = np.array(
            [
                [math.cos(m) / 2 + d * math.sin(m) / (2 * b), math.cos(m) / 2 - d * math.sin(m) / (2 * b)],
                [math.sin(m) / 2 - d * math.cos(m) / (2 * b), math.sin(m) / 2 + d * math.cos(m) / (2 * b)],
                [-1 / b, 1 / b],
            ]
        )
        Q = sigma**2 * np.diag([abs(dl), abs(dr)])
        P = F @ P @ F.T + G @ Q @ G.T
        step(p, d, w)
        out.append((p.copy(), P.copy()))
    return out


def improve(n=300, length=60, ds=0.05, seed=3, over=np.mean, every=10):
    """Error of the position (root mean square of n robots; with over=np.max the worst robot) with wheels, with a gyroscope, and with a landmark every 10 m.
    every: keep one of so many steps (0.05 m each). 10 is enough for the chart, a largest value needs 1.
    Right wheel wrong by 0.3 % (standard deviation, different for each robot), random errors as in the cloud,
    gyroscope: rest of the offset 0.2 degrees per second at 0.5 m/s. Landmark: 5 cm and 1 degree."""
    r = np.random.default_rng(seed)
    T = np.zeros((n, 3))
    est = {k: np.zeros((n, 3)) for k in 'wgl'}
    size = 1 + r.normal(size=n) * 0.003
    offset = r.normal(size=n) * math.radians(0.2) * ds / 0.5
    out = [[0.0, 0.0, 0.0, 0.0]]
    for i in range(int(length / ds)):
        k = 0.6 * math.sin(i * ds / 4)
        tl, tr = ds * (1 - k * B / 2), ds * (1 + k * B / 2)
        d, w = (tl + tr) / 2, (tr - tl) / B
        step(T, d, w)
        ml = tl + r.normal(size=n) * SIGMA * math.sqrt(ds)
        mr = tr * size + r.normal(size=n) * SIGMA * math.sqrt(ds)
        D, turn = (ml + mr) / 2, (mr - ml) / B
        gyro = w + offset + r.normal(size=n) * math.radians(0.02)
        for q, t in (('w', turn), ('g', gyro), ('l', gyro)):
            step(est[q], D, t)
        if (i + 1) * ds % 10 < 1e-6 or 10 - (i + 1) * ds % 10 < 1e-6:
            out.append([(i + 1) * ds] + [float(np.sqrt(over((((est[q] - T)[:, :2]) ** 2).sum(1)))) for q in 'wgl'])
            est['l'][:, :2] = T[:, :2] + r.normal(size=(n, 2)) * 0.05
            est['l'][:, 2] = T[:, 2] + r.normal(size=n) * math.radians(1)
            out.append([(i + 1) * ds + 0.01] + [float(np.sqrt(over((((est[q] - T)[:, :2]) ** 2).sum(1)))) for q in 'wgl'])
        elif i % every == every - 1:
            out.append([(i + 1) * ds] + [float(np.sqrt(over((((est[q] - T)[:, :2]) ** 2).sum(1)))) for q in 'wgl'])
    return np.array(out)


def umbmark(ends_cw, ends_ccw, side, b=B):
    """Borenstein and Feng (1996), equations 4.20 to 4.32: from the mean end points of both directions to the corrections.
    End points: true position minus believed position, start (0, 0), first side along x."""
    cw, ccw = np.mean(ends_cw, 0), np.mean(ends_ccw, 0)
    alpha = ((cw[0] + ccw[0]) / (-4 * side) + (cw[1] - ccw[1]) / (-4 * side)) / 2
    beta = ((cw[0] - ccw[0]) / (-4 * side) + (cw[1] + ccw[1]) / (-4 * side)) / 2
    q = b * math.sin(beta / 2)
    Ed = (side + q) / (side - q)  # the same as (R + b/2) / (R - b/2), and right for beta = 0, too
    R = side / 2 / math.sin(beta / 2) if beta else math.inf  # only to print it
    Eb = (math.pi / 2) / (math.pi / 2 - alpha)
    return dict(cw=cw, ccw=ccw, alpha=alpha, beta=beta, R=R, Ed=Ed, Eb=Eb, cL=2 / (Ed + 1), cR=2 / (1 / Ed + 1))


def loop(points, ds=0.01):
    """a closed smooth line through the points, one point every ds"""
    from scipy.interpolate import splev, splprep

    t, _ = splprep(np.array(points, float).T, s=0, k=3, per=True)
    q = np.array(splev(np.linspace(0, 1, 6000), t)).T
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]
    return np.array([np.interp(np.arange(0, s[-1], ds), s, q[:, i]) for i in (0, 1)]).T


ROOM = [(0, 0), (2.4, -0.15), (4.6, 0.35), (5.2, 1.7), (3.9, 2.6), (2.5, 1.9), (1.1, 2.7), (-0.6, 2.4), (-1.1, 1.0), (0, 0)]


def two_positions(rounds=2, every=6.0, seed=2, size=1.004, speed=0.5):
    """One robot drives rounds on a closed line. odom: wheels only. map: odom, corrected at a landmark every `every` metres
    (5 cm and 1 degree of error). Returns arrays every 1 cm: true pose, odom pose, map pose, and the indices of the landmarks."""
    r = np.random.default_rng(seed)
    way = loop(ROOM)
    way = np.vstack([way] * rounds)
    dx = np.diff(way, axis=0)
    head = np.unwrap(np.arctan2(dx[:, 1], dx[:, 0]))
    true = np.c_[way[:-1], head]
    odom = [true[0].copy()]
    shift = np.array([0.0, 0.0, 0.0])  # the frame odom, seen in the frame map: x, y, angle

    def moved(o):
        c, s = math.cos(shift[2]), math.sin(shift[2])
        return np.array([shift[0] + c * o[0] - s * o[1], shift[1] + s * o[0] + c * o[1], shift[2] + o[2]])

    maps, marks = [true[0].copy()], []
    p = true[0].copy()
    for i in range(1, len(true)):
        d, w = math.hypot(*(true[i, :2] - true[i - 1, :2])), true[i, 2] - true[i - 1, 2]
        ml = (d - w * B / 2) + r.normal() * SIGMA * math.sqrt(d)
        mr = (d + w * B / 2) * size + r.normal() * SIGMA * math.sqrt(d)
        step(p, (ml + mr) / 2, (mr - ml) / B)
        odom.append(p.copy())
        if i % int(every * 100) == 0:
            seen = true[i] + np.r_[r.normal(size=2) * 0.05, r.normal() * math.radians(1)]
            a = seen[2] - p[2]
            c, s = math.cos(a), math.sin(a)
            shift[:] = [seen[0] - c * p[0] + s * p[1], seen[1] - s * p[0] - c * p[1], a]
            marks.append(i)
        maps.append(moved(p))
    return true, np.array(odom), np.array(maps), marks


def jump(odom, maps, i):
    """How far does the map position jump at step i (metres)? Position after the correction, minus the position that the
    odometry of this step would have given without it. The own movement of the robot in this step does not count."""
    a = maps[i - 1][2] - odom[i - 1][2]
    d = odom[i][:2] - odom[i - 1][:2]
    before = maps[i - 1][:2] + np.array([math.cos(a) * d[0] - math.sin(a) * d[1], math.sin(a) * d[0] + math.cos(a) * d[1]])
    return math.hypot(*(maps[i][:2] - before))


def slip_turn(seed=1, dt=0.02):
    """The wheels turn the robot by 90 degrees in 2 s. From 0.6 s to 1.5 s one wheel is on a wet spot, and the robot turns
    only at a quarter of the ordered rate. Returns time, direction from the wheels, direction from the gyroscope."""
    r = np.random.default_rng(seed)
    t = np.arange(0, 3 + dt / 2, dt)
    order = np.where((t > 0.4) & (t <= 2.4), 45.0, 0.0)
    true = np.where((t > 1.0) & (t <= 1.9), 0.26 * order, order)
    wheels = np.cumsum(order) * dt
    gyro = np.cumsum(true + r.normal(size=len(t)) * 1.0 + 0.2) * dt
    return t, wheels, gyro
