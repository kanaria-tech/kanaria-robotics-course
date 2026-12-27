import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import random, sys, math, time

DT = 0.01
GOAL = 1.5
WALL = 1.65
LIMIT = 30.0


def simulate(kp, kd, w, T=5.0):
    x = v = 0.0
    late = [0.0] * int(round(w['delay'] / DT))
    last = 0.0
    n = int(T / DT)
    for i in range(n):
        f = max(-LIMIT, min(LIMIT, kp * (GOAL - x) - kd * v))
        late.append(f)
        f = late.pop(0) * w['motor']
        fr = w['friction']
        if abs(v) < 0.005 and abs(f) < fr:
            v = 0.0
        else:
            s = 1 if (v > 0 or (v == 0 and f > 0)) else -1
            nv = v + DT * (f - s * fr) / w['mass']
            v = nv if nv * v >= 0 else 0.0
        x += DT * v
        if x > WALL:
            return 9.0
        if abs(x - GOAL) > 0.05:
            last = (i + 1) * DT
    return last if last < T - 0.02 else 6.0


def world(r, s, m, fr, dl):
    j = lambda a: a * (1 + r.uniform(-s, s)) if s else a
    return dict(mass=j(m), friction=max(0, j(fr)), motor=1 - r.uniform(0, 0.3 * s) if s else 1.0, delay=dl if not s else r.uniform(0, dl + 0.12 * s))


def train(s, m=2.0, fr=1.0, dl=0.0, n=300, W=20, seed=1):
    r = random.Random(seed)
    ws = [world(r, s, m, fr, dl) for _ in range(W if s else 1)]
    best = (99,)
    for i in range(n):
        kp = math.exp(r.uniform(math.log(5), math.log(400)))
        kd = math.exp(r.uniform(math.log(2), math.log(100)))
        c = 0
        for w in ws:
            c += simulate(kp, kd, w)
            if c / len(ws) > best[0]:
                break
        else:
            best = (c / len(ws), kp, kd)
    return best


REAL = [dict(mass=2.0 + l, friction=3.0, motor=0.85, delay=0.05) for l in (0, 1, 2, 3, 4, 6)]
if __name__ == '__main__':
    for a in [(0.0,), (0.0, 2, 3, 0.05), (0.0, 4, 3, 0.05), (0.2,), (0.4,), (0.6,), (0.8,), (0.9,)]:
        t = time.time()
        b = train(*a)
        print(a, 'sim %.2f kp %.0f kd %.0f' % b, 'real', [round(simulate(b[1], b[2], w), 2) for w in REAL], round(time.time() - t, 1), 's')
