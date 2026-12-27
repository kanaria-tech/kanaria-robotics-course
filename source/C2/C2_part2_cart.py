"""The delivery cart of C2, part 2: shared by the number scripts, the animations and the book figures.
A cart on a rail: 2 kg empty, goal at 1.50 m, shelf at 1.65 m, largest force 30 N, one step 10 ms.
practice world: friction 1 N, no delay, motor 100%.   test world: friction 2 N, delay 50 ms, motor 85%, parcels of 0 to 6 kg."""

import numpy as np, math, random
from numba import njit

LIMIT, GOAL, SHELF, DT = 30.0, 1.5, 1.65, 0.01
PARCELS = (0, 1, 2, 3, 4, 6)
PRACTICE = (2.0, 1.0, 0.0, 1.0)  # mass, friction, delay, strength of the motor
TEST = [(2.0 + k, 2.0, 0.05, 0.85) for k in PARCELS]


@njit(cache=True)
def drive(kp, kd, mass, fr, delay, motor, T=5.0, stop=True):
    """positions, commands, arrival time (9 = hit the shelf, 6 = not there in time), step of the crash or -1, furthest place, speeds"""
    n, d = int(round(T / DT)), int(round(delay / DT))
    x = v = arr = 0.0
    X, V, U = np.zeros(n + 1), np.zeros(n + 1), np.zeros(n)
    dead = -1
    for i in range(n):
        U[i] = max(-LIMIT, min(LIMIT, kp * (GOAL - x) - kd * v))
        f = U[i - d] if i >= d else 0.0
        v += DT * (f * motor - fr * max(-1.0, min(1.0, v / 0.02))) / mass
        x += DT * v
        X[i + 1], V[i + 1] = x, v
        if x > SHELF and dead < 0:
            dead = i + 1
            if stop:
                X[i + 1 :] = SHELF
                break
        if abs(x - GOAL) > 0.05:
            arr = (i + 1) * DT
    t = 9.0 if dead > 0 else arr if arr < T - 0.1 else 6.0
    return X, U, t, dead, X.max(), V


def tries(mass, fr, delay, seed=3, n=300, worlds=20):
    """The training of the exercise, number for number: same random numbers, same rule (of two equally good pairs the first one wins). Returns best time, best pair, all pairs with their times."""
    r = random.Random(seed)
    if mass[0] == mass[1] and fr[0] == fr[1] and delay[0] == delay[1]:
        worlds = 1
    W = [(r.uniform(*mass), r.uniform(*fr), r.uniform(*delay)) for _ in range(worlds)]
    G = [(math.exp(r.uniform(1.6, 6.0)), math.exp(r.uniform(0.7, 4.6))) for _ in range(n)]
    A = np.array([[drive(*g, *w, 1.0)[2] for w in W] for g in G])
    m = A.mean(1)
    k = int(np.argmin(m))
    return m[k], G[k], np.array(G), m, W, A
