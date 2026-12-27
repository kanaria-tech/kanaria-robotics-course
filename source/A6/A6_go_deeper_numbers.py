"""Numbers of the Go deeper part of A6: state space, poles, sampled loop, margins, controllability, Lyapunov, LQR, delay, gear play.

    .venv/bin/python A6/A6_go_deeper_numbers.py"""

import json
import math
import sys
from pathlib import Path

import numpy as np
from A6_model import DT, FRICTION, G, HAND, KD, KI, KP, LOADS, WEIGHT, facts, inertia, pull, run
from A6_numbers import EXTRA, L, NAMES, head, limit_delay, loop, margins
from scipy.linalg import eigvals, expm, solve_continuous_are
from scipy.optimize import brentq

HERE = Path(__file__).resolve().parent
np.set_printoptions(precision=4, suppress=True, linewidth=150)
data = {}

if __name__ == '__main__':
    # ---------------------------------------------------------------- G1
    head('G1 state space: x = (angle error, speed, sum)')
    for n, m in zip(NAMES, L):
        J = float(inertia(m))
        A = np.array([[0, 1], [0, -FRICTION / J]])
        B = np.array([[0], [1 / J]])
        print(n, 'A =', A.tolist(), 'B =', B.ravel().round(2).tolist())
    J, P = float(inertia(1.0)), float(pull(1.0))
    for a in (0, 45, 90):
        k = P * math.sin(math.radians(a)) / J
        print(f'1 kg, linearised at {a} deg: entry of the weight {k:.1f} per s2; eigenvalues', np.round(np.linalg.eigvals([[0, 1], [k, -FRICTION / J]]), 2))
    for d in (5, 10, 20, 30, 45):
        true = P * (math.cos(math.radians(45 + d)) - math.cos(math.radians(45)))
        line = -P * math.sin(math.radians(45)) * math.radians(d)
        print(f'weight torque {d} deg above 45 deg: change {true:.2f} Nm, the line says {line:.2f} Nm, error {100 * (line / true - 1):.0f}%')
    M_, m_, l_ = 1.0, 0.2, 0.5
    Ac = np.array([[0, 0, 1, 0], [0, 0, 0, 1], [0, -m_ * G / M_, 0, 0], [0, (M_ + m_) * G / M_ / l_, 0, 0]])
    Bc = np.array([[0], [0], [1 / M_], [-1 / M_ / l_]])
    e = np.linalg.eigvals(Ac)
    lam = max(e.real)
    print('cart and pole: entries', round(Ac[3, 1], 2), round(Ac[2, 1], 2), Bc.ravel().tolist(), 'eigenvalues', np.round(e, 2), f'doubling {math.log(2) / lam:.3f} s, in one second x{math.exp(lam):.0f}')

    # ---------------------------------------------------------------- G2
    head('G2 poles of the arm with its controller, fresh data: J s3 + (KD S + b) s2 + KP S s + KI S')
    for n, m in zip(NAMES, L):
        J = float(inertia(m))
        for S in (0.1, 0.2, 0.4, 1.0, 3.0):
            p = np.roots([J, KD * S + FRICTION, KP * S, KI * S])
            print(f'{n:11s} strength {S}: poles', np.round(p, 2), 'slowest decay', round(-max(p.real), 2))
    data['poles'] = {f'{m:g}': [[S, *[[round(float(q.real), 3), round(float(q.imag), 3)] for q in np.roots([float(inertia(m)), KD * S + FRICTION, KP * S, KI * S])]] for S in np.geomspace(0.05, 3, 80).round(4)] for m in L}

    head('G2 the slow loop of A2: P 20, D 3, weight known, control every n-th step')

    def sampled(T, J=0.128, kp=20.0, kd=3.0, ki=0.0):
        """largest |eigenvalue| of one control step. State: angle, speed, angle before, sum"""
        A = np.array([[0, 1, 0], [0, -FRICTION / J, 1 / J], [0, 0, 0]])
        E = expm(A * T)
        F, H = E[:2, :2], E[:2, 2:]
        X = np.zeros((4, 4))
        K = np.array([-kp - kd / T, 0, kd / T, -ki])
        X[:2, :2] = F
        X[:2] += H @ K[None]
        X[2, 0] = 1
        X[3] = [T, 0, 0, 1]
        ev = np.linalg.eigvals(X)
        if not ki:
            ev = np.delete(ev, np.argmin(abs(ev - 1)))
        return ev

    Ts = np.arange(0.002, 0.12, 0.0005)
    big = [abs(sampled(T)).max() for T in Ts]
    lim = brentq(lambda T: abs(sampled(T)).max() - 1, 0.04, 0.08)
    print(f'the limit of the loop time: {1000 * lim:.1f} ms')
    for T in (0.002, 0.02, 0.05, 0.06, 0.08):
        ev = sampled(T)
        print(f'{1000 * T:.0f} ms: eigenvalues', np.round(ev, 3), 'largest', round(abs(ev).max(), 3))
    data['loop_time'] = [[round(1000 * float(T), 1), round(float(b), 4)] for T, b in zip(Ts, big)]
    c = limit_delay(0.0, 1.0, ki=0.0, extra=0.0)
    print(f'for comparison: a steady delay may be {1000 * c:.0f} ms; half of the loop time for the held torque plus half for the speed = one loop time')
    for ev_ in (24, 27, 28, 29, 30, 32):
        o = run(ki=0.0, delay=0.0, every=ev_, push=10, T=10, load=0.0)
        print('   simulation, every', 2 * ev_, 'ms: swing in the last second', round(float(np.ptp(o['q'][-500:])), 3))

    # ---------------------------------------------------------------- G3
    head('G3 distance from -1 and the integral of ln|S|')
    w = np.geomspace(1e-3, 1e5, 400001)
    for S in (1.0, 3.0):
        for n, m in zip(NAMES, L):
            if S == 3 and m == 0:
                pass
            s_ = 1 / np.abs(1 + loop(w, m, S, 0.02))
            i = s_.argmax()
            y = np.log(s_)
            I = np.trapezoid(y, w)
            pos = np.trapezoid(np.maximum(y, 0), w)
            print(f'strength {S} {n:11s}: closest to -1: {1 / s_[i]:.2f}, sensitivity peak {s_[i]:.2f} at {w[i] / 2 / math.pi:.1f} Hz; area above {pos:.1f}, below {pos - I:.1f}, sum {I:.2f}')
    f = np.geomspace(0.05, 30, 200)
    for m in L:
        l = loop(2 * math.pi * f, m, 1.0, 0.02)
        ph = np.degrees(np.unwrap(np.angle(l)))
        ph -= 360 * round((ph[0] + 270) / 360)
        data[f'bode_{m:g}'] = [np.round(20 * np.log10(abs(l)), 2).tolist(), np.round(ph, 1).tolist()]
    data['bode_f'] = f.round(4).tolist()

    # ---------------------------------------------------------------- G4
    head('G4 controllability and observability')
    ctrb = lambda A, B: np.hstack([np.linalg.matrix_power(A, i) @ B for i in range(len(A))])
    obsv = lambda A, C_: np.vstack([C_ @ np.linalg.matrix_power(A, i) for i in range(len(A))])
    print('cart and pole, one motor: rank', np.linalg.matrix_rank(ctrb(Ac, Bc)), 'of 4')
    for name, C_ in (('cart position only', [[1, 0, 0, 0]]), ('tilt only', [[0, 1, 0, 0]])):
        print('observe', name, ': rank', np.linalg.matrix_rank(obsv(Ac, np.array(C_, float))), 'of 4')

    def two(l1, l2):
        """tilts and speeds of two light poles on one cart whose acceleration is the input"""
        A = np.zeros((4, 4))
        A[0, 1] = A[2, 3] = 1
        A[1, 0], A[3, 2] = G / l1, G / l2
        return A, np.array([[0], [-1 / l1], [0], [-1 / l2]])

    for l2 in (0.5, 0.49, 0.45, 0.4, 0.25):
        A, B = two(0.5, l2)
        K = ctrb(A, B)
        # smallest effort (integral of acceleration squared) that brings both poles upright within one second, from 1 degree against each other
        big_ = expm(np.block([[A, B @ B.T], [np.zeros((4, 4)), -A.T]]))  # Van Loan: the integral without a sum
        W = big_[:4, 4:] @ big_[:4, :4].T  # integral of e^(A s) B B' e^(A' s) over one second
        go = expm(A)
        x0 = np.radians([1, 0, -1, 0])
        effort = math.sqrt((go @ x0) @ np.linalg.solve(W, go @ x0)) if np.linalg.matrix_rank(K) == 4 else math.inf
        print(f'poles 0.50 m and {l2} m: rank {np.linalg.matrix_rank(K)}; cart acceleration for 1 second of catching, root mean square {effort:.1f} m/s2')

    # ---------------------------------------------------------------- G6
    head('G6 LQR: cart and pole, and the arm')
    for name, Q, R in (('gentle', np.diag([1.0, 10, 1, 1]), 10.0), ('hurried', np.diag([100.0, 10, 1, 1]), 0.1)):
        X = solve_continuous_are(Ac, Bc, Q, np.array([[R]]))
        K = (Bc.T @ X / R).ravel()
        ev = np.linalg.eigvals(Ac - Bc @ K[None])
        open_loop = lambda x: (K[None] @ np.linalg.solve(1j * x * np.eye(4) - Ac, Bc))[0, 0]
        ww = np.geomspace(0.01, 1000, 5001)
        l = np.array([open_loop(x) for x in ww])
        wcs = [brentq(lambda x: abs(open_loop(x)) - 1, ww[i], ww[i + 1], xtol=1e-12) for i in np.where((abs(l[:-1]) - 1) * (abs(l[1:]) - 1) < 0)[0]]  # solved, not the nearest sample
        pms = [(round(x, 3), round(math.degrees(abs(np.angle(-open_loop(x)))), 2), round(1000 * (np.angle(-open_loop(x)) % (2 * math.pi)) / x, 2)) for x in wcs]
        print(name, 'K =', K.round(2), 'poles', ev.round(2), 'smallest distance from -1:', round(abs(1 + l).min(), 3), 'crossings (rad/s, margin deg, delay ms):', pms)
    for m in L:
        J = float(inertia(m))
        A, B = np.array([[0, 1], [0, -FRICTION / J]]), np.array([[0], [1 / J]])
        Q, R = np.diag([1 / math.radians(5) ** 2, 1 / 1.0**2]), 1 / 2.0**2
        X = solve_continuous_are(A, B, Q, np.array([[R]]))
        print(f'arm with {m:g} kg, prices: 5 degrees, 1 rad/s, 2 Nm -> KP, KD =', (B.T @ X / R).ravel().round(2), 'P matrix', X.round(3).tolist())

    # ---------------------------------------------------------------- G7
    head('G7 formula of the delay limit for P and D on an inertia')
    for m in L:
        J = float(inertia(m))
        w2 = (KD**2 + math.sqrt(KD**4 + 4 * J**2 * KP**2)) / (2 * J**2)
        w_ = math.sqrt(w2)
        print(f'{m:g} kg: crossover {w_:.1f} rad/s, limit {1000 * math.atan(KD * w_ / KP) / w_:.0f} ms (without friction and sum); full model with sum {1000 * limit_delay(m, 1.0, extra=0.0):.0f} ms')
    for name, r in (('arm straight up', math.sqrt(WEIGHT / 0.128)), ('pencil 18 cm', math.sqrt(1.5 * G / 0.18)), ('ruler 30 cm', math.sqrt(1.5 * G / 0.3)), ('stick 1 m', math.sqrt(1.5 * G / 1.0)), ('broom 1.4 m', math.sqrt(1.5 * G / 1.4)), ('cart pole 0.5 m, cart as motor', math.sqrt(G / 0.5))):
        print(f'{name}: rate {r:.2f} per s, doubles in {1000 * math.log(2) / r:.0f} ms; P and D can bear less than sqrt(2)/rate = {1000 * math.sqrt(2) / r:.0f} ms')

    # check of sqrt(2)/rate by a search over kp, kd: x'' = r2 x - kp x(t-tau) - kd x'(t-tau)
    r, best = 1.0, 0.0
    for a in np.geomspace(1.0005, 3, 60):
        for b in np.linspace(0.05, 3, 80):
            # crossing: |kp + i kd w|^2 = (w^2 + 1)^2, phase of (kp + i kd w) = w tau
            q = np.roots([1, 2 - b * b, 1 - a * a])
            q = q[(abs(q.imag) < 1e-9) & (q.real > 0)].real
            if len(q):
                w_ = math.sqrt(max(q))
                best = max(best, math.atan2(b * w_, a) / w_)
    print(f'search over all P and D: largest delay x rate = {best:.3f} (sqrt 2 = {math.sqrt(2):.3f})')
    HERE.joinpath('A6_go_deeper_data.json').write_text(json.dumps(data))
