"""Numbers and data for the slides "Go deeper" C2.G11 to C2.G19, G21 and G22 (all calculated with the model of the delivery cart).
Use: python3 C2/C2_part2_deeper_numbers.py                  everything, about 6 minutes
     python3 C2/C2_part2_deeper_numbers.py ident sobol      only these parts
Results: C2/C2_part2_deeper_numbers.json (numbers) and C2/intermediate/C2_part2_deeper_*.npz (curves for the pictures)"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import json
from C2_part2_cart import *
from scipy.optimize import least_squares
from scipy import stats

FILE, KEEP = ROOT + '/C2/C2_part2_deeper_numbers.json', ROOT + '/C2/intermediate/C2_part2_deeper_'
out = json.load(open(FILE)) if os.path.exists(FILE) else {}
want = sys.argv[1:]
do = lambda n: not want or n in want
rnd = lambda a, k=3: [round(float(z), k) for z in np.ravel(a)]
TRUE = np.array([2.0, 0.05, 0.85])  # friction N, delay s, strength of the motor
NAMES = ['friction', 'delay', 'strength']
UNIT = np.array([1.0, 0.01, 0.1])  # for the scaling of the three unknowns
SIG = 0.03  # noise of the measured speed, m/s


@njit(cache=True)
def speed(u, fr, delay, motor, mass=2.0, visc=0.0, strib=0.0):
    """speed after every step for the ordered forces u. A delay between two steps is interpolated, so that the result is smooth."""
    n = delay / DT
    k = int(np.floor(n))
    a = n - k
    v = 0.0
    o = np.zeros(len(u))
    for i in range(len(u)):
        f1 = u[i - k] if i >= k else 0.0
        f2 = u[i - k - 1] if i >= k + 1 else 0.0
        f = (1 - a) * f1 + a * f2
        s = max(-1.0, min(1.0, v / 0.02))
        v += DT * (f * motor - (fr + strib * np.exp(-((v / 0.15) ** 2))) * s - visc * v) / mass
        o[i] = v
    return o


@njit(cache=True)
def loglik(u, P, y, noise):
    o = np.zeros(len(P))
    for i in range(len(P)):
        e = speed(u, P[i, 0], P[i, 1], P[i, 2]) - y
        o[i] = -0.5 * np.sum(e * e) / noise**2
    return o


def jac(u, p, mass=2.0, with_mass=False):
    h = np.array([1e-3, 1e-4, 1e-4])
    J = [(speed(u, *(p + h * e), mass) - speed(u, *(p - h * e), mass)) / (2 * (h @ e)) for e in np.eye(3)]
    if with_mass:
        J.append((speed(u, *p, mass + 1e-3) - speed(u, *p, mass - 1e-3)) / 2e-3)
    return np.array(J).T


def fit(u, y, p0=(1.0, 0.02, 1.0), mass=2.0):
    s = least_squares(lambda q: speed(u, *(q * UNIT), mass) - y, np.array(p0) / UNIT, diff_step=1e-3, bounds=([0, 0, 0.5], [100, 20, 100]))
    return s.x * UNIT, s.fun


T = 220
t = np.arange(T) * DT
PUSH = np.r_[np.full(50, 12.0), np.zeros(T - 50)]
SOFT = 3.2 * np.sin(2 * np.pi * t / 2.2)
OLD = np.r_[np.full(40, 14.0), np.zeros(30), np.full(35, -16.0), np.zeros(35), np.full(20, 10.0), np.full(40, -8.0), np.zeros(20)]


def path(u):
    """places during the recording and afterwards without a force, until the cart stands"""
    return np.cumsum(speed(np.r_[u, np.zeros(400)], *TRUE)) * DT


# ------------------------------------------------------------------ G11, G12: identification, uncertainty, design of the movement
if do('ident'):
    r = np.random.default_rng(5)

    def info(u):
        J = jac(u, TRUE)
        F = J.T @ J / SIG**2
        C = np.linalg.pinv(F)
        return F, np.sqrt(np.diag(C)), np.linalg.cond(J * UNIT)

    # best of 20,000 random sequences: up to seven pieces of at least 0.1 s, -16 to 16 N. All places of the cart, until it has rolled out,
    # lie within 1.5 m. Where the cart starts on the rail is free: the best sequence goes 1.27 m to one side only, so it must start near the other end
    best = (-1e9, None)
    for _ in range(20000):
        k = r.integers(3, 8)
        c = np.sort(r.choice(np.arange(1, 22), k - 1, replace=False)) * 10
        u = np.zeros(T)
        for a, b_ in zip(np.r_[0, c], np.r_[c, T]):
            u[a:b_] = r.choice([-16, -12, -8, -4, 0, 4, 8, 12, 16])
        x = path(u)
        if max(x.max(), 0) - min(x.min(), 0) > 1.5:
            continue
        J = jac(u, TRUE) * UNIT
        sg = np.linalg.slogdet(J.T @ J)[1]
        if sg > best[0]:
            best = (sg, u)
    BEST = best[1]
    res = {}
    for n, u in (('soft', SOFT), ('one push', PUSH), ('old sequence', OLD), ('designed', BEST)):
        F, sd, cond = info(u)
        P = []
        inside = 0
        for k in range(400):
            y = speed(u, *TRUE) + r.normal(0, SIG, T)
            p, e = fit(u, y)
            P.append(p)
            J = jac(u, p)
            s2 = (e @ e) / (T - 3)
            se = np.sqrt(np.diag(np.linalg.pinv(J.T @ J) * s2))
            inside += np.abs(p - TRUE) < 1.97 * se
        P = np.array(P)
        x = path(u)
        res[n] = dict(sd_formula=rnd(sd, 5), sd_400_repeats=rnd(P.std(0), 5), covered_95=rnd(np.array(inside) / 400 * 100, 1), condition=round(float(cond), 1), way=rnd([min(x.min(), 0), max(x.max(), 0)]), rail=round(float(max(x.max(), 0) - min(x.min(), 0)), 2), top_speed=round(float(np.abs(speed(u, *TRUE)).max()), 2))
        print(n, res[n])
    out['identification'] = res
    # the region for friction and strength from ONE recording each: how often is the truth inside?
    hit = 0
    for k in range(2000):
        p, e = fit(PUSH, speed(PUSH, *TRUE) + r.normal(0, SIG, T))
        J = jac(PUSH, p)
        C = (np.linalg.inv(J.T @ J) * (e @ e) / (T - 3))[np.ix_((0, 2), (0, 2))]
        d = (p - TRUE)[[0, 2]]
        hit += d @ np.linalg.solve(C, d) < 2 * stats.f.ppf(0.95, 2, T - 3)
    out['ellipse from one push contains the truth, percent of 2000'] = hit / 20
    print('ellipse from one push contains the truth', hit / 20, '%')
    y = speed(PUSH, *TRUE) + np.random.default_rng(2).normal(0, SIG, T)
    np.savez(KEEP + 'ident.npz', PUSH=PUSH, SOFT=SOFT, OLD=OLD, BEST=BEST)

# ------------------------------------------------------------------ G11: two ways to fit the same data
if do('two_ways'):
    BEST = np.load(KEEP + 'ident.npz')['BEST']
    r = np.random.default_rng(21)
    res = {'accelerations': [], 'whole curve': []}

    def late(u, n):
        k = int(np.floor(n + 1e-9))
        z = lambda j: np.r_[np.zeros(j), u[: T - j]]
        return (1 - (n - k)) * z(k) + (n - k) * z(k + 1)

    for k in range(400):
        y = speed(BEST, *TRUE) + r.normal(0, SIG, T)
        a = np.diff(np.r_[0, y]) / DT  # the noise of the difference is 100 times the noise of the speed
        best = None
        for n in np.arange(0, 11.05, 0.1):  # the delay is tried in steps of 1 ms, the other two follow from linear least squares
            f = late(BEST, n)
            A = np.c_[f, -np.clip(np.r_[0, y[:-1]] / 0.02, -1, 1)]
            p, *_ = np.linalg.lstsq(A, 2.0 * a, rcond=None)
            e = np.sum((A @ p - 2.0 * a) ** 2)
            if best is None or e < best[0]:
                best = (e, [p[1], n * DT, p[0]])
        res['accelerations'].append(best[1])
        res['whole curve'].append(fit(BEST, y)[0])
    out['two ways'] = {n: dict(mean=rnd(np.mean(v, 0), 4), sd=rnd(np.std(v, 0), 4)) for n, v in res.items()}
    print(out['two ways'])

# ------------------------------------------------------------------ G14: residuals and another movement
if do('residual'):
    BEST = np.load(KEEP + 'ident.npz')['BEST']
    r = np.random.default_rng(11)
    NEW = np.r_[np.full(60, 5.0), np.full(60, 9.0), np.full(50, -14.0), np.full(50, -3.0)]  # a movement that was not used for the fit
    res = {}
    keep = dict(NEW=NEW, BEST=BEST)
    # case A: the model has the right form. case B: the true cart has friction that grows with speed and is larger near standstill
    for n, q in (('right form', (2.0, 0.05, 0.85, 2.0, 0.0, 0.0)), ('friction of another form', (1.2, 0.05, 0.85, 2.0, 1.1, 1.0))):
        lag, e1, e2, p_ = [], [], [], []
        for k in range(200):
            y = speed(BEST, *q) + r.normal(0, SIG, T)
            p, e = fit(BEST, y)
            z = speed(NEW, *q) + r.normal(0, SIG, T)
            f = z - speed(NEW, *p)
            c = e - e.mean()
            lag.append((c[1:] @ c[:-1]) / (c @ c))
            e1.append(np.sqrt(np.mean(e**2)))
            e2.append(np.sqrt(np.mean(f**2)))
            p_.append(p)
            if k == 0:
                keep[n + ' y'], keep[n + ' fit'], keep[n + ' z'], keep[n + ' pred'] = y, speed(BEST, *p), z, speed(NEW, *p)
        res[n] = dict(found=rnd(np.mean(p_, 0)), error_same=rnd(np.mean(e1)), error_new=rnd(np.mean(e2)), neighbour_correlation=rnd(np.mean(lag)))
        print(n, res[n])
    out['residuals'] = dict(res, limit_of_the_correlation=round(1.96 / np.sqrt(T), 3))
    np.savez(KEEP + 'residual.npz', **keep)

# ------------------------------------------------------------------ G13: what cannot be found
if do('identifiable'):
    BEST = np.load(KEEP + 'ident.npz')['BEST']
    U4 = np.array([1.0, 0.01, 0.1, 1.0])
    J = jac(BEST, TRUE, with_mass=True) * U4
    s, Vt = np.linalg.svd(J)[1:]
    print('singular values', s, 'weak direction (friction, delay, strength, mass)', Vt[-1] * U4 / (Vt[-1] * U4)[-1])
    y = speed(BEST, *TRUE) + np.random.default_rng(3).normal(0, SIG, T)
    ms = np.linspace(1, 5, 17)
    # a plate of 2 kg on the cart, the same movement again: now both movements must fit
    y2 = speed(BEST, *TRUE, 4.0) + np.random.default_rng(4).normal(0, SIG, T)
    a, b_, prm = [], [], []
    for m in ms:
        p, e = fit(BEST, y, (m / 2, 0.03, m / 2), m)
        a.append(np.sqrt(np.mean(e**2)))
        prm.append(p)
        q = least_squares(lambda z: np.r_[speed(BEST, *(z * UNIT), m) - y, speed(BEST, *(z * UNIT), m + 2) - y2], np.array([m / 2, 0.03, 0.43 * m]) / UNIT, diff_step=1e-3, bounds=(0, 100))
        b_.append(np.sqrt(np.mean(q.fun**2)))
    J2 = np.r_[jac(BEST, TRUE, 2.0, True), jac(BEST, TRUE, 4.0, True)]
    sd = np.sqrt(np.diag(np.linalg.inv(J2.T @ J2))) * SIG
    print('error one movement', rnd(a), 'with the plate', rnd(b_), 'sd with plate', sd)
    out['identifiable'] = dict(singular_values=rnd(s, 5), weak_direction=rnd(Vt[-1] * U4 / (Vt[-1] * U4)[-1]), masses=rnd(ms), error=rnd(a, 4), error_with_plate=rnd(b_, 4), found={str(m): rnd(p) for m, p in zip(ms, prm)}, sd_with_plate=rnd(sd, 5))

# ------------------------------------------------------------------ G15: sensitivity
KP, KD = 232.43414927188533, 54.022698324502024  # tuned for the test world with the empty cart, see C2_part2_numbers.py


@njit(cache=True)
def far(kp, kd, mass, fr, delay, motor):
    n, d = 300, delay / DT
    k = int(np.floor(d))
    a = d - k
    x = v = mx = 0.0
    U = np.zeros(n)
    for i in range(n):
        U[i] = max(-LIMIT, min(LIMIT, kp * (GOAL - x) - kd * v))
        f = (1 - a) * (U[i - k] if i >= k else 0.0) + a * (U[i - k - 1] if i >= k + 1 else 0.0)
        v += DT * (f * motor - fr * max(-1.0, min(1.0, v / 0.02))) / mass
        x += DT * v
        mx = max(mx, x)
    return mx


if do('sobol'):
    lo, hi = np.array([2.0, 1.0, 0.03, 0.75]), np.array([3.0, 3.0, 0.07, 0.95])
    f = lambda P: np.array([far(KP, KD, *q) for q in P])
    N = 40000
    q = stats.qmc.Sobol(8, seed=1).random(N // 1024 * 1024 + 1024 - 1)[:N]
    A, B = lo + q[:, :4] * (hi - lo), lo + q[:, 4:] * (hi - lo)
    fa, fb = f(A), f(B)
    var = np.var(np.r_[fa, fb])
    S1, ST = [], []
    for i in range(4):
        C = A.copy()
        C[:, i] = B[:, i]
        fc = f(C)
        S1.append(np.mean(fb * (fc - fa)) / var)
        ST.append(np.mean((fa - fc) ** 2) / 2 / var)
    print('mass, friction, delay, strength: first', S1, 'total', ST, 'sum', sum(S1), 'mean', fa.mean(), 'sd', np.sqrt(var))
    p0 = np.array([2.5, 2.0, 0.05, 0.85])
    # one at a time, from the middle: change by one tenth
    loc = []
    for i in range(4):
        e = np.zeros(4)
        e[i] = 0.1 * p0[i]
        loc.append((far(KP, KD, *(p0 + e)) - far(KP, KD, *p0)) * 100)
    print('one tenth more, cm', loc, 'middle', far(KP, KD, *p0))
    pair = {n: (far(KP, KD, *w) - GOAL) * 100 for n, w in {'tuned': (2, 2, 0.05, 0.85), 'mass': (3, 2, 0.05, 0.85), 'delay': (2, 2, 0.1, 0.85), 'half delay': (2, 2, 0.07, 0.85), 'mass and half delay': (3, 2, 0.07, 0.85)}.items()}
    print(pair)
    out['sensitivity'] = dict(ranges=[rnd(lo), rnd(hi)], first=rnd(S1), total=rnd(ST), middle_cm=round((far(KP, KD, *p0) - GOAL) * 100, 1), one_tenth_more_cm=rnd(loc, 2), pairs_cm={k: round(v, 1) for k, v in pair.items()})
    # delay as a turning of the phase: open loop s (kd p + kp) exp(-p tau) / (m p^2)
    CP, CD = 103.512, 38.431  # the winner of experiment 5 of the exercise
    w = np.logspace(0, 2.3, 200000)
    ph = {}
    for n, (kp, kd, m) in {'tuned, empty cart': (KP, KD, 2.0), 'careful pair, empty cart': (CP, CD, 2.0), 'careful pair, 6 kg': (CP, CD, 8.0)}.items():
        L = 0.85 * (kd * 1j * w + kp) / (m * (1j * w) ** 2)
        k = np.argmin(np.abs(np.abs(L) - 1))
        wc = w[k]
        pm = np.degrees(np.angle(L[k])) % 360 - 180
        ph[n] = dict(crossover_rad_s=round(wc, 1), margin_without_delay_deg=round(pm, 1), eaten_by_50ms_deg=round(np.degrees(wc * 0.05), 1), eaten_by_step_deg=round(np.degrees(wc * 0.005), 1), largest_delay_ms=round(np.radians(pm) / wc * 1000, 1))
        print(n, ph[n])
    out['phase'] = ph
    # the same loop in steps of 10 ms, without friction: the largest root decides whether the swinging dies out (below 1) or grows
    root = {}
    for n, (kp, kd, m) in {'tuned, empty cart': (KP, KD, 2.0), 'careful pair, empty cart': (CP, CD, 2.0), 'careful pair, 6 kg': (CP, CD, 8.0)}.items():
        o = []
        for d in range(0, 40):
            a, b_ = 0.85 * kp * DT * DT / m, 0.85 * kd * DT / m
            # v' = v - (kp x + kd v)[d steps ago] 0.85 DT / m, x' = x + DT v'
            A_ = np.zeros((2 + 2 * d, 2 + 2 * d))
            j = 2 * d
            A_[1, 1] = 1
            A_[1, j] -= 0.85 * kp * DT / m
            A_[1, j + 1] -= 0.85 * kd * DT / m
            A_[0] = DT * A_[1]
            A_[0, 0] += 1
            for q in range(d):
                A_[2 + 2 * q, 2 * q] = A_[3 + 2 * q, 2 * q + 1] = 1
            o.append(np.abs(np.linalg.eigvals(A_)).max())
        root[n] = dict(last_stable_delay_ms=int(10 * max(k for k in range(40) if o[k] < 1)), roots=rnd(o[:12]))
        print('steps of 10 ms:', n, root[n])
    out['stable in steps'] = root

# ------------------------------------------------------------------ G16: average, worst case, the winner is too good
GAINS = np.random.default_rng(1)
GAINS = np.c_[np.exp(GAINS.uniform(1.6, 6, 3000)), np.exp(GAINS.uniform(0.7, 4.6, 3000))]


@njit(cache=True)
def table(G, W):
    o = np.zeros((len(G), len(W)))
    for i in range(len(G)):
        for j in range(len(W)):
            o[i, j] = drive(G[i, 0], G[i, 1], W[j, 0], W[j, 1], W[j, 2], W[j, 3])[2]
    return o


if do('random'):
    r = np.random.default_rng(8)
    draw = lambda n: np.c_[r.uniform(2, 8, n), r.uniform(1, 3, n), r.uniform(0.03, 0.07, n), r.uniform(0.8, 0.95, n)]
    G = GAINS[:1000]
    big = table(G, draw(4000))  # the test worlds: never used for a choice
    pool = table(G, draw(20000))  # the practice worlds are taken from here
    true = big.mean(1)
    print('best possible average', true.min())
    out['best pair of the 1,000'] = round(float(true.min()), 3)  # the same for all numbers of practice worlds
    rows = []
    for n in (1, 2, 5, 10, 20, 50, 100, 500):
        a, b_, win = [], [], []
        for k in range(300):
            m = pool[:, r.choice(20000, n, replace=False)].mean(1)
            i = np.argmin(m)
            win.append(i)
            a.append(m[i])
            b_.append(true[i])
        rows.append([n, np.mean(a), np.mean(b_)])
        if n == 1:  # what the 3.55 s consist of
            q = big[win]
            out['winner of one world, elsewhere'] = dict(crash_percent=round((q == 9).mean() * 100, 1), late_percent=round((q == 6).mean() * 100, 1), time_of_the_arrived=round(q[q < 5].mean(), 2))
            print(out['winner of one world, elsewhere'])
        print('practice worlds %d: practice %.2f s, in 4,000 other worlds %.2f s' % tuple(rows[-1]))
    crit = {n: [] for n in ('average', 'worst world', 'average of the worst 5%', 'median')}
    for k in range(200):  # 200 trainings with 500 practice worlds each
        c = pool[:, r.choice(20000, 500, replace=False)]
        srt = np.sort(c, 1)
        for n, v in {'average': c.mean(1), 'worst world': srt[:, -1], 'average of the worst 5%': srt[:, -25:].mean(1), 'median': np.median(c, 1)}.items():
            i = np.lexsort((c.mean(1), v))[0]
            z = big[i]
            crit[n].append([*G[i], z.mean(), (z == 9).mean() * 100, (z == 6).mean() * 100, np.median(z), np.sort(z)[-200:].mean(), z[z < 5].mean(), z[z < 5].max()])
    for n, q in crit.items():
        q = np.array(q)
        crit[n] = dict(zip(('pull', 'brake', 'average', 'crash_percent', 'late_percent', 'median', 'worst5', 'time_of_the_arrived', 'slowest_of_the_arrived'), rnd(q.mean(0), 2)), trainings_without_a_crash=int((q[:, 3] == 0).sum()), largest_crash_percent=round(q[:, 3].max(), 2), middle_pair=rnd(np.median(q[:, :2], 0), 0))
        print(n, crit[n])
    out['winner too good'] = [rnd(z, 2) for z in rows]
    out['criteria'] = crit

# ------------------------------------------------------------------ G17: ranges from data
if do('ranges'):
    PU = np.r_[np.full(50, 12.0), np.zeros(50)]
    r = np.random.default_rng(12)
    lo, hi = np.array([0.0, 0.0, 0.6]), np.array([5.0, 0.12, 1.1])
    noise = 0.10  # a poor speed sensor, m/s
    y = speed(PU, *TRUE) + r.normal(0, noise, 100)
    # 5 million guesses from the wide ranges; each one gets a weight: how well does it explain the recorded push?
    n = 5_000_000
    P = r.uniform(lo, hi, (n, 3))
    ll = loglik(PU, P, y, noise)
    w = np.exp(ll - ll.max())
    w /= w.sum()
    post = P[r.choice(n, 4000, p=w)]
    print('effective number of guesses', 1 / np.sum(w**2), 'mean', post.mean(0), 'sd', post.std(0), 'corr', np.corrcoef(post.T)[0, 2])
    mass = lambda k: r.uniform(2, 8, k)
    test = np.c_[mass(1000), np.full(1000, 2.0), np.full(1000, 0.05), np.full(1000, 0.85)]
    TT = table(GAINS, test)
    res = {}
    wide = lambda k: np.c_[mass(k), r.uniform(lo, hi, (k, 3))]
    data = lambda k: np.c_[mass(k), post[r.integers(0, 4000, k)]]
    one = lambda k: np.c_[mass(k), np.tile([1.0, 0.0, 1.0], (k, 1))]
    for nme, d in (('guess, no range', one), ('wide ranges', wide), ('ranges from one push', data)):
        tm, ok = [], []
        for k in range(20):
            i = np.argmin(table(GAINS[:1000], d(40)).mean(1))
            z = TT[i]
            ok.append((z < 5).mean() * 100)
            tm.append(z[z < 5].mean())
        res[nme] = dict(success=round(np.mean(ok), 1), worst_success=round(np.min(ok), 1), time=round(np.mean(tm), 2))
        print(nme, res[nme])
    out['ranges'] = dict(res, posterior_mean=rnd(post.mean(0)), posterior_sd=rnd(post.std(0), 4), corr_friction_strength=round(float(np.corrcoef(post.T)[0, 2]), 2), before=[rnd(lo), rnd(hi)])
    np.savez(KEEP + 'ranges.npz', post=post, prior=P[:4000], y=y, u=PU)

# ------------------------------------------------------------------ G18: estimate the mass while driving
if do('adapt'):
    r = np.random.default_rng(4)
    res = {}
    for m in (2.0, 5.0, 8.0):
        E = []
        for k in range(400):
            u = np.full(60, 12.0)
            v = speed(u, *TRUE, m) + r.normal(0, SIG, 60)
            # recursive least squares for a = 1/m: v(t) = a * impulse(t), impulse = (s F - friction) * time since the start of the movement
            P_, a = 1e4, 0.2
            e = []
            for i in range(60):
                ph = max(0.0, (12 * 0.85 - 2.0) * (i * DT + DT - 0.05))
                K = P_ * ph / (SIG**2 + ph * P_ * ph)
                a += K * (v[i] - ph * a)
                P_ *= 1 - K * ph
                e.append(1 / max(a, 0.05))
            E.append(e)
        E = np.array(E)
        res[str(m)] = dict(mean=rnd(E.mean(0)[[7, 9, 14, 19, 29, 59]], 2), sd=rnd(E.std(0)[[7, 9, 14, 19, 29, 59]], 2))
        print('mass', m, 'after 80, 100, 150, 200, 300, 600 ms', res[str(m)])
        np.save(KEEP + f'adapt_{int(m)}.npy', np.c_[E[:6].T, E.mean(0), E.std(0), np.quantile(E, 0.025, 0), np.quantile(E, 0.975, 0)])
    # wrong ideas about friction and motor: estimate = (s F - friction)_believed / (s F - friction)_true * mass
    out['adapt'] = dict(res, believed_100_percent_motor_1N=round((12 - 1) / (12 * 0.85 - 2), 3), believed_70_percent_3N=round((12 * 0.7 - 3) / (12 * 0.85 - 2), 3))
    print(out['adapt'])

# ------------------------------------------------------------------ G19: how many tries prove that it works?
if do('trials'):
    def cp(k, n, a=0.05):
        return (stats.beta.ppf(a / 2, k, n - k + 1) if k else 0.0, stats.beta.ppf(1 - a / 2, k + 1, n - k) if k < n else 1.0)

    q = {f'{k} of {n}': rnd(np.array(cp(k, n)) * 100, 1) for k, n in ((0, 6), (5, 6), (6, 6), (20, 20), (15, 25), (95, 100), (100, 100), (300, 300))}
    print(q)
    one = {n: round((1 - 0.05 ** (1 / n)) * 100, 2) for n in (6, 20, 59, 100, 300)}  # no failure in n tries: 95% sure that the failure rate is below this
    fisher = [stats.fisher_exact([[a, n - a], [b_, n - b_]])[1] for a, b_, n in ((5, 6, 6), (15, 18, 20), (80, 92, 100))]
    print(one, 'Fisher', fisher)
    out['trials'] = dict(intervals=q, no_failure_limit=one, fisher=dict(zip(['5 against 6 of 6', '15 against 18 of 20', '80 against 92 of 100'], rnd(fisher))))

# ------------------------------------------------------------------ G21: alarm
if do('alarm'):
    r = np.random.default_rng(9)
    n, W_ = 20000, 520
    sig = 0.07
    z = r.normal(0, 1, (n, W_))
    # drift as on the slide with the gear: friction grows from week 0 on by 1.55 * (w/26)^2 N m
    drift = 1.55 * (np.arange(W_) / 26) ** 2 / sig
    drift = np.minimum(drift, 100)

    def first(a):
        return np.where(a.any(1), a.argmax(1) + 1, W_)

    def cusum(x, k, h):
        g = np.zeros(n)
        f = np.full(n, W_)
        for i in range(W_):
            g = np.maximum(0, g + x[:, i] - k)
            hit = (g > h) & (f == W_)
            f[hit] = i + 1
        return f

    res = {}
    for nme, fn in {
        'one value above 2 sigma': lambda x: first(x > 2),
        'one value above 3 sigma': lambda x: first(x > 3),
        'CUSUM k = 0.5, h = 4': lambda x: cusum(x, 0.5, 4.0),
        'CUSUM k = 0.5, h = 4.8': lambda x: cusum(x, 0.5, 4.8),
    }.items():
        a, d, e = fn(z), fn(z + drift), fn(z + 1.0)  # healthy, growing wear, a step of one sigma
        res[nme] = dict(weeks_for_a_step_of_one_sigma=round(e.mean(), 1), false_within_a_year=round((a <= 52).mean() * 100, 1), mean_weeks_to_alarm=round(d.mean(), 1), friction_then=round(1.55 * (d.mean() / 26) ** 2, 2))
        print(nme, res[nme])
    out['alarm'] = res
    # a healthy gear whose normal friction swings slowly by 0.05 N m, as in the picture of the wear, but the expected value stays at 2 N m
    wave = 0.05 * np.sin(np.arange(W_) / 5) / sig
    out['false alarm in a year, slow wave of 0.05 N m'] = {k: round((fn(z + wave) <= 52).mean() * 100, 1) for k, fn in {'one value above 3 sigma': lambda x: first(x > 3), 'CUSUM k = 0.5, h = 4': lambda x: cusum(x, 0.5, 4.0)}.items()}
    print('with a slow wave', out['false alarm in a year, slow wave of 0.05 N m'])

# ------------------------------------------------------------------ G22: late values
@njit(cache=True)
def jitter(kp, kd, mass, p, late, zero, seed, fr=2.0, motor=0.85, base=5):
    """every command arrives 'base' steps later, with probability p 'late' steps later still. Missing: keep the old one (zero=0) or no force (zero=1)."""
    np.random.seed(seed)
    n = 500
    x = v = mx = 0.0
    slot = np.zeros(n + 200)
    born = np.full(n + 200, -1)
    act, ab = 0.0, -1
    for i in range(n):
        u = max(-LIMIT, min(LIMIT, kp * (GOAL - x) - kd * v))
        j = i + base + (late if np.random.random() < p else 0)
        if born[j] < i:
            slot[j], born[j] = u, i
        if born[i] > ab:
            act, ab = slot[i], born[i]
        elif zero:
            act = 0.0
        v += DT * (act * motor - fr * max(-1.0, min(1.0, v / 0.02))) / mass
        x += DT * v
        mx = max(mx, x)
    return mx


if do('late'):
    res = {}
    for nme, a in {'all in time': (0, 0, 0), '1% are 100 ms late': (0.01, 10, 0), '10% are 100 ms late': (0.1, 10, 0), '30% are 100 ms late': (0.3, 10, 0), '30% are 100 ms late, then no force': (0.3, 10, 1), 'every value 30 ms late': (1.0, 3, 0), 'every value 100 ms late': (1.0, 10, 0)}.items():
        q = np.array([jitter(KP, KD, 2.0, *a, s) for s in range(4000)])
        res[nme] = [round((np.median(q) - GOAL) * 100, 1), round((np.quantile(q, 0.99) - GOAL) * 100, 1), round((q > SHELF).mean() * 100, 1)]
        print(nme, 'past the goal: median, 99%, hits the shelf %', res[nme])
    out['late'] = res
json.dump(out, open(FILE, 'w'), indent=1)
