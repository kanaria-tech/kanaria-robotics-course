"""Same robot, same rule and same scoring as exercise B1_1, without Webots: no mass, no tyres.

delay: age of the position in seconds, exactly as in the exercise (0.15 s = 15 steps of 0.01 s).
lag: time constant of the motors. It is not a part of the delay.
The distance is measured to the nearest place on the line, between the path points, too. The drive ends on the finish line,
which stands at right angles to the end of the path."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, math, numpy as np

sys.path.insert(0, (ROOT + '/webots_exercises/B1_1_follow_the_path/controllers/follow'))
from track import PATH

P = np.array(PATH)
c_, s_ = math.cos, math.sin


def distance(path, x, y):
    """Metres from (x, y) to the nearest place on the line. Positive: left of it. The same as distance() of the exercise."""
    a, d = path[:-1], np.diff(path, axis=0)
    k = np.clip(((x - a[:, 0]) * d[:, 0] + (y - a[:, 1]) * d[:, 1]) / (d * d).sum(1), 0, 1)
    r = np.hypot(x - a[:, 0] - k * d[:, 0], y - a[:, 1] - k * d[:, 1])
    i = int(r.argmin())
    return float(r[i]) if d[i, 0] * (y - a[i, 1]) - d[i, 1] * (x - a[i, 0]) >= 0 else -float(r[i])


def run(L=0.3, V=0.4, LT=0.0, delay=0.15, law='pp', path=P, x0=(0, 0, 0.0), k=2.0, dt=0.01, lost=0.30, T=60, lag=0.03):
    x, y, a = x0
    v = w = 0.0
    old = []
    i = 0
    out = []
    way = path[-1] - path[-2]
    way = way / np.hypot(*way)
    behind = None  # metres behind the finish line, in the last step
    n = len(path)
    D = int(round(delay / dt))
    for s in range(int(T / dt)):
        old.append((x, y, a))
        X, Y, A = old[max(0, len(old) - 1 - D)]
        i += int(np.argmin(np.hypot(*(path[i : i + 60] - (X, Y)).T)))
        la = L + LT * V
        t = path[min(i + 3, n - 1)] - path[max(0, i - 3)]
        ta = math.atan2(t[1], t[0])
        e = (t[0] * (Y - path[i][1]) - t[1] * (X - path[i][0])) / np.hypot(*t)
        if law == 'pp':
            g = None
            for q in range(i, n):
                if math.hypot(path[q][0] - X, path[q][1] - Y) >= la:
                    g = path[q]
                    break
            if g is None:
                d = path[-1] - path[-6]
                g = path[-1] + d / np.hypot(*d) * la
            dx, dy = g - (X, Y)
            W = V * 2 * (-s_(A) * dx + c_(A) * dy) / (dx * dx + dy * dy)
        elif law == 'bang':
            W = -0.9 * np.sign(e)
            g = path[i]
        elif law == 'P':
            W = -k * e
            g = path[i]
        elif law == 'PD':
            W = -k * e + 3.0 * ((ta - A + math.pi) % (2 * math.pi) - math.pi)
            g = path[i]
        W = max(-8, min(8, W))
        v += (V - v) * dt / lag
        w += (W - w) * dt / lag
        x += v * c_(a + w * dt / 2) * dt
        y += v * s_(a + w * dt / 2) * dt
        a += w * dt
        er = distance(path, x, y)
        out.append((s * dt, x, y, a, er, g[0], g[1]))
        if abs(er) > lost:
            return np.array(out), False
        before, behind = behind, float(way @ (np.array((x, y)) - path[-1]))
        # only in the second half of the path: a closed path passes its own end at the beginning, too
        if before is not None and before < 0 <= behind and i > n // 2 and math.hypot(*(path[-1] - (x, y))) <= 0.5:
            k = before / (before - behind)  # the last entry moves back to the moment of the crossing
            out[-1] = tuple(p + k * (q - p) for p, q in zip(out[-2], out[-1]))
            return np.array(out), True
    return np.array(out), False  # the time T is over and the robot has not arrived


if __name__ == '__main__':
    for kw in ({}, dict(L=0.1), dict(L=0.6), dict(L=0.8), dict(V=0.8), dict(V=1.0), dict(V=1.0, L=0.15, LT=0.3), dict(L=0.1, delay=0.0)):
        o, ok = run(**kw)
        print(kw, ok, round(o[-1, 0], 1), 'avg %.1f max %.1f cm' % (100 * np.abs(o[:, 4]).mean(), 100 * np.abs(o[:, 4]).max()))
