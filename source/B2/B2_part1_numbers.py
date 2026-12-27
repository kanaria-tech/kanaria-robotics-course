import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/B2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

w_ = sys.argv[1:]
sys.argv = [sys.argv[0], '-']
from B2_part1_motion_planning import *

J = json.load(open(JP))
VM, AM_ = np.radians(180), np.radians(450)
W = World(0.05)
W.hit(q1)
print(
    'goal contacts at 5 cm:',
    [
        (W.m.geom(int(a)).name, W.m.body(W.m.geom_bodyid[a]).name, W.m.body(W.m.geom_bodyid[b]).name, round(float(x), 3))
        for (a, b), x in zip(W.d.contact.geom[: W.d.ncon], W.d.contact.dist)
        if 0 in (W.m.geom_bodyid[a], W.m.geom_bodyid[b])
    ],
)


def stops(p):  # stop at every corner
    T = 0
    for a, b in zip(p, p[1:]):
        D = np.abs(b - a).max()
        T += 2 * math.sqrt(D / AM_) if D < VM**2 / AM_ else D / VM + VM / AM_
    return T


def topp(Q):
    Q = np.array(Q)
    ds = np.linalg.norm(np.diff(Q, axis=0), axis=1)
    s = np.r_[0, np.cumsum(ds)]
    n = 1200
    S = np.linspace(0, s[-1], n)
    X = np.column_stack([np.interp(S, s, Q[:, j]) for j in range(6)])
    k = np.hanning(41)
    k /= k.sum()
    X = np.column_stack([np.convolve(np.r_[[X[0, j]] * 20, X[:, j], [X[-1, j]] * 20], k, 'valid') for j in range(6)])
    h = S[1]
    d1 = np.gradient(X, h, axis=0)
    d2 = np.gradient(d1, h, axis=0)
    vm = np.min(np.minimum(VM / np.maximum(np.abs(d1), 1e-6), np.sqrt(0.6 * AM_ / np.maximum(np.abs(d2), 1e-6))), axis=1)
    v = vm.copy()
    v[0] = v[-1] = 0
    am = 0.6 * AM_ / np.max(np.abs(d1) + 1e-9, axis=1)
    for i in range(1, n):
        v[i] = min(v[i], math.sqrt(v[i - 1] ** 2 + 2 * am[i - 1] * h))
    for i in range(n - 2, -1, -1):
        v[i] = min(v[i], math.sqrt(v[i + 1] ** 2 + 2 * am[i + 1] * h))
    t = np.r_[0, np.cumsum(2 * h / np.maximum(v[1:] + v[:-1], 1e-4))]
    return t, v[:, None] * d1, X


o = []
for i in range(30):
    p, s = pickle.load(open(f'{ROOT}/B2/intermediate/path{i}.pkl', 'rb'))
    o.append((stops(p), stops(s), topp(dens(s, 0.02))[0][-1], len(p), len(s)))
o = np.array(o)
print('median s raw/short/smoothed', np.median(o, axis=0))
J['times'] = np.median(o, axis=0).round(2).tolist()
p, s = pickle.load(open(f"{ROOT}/B2/intermediate/path{J['best']}.pkl", 'rb'))
t, v, X = topp(dens(s, 0.02))
T = np.arange(0, t[-1], 0.02)
J['speed'] = dict(t=T.round(3).tolist(), q=[np.degrees(np.interp(T, t, v[:, j])).round(1).tolist() for j in range(6)])
print('best time', t[-1], 'max speed', np.degrees(np.abs(v)).max())
# straight line past the base: joint speeds explode close to the singularity
A = A0.A
X0 = 0.15
a = np.array([X0, -0.50, 0.30])
b = np.array([X0, 0.50, 0.30])
r = np.random.default_rng(0)
q = None
while q is None:
    g0 = np.radians([r.uniform(60, 260), r.uniform(-140, -60), r.uniform(60, 140), r.uniform(-150, -60), -90, 0])
    q = A.ik(g0, a, DOWN)
    if q is not None:
        c = q.copy()
        ok = True
        for k in range(101):
            c = A.ik(c, a + (b - a) * k / 100, DOWN)
            if c is None or abs(c - q).max() > 6:
                ok = False
                break
        if not ok:
            q = None
n = 200
Q = []
for k in range(n + 1):
    q = A.ik(q, a + (b - a) * k / n, DOWN)
    Q.append(q.copy())
Q = np.array(Q)
sp = 0.25
tt = np.arange(n + 1) * (np.linalg.norm(b - a) / n) / sp
dq = np.degrees(np.gradient(Q, tt, axis=0))
print('LIN max joint speed deg/s', np.abs(dq).max(axis=0).round())
q_a, q_b = Q[0], Q[-1]
PT = []
Tq = tt[-1]
dp = np.degrees((q_b - q_a)[None] * np.gradient(np.array([quintic(x / Tq) for x in tt]), tt)[:, None])
hp = np.array([A.fk(q_a + (q_b - q_a) * quintic(x / Tq))[0] for x in tt])
print('PTP max', np.abs(dp).max(axis=0).round(), 'max deviation from the line cm', 100 * np.abs(hp[:, 0] - a[0]).max())
J['lin'] = dict(
    t=tt.round(3).tolist(),
    lin=np.abs(dq).max(axis=1).round(1).tolist(),
    ptp=np.abs(dp).max(axis=1).round(1).tolist(),
    x=hp[:, 0].round(4).tolist(),
    y=hp[:, 1].round(4).tolist(),
)
# shoulder torque of the UR5e against distance
sp_ = ursp(False)
w3 = [b for b in sp_.bodies if b.name == 'wrist_3_link'][0]
lb = w3.add_body(name='load', pos=(0, 0.16, 0))
e = g(lb, SP, [0.03, 0, 0], (0, 0, 0))
R = {}
for M in (0, 2.5, 5):
    e.mass = max(M, 1e-4)
    m = sp_.compile()
    d = mujoco.MjData(m)
    o = []
    B = Arm(ursp(False), 0.0)
    q = np.radians([180, -120, 140, -110, -90, 0])
    for r_ in np.arange(0.30, 0.80, 0.02):
        q2 = B.ik(q, np.array([r_, -0.13, 0.30]), DOWN)
        if q2 is None:
            break
        q = q2
        d.qpos[:6] = q
        mujoco.mj_forward(m, d)
        o.append((round(float(r_), 2), abs(float(d.qfrc_bias[1]))))
    R[M] = o
    print(M, o[0], o[-1], len(o))
J['torque'] = {str(k): v for k, v in R.items()}
json.dump(J, open(JP, 'w'), default=float)
