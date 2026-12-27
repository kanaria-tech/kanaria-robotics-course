import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
import warnings

warnings.filterwarnings('ignore')
from B2_shared_arm_kinematics import *
import json, time, pickle

do = do_(sys.argv[1:])
JP = ROOT + '/B2/B2_part1_numbers.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}


def scenery(w, col=True):
    """a shelf with an upright board between start and goal, a pillar"""
    L = [g(w, BX, [0.16, 0.014, 0.27], (0.50, 0.0, 0.27), WOOD), g(w, BX, [0.16, 0.13, 0.012], (0.50, 0.0, 0.545), (0.62, 0.36, 0.17, 1))]
    fl = g(w, BX, [0.62, 0.62, 0.01], (0.32, 0.0, -0.012), FLOOR)
    if col:
        [solid(e) for e in L + [fl]]
    return L


class World:
    def __init__(s, pad=0.0):
        sp = ursp(False)
        s.L = scenery(sp.worldbody)
        for e, n in zip(sp.worldbody.geoms, ('upright board', 'shelf board', 'floor')):
            e.name = n
        w3 = [b for b in sp.bodies if b.name == 'wrist_3_link'][0]
        # one box around the open gripper Robotiq 2F-85: 15.2 cm wide, 7.8 cm thick, 16.4 cm long (measured on the model that is drawn)
        e = g(w3, BX, [0.076, 0.082, 0.039], (0, 0.180, 0), DARK)
        solid(e)
        e.name = 'tool'
        s.A = Arm(sp, 0.18)
        m = s.A.m
        s.m = m
        s.d = s.A.d
        s.base = mujoco.mj_name2id(m, mujoco.mjtObj.mjOBJ_BODY, 'base')
        s.n = 0
        for i in range(m.ngeom):
            if m.geom_bodyid[i] > 0 and m.geom_contype[i]:
                m.geom_margin[i] = pad
        s.lo, s.hi = np.radians([-360, -200, -160, -360, -360, -360]), np.radians([360, 20, 160, 360, 360, 360])

    def hit(s, q):
        s.n += 1
        s.d.qpos[s.A.qa] = q
        mujoco.mj_kinematics(s.m, s.d)
        mujoco.mj_comPos(s.m, s.d)
        mujoco.mj_collision(s.m, s.d)
        for c in range(s.d.ncon):
            a, b = s.d.contact.geom[c]
            A, B = s.m.geom_bodyid[a], s.m.geom_bodyid[b]
            if {A, B} <= set([0]) or abs(int(A) - int(B)) <= 1 and min(A, B) > 0:
                continue
            if min(A, B) > 0 and s.d.contact.dist[c] >= 0:
                continue  # padding only against the world
            if min(A, B) == 0 and max(A, B) <= 2:
                continue  # base and shoulder may touch the floor
            return True
        return False

    def edge(s, a, b, st=0.05):
        n = max(1, math.ceil(np.abs(b - a).max() / st - 1e-9))  # no joint moves more than st between two tests
        return not any(s.hit(a + (b - a) * k / n) for k in range(1, n + 1))


def rrtc(W, q0, q1, r, step=0.35, it=4000):
    T = [[q0], [q1]]
    P = [[-1], [-1]]
    for k in range(it):
        a = k % 2
        b = 1 - a
        x = q0 + (q1 - q0) * 0.5 + r.normal(size=6) * np.array([1.6, 1.1, 1.1, 1.4, 0.9, 0.9]) if r.random() > 0.1 else T[b][0]
        x = np.clip(x, W.lo, W.hi)
        A = np.array(T[a])
        i = int(np.argmin(((A - x) ** 2).sum(1)))
        v = x - A[i]
        L = np.linalg.norm(v)
        n = A[i] + v * min(1, step / L)
        if not W.edge(A[i], n):
            continue
        T[a].append(n)
        P[a].append(i)
        B = np.array(T[b])
        j = int(np.argmin(((B - n) ** 2).sum(1)))
        c = B[j]
        while True:
            v = n - c
            L = np.linalg.norm(v)
            e = c + v * min(1, step / L)
            if not W.edge(c, e):
                break
            T[b].append(e)
            P[b].append(j)
            j = len(T[b]) - 1
            c = e
            if L <= step:

                def back(t, i):
                    o = []
                    while i >= 0:
                        o.append(T[t][i])
                        i = P[t][i]
                    return o

                pa = back(a, len(T[a]) - 1)[::-1]
                pb = back(b, j)
                path = pa + pb[1:] if a == 0 else (back(1, len(T[1]) - 1) and (back(0, j)[::-1] + back(1, len(T[1]) - 1)[1:]))
                return path, k + 1
    return None, it


def length(p):
    return float(sum(np.linalg.norm(b - a) for a, b in zip(p, p[1:])))


def dens(p, st=0.02):
    o = [p[0]]
    for a, b in zip(p, p[1:]):
        n = max(1, math.ceil(np.abs(b - a).max() / st - 1e-9))
        o += [a + (b - a) * k / n for k in range(1, n + 1)]
    return o


def short(W, p, r, n=150, st=0.01):
    """cut corners. The search tests in steps of 0.05 rad, a short cut is tested in finer steps, because the arm will really move along it"""
    p = [np.array(x) for x in p]
    for _ in range(n):
        D = dens(p, 0.05)
        if len(D) < 4:
            break
        i, j = sorted(r.integers(0, len(D), 2))
        if j - i < 2:
            continue
        if W.edge(D[i], D[j], st):
            p = D[: i + 1] + D[j:]
    # keep corners only
    q = [p[0]]
    for a, b, c in zip(p, p[1:], p[2:]):
        u = b - a
        v = c - b
        if np.linalg.norm(u) > 1e-6 and np.linalg.norm(v) > 1e-6 and u @ v / np.linalg.norm(u) / np.linalg.norm(v) < 0.9999:
            q.append(b)
    return q + [p[-1]]


A0 = World(0.0)
S = np.array([0.52, -0.32, 0.12])
Gl = np.array([0.52, 0.32, 0.12])
q0 = A0.A.ik(np.radians([160, -100, 100, -90, -90, 0]), S, DOWN)
q1 = A0.A.ik(q0 + np.array([1, 0, 0, 0, 0, 0.0]), Gl, DOWN)
q1 = (q1 - q0 + pi) % (2 * pi) - pi + q0
if 'test' in sys.argv:
    print(np.degrees(q0).round(), np.degrees(q1).round(), A0.hit(q0), A0.hit(q1), A0.edge(q0, q1))
    r = np.random.default_rng(0)
    t = time.time()
    p, k = rrtc(A0, q0, q1, r)
    print(None if p is None else (len(p), length(p)), k, A0.n, time.time() - t)
    s = short(A0, p, r)
    print(len(s), length(s), length([q0, q1]))
if do('stat'):
    R = []
    for sd in range(100):
        r = np.random.default_rng(sd)
        n0 = A0.n
        t = time.time()
        p, k = rrtc(A0, q0, q1, r)
        t1 = time.time() - t
        n1 = A0.n - n0
        if p is None:
            R.append(None)
            continue
        L = length(p)
        s = short(A0, p, r)
        R.append((L, length(s), t1 * 1000, time.time() - t, n1, k, len(p), len(s)))
        if sd < 30:
            pickle.dump((p, s), open(f'{ROOT}/B2/intermediate/path{sd}.pkl', 'wb'))
    ok = [x for x in R if x]
    a = np.array(ok)
    print(
        'success',
        len(ok),
        'raw len',
        a[:, 0].min(),
        np.median(a[:, 0]),
        a[:, 0].max(),
        'short',
        a[:, 1].min(),
        np.median(a[:, 1]),
        a[:, 1].max(),
        'ms',
        np.median(a[:, 2]),
        a[:, 2].max(),
        'checks',
        np.median(a[:, 4]),
        a[:, 4].max(),
    )
    J['stat'] = dict(
        raw=a[:, 0].round(2).tolist(),
        short=a[:, 1].round(2).tolist(),
        ms=a[:, 2].round(1).tolist(),
        checks=a[:, 4].tolist(),
        ok=len(ok),
        direct=length([q0, q1]),
    )
    best = int(np.argmin([x[1] if x and i < 30 else 99 for i, x in enumerate(R)]))
    J['best'] = best
    print('best', best)
if do('pad'):
    o = []
    for pad in (0, 0.02, 0.05, 0.08, 0.12):
        W = World(pad)
        ok = 0
        L = []
        T = []
        ck = []
        for sd in range(30):
            r = np.random.default_rng(sd)
            n0 = W.n
            t = time.time()
            p, k = rrtc(W, q0, q1, r, it=1500)
            T.append(time.time() - t)
            ck.append(W.n - n0)
            if p is not None:
                ok += 1
                L.append(length(short(W, p, r, 100)))
        o.append((pad * 100, ok, float(np.median(L)) if L else None, float(np.median(T) * 1000), float(np.median(ck))))
        print(o[-1], 'start hit', W.hit(q0), W.hit(q1), flush=True)
    J['pad'] = o
json.dump(J, open(JP, 'w'), default=float)
