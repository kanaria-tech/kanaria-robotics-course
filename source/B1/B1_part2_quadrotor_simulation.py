import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files

import math, numpy as np

CORNERS = [(0, 0, 1), (1, 1, 1), (-1, 1, 1), (-1, -1, 1), (0, 0, 1)]


def clip(v, l):
    return max(-l, min(l, v))


def tilt(roll, pitch):
    """How far the drone leans in any direction, in degrees: the angle between its own "up" and the real "up" (as in tools.py of the exercise)."""
    return math.degrees(math.acos(clip(math.cos(roll) * math.cos(pitch), 1.0)))


def rot(q):
    w, x, y, z = q
    return np.array(
        [
            [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
            [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
            [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)],
        ]
    )


def fly(KP_POSITION=1.2, KP_SPEED=2.5, KI_SPEED=0.0, KP_ANGLE=8.0, KP_RATE=25.0, INNER_RATE=250, WIND=0.0, LOAD=0.0, T=20, goals=None, lag=25, fail=None, ref=None, start=None):
    """ref(t): position, speed and acceleration of a moving goal (feedforward); without it only the position of the goal is used.
    start: position and speed. The drone then hovers at the beginning, its propellers have the right speed. Without start it takes off from the ground"""
    m, arm, k, dr = 0.5, 0.12, 1.362e-5, 2e-7
    I = np.array([0.0035, 0.0035, 0.006])  # what the program knows. The real values follow, with the parcel on top of the drone (as in tools.py of the exercise)
    M, size = m + LOAD, 0.06 * (LOAD / 0.1) ** (1 / 3)
    up_, c = 0.03 + size / 2, LOAD * (0.03 + size / 2) / (m + LOAD)
    J = I + np.array([m * c**2 + LOAD * (size**2 / 6 + (up_ - c) ** 2)] * 2 + [LOAD * size**2 / 6])
    SP = (1, -1, -1, 1)
    PL = ((1, 1), (1, -1), (-1, 1), (-1, -1))
    dt = 0.001
    p = np.array([0, 0, 0.05])
    v = np.zeros(3)
    if start:
        p, v = np.array(start[0], float), np.array(start[1], float)
    q = np.array([1.0, 0, 0, 0])
    w = np.zeros(3)
    now = np.full(4, math.sqrt((m + LOAD) * 9.81 / 4 / k) if start else 0.0)
    want = now.copy()
    mem = [0.0] * 3
    ang = (0.0, 0.0)
    lift = 9.81
    log = []
    G = goals or (lambda t: CORNERS[min(int(t / 4), len(CORNERS) - 1)])
    for n in range(int(T * 1000)):
        t = n * dt
        c = n // 4
        R = rot(q)
        if n % 4 == 0:
            g, gv, ga = ref(t) if ref else (G(t), (0, 0, 0), (0, 0, 0))
            roll = math.atan2(R[2, 1], R[2, 2])
            pitch = -math.asin(clip(R[2, 0], 1))
            yaw = math.atan2(R[1, 0], R[0, 0])
            if c % 5 == 0:
                push = [0] * 3
                for i in range(3):
                    s = gv[i] + clip(KP_POSITION * (g[i] - p[i]), 1.5)
                    e = s - v[i]
                    mem[i] = clip(mem[i] + e / 50, 2.0)
                    push[i] = ga[i] + KP_SPEED * e + KI_SPEED * mem[i]
                ang = (clip(-push[1] / 9.81, 0.5), clip(push[0] / 9.81, 0.5))
                lift = 9.81 + push[2]
            if c % round(250 / INNER_RATE) == 0:
                ra = [KP_ANGLE * (ang[0] - roll), KP_ANGLE * (ang[1] - pitch), -2 * yaw]
                tu = [I[i] * KP_RATE * (ra[i] - w[i]) for i in range(3)]
                up = m * lift / 4
                for i, (x, y) in enumerate(PL):
                    f = up + y * tu[0] / (4 * arm) - x * tu[1] / (4 * arm) - SP[i] * tu[2] * k / (4 * dr)
                    want[i] = math.sqrt(clip(max(0, f), 5) / k)
            log.append((t, *g, *p, *ang, roll, pitch, yaw, lift, *now))
            if tilt(roll, pitch) > 75 or (t > 2 and p[2] < 0.06):
                return np.array(log), True
        now += (want - now) * dt / lag * 1000
        if fail and t > fail[1]:
            now[fail[0]] = 0
        f = k * now**2
        tau = np.array(
            [sum(f[i] * PL[i][1] for i in range(4)) * arm, -sum(f[i] * PL[i][0] for i in range(4)) * arm, -sum(SP[i] * dr * now[i] ** 2 for i in range(4))]
        )
        a = R[:, 2] * f.sum() / M + np.array([0, 0, -9.81]) + np.array([-0.12 * v[0], 0.12 * (-WIND - v[1]), -0.12 * v[2]]) / M
        w = w + dt * (tau - np.cross(w, J * w)) / J
        v = v + dt * a
        p = p + dt * v
        if p[2] < 0.025:
            p[2] = 0.025
            v = np.zeros(3)
        dq = np.array(
            [
                -q[1] * w[0] - q[2] * w[1] - q[3] * w[2],
                q[0] * w[0] + q[2] * w[2] - q[3] * w[1],
                q[0] * w[1] - q[1] * w[2] + q[3] * w[0],
                q[0] * w[2] + q[1] * w[1] - q[2] * w[0],
            ]
        )
        q = q + 0.5 * dt * dq
        q /= np.linalg.norm(q)
    return np.array(log), False


def rep(L):
    log, cr = L
    out = []
    for k, c in enumerate(CORNERS):
        r = log[(log[:, 0] >= 4 * k) & (log[:, 0] < 4 * k + 4)]
        if len(r) < 200:
            break
        a = np.array(CORNERS[k - 1] if k else (0, 0, 0))
        way = np.array(c) - a
        out.append(
            (
                round(100 * max(0, ((r[:, 4:7] - c) @ way / np.linalg.norm(way)).max())),
                round(100 * np.linalg.norm(r[-1, 4:7] - c)),
                round(max(tilt(*q) for q in r[:, 9:11])),
            )
        )
    return out, ('CRASH %.1f' % log[-1, 0] if cr else 'ok')


if __name__ == '__main__':
    for kw in (
        {},
        dict(KP_POSITION=3.0),
        dict(KP_POSITION=4.0),
        dict(KP_POSITION=6.0),
        dict(INNER_RATE=50),
        dict(INNER_RATE=25),
        dict(INNER_RATE=10),
        dict(WIND=5.0),
        dict(WIND=5.0, KI_SPEED=2.0),
        dict(LOAD=0.1),
        dict(LOAD=0.1, KI_SPEED=2.0),
        dict(KP_ANGLE=2.0),
        dict(KP_ANGLE=3.0),
        dict(KP_ANGLE=16.0),
        dict(KP_SPEED=5.0),
        dict(KP_RATE=60.0),
    ):
        print(kw, *rep(fly(**kw)))
