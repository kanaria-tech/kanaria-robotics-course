"""All dynamics used in A2 part 2.  Numbers printed here are the numbers on the slides."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/A2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import numpy as np, math
from scipy.linalg import solve_continuous_are

from A2_part2_arm import measure  # the report of the exercise

G = 9.81
# ---- the lifting arm of the exercise : I qdd = tau - b qd - m g c cos q
M_, C_, I_, B_ = 1.2, 0.30, 0.128, 0.1
TG = M_ * G * C_


def lift(
    kp=20.0,
    ki=0.0,
    kd=0.0,
    ff=False,
    mass=1.2,
    every=1,
    T=6.0,
    q0=-math.pi / 2,
    target=0.0,
    tmax=12.0,
    windup=False,
    dt=0.002,
    sub=4,
    noise=0,
    ref=None,
    full=False,
    friction=True,
    out=False,
    seed=0,
):
    """Same controller as the exercise. ref(t) -> (q, qd, qdd) for tracking, read at the time of the measurement, as in the exercise."""
    q, w = q0, 0.0
    old = q
    integ = 0.0
    tau = 0.0
    n = int(T / dt)
    Q = np.zeros(n + 1)
    U = np.zeros(n + 1)
    Q[0] = q
    r = np.random.default_rng(seed)
    cdt = every * dt
    for k in range(1, n + 1):
        if k % every == 0:
            ym = q + (r.normal() * noise if noise else 0)
            rq, rv, ra = ref((k - 1) * dt) if ref else (target, 0.0, 0.0)  # q is still the angle of the last step
            e = rq - ym
            sp = (ym - old) / cdt
            old = ym
            tau = kp * e + ki * integ - kd * (sp - (rv if full or ref else 0))
            if ff:
                tau += mass * G * C_ * math.cos(rq if ref else ym)
            if full:
                tau += I_ * ra + (B_ * rv if friction else 0)
            if abs(tau) < tmax or windup:
                integ += e * cdt
            tau = max(-tmax, min(tmax, tau))
        for _ in range(sub):
            h = dt / sub
            w += h * (tau - B_ * w - TG * math.cos(q)) / I_
            q += h * w
        Q[k] = q
        U[k] = tau
    return (np.arange(n + 1) * dt, np.degrees(Q), U)


# ---- two-link arm, horizontal plane or vertical
class Two:
    def __init__(s, l1=0.40, l2=0.30, m1=2.0, m2=1.2, mh=0.8, g=0.0):
        s.l1, s.l2, s.m1, s.m2, s.mh, s.g = l1, l2, m1, m2, mh, g

    def M(s, b):
        l1, l2 = s.l1, s.l2
        I1 = s.m1 * l1 * l1 / 3
        I2 = s.m2 * l2 * l2 / 3 + s.mh * l2 * l2
        mt = (s.m2 + s.mh) * l1 * l1
        h = (s.m2 * l2 / 2 + s.mh * l2) * l1
        c = math.cos(b)
        return np.array([[I1 + I2 + mt + 2 * h * c, I2 + h * c], [I2 + h * c, I2]]), h

    def acc(s, q, w, tau, d=(0.0, 0.0)):
        M, h = s.M(q[1])
        sb = math.sin(q[1])
        C = np.array([-h * sb * (2 * w[0] * w[1] + w[1] ** 2), h * sb * w[0] ** 2])
        g1 = s.g * ((s.m1 / 2 + s.m2 + s.mh) * s.l1 * math.cos(q[0]) + (s.m2 / 2 + s.mh) * s.l2 * math.cos(q[0] + q[1]))
        g2 = s.g * (s.m2 / 2 + s.mh) * s.l2 * math.cos(q[0] + q[1])
        return np.linalg.solve(M, np.asarray(tau) - C - [g1, g2] - np.asarray(d) * w)


def rk(f, x, h):
    a = f(x)
    b = f(x + h / 2 * a)
    c = f(x + h / 2 * b)
    d = f(x + h * c)
    return x + h / 6 * (a + 2 * b + 2 * c + d)


# ---- cart-pole, point mass on a massless rod; th = 0 upright, positive to the right
CM, PM, PL = 1.0, 0.2, 0.5


def cp(x, u):
    p, th, v, w = x[..., 0], x[..., 1], x[..., 2], x[..., 3]
    s, c = np.sin(th), np.cos(th)
    a = (u + PM * PL * w * w * s - PM * G * s * c) / (CM + PM * s * s)
    al = (G * s - a * c) / PL
    return np.stack([v, w, a, al], -1)


A = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [0, -PM * G / CM, 0, 0], [0, (CM + PM) * G / (CM * PL), 0, 0]])
B = np.array([[0], [0], [1 / CM], [-1 / (CM * PL)]])


def lqr(Q, R):
    P = solve_continuous_are(A, B, np.diag(Q), np.array([[R]]))
    return (B.T @ P / R)[0]


def cpsim(K, x0, T=5.0, umax=1e9, dt=0.002):
    x = np.array(x0, float)
    X = [x.copy()]
    U = []
    for k in range(int(T / dt)):
        u = float(np.clip(-K @ x, -umax, umax))
        x = rk(lambda y: cp(y, u), x, dt)
        X.append(x.copy())
        U.append(u)
    return np.array(X), np.array(U)


# ---- trajectories
def trap(D, v, a):
    if D < v * v / a:
        v = math.sqrt(D * a)
    ta = v / a
    T = D / v + ta

    def f(t):
        if t <= 0:
            return 0.0, 0.0, 0.0
        if t < ta:
            return a * t * t / 2, a * t, a
        if t < T - ta:
            return a * ta * ta / 2 + v * (t - ta), v, 0.0
        if t < T:
            r = T - t
            return D - a * r * r / 2, a * r, -a
        return D, 0.0, 0.0

    return f, T


def mj(D, T):
    def f(t):
        s = min(1, max(0, t / T))
        return D * (10 * s**3 - 15 * s**4 + 6 * s**5), D / T * (30 * s**2 - 60 * s**3 + 30 * s**4), D / T**2 * (60 * s - 180 * s * s + 120 * s**3)

    return f


def swing(f, T, L=0.5, Tend=5.0, dt=0.001, jump=0.0):
    th, w = 0.0, -jump / L
    out = []
    for k in range(int(Tend / dt)):
        t = k * dt
        a = f(t)[2]
        w += dt * (-G / L * math.sin(th) - a / L * math.cos(th) - 0.02 * w)
        th += dt * w
        out.append((t, f(t)[0], th))
    return np.array(out)


if __name__ == '__main__':
    for n, k in dict(
        p20={},
        p40=dict(kp=40),
        p100=dict(kp=100),
        kd1=dict(kd=1),
        kd3=dict(kd=3),
        kp40kd3=dict(kp=40, kd=3),
        kp100kd3=dict(kp=100, kd=3),
        pid10=dict(kd=3, ki=10),
        pid40=dict(kd=3, ki=40),
        pid120=dict(kd=3, ki=120),
        ff=dict(kd=3, ff=True),
        ffw=dict(kd=3, ff=True, mass=0.9),
        e25=dict(kd=3, ff=True, every=25),
        e40=dict(kd=3, ff=True, every=40),
    ).items():
        t, q, u = lift(**k)
        print(n, measure(t, q), 'peak torque', round(abs(u).max(), 1))
    print('gravity torque horizontal', TG)
    tl = Two()
    for b in (0, 90, 150):
        print('inertia about shoulder, elbow', b, tl.M(math.radians(b))[0][0, 0].round(3))
    for w in (0.5, 1.0, 2.0):
        ref = lambda t, w=w: (
            math.radians(40) * math.sin(2 * math.pi * w * t),
            math.radians(40) * 2 * math.pi * w * math.cos(2 * math.pi * w * t),
            -math.radians(40) * (2 * math.pi * w) ** 2 * math.sin(2 * math.pi * w * t),
        )
        for n, k in dict(pd=dict(), grav=dict(ff=True), full=dict(ff=True, full=True)).items():
            t, q, u = lift(kp=20, kd=3.0, T=6, q0=0.0, ref=ref, **k)
            r = np.degrees([ref(x)[0] for x in t])
            m = t > 2
            print(
                'track',
                w,
                'Hz',
                n,
                'rms',
                round(float(np.sqrt(np.mean((q - r)[m] ** 2))), 2),
                'max',
                round(abs((q - r)[m]).max(), 1),
                'tau',
                round(abs(u[m]).max(), 1),
            )
    for n, (f, T, j) in dict(
        step=((lambda t: (min(t, 2) * 0.5, 0.5 if t < 2 else 0, 0.0)), 2.0, 0.5), trap=(trap(1.0, 2 / 3, 4 / 3)[0], 2.0, 0), mj=(mj(1.0, 2.0), 2.0, 0)
    ).items():
        o = swing(f, T, jump=j)
        if n == 'step':  # second velocity jump at t=2
            th, w = 0.0, -1.0
            o = []
            dt = 0.001
            for k in range(5000):
                t = k * dt
                if k == 2000:
                    w += 0.5 / 0.5 * math.cos(th)
                w += dt * (-G / 0.5 * math.sin(th) - 0.02 * w)
                th += dt * w
                o.append((t, min(t, 2) * 0.5, th))
            o = np.array(o)
        r = np.degrees(o[:, 2])
        print('swing', n, 'during', round(abs(r[:2000]).max(), 1), 'after', round(abs(r[2100:]).max(), 1))
    print('trap 1m .5 1 ->', trap(1, 0.5, 1)[1], ' .1m ->', trap(0.1, 0.5, 1)[1], 'mj peak v', 1.875, 'peak a', 10 / math.sqrt(3))
    for n, Q, R in (('gentle', (1, 10, 1, 1), 10.0), ('hurried', (100, 10, 1, 1), 0.1)):
        K = lqr(Q, R)
        X, U = cpsim(K, (0, math.radians(12), 0, 0))
        set_ = np.where((abs(X[:, 0]) > 0.02) | (abs(X[:, 1]) > math.radians(1)))[0][-1] * 0.002
        print('lqr', n, K.round(2), 'peak F', abs(U).max().round(1), 'cart travel', abs(X[:, 0]).max().round(2), 'settle', set_)
    print('eig open', np.linalg.eigvals(A).round(2))
