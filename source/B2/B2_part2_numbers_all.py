"""All numbers of deck and chapter B2_2 -> B2_part2_numbers_all.json (run: .venv/bin/python B2/B2_part2_numbers_all.py [section ...])

Sign convention of the course: F is the force of the HAND ON ITS SURROUNDINGS, tau = J^T F.
"""

import os, sys, json, math

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # noqa: F401  (goes to the main folder)
import numpy as np
from scipy.optimize import brentq
from scipy.spatial.transform import Rotation as Rot

JP = ROOT + '/B2/B2_part2_numbers_all.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}
want = sys.argv[1:]
do = lambda k: not want or k in want
r = lambda a, n=2: [round(float(x), n) for x in a]


def quint(u):
    u = np.clip(u, 0, 1)
    return u**3 * (10 - 15 * u + 6 * u * u)


# ───────────────────────── wall: three ways to meet a wall that is 10 mm closer (hand 5 kg, wall 50,000 N/m)
if do('wall'):
    dt, m, kw, dw, T = 1e-4, 5.0, 50000.0, 250.0, 2.4

    def meet(mode):
        x, v, X, F, V = -0.06, 0.0, [], [], []
        for i in range(int(T / dt)):
            t = i * dt
            xd = -0.06 + 0.07 * quint(t / 1.2)
            fw = max(0.0, kw * x + dw * v) if x > 0 else 0.0  # force of the hand on the wall
            u = {'pos': 20000 * (xd - x) - 600 * v, 'imp': 500 * (xd - x) - 100 * v, 'force': 15 - 150 * v}[mode]
            v += (u - fw) / m * dt
            x += v * dt
            X.append(x), F.append(fw), V.append(v)
        return map(np.array, (X, F, V))

    o = {}
    for k in ('pos', 'imp', 'force'):
        X, F, V = meet(k)
        i = int(np.argmax(F > 0))
        o[k] = dict(end=round(F[-1], 1), peak=round(F.max(), 1), t_contact=round(i * dt, 2), v_contact=round(float(V[i - 1]), 3), F=r(np.maximum.reduceat(F, np.arange(0, len(F), 100)), 1), x=r(1000 * X[::100], 2))  # F: the largest value in each 10 ms, so that no peak is lost
        print('wall', k, {a: b for a, b in o[k].items() if a not in 'Fx'})
    o['t'] = r(np.arange(0, T, 0.01), 2)
    o['series'] = round(20000 * 50000 / 70000 * 0.01, 1)  # two springs in a row
    print('two springs in a row', o['series'])
    J['wall'] = o

# ───────────────────────── soft: error of the surface, soft spring stretched far against stiff spring
if do('soft'):
    e = np.arange(-4, 4.01, 0.5)  # surface higher than planned, mm
    J['soft'] = dict(e=r(e, 1), soft=r(500 * (30 + e) / 1000, 1), stiff=r(np.maximum(0, 20000 * (0.75 + e) / 1000), 1))
    print('soft', J['soft'])

# ───────────────────────── damp: 5 kg on a virtual spring of 500 N/m, let go at 50 mm
if do('damp'):
    m, K, dt = 5.0, 500.0, 1e-4
    o = {}
    for D in (10, 70, 200):
        x, v, X = 0.05, 0.0, []
        for i in range(int(4 / dt)):
            v += (-K * x - D * v) / m * dt
            x += v * dt
            X.append(1000 * x)
        X = np.array(X)
        settle = (np.where(np.abs(X) > 2.5)[0].max() + 1) * dt
        o[str(D)] = dict(zeta=round(D / 2 / math.sqrt(K * m), 2), over=round(-X.min(), 1), settle5=round(settle, 2), x=r(X[: int(2 / dt)][::200], 1))
        print('damp', D, {a: b for a, b in o[str(D)].items() if a != 'x'})
    o['t'] = r(np.arange(100) * 0.02)
    print('frequency Hz', math.sqrt(K / m) / 2 / math.pi)
    J['damp'] = o

# ───────────────────────── hit: free mass 5 kg meets a spring; no force of a motor
if do('hit'):

    def hit(v0, k, m=5.0, dt=1e-6):
        x, v, F = 0.0, v0, 0.0
        while x >= 0:
            v -= k * x / m * dt
            x += v * dt
            F = max(F, k * x)
        return F

    V = (0.02, 0.05, 0.1, 0.2, 0.4)
    J['hit'] = dict(v=V, hard=r([hit(v, 50000) for v in V], 0), pad=r([hit(v, 5000) for v in V], 0), formula=r([v * math.sqrt(5 * 50000) for v in V], 1), formula_pad=r([v * math.sqrt(5 * 5000) for v in V], 1))
    print('hit', J['hit'])

# ───────────────────────── delay: force loop v = G (Fd - F(t - tau)), F = k x; the limit of THIS loop and of its relatives
def limit(tau, lag=0.0):
    """largest total gain K (1/s) of  x' = -K x(t - tau)  with a first-order lag in the speed"""
    if lag == 0:
        return math.pi / 2 / tau, math.pi / 2 / tau
    w = brentq(lambda w: math.atan2(1, lag * w) - w * tau, 1e-6, math.pi / 2 / tau - 1e-9)
    return w / math.sin(w * tau), w


def force_loop(k, G=0.002, tau=0.02, Fd=15.0, T=1.2, dt=1e-4, lag=0.0, lift=True):
    n = int(round(tau / dt))
    f = [0.0] * (n + 1)
    x = v = 0.0
    F = []
    for i in range(int(T / dt)):
        f.append(max(0.0, k * x) if lift else k * x)
        vc = G * (Fd - f[-1 - n])
        v = vc if lag == 0 else v + (vc - v) / lag * dt
        x += v * dt
        F.append(f[-1])
    return np.array(F)


if do('delay'):
    o = {}
    for k in (5000, 20000, 50000):
        F = force_loop(k)
        up = np.where((F[1:] > 15) & (F[:-1] <= 15))[0]
        off = float((F[6000:] <= 0).mean())
        o[str(k)] = dict(product=round(0.002 * k * 0.02, 2), max=round(F.max(), 1), off_share=round(off, 2), F=r(F[:8000][::40], 1), hz=round(1e4 / np.diff(up).mean(), 1) if len(up) > 2 else None)
        print('force loop', k, {a: b for a, b in o[str(k)].items() if a != 'F'})
    o['t'] = r(np.arange(200) * 0.004, 3)
    K, w = limit(0.02)
    o['ideal'] = dict(K=round(K, 1), product=round(K * 0.02, 3), k=round(K / 0.002), hz=round(w / 2 / math.pi, 1))
    for lag in (0.02, 0.05, 0.1):
        K, w = limit(0.02, lag)
        o[f'lag{lag}'] = dict(K=round(K, 1), product=round(K * 0.02, 3), k=round(K / 0.002, -2), hz=round(w / 2 / math.pi, 1))
        # check with a simulation just below and above the limit (without lifting off: the linear loop)
        for q in (0.95, 1.05):
            F = force_loop(q * K / 0.002, T=4, lag=lag, lift=False) - 15
            print('   check lag', lag, q, 'late amplitude / early amplitude', round(np.abs(F[-4000:]).max() / np.abs(F[8000:12000]).max(), 2))
    print({a: b for a, b in o.items() if a.startswith(('ideal', 'lag'))})
    # map of the limit: total gain against lag
    lags = np.r_[1e-6, np.arange(0.005, 0.1001, 0.005)]
    o['map'] = dict(lag_ms=r(lags * 1000, 0), k=[round(limit(0.02, L)[0] / 0.002) for L in lags])
    J['delay'] = o

# ───────────────────────── person: square and time to a point
if do('person'):
    o = {}

    def point(K, tau, T=60, dt=0.001, tol=0.05):
        n = int(round(tau / dt))
        x = np.empty(int(T / dt) + n + 1)
        x[: n + 1] = 1
        for i in range(n, len(x) - 1):
            x[i + 1] = x[i] - K * x[i - n] * dt
        x = x[n:]
        b = np.where(np.abs(x) > tol)[0]
        return (b.max() + 1) * dt, float(-x.min())

    best = min(((point(c / 1.0, 1.0, dt=0.005)[0], c) for c in np.arange(0.3, 0.8, 0.01)))
    o['best_product'], o['best_time_in_delays'] = round(float(best[1]), 2), round(best[0], 2)
    o['time'] = {}
    for extra in (0, 0.25, 0.5, 1.0, 2.0):
        tau = extra + 0.15
        t2, ov = point(best[1] / tau, tau)
        t05, _ = point(0.5 / tau, tau)
        o['time'][str(extra)] = dict(gain=round(best[1] / tau, 2), t5=round(t2, 1), t5_with_half=round(t05, 1), over=round(ov, 3))
    # the same person who does not change the gain (2 per second)
    o['fixed_gain'] = {str(e): point(2.0, e + 0.15, T=200)[0] for e in (0, 0.3, 0.6)}
    o['limit_extra'] = round(math.pi / 2 / 2 - 0.15, 2)
    o['moon'] = round(2 * 384400 / 299792.458, 2)
    print('person', o)
    J['person'] = o

# ───────────────────────── look: camera wrong by 5 degrees and 5 per cent
if do('look'):
    A = 1.05 * np.array([[math.cos(math.radians(5)), -math.sin(math.radians(5))], [math.sin(math.radians(5)), math.cos(math.radians(5))]])
    d = np.array([0.40, 0.0])
    once = np.linalg.norm(A @ d - d)
    e = d.copy()
    E = [e.copy()]
    for k in range(60):
        e = e - 0.15 * A @ e
        E.append(e.copy())
    n = [1000 * np.linalg.norm(q) for q in E]
    gs = 0.15 * 1.05
    o = dict(once=round(1000 * once, 1), once5deg=round(400 * math.sin(math.radians(5)), 1), once30=round(300 * 2 * math.sin(math.radians(2.5)), 1), n=r(n, 2), path=[r(1000 * q, 1) for q in E], max_angle=round(math.degrees(math.acos(gs / 2)), 1), k=[0, 5, 10, 15, 20, 30, 40])
    o['bars'] = r([n[i] for i in o['k']], 1)
    print('look', {a: b for a, b in o.items() if a not in ('n', 'path')})
    # a camera that is turned by more than the limit
    for deg in (80, 85, 86, 90):
        c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
        print('   turned by', deg, 'factor per picture', round(math.hypot(1 - gs * c, gs * s_), 4))
    J['look'] = o

# ───────────────────────── camera loop: e' = -lam e(t - 0.12); limit also for pictures at 30 per second
if do('vs'):
    o, dt = {}, 0.001
    for lam in (1.0, 4.0, 12.0):
        n = 120
        b = [100.0] * (n + 1)
        for i in range(int(20 / dt)):
            b.append(b[-1] - lam * b[-1 - n] * dt)
        b = np.array(b[n + 1 :])
        t5 = (np.where(np.abs(b) > 5)[0].max() + 1) * dt
        o[str(int(lam))] = dict(e=r(b[:3000][::30], 1), min=round(b.min(), 1), t5=round(t5, 2), product=round(lam * 0.12, 2))
        print('camera loop', lam, {a: b_ for a, b_ in o[str(int(lam))].items() if a != 'e'})
    o['t'] = r(np.arange(100) * 0.03, 2)
    o['limit'] = round(math.pi / 2 / 0.12, 1)
    # x[k+1] = x[k] - g x[k-n]: g < 2 sin(pi / (2 (2 n + 1)))
    for n in (0, 1, 3):
        g = 2 * math.sin(math.pi / (2 * (2 * n + 1)))
        P = np.zeros(n + 2)
        P[0], P[1] = 1, -1
        P[-1] += g if n else 0
        if n == 0:
            P = np.array([1, -1 + g])
        o[f'sampled{n}'] = dict(g=round(g, 3), lam=round(30 * g, 1), root=round(float(np.abs(np.roots(P)).max()), 4))
        print('   pictures late by', n, o[f'sampled{n}'])
    J['vs'] = o

# ───────────────────────── ibvs: four points
PT = np.array([[-0.1, -0.1, 0], [0.1, -0.1, 0], [0.1, 0.1, 0], [-0.1, 0.1, 0]])
RG = np.diag([1.0, -1.0, -1.0])


def proj(R, t):
    q = (PT - t) @ R
    return q[:, :2] / q[:, 2:3], q[:, 2]


def Ls(s, Z):
    L = []
    for (x, y), z in zip(s, Z):
        L += [[-1 / z, 0, x / z, x * y, -(1 + x * x), y], [0, -1 / z, y / z, 1 + y * y, -x * y, -x]]
    return np.array(L)


def ibvs(R0, t0, lam=1.0, T=6, dt=0.02, Zest=None, mode='now', stop=1e-5):
    """stops when the error is small, or when a point is nearer than 1 cm to the camera (no real camera could see it there)"""
    sg, Zg = proj(RG, np.array([0, 0, 0.5]))
    R, t = R0.copy(), np.array(t0, float)
    S, TT = [], []
    Lg = Ls(sg, Zg)
    for i in range(int(T / dt)):
        if ((PT - t) @ R)[:, 2].min() < 0.01:  # tested before the picture is calculated: at a distance of zero there is none
            break
        s, Z = proj(R, t)
        S.append(s.copy()), TT.append(t.copy())
        e = (s - sg).ravel()
        if np.linalg.norm(e) < stop:
            break
        L = {'now': Ls(s, Z if Zest is None else np.full(4, Zest)), 'goal': Lg}[mode] if mode != 'mean' else (Ls(s, Z) + Lg) / 2
        v = -lam * np.linalg.pinv(L) @ e
        t = t + R @ v[:3] * dt
        R = R @ Rot.from_rotvec(v[3:] * dt).as_matrix()
    return np.array(S), np.array(TT), R, float(np.linalg.norm(e)), i * dt


if do('ibvs'):
    o = {}
    R0 = RG @ Rot.from_euler('xyz', [14, -16, 35], degrees=True).as_matrix()
    a = ibvs(R0, [0.24, 0.16, 0.78], T=20)
    way = np.linalg.norm(np.diff(a[1], axis=0), axis=1).sum()
    o['main'] = dict(end=r(a[1][-1], 4), err=a[3], t=a[4], way=round(way, 3), straight=round(float(np.linalg.norm(a[1][0] - [0, 0, 0.5])), 3), far=round(float(np.abs(a[0]).max()), 3))
    o['wrong_depth'] = {}
    for z in (0.2, 1.0, 2.0):
        b = ibvs(R0, [0.24, 0.16, 0.78], T=60, Zest=z, dt=0.005)
        o['wrong_depth'][str(z)] = dict(end=r(b[1][-1], 4), err=b[3], t=round(b[4], 1), max_h=round(float(b[1][:, 2].max()), 2), min_h=round(float(b[1][:, 2].min()), 2))
    rt = []
    for deg in (30, 60, 90, 120, 150, 165, 170, 175, 179):
        for dt in (0.02, 0.005):
            q = ibvs(RG @ Rot.from_euler('z', deg, degrees=True).as_matrix(), [0, 0, 0.5], T=400, dt=dt)
            row = [deg, round(float(100 * q[1][:, 2].max()), 1), round(q[4], 1), q[3] < 1e-4]
        rt.append(row)
        print('   turned by', row)
    o['retreat'] = rt
    q = ibvs(RG @ Rot.from_euler('z', 180, degrees=True).as_matrix(), [0, 0, 0.5], T=12, dt=0.005)
    o['half_turn'] = dict(h12s=round(float(q[1][-1, 2]), 1), err=q[3])
    for mode in ('goal', 'mean'):
        q = ibvs(RG @ Rot.from_euler('z', 165, degrees=True).as_matrix(), [0, 0, 0.5], T=60, dt=0.0002 if mode == 'goal' else 0.005, mode=mode)
        o['turn165_' + mode] = dict(max=round(float(100 * q[1][:, 2].max()), 1), min=round(float(100 * q[1][:, 2].min()), 1), err=q[3], end=r(q[1][-1], 3), t=round(q[4], 2), nearer_than_1_cm=q[3] > 1e-3)
    # condition number: small and far object against large and near object
    for name, size, z in (('near', 0.1, 0.5), ('far', 0.02, 1.0)):
        q = np.array([[-size, -size], [size, -size], [size, size], [-size, size]]) / z
        o['cond_' + name] = round(float(np.linalg.cond(Ls(q, np.full(4, z)))), 0)
    # three points: other camera positions with the same picture (count by random starts)
    print('ibvs', {a: b for a, b in o.items() if a != 'retreat'})
    J['ibvs'] = o

# ───────────────────────── admittance against impedance at a hard contact
if do('adm'):
    # admittance: M a + D v = F_ext (virtual), the position loop of the arm follows with a lag T; surface k
    M, D, T = 5.0, 150.0, 0.02
    klim = D * (M + D * T) / (M * T)
    o = dict(M=M, D=D, T=T, k=round(klim))
    for q in (0.95, 1.05):
        rt = np.roots([M * T, M + D * T, D, q * klim])
        print('admittance', q, 'largest real part', round(float(rt.real.max()), 3))
    # impedance: arm of 5 kg, spring 500, damper 70, on the surface k: roots for a very hard surface
    o['imp_real'] = {str(k): round(float(np.roots([5, 70, 500 + k]).real.max()), 2) for k in (5e4, 1e6, 1e8)}
    o['D'] = {str(d): round(d * (M + d * T) / (M * T)) for d in (50, 100, 150, 300, 600)}
    print('adm', o)
    J['adm'] = o

# ───────────────────────── sampled virtual spring: largest stiffness for a program with 1000 steps per second
if do('sampled'):
    from scipy.linalg import expm

    def rho(K, D, m=5.0, T=0.001, n=1):
        """mass with the force K x + D v, calculated from values that are n samples old and held for one sample"""
        A = expm(np.array([[0, 1, 0], [0, 0, 1 / m], [0, 0, 0]]) * T)
        S = np.zeros((2 + n, 2 + n)) if n else np.zeros((2, 2))
        Ad, Bd = A[:2, :2], A[:2, 2]
        if n == 0:
            return np.abs(np.linalg.eigvals(Ad - np.outer(Bd, [K, D]))).max()
        S[:2, :2] = Ad
        S[:2, 2 + n - 1] = Bd
        S[2, :2] = [-K, -D]
        for i in range(1, n):
            S[2 + i, 2 + i - 1] = 1
        return np.abs(np.linalg.eigvals(S)).max()

    def kmax(n, T=0.001, m=5.0):
        f = lambda q: rho(10**q, 1.4 * math.sqrt(10**q * m), m, T, n) - 1
        q = np.arange(2, 8, 0.005)
        s = [f(a) for a in q]
        i = next(i for i, a in enumerate(s) if a > 0)
        return 10 ** brentq(f, q[i - 1], q[i])  # the exact border

    o = {f'{int(T*1e3)}ms_{n}': round(kmax(n, T), 1) for T in (0.001, 0.01, 0.05) for n in (0, 1, 2)}
    o['colgate'] = {str(b): round(2 * b / 0.001) for b in (5, 10, 20)}  # K < 2 b / T for B = 0
    print('sampled spring, largest stiffness', o)
    J['sampled'] = o

# ───────────────────────── energy: an ideal spring with a brake never adds energy; a late one can
if do('energy'):

    def run(tau, K=2000.0, D=60.0, m=5.0, kw=50000.0, T=1.0, dt=1e-4):
        n = int(round(tau / dt))
        x, v = -0.03, 0.0
        H = [(x, v)] * (n + 1)
        E, X, F = [], [], []
        for i in range(int(T / dt)):
            xo, vo = H[-1 - n]
            fw = kw * x if x > 0 else 0.0
            u = K * (0.0075 - xo) - D * vo
            v += (u - fw) / m * dt
            x += v * dt
            H.append((x, v))
            E.append(0.5 * m * v * v + 0.5 * K * (0.0075 - x) ** 2 + (0.5 * kw * x * x if x > 0 else 0))
            X.append(1000 * x), F.append(fw)
        return np.array(E), np.array(X), np.array(F)

    o = {}
    for tau in (0, 0.02, 0.04):
        E, X, F = run(tau)
        up = float(np.maximum(0, np.diff(E[::10])).sum())
        o[str(tau)] = dict(E=r(E[::50], 3), start=round(E[0], 3), end=round(E[-1], 3), max=round(E.max(), 3), added=round(up, 3), F=r(F[::50], 1))
        print('energy, delay', tau, {a: b for a, b in o[str(tau)].items() if a not in ('E', 'F')})
    o['t'] = r(np.arange(200) * 0.005, 3)
    J['energy'] = o

# ───────────────────────── bilateral teleoperation in one direction: position and force, or waves
if do('bilateral'):

    def tele(tau, mode, T=4.0, dt=1e-4, b=20.0, kw=5000.0):
        """leader 0.5 kg moved by a hand (spring 300 N/m, damper 10), follower 0.5 kg with spring and damper to the delayed leader, wall at 50 mm"""
        n = int(round(tau / dt))
        xl = vl = xf = vf = 0.0
        q = dict(x=[0.0] * (n + 1), v=[0.0] * (n + 1), F=[0.0] * (n + 1), u=[0.0] * (n + 1), w=[0.0] * (n + 1))
        Ks, Bs, a = 1000.0, 40.0, math.sqrt(2 * b)
        xd = 0.0
        XL, XF, FC, FH = [], [], [], []
        for i in range(int(T / dt)):
            t = i * dt
            goal = 0.08 * quint(t / 1.0)
            fh = 300 * (goal - xl) - 10 * vl  # force of the person on the leader
            fw = max(0.0, kw * (xf - 0.05) + 20 * vf) if xf > 0.05 else 0.0
            if mode == 'direct':
                fc = Ks * (q['x'][-1 - n] - xf) + Bs * (q['v'][-1 - n] - vf)
                back = q['F'][-1 - n]
            else:
                u, w = q['u'][-1 - n], q['w'][-1 - n]
                fc = (Ks * (xd - xf) + Bs * (a * u / b - vf)) / (1 + Bs / b)
                vd = (a * u - fc) / b
                xd += vd * dt
                q['w'].append(u - math.sqrt(2 / b) * fc)
                back = b * vl - a * w
                q['u'].append(a * vl - w)
            vl += (fh - back) / 0.5 * dt
            xl += vl * dt
            vf += (fc - fw) / 0.5 * dt
            xf += vf * dt
            q['x'].append(xl), q['v'].append(vl), q['F'].append(fc)
            if abs(xl) > 1 or abs(xf) > 1:
                break
            XL.append(1000 * xl), XF.append(1000 * xf), FC.append(fw), FH.append(back)
        return [np.array(z) for z in (XL, XF, FC, FH)]

    o = {}
    for tau in (0.0, 0.02, 0.05, 0.1, 0.2):
        for mode in ('direct', 'wave'):
            XL, XF, FC, FH = tele(tau, mode)
            late = XF[-10000:] if len(XF) == 40000 else np.array([np.nan])
            lead = float(np.ptp(XL[-10000:])) if len(XL) == 40000 else None
            o[f'{mode}_{tau}'] = dict(amp_leader=None if lead is None else round(lead, 2), ok=len(XF) == 40000, amp=round(float(np.ptp(late)), 2) if len(XF) == 40000 else None, peak=round(float(FC.max()), 1), end_wall=round(float(FC[-1]), 1), end_hand=round(float(FH[-1]), 1), leader=r(XL[::100], 1), follower=r(XF[::100], 1), wall=r(FC[::100], 1), hand=r(FH[::100], 1))
            print('bilateral', mode, tau, {k: v for k, v in o[f'{mode}_{tau}'].items() if k in ('ok', 'amp', 'amp_leader', 'peak', 'end_wall', 'end_hand')})
    o['t'] = r(np.arange(400) * 0.01, 2)
    J['bilateral'] = o

# ───────────────────────── two arms, roll, layers, small ones
if do('small'):
    o = dict(
        stiff=[r([k * e for e in (0.01,)], 0)[0] for k in (500, 20000, 1000000)],
        two_stiff=round(1 / (1 / 200 + 1 / 200), 1),
        two_soft=round(1 / (1 / 200 + 1 / 1), 3),
        roll=dict(rad=40 / 10, deg=round(math.degrees(4), 0)),
        layer_way=round(0.2 / 20, 3),
        dof=dict(spring20=[round(100 * 20 / k, 1) for k in (400, 2000)]),
        fall=dict(d200=15 / 200, d10=15 / 10),
        load_1kg_mm=dict(stiff=round(9810 / 20000, 2), soft=round(9810 / 500, 1)),  # an arm that does not know its load of 1 kg
        glass_breaks_mm=dict(push2=60 / 20 - 2, push0=60 / 20),  # so much higher than drawn may the glass of the exercise be: 60 N at 20 N/mm
    )
    print('small', o)
    J['small'] = o

# ───────────────────────── people: a robot hits a hand. ALL VALUES ARE INVENTED EXAMPLES, not the values of a standard
if do('people'):
    hand, k, trapped = 0.6, 75000.0, 80.0  # kg, N/m, N (a short hit may have twice the value)
    each = lambda robot, body=hand: math.sqrt(k / (1 / body + 1 / robot))  # force for each 1 m/s of closing speed
    down = lambda v: math.floor(100 * v) / 100  # an allowed value is rounded down
    o = dict(mu=round(1 / (1 / hand + 1 / 5), 3), each=round(each(5), 1), force={str(v): round(v * each(5)) for v in (0.25, 0.5, 0.75, 1.0)})
    o['hit'] = {str(m): down(2 * trapped / each(m)) for m in (2, 5, 10, 20)}
    o['trapped'] = down(trapped / each(5, float('inf')))  # the hand cannot move away: like a very heavy body, without the push of the motors
    print('people', o)
    J['people'] = o

# ───────────────────────── success rates
if do('rate'):
    from scipy.stats import beta

    def wilson(k, n, z=1.959964):
        p = k / n
        c = (p + z * z / 2 / n) / (1 + z * z / n)
        h = z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / (1 + z * z / n)
        return [round(100 * (c - h), 1), round(100 * (c + h), 1)]

    def exact(k, n):
        return [round(100 * float(beta.ppf(0.025, k, n - k + 1)) if k else 0, 1), round(100 * float(beta.ppf(0.975, k + 1, n - k)) if k < n else 100, 1)]

    o = {f'{k}/{n}': dict(p=round(100 * k / n, 1), wilson=wilson(k, n), exact=exact(k, n)) for k, n in ((7, 10), (70, 100), (700, 1000), (21, 45), (20, 45), (12, 45), (4, 45), (6, 15), (21, 25), (5, 25), (10, 10), (6, 10), (2, 10), (300, 300))}
    o['zero_errors_for_9999'] = math.ceil(math.log(0.05) / math.log(0.9999))
    # two robots: Fisher (independent attempts), and McNemar for the same scenes: from the totals alone only a range is known
    from scipy.stats import binomtest, fisher_exact

    o['fisher'] = {f'{a}/{n} {b}/{n}': round(float(fisher_exact([[a, n - a], [b, n - b]])[1]), 5) for a, b, n in ((8, 6, 10), (80, 60, 100), (16, 12, 20), (40, 30, 50), (32, 24, 40))}
    pair = lambda a, b, n: [round(float(binomtest(a - m, a + b - 2 * m).pvalue), 4) for m in range(max(0, a + b - n), min(a, b) + 1)]
    o['paired'] = {f'{a} {b} of {n}': [min(pair(a, b, n)), max(pair(a, b, n))] for a, b, n in ((21, 12, 45), (21, 4, 45), (21, 20, 45))}
    for k, v in o.items():
        print('rate', k, v)
    J['rate'] = o

json.dump(J, open(JP, 'w'), indent=0)
