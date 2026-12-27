"""Second half of C3_part2_numbers.py: tests of a filter, particle filter, tracking, graphs. It is loaded by C3_part2_numbers.py"""

import contextlib, io, json, math, random, re, sys, types
from math import cos, sin, pi, sqrt, hypot
import numpy as np
from scipy.stats import chi2

PARTS = {}


def part(f):
    PARTS[f.__name__] = f
    return f


def quiet_import(name):
    """the figure scripts draw what stands in sys.argv: import them without drawing"""
    old, sys.argv = sys.argv, ['x', 'nothing']
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            return __import__(name)
    finally:
        sys.argv = old


pool = lambda: __import__('multiprocessing').get_context('fork').Pool(3)


# ───────────────────────── is the filter as good as it says? (C3.3, C3.G15)
def surprises_of(job):
    """the program of the exercise with one more line: it writes down (surprise)² / S for every distance"""
    import C3_part2_exercise_without_webots as X
    from C3_part2_numbers import SETTINGS

    name, seed = job
    log, read = [], open

    class Patched(str):
        pass

    def patched_open(f, *a, **k):
        g = read(f, *a, **k)
        if str(f).endswith('estimate.py'):
            text = g.read()
            assert text.count('    surprise = measured - expected\n') == 1
            text = text.replace('    surprise = measured - expected\n', '    surprise = measured - expected\n    LOG.append(surprise ** 2 / S)\n')
            return io.StringIO('from tools import LOG\n' + text)
        text = g.read()
        return io.StringIO(text + '\nLOG = []\n')

    X.open = patched_open
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            X.run(seed=seed, **SETTINGS[name])
        log = sys.modules['tools'].LOG
    finally:
        del X.open
    a = np.sqrt(np.array(log[20:]))
    return name, float((a > 1).mean()), float((a > 2).mean()), float((a**2).mean())


@part
def surprises():
    """share of the surprises that are larger than 1 and 2 sigma. A bell has 32 and 4.6 percent. 200 noise sequences"""
    names = ['2', '3a', '3b', '4', '6', '7']
    with pool() as p:
        R = p.map(surprises_of, [(k, s) for k in names for s in range(1000, 1200)], chunksize=10)
    out = {}
    for k in names:
        a = np.array([q[1:] for q in R if q[0] == k])
        out[k] = dict(over1=float(a[:, 0].mean()), over2=float(a[:, 1].mean()), nis=float(a[:, 2].mean()), over2_low=float(np.percentile(a[:, 1], 5)), over2_high=float(np.percentile(a[:, 1], 95)))
    return out


def consistency_run(seed, qf, rf, q=1.0, r=0.05, dt=0.1, n=100):
    """a cart whose speed changes at random (exactly the model). The filter uses qf * q and rf * r"""
    g = np.random.default_rng(seed)
    F, G = np.array([[1, dt], [0, 1]]), np.array([dt * dt / 2, dt])
    x, P = np.zeros(2), np.diag([0.05**2, 0.5**2])
    t = x + g.normal(size=2) * np.sqrt(np.diag(P))
    Q, nees, nis, e = np.outer(G, G) * (qf * q) ** 2, [], [], []
    for _ in range(n):
        t = F @ t + G * g.normal() * q
        z = t[0] + g.normal() * r
        x, P = F @ x, F @ P @ F.T + Q
        S = P[0, 0] + (rf * r) ** 2
        nis.append((z - x[0]) ** 2 / S)
        K = P[:, 0] / S
        x, P = x + K * (z - x[0]), P - np.outer(K, P[0])
        nees.append((t - x) @ np.linalg.solve(P, t - x))
        e.append(t[0] - x[0])
    return nees, nis, e


@part
def consistency():
    """NEES (needs the truth, 2 numbers in the state) and NIS (needs only the measurements) for right and wrong noise numbers"""
    M, n = 50, 100
    out = dict(
        nees_bounds=[float(chi2.ppf(p, 2 * M) / M) for p in (0.025, 0.975)],
        nis_bounds=[float(chi2.ppf(p, n) / n) for p in (0.025, 0.975)],
    )
    for name, qf, rf in (('right', 1, 1), ('r_small', 1, 1 / 3), ('r_large', 1, 3), ('q_small', 1 / 10, 1), ('q_large', 10, 1)):
        R = [consistency_run(s, qf, rf) for s in range(1000)]
        nees, nis, e = (np.array([q[i] for q in R]) for i in range(3))
        first = nees[:M].mean(0)
        lo, hi = out['nis_bounds']
        m = nis.mean(1)
        out[name] = dict(
            nees=float(nees.mean()), nis=float(nis.mean()), rms=float(np.sqrt((e**2).mean())), curve=first.round(3).tolist(),
            nees_inside=float(((first > out['nees_bounds'][0]) & (first < out['nees_bounds'][1])).mean()),
            one_run_alarm=float(((m < lo) | (m > hi)).mean()), nis_runs=[float(np.percentile(m, 5)), float(np.percentile(m, 95))],
        )
    # one single moment says little: spread of one NEES value of the right filter
    out['one_value'] = [float(chi2.ppf(p, 2)) for p in (0.05, 0.95)]
    return out


@part
def smoother():
    """the cart again: filter (only the past) against smoother (the whole drive), 300 drives"""
    dt, q, r = 0.1, 1.0, 0.05
    F, Q = np.array([[1, dt], [0, 1]]), q * q * np.array([[dt**4 / 4, dt**3 / 2], [dt**3 / 2, dt**2]])
    from C3_part2_numbers import cart

    E = []
    for s in range(300):
        t, xt, vt, z = cart(s)
        x, P, X, PP, Xm, Pm = np.zeros(2), np.diag([1.0, 1.0]), [], [], [], []
        for y in z:
            x, P = F @ x, F @ P @ F.T + Q
            Xm.append(x)
            Pm.append(P)
            K = P[:, 0] / (P[0, 0] + r * r)
            x, P = x + K * (y - x[0]), P - np.outer(K, P[0])
            X.append(x)
            PP.append(P)
        S = [X[-1]]
        for k in range(len(z) - 2, -1, -1):
            C = PP[k] @ F.T @ np.linalg.inv(Pm[k + 1])
            S.insert(0, X[k] + C @ (S[0] - Xm[k + 1]))
        X, S = np.array(X), np.array(S)
        f = lambda a, b: float(np.sqrt(np.mean((a - b)[10:-10] ** 2)))
        E.append((f(X[:, 0], xt), f(S[:, 0], xt), f(X[:, 1], vt), f(S[:, 1], vt)))
    return dict(zip(('place_filter', 'place_smoother', 'speed_filter', 'speed_smoother'), np.mean(E, 0).tolist()))


@part
def twice():
    """the same measurement is given to the filter as if it were ten independent ones"""
    return dict(claimed=[0.10 / sqrt(k) for k in (1, 2, 10)], real=0.10, inside=float(chi2.cdf(1.96**2 / 10, 1)))


# ───────────────────────── C3.4
def pf_once(job):
    P = quiet_import('C3_part2_particle_filter')
    kind, N, seed = job
    if kind == 'many':
        e, _ = P.run(N, seed)
        return job, bool(e[-8:].mean() < 0.3)  # found: mean error of the last 8 steps (70 cm of driving) below 30 cm
    jp = np.concatenate([P.TR[70:100], P.TR[8:120]])
    e, _ = P.run(1500, seed, inject=N, jump=30, T=jp, known=True)
    return job, e.tolist()


@part
def guesses():
    """how often does the robot find itself? 200 runs for each number of guesses, 18 m of driving. Found: error below 30 cm at the end"""
    Ns, M = [50, 100, 200, 500, 1000, 2000, 5000], 200
    with pool() as p:
        R = p.map(pf_once, [('many', N, 5000 + s) for N in reversed(Ns) for s in range(M)], chunksize=4)
    out = []
    for N in Ns:
        k = sum(ok for (a, b, c), ok in R if b == N)
        f = k / M
        out.append((N, f, 2 * sqrt(f * (1 - f) / M)))
    P = quiet_import('C3_part2_particle_filter')
    way = float(np.hypot(*np.diff(P.TR[:, :2], axis=0).T).sum())
    return dict(found=out, runs=M, way=way, steps=len(P.TR), two_sigma_30=2 * sqrt(0.5 * 0.5 / 30))


@part
def kidnapped():
    """200 runs with 1500 guesses. The robot knows its place at the start. At step 30 it is put into another room"""
    out = {}
    with pool() as p:
        R = p.map(pf_once, [('kid', a, 7000 + s) for a in (0.0, 0.05) for s in range(200)], chunksize=5)
    for a in (0.0, 0.05):
        E = np.array([e for (k, b, s), e in R if b == a])
        out[str(a)] = dict(median=np.median(E, 0).round(3).tolist(), found=float((E[:, -8:].mean(1) < 0.3).mean()), before=float((E[:, 21:29].mean(1) < 0.3).mean()))
    return out


@part
def program():
    """the particle filter on the slide against the histogram filter: same doors (30 cm to each side), same drive (sigma 10 cm), same window (40 cm)"""
    doors = np.array([2.0, 3.5, 8.0])

    def once(seed, n=1000):
        r = np.random.default_rng(seed)
        x = r.uniform(0, 10, n)

        def look(x):
            near = np.abs(x[:, None] - doors).min(1) < 0.3
            w = np.where(near, 0.8, 0.1)
            return r.choice(x, n, p=w / w.sum())

        x = look(x)
        x = x + 1.5 + r.normal(0, 0.1, n)
        x = look(x)
        return float(np.mean(np.abs(x - 3.5) < 0.4))

    a = np.array([once(s) for s in range(1000)])
    # the same calculation with cells of 1 cm. As in the program, a guess may leave the corridor at the right end
    X = np.arange(-200, 1400) / 100 + 0.005
    ring = np.where(np.abs(X[:, None] - doors).min(1) < 0.3, 0.8, 0.1)
    b = ((X > 0) & (X < 10)) * ring
    k = np.exp(-0.5 * (np.arange(-60, 61) / 10) ** 2)
    b = np.convolve(np.concatenate([np.zeros(150), b[:-150]]), k / k.sum(), 'same') * ring
    b = b / b.sum()
    many = [float(np.mean([once(s, m) for s in range(200)])) for m in (100, 1000, 10000)]
    return dict(seed0=once(0), mean=float(a.mean()), sd=float(a.std()), histogram=float(b[np.abs(X - 3.5) < 0.4].sum()), many=many, hundred=float(np.std([once(s, 100) for s in range(1000)])))


@part
def drawing():
    """effective number of guesses during the drive, and what one drawing costs"""
    P = quiet_import('C3_part2_particle_filter')
    e, O = P.run(3000, P.J['main']['seed'], keep=True)
    neff = [float(1 / np.sum(o[1] ** 2)) for o in O]
    r = np.random.default_rng(0)
    n = 1000
    alone = np.mean([len(np.unique(r.integers(0, n, n))) / n for _ in range(200)])
    w = np.array(P.J['wheel']['w'])
    lost = np.mean([3 not in r.choice(8, 8, p=w) for _ in range(20000)])
    return dict(neff=[round(a, 1) for a in neff], n=3000, draws=int(sum(a < 1500 for a in neff)), steps=len(neff), survive_independent=float(alone), survive_comb=1.0, best_lost=float(lost), wheel=P.J['wheel'], example=(1 / sum(w**2)))


# ───────────────────────── C3.8
def track_minute(seed):
    T = quiet_import('C3_part2_ekf_and_tracking')
    X = T.world(60, 5, seed)
    O = T.detect(X, seed)
    out = {}
    for name, kw in (('last', dict(mode='last')), ('kf5', dict(mode='kf', keep=5)), ('kf20', dict(mode='kf', keep=20)), ('kf60', dict(mode='kf', keep=60))):
        o, n = T.track(O, **kw)
        q = T.score(X, o)
        q.pop('ghosts')
        # IDF1: the best one-to-one match between people and names over the whole minute
        names = sorted({l[0] for f in o for l in f})
        ov, boxes = np.zeros((5, max(1, len(names)))), 0
        for k in range(len(X)):
            boxes += len(o[k])
            for l in o[k]:
                d = np.hypot(*(X[k] - l[1][:2]).T)
                ov[d < 0.5, names.index(l[0])] += 1
        a, b = T.linear_sum_assignment(-ov)
        gt = 5 * len(X)
        q.update(n=n, mota=1 - q['miss'] - q['ghost'] * len(X) / gt - q['switch'] / gt, idf1=2 * ov[a, b].sum() / (gt + boxes))
        out[name] = q
    out['detector'] = 1 - np.mean([sum(1 for d in f if d[2] >= 0) for f in O]) / 5
    return out


@part
def tracker():
    """30 different minutes with 5 people"""
    with pool() as p:
        R = p.map(track_minute, range(30))
    out = {k: {q: float(np.mean([r[k][q] for r in R])) for q in R[0][k]} for k in ('last', 'kf5', 'kf20', 'kf60')}
    out['sd_names'] = {k: float(np.std([r[k]['n'] for r in R])) for k in ('last', 'kf5', 'kf20', 'kf60')}
    out['detector_misses'] = float(np.mean([r['detector'] for r in R]))
    return out


@part
def ghosts():
    """what the column "ghosts" of the table means: the same 30 minutes, one process"""
    T = quiet_import('C3_part2_ekf_and_tracking')
    out = {}
    for name, kw in (('last', dict(mode='last')), ('kf5', dict(mode='kf', keep=5)), ('kf20', dict(mode='kf', keep=20)), ('kf60', dict(mode='kf', keep=60))):
        G, far = [], 0
        for sd in range(30):
            X = T.world(60, 5, sd)
            o, _ = T.track(T.detect(X, sd), **kw)
            G += T.score(X, o)['ghosts']
            far += sum(np.hypot(*(X[k] - l[1][:2]).T).min() >= 0.5 for k in range(len(X)) for l in o[k])
        G = np.array(G)
        out[name] = dict(mean=float(G.mean()), pictures_with_one=float((G > 0).mean()), nobody_near=far / len(G))
    return out


def short_scene(sd):
    T = quiet_import('C3_part2_ekf_and_tracking')
    X = T.world(16, 5, sd)
    O = T.detect(X, sd)
    return T.track(O, 'last')[1], T.track(O, 'kf', 30)[1]


@part
def scene():
    """the scene of the animation (16 s): 40 different runs"""
    with pool() as p:
        R = np.array(p.map(short_scene, range(20, 60)))
    return dict(names_last=float(np.median(R[:, 0])), names_kf=float(np.median(R[:, 1])), kf_exactly_5=int((R[:, 1] == 5).sum()), of=40, last_range=[int(R[:, 0].min()), int(R[:, 0].max())], kf_range=[int(R[:, 1].min()), int(R[:, 1].max())])


@part
def prediction():
    """where will a person be? 30 minutes, 5 people"""
    T = quiet_import('C3_part2_ekf_and_tracking')
    hs = [0, 0.2, 0.5, 1, 1.5, 2, 3, 4]
    E, E0 = {h: [] for h in hs}, {h: [] for h in hs}
    for sd in range(30):
        X = T.world(60, 5, sd)
        for i in range(5):
            t, r = T.Tk(X[0, i]), np.random.default_rng(sd * 10 + i)
            for k in range(1, len(X) - 45):
                t.pred()
                t.upd(X[k, i] + r.normal(size=2) * 0.08)
                if k > 20 and k % 5 == 0:
                    for h in hs:
                        m = int(h * 10)
                        E[h].append(np.hypot(*(t.x[:2] + t.x[2:] * h - X[k + m, i])))
                        E0[h].append(np.hypot(*(t.x[:2] - X[k + m, i])))
    f = lambda e, p: [round(float(np.percentile(e[h], p)), 3) for h in hs]
    return dict(h=hs, moving=f(E, 50), moving90=f(E, 90), still=f(E0, 50))


@part
def assignment():
    C = np.array([[0.9, 2.1], [0.1, 1.1]])
    from scipy.optimize import linear_sum_assignment

    a = linear_sum_assignment(C)
    return dict(best=float(C[a].sum()), pairs=[a[0].tolist(), a[1].tolist()], greedy=2.2, five=math.factorial(5), twenty=math.factorial(20), chi95=float(chi2.ppf(0.95, 2)), chi99=float(chi2.ppf(0.99, 2)))


# ───────────────────────── C3.9
@part
def springs():
    """three places in a row; the camera is once as exact, twice and ten times as exact as the wheels"""
    o = {}
    for k in (0.5, 1, 2, 10):
        w = k * k
        x2 = (2 + 4.6 * w) / (1 + 2 * w)
        o[str(k)] = (x2 / 2, x2)
    K = 2 / 3
    return dict(x=o, kalman=(K, 2.0 + K * 0.3), before=0.3**2, after=3 * 0.1**2, quiz=(2.2, 4.4))


def graph_once(seed):
    G = quiet_import('C3_part2_factor_graphs')
    r = np.random.default_rng(seed)
    E = [(i, i + 1, G.rel(G.TRU[i], G.TRU[i + 1]) + G.BIAS + r.normal(size=3) * G.SO, G.IO) for i in range(G.n - 1)]
    X0 = [G.TRU[0]]
    for e in E:
        X0.append(G.add(X0[-1], e[2]))
    X0 = np.array(X0)
    LC = [(i, j, G.rel(G.TRU[i], G.TRU[j]) + r.normal(size=3) * np.array([0.03, 0.03, math.radians(1)]), G.IL) for i, j, _, _ in G.LC]
    XS, er, _ = G.solve(X0, E + LC, 8)
    bad = (20, 52, np.array([0.1, 0.1, 0.0]), G.IL)
    A = G.settle(X0, E + LC + [bad])[0]
    B = G.settle(XS, E + LC + [bad], robust=True)[0]
    C = G.settle(X0, E + LC + [bad], robust=True)[0]
    return [G.mean_error(x) for x in (X0, XS, A, B, C)] + [er[k] for k in range(5)]


@part
def graph():
    """the drive around the block: the one of the picture, and 200 others with new noise"""
    G = quiet_import('C3_part2_factor_graphs')
    with pool() as p:
        R = np.array(p.map(graph_once, range(200)))
    k = ('wheels', 'graph', 'wrong_loop', 'robust_good_start', 'robust_bad_start')
    return dict(
        picture=G.J['loop'], smooth=G.J['smooth'], sparse=G.J['sparse'], robust=G.J['robust'],
        many={a: dict(median=float(np.median(R[:, i])), low=float(np.percentile(R[:, i], 5)), high=float(np.percentile(R[:, i], 95))) for i, a in enumerate(k)},
        robust_bad_start_fails=float((R[:, 4] > 2 * R[:, 1]).mean()), robust_good_start_fails=float((R[:, 3] > 2 * R[:, 1]).mean()),
    )


@part
def square():
    """the square with GTSAM"""
    import gtsam
    from gtsam import Pose2, BetweenFactorPose2, PriorFactorPose2, noiseModel

    wheels, camera = noiseModel.Diagonal.Sigmas([0.05] * 3), noiseModel.Diagonal.Sigmas([0.02] * 3)
    graph, guess = gtsam.NonlinearFactorGraph(), gtsam.Values()
    graph.add(PriorFactorPose2(0, Pose2(0, 0, 0), camera))
    guess.insert(0, Pose2(0, 0, 0))
    side = Pose2(2.05, 0, 1.60)
    for i in range(1, 5):
        graph.add(BetweenFactorPose2(i - 1, i, side, wheels))
        guess.insert(i, guess.atPose2(i - 1).compose(side))
    graph.add(BetweenFactorPose2(4, 0, Pose2(0, 0, 0), camera))
    res = gtsam.LevenbergMarquardtOptimizer(graph, guess).optimize()
    f = lambda v: [(v.atPose2(i).x(), v.atPose2(i).y(), v.atPose2(i).theta()) for i in range(5)]
    a, b = np.array(f(guess)), np.array(f(res))
    m = gtsam.Marginals(graph, res)
    return dict(
        before=a.round(4).tolist(), after=b.round(4).tolist(), sides=[float(hypot(*(b[i + 1] - b[i])[:2])) for i in range(4)], error=(graph.error(guess), graph.error(res)),
        turns=[float(math.degrees((b[i + 1, 2] - b[i, 2]) % (2 * pi))) for i in range(4)], sigma_corner2=[float(q) for q in np.sqrt(np.diag(m.marginalCovariance(2)))],
    )


# ───────────────────────── Go deeper
@part
def unknowns():
    """C3.G17: 1000 guesses, one look that is five times as exact as the spread of the guesses, d unknowns: how many guesses do the work?"""
    out, r = [], np.random.default_rng(0)
    for d in range(1, 9):
        q = []
        for _ in range(400):
            x, true = r.normal(size=(1000, d)), r.normal(size=d)
            l = -0.5 * (((x - true - r.normal(size=d) * 0.2) / 0.2) ** 2).sum(1)
            w = np.exp(l - l.max())
            w /= w.sum()
            q.append(1 / np.sum(w**2))
        out.append((d, float(np.median(q))))
    return dict(one_look=out)


@part
def near_guess():
    """the same experiment: how often is there a guess within two sigma (of the measurement) of the truth, in every unknown? 400 cases"""
    r = np.random.default_rng(1)
    out = []
    for d in range(1, 9):
        hit = 0
        for _ in range(400):
            x, true = r.normal(size=(1000, d)), r.normal(size=d)
            hit += (np.abs(x - true) < 2 * 0.2).all(1).any()
        out.append((d, hit / 400))
    return out


@part
def intersection():
    """C3.G16: two estimates of the same place that share an error. Plain fusion and covariance intersection, 200,000 cases"""
    r = np.random.default_rng(0)
    n = 200000
    common = r.normal(size=n) * 0.08  # both use the same wheels
    a, b = common + r.normal(size=n) * 0.06, common + r.normal(size=n) * 0.06  # each has a sigma of 0.10
    f = (a + b) / 2
    claim = 0.10 / sqrt(2)
    return dict(each=float(a.std()), fused=float(f.std()), claimed=claim, inside=float(np.mean(np.abs(f) < 1.96 * claim)), ci=0.10, inside_ci=float(np.mean(np.abs(f) < 1.96 * 0.10)))


@part
def beam():
    """C3.G11: probability of one laser value for a guess whose map says "wall at 3 m" """
    s, zmax, w, lam = 0.10, 5.0, (0.70, 0.15, 0.05, 0.10), 1.0

    def p(z, zs=3.0):
        g = math.exp(-0.5 * ((z - zs) / s) ** 2) / s / sqrt(2 * pi)
        short = lam * math.exp(-lam * z) / (1 - math.exp(-lam * zs)) if z < zs else 0
        return w[0] * g + w[1] * short + w[3] / zmax

    bell = lambda z: math.exp(-0.5 * ((z - 3.0) / s) ** 2) / s / sqrt(2 * pi)
    return dict(p={str(z): p(z) for z in (1.0, 2.9, 3.0, 3.2, 4.0)}, bell={str(z): bell(z) for z in (1.0, 2.9, 3.0, 3.2, 4.0)})
