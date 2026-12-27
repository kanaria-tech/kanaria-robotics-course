"""Numbers of deck D1_2 and of its chapter that do not come from Webots. Writes D1_part2_measured.json.
../.venv/bin/python D1/D1_part2_numbers.py [part ...]    without a part: all of them, about 40 minutes
parts: cone cake can outline robust cup twist picks light learn seen rc shake reach
The Webots exercise is measured by D1_part2_webots_measurements.py, the Go deeper items by D1_part2_numbers_deeper.py."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1', ROOT + '/webots_exercises/D1_2_hold_it/controllers/hold']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, time
import numpy as np
import tools as TT

RESULT = ROOT + '/D1/D1_part2_measured.json'
PARTS = sys.argv[1:] or 'cone cake can outline robust cup twist picks light learn seen rc shake reach'.split()
do = lambda n: n in PARTS
G = 9.81
deg, rad = math.degrees, math.radians
MID = lambda g: -g.angle - g.arm
ROOM = lambda g: -g.angle - g.arm + 2 * min(g.room, 20)


def keep(name, value):
    import fcntl

    with open(RESULT + '.lock', 'w') as L:
        fcntl.flock(L, fcntl.LOCK_EX)
        J = json.load(open(RESULT)) if os.path.exists(RESULT) else {}
        J[name] = value
        json.dump(J, open(RESULT, 'w'), indent=1, default=float)
    os.remove(RESULT + '.lock') if os.path.exists(RESULT + '.lock') else None
    print(name, json.dumps(value, default=float)[:1500], flush=True)


# ---- D1.2: friction cone
if do('cone'):
    A = {str(m): deg(math.atan(m)) for m in (0.1, 0.2, 0.3, 0.35, 0.4, 0.5, 0.7)}
    F = 20.0  # newtons, one finger
    keep('cone', dict(angle=A, push={str(a): dict(into=F * math.cos(rad(a)), along=F * math.sin(rad(a)), friction=0.5 * F * math.cos(rad(a))) for a in (10, 20, 30, 40)}))

# ---- the slice of cake: half of the angle at the tip, and what is left of the friction to carry the weight
if do('cake'):
    o = TT.THINGS[4][3]
    half = deg(math.atan2(39, 120))
    res = dict(tip=2 * half, half=half, friction_needed=math.tan(rad(half)), weight=TT.THINGS[4][2] * G)
    for mu in (0.3, 0.35, 0.5):
        for f in (15, 60):
            n, t = f * math.cos(rad(half)), f * math.sin(rad(half))
            res[f'mu{mu}_F{f}'] = dict(into=n, along=t, limit=mu * n, left_for_weight=2 * math.sqrt(max(0, (mu * n) ** 2 - t**2)))
    best = {}
    for s in range(40):  # the smallest angle that random candidates find
        c = TT.candidates(o, (0, 0), 400, s)
        best[s] = min(g.angle for g in c)
    res['smallest_angle_of_400'] = [min(best.values()), max(best.values())]
    # the grasp that the mark -angle - arm chooses in the exercise: both fingers
    g = max(TT.candidates(o, (0, 0), 400, 4), key=MID)
    u = np.array([math.cos(g.turn), math.sin(g.turn)])
    ang = []
    for p, sg in ((g.a, 1), (g.b, -1)):
        d = [(abs((q[0] - r[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - r[1])) / math.hypot(q[0] - r[0], q[1] - r[1]), r, q) for r, q in zip(o, o[1:] + o[:1])]
        _, r, q = min(d, key=lambda k: k[0])
        n = np.array([-(q[1] - r[1]), q[0] - r[0]])
        n = n / np.linalg.norm(n)
        ang.append(deg(math.acos(min(1, abs(n @ u)))))
    res['chosen'] = ang
    keep('cake', res)

# ---- the can of the breakfast table: 66 mm x 120 mm, full (0.33 l and the metal)
if do('can'):
    m, mu = 0.35, 0.5
    keep('can', dict(mass=m, weight=m * G, still=m * G / (2 * mu), lift=m * (G + 5) / (2 * mu), wet=m * (G + 5) / (2 * 0.2), cup=0.3 * (G + 5) / (2 * mu)))


# ---- how much of an outline works?
def smooth_outline(n=1440):
    t = np.linspace(0, 2 * math.pi, n, endpoint=False)
    r = 150 + 46 * np.cos(2 * t) + 26 * np.cos(3 * t + 0.6) + 12 * np.cos(5 * t)
    return np.stack([r * np.cos(t) * 1.25, r * np.sin(t) * 0.92], 1)


def inward(Q):
    d = np.roll(Q, -1, 0) - np.roll(Q, 1, 0)
    n = np.stack([-d[:, 1], d[:, 0]], 1)
    return n / np.linalg.norm(n, axis=1)[:, None]


if do('outline'):
    Q = smooth_outline()
    N = inward(Q)
    res = {}
    for mu in (0.2, 0.3, 0.5, 0.7):
        al = math.atan(mu)
        d = Q[None] - Q[:, None]
        L = np.linalg.norm(d, axis=2) + 1e-9
        u = d / L[..., None]
        c1 = np.einsum('ijk,ik->ij', u, N)
        c2 = -np.einsum('ijk,jk->ij', u, N)
        ok = (c1 > math.cos(al)) & (c2 > math.cos(al)) & (L > 5)
        # pressing exactly straight: the partner lies on the inward normal of the first point
        j = np.where(L > 5, c1, -2).argmax(1)
        straight = c2[np.arange(len(Q)), j] > math.cos(al)
        res[str(mu)] = dict(straight=float(straight.mean()), any_partner=float(ok.any(1).mean()), pairs=float(ok.sum() / (len(Q) * (len(Q) - 1))))
    keep('outline', res)


# ---- robust: the hand arrives beside the planned place. 60 other sets of random grasps
from D1_part2_robust import P_side as works

if do('robust'):
    E = np.arange(-36, 36.01, 1.0)
    S = list(range(0, 13))
    w = {s: (np.exp(-0.5 * (E / s) ** 2) if s else (E == 0).astype(float)) for s in S}
    w = {s: v / v.sum() for s, v in w.items()}
    R = {k: [] for k in ('mid', 'room')}
    T = {k: [] for k in ('mid', 'room')}
    for seed in range(60):
        for nm, f in (('mid', MID), ('room', ROOM)):
            P = []
            for i, t in enumerate(TT.THINGS):
                g = max(TT.candidates(t[3], t[4], 400, 1000 * seed + i), key=f)
                P.append([works(g, t[3], e) for e in E])
            P = np.array(P, float)
            R[nm].append([float((P @ w[s]).mean()) for s in S])
            T[nm].append([float(v) for v in P @ w[7]])
    out = {'errors': S}
    for nm in R:
        a = np.array(R[nm])
        out[nm] = dict(mean=a.mean(0).tolist(), low=np.percentile(a, 10, axis=0).tolist(), high=np.percentile(a, 90, axis=0).tolist(), by_thing_at_7=np.array(T[nm]).mean(0).tolist())
    keep('robust', out)


# ---- the cup of part 1: which places survive an error of 7 mm?
def cup_solid(p):
    """is the point (metres) inside the material of the cup?"""
    x, y, z = p[..., 0], p[..., 1], p[..., 2]
    r = np.hypot(x, y)
    wall = (z >= 0) & (z <= 0.09) & (r <= 0.030 + 0.010 * z / 0.09)
    hollow = (z >= 0.006) & (r < 0.027 + 0.009 * (z - 0.006) / 0.084)
    ring = (np.hypot(np.hypot(x - 0.052, z - 0.047) - 0.024, y) <= 0.005) & (r > 0.030 + 0.010 * z / 0.09)
    return (wall & ~hollow) | ring


def cup_model():
    from scene3d import cup_mesh

    M = cup_mesh()
    # the handle is a complete ring: take away the part that sticks through the wall into the cup
    V, n_ring = M.vertices, 40 * 16 * 2
    inside = np.hypot(V[:, 0], V[:, 1]) < 0.030 + 0.010 * V[:, 2] / 0.09 - 1e-6
    away = (np.arange(len(M.faces)) >= len(M.faces) - n_ring) & inside[M.faces].all(1)
    M.update_faces(~away)
    return M


def cup_test(shots=200, n=2500, seed=0, sizes=(0, 3.5, 7, 10.5)):
    import trimesh

    r = np.random.default_rng(seed)
    M = cup_model()
    P, fi = trimesh.sample.sample_surface(M, n, seed=seed)
    Nn = M.face_normals[fi]
    T = M.triangles
    A, E1, E2 = T[:, 0], T[:, 1] - T[:, 0], T[:, 2] - T[:, 0]

    def shoot(o, d):  # all distances along rays o + t d, inf where nothing is hit
        h = np.cross(d, E2)
        a = np.einsum('ij,ij->i', E1, h)
        f = np.where(np.abs(a) > 1e-12, 1 / np.where(np.abs(a) > 1e-12, a, 1), 0)
        s = o - A
        u = f * np.einsum('ij,ij->i', s, h)
        q = np.cross(s, E1)
        v = f * (q @ d)
        t = f * np.einsum('ij,ij->i', E2, q)
        ok = (np.abs(a) > 1e-12) & (u >= 0) & (v >= 0) & (u + v <= 1)
        return np.where(ok, t, np.inf)

    # The hand is tested while it is open: two fingers and a palm behind them must find free space.
    # one finger: 22 mm wide, 9 mm thick, 55 mm long, tip 10 mm beyond the point of contact. Local axes: closing, side, approach
    fx, fy, fz = np.meshgrid(np.linspace(0, 0.009, 4), np.linspace(-0.011, 0.011, 9), np.linspace(-0.045, 0.010, 20), indexing='ij')
    box = np.stack([fx.ravel(), fy.ravel(), fz.ravel()], 1)
    HALF = 0.0425
    palm = np.stack([q.ravel() for q in np.meshgrid(np.linspace(-0.052, 0.052, 36), np.linspace(-0.011, 0.011, 9), np.linspace(-0.075, -0.045, 11), indexing='ij')], 1)
    hand = np.concatenate([box * [1, 1, 1] + [HALF, 0, 0], box * [-1, 1, 1] - [HALF, 0, 0], palm])

    def free(C, R):
        q = C + hand @ R.T
        return not (cup_solid(q).any() or (q[:, 2] < 0.001).any())

    cosmu = math.cos(math.atan(0.5))

    def closes(C, d):
        # Only the line between the middles of the two pads is tested: the first surface that it meets from each side must be inside
        # the cone. The width of the pads, a cup that moves while the fingers close, and its weight are not in this test.
        t1, t2 = shoot(C - HALF * d, d), shoot(C + HALF * d, -d)
        t1, t2 = np.where(t1 > 0, t1, np.inf), np.where(t2 > 0, t2, np.inf)
        k1, k2 = t1.argmin(), t2.argmin()
        if not np.isfinite(t1[k1]) or not np.isfinite(t2[k2]) or t1[k1] + t2[k2] >= 2 * HALF:
            return False
        return abs(M.face_normals[k1] @ d) > cosmu and abs(M.face_normals[k2] @ d) > cosmu

    out = []
    for p, nn in zip(P, Nn):
        d = -nn + r.normal(size=3) * 0.12
        d /= np.linalg.norm(d)
        t = shoot(p + d * 1e-5, d)
        t = np.sort(t[(t > 3e-3) & np.isfinite(t)])
        if not len(t):
            continue
        # contact with the second finger: through the wall (rim), through the ring (handle) or across the whole cup
        for w in {round(float(t[0]), 4), round(float(t[-1]), 4)}:
            if w > 2 * HALF - 0.001:
                continue
            c = p + d * w / 2
            z = r.normal(size=3)
            z[2] = -abs(z[2]) - 0.3
            z -= (z @ d) * d
            z /= np.linalg.norm(z)
            if z[2] > 0.1:
                continue
            R = np.stack([d, np.cross(z, d), z], 1)
            # both surfaces must be inside the cone, the open hand must find room, and the line must meet these two surfaces first
            b = p + d * w
            k = np.abs(shoot(p + d * 1e-5, d) - w).argmin()
            if -nn @ d < cosmu or abs(M.face_normals[k] @ d) < cosmu or not free(c, R) or not closes(c, d):
                continue
            q = (p + b) / 2
            on_ring = lambda v: np.hypot(np.hypot(v[0] - 0.052, v[2] - 0.047) - 0.024, v[1]) < 0.0056
            # rim: across the wall, in the upper third of the cup. Deeper inside it is only counted
            kind = 'handle' if on_ring(p) and on_ring(b) else ('body' if w > 0.050 else 'other' if w > 0.012 else 'rim' if q[2] > 0.060 else 'wall lower down')
            out.append((kind, q, d, z, w))
            break
    res = {}
    rows = []
    for kind, c, d, z, w in out:
        R = np.stack([d, np.cross(z, d), z], 1)
        L = []
        for s in sizes:
            if not s:
                L.append(1.0)
                continue
            e = r.normal(size=(shots, 2)) * s / math.sqrt(2) / 1000  # s is the typical length of the whole error, so s / sqrt(2) in x and in y
            L.append(np.mean([free(c + np.r_[v, 0], R) and closes(c + np.r_[v, 0], d) for v in e]))
        rows.append((kind, *c, *d, *z, w, *L))
    for k in ('body', 'rim', 'handle', 'wall lower down'):
        a = np.array([q[-len(sizes) :] for q in rows if q[0] == k])
        if len(a):
            res[k] = dict(number=len(a), mean=a.mean(0).tolist(), low=np.percentile(a, 10, axis=0).tolist(), high=np.percentile(a, 90, axis=0).tolist(), best_tenth=np.sort(a, 0)[-max(1, len(a) // 10) :].mean(0).tolist())
    return res, rows


def cup_first_touch(rows, shots=200, size=7):
    """The same grasps with a stricter rule: two stiff, flat pads of 22 x 55 mm close, the cup does not move, and the first point that
    each pad touches must be inside the cone. The surface of the cup is replaced by 60,000 points."""
    import trimesh

    r, M = np.random.default_rng(5), cup_model()
    Q, f = trimesh.sample.sample_surface(M, 60000, seed=1)
    N, cosmu, res = M.face_normals[f], math.cos(math.atan(0.5)), {}
    k = ~((np.hypot(np.hypot(Q[:, 0] - 0.052, Q[:, 2] - 0.047) - 0.024, Q[:, 1]) < 0.0049) & (np.hypot(Q[:, 0], Q[:, 1]) < 0.0301 + 0.010 * Q[:, 2] / 0.09))  # wall behind the handle
    Q, N = Q[k], N[k]
    for q in rows:
        C, d, z, w = np.array(q[1:4]), np.array(q[4:7]), np.array(q[7:10]), q[10]
        R = np.stack([d, np.cross(z, d), z], 1)
        L, nx = (Q - C) @ R, (N @ R)[:, 0]  # seen from the hand: closing, side, approach

        def touch(v):
            x, y, a = (L - np.r_[v, 0] @ R).T
            m = (abs(y) <= 0.011) & (a >= -0.045) & (a <= 0.010)
            palm = (abs(x) <= 0.052) & (abs(y) <= 0.011) & (a >= -0.075) & (a < -0.045)
            if (m & (abs(x) >= 0.0425) & (abs(x) <= 0.0515)).any() or palm.any() or (m & (abs(x) < 0.0425)).sum() == 0:
                return False, 0  # an open finger or the palm hits the cup, or nothing is between the fingers
            m &= abs(x) < 0.0425
            x, n = x[m], nx[m]
            good = min(n[x > x.max() - 0.0004].max(), (-n[x < x.min() + 0.0004]).max()) > cosmu
            return good, max(x.max(), -x.min()) - w / 2

        good, early = touch(np.zeros(2))
        e = r.normal(size=(shots, 2)) * size / math.sqrt(2) / 1000
        res.setdefault(q[0], []).append((good, 1000 * early, np.mean([touch(v)[0] for v in e]) if good else 0))
    a = {k: np.array(v, float) for k, v in res.items()}
    return {k: dict(number=len(v), work_without_error=int(v[:, 0].sum()), survive=float(v[v[:, 0] > 0, 2].mean()), pad_too_early_mm=float(np.median(v[:, 1])), more_than_2_mm=int((v[:, 1] > 2).sum())) for k, v in a.items()}


if do('cup'):
    t0 = time.time()
    res, rows = cup_test()
    res['first_touch'] = cup_first_touch([q for q in rows if q[0] in ('body', 'rim', 'handle')])
    res['sizes'] = [0, 3.5, 7, 10.5]
    json.dump(rows, open(start.TMP + '/cup_grasps.json', 'w') if hasattr(start, 'TMP') else open('/tmp/robotics/D1/cup_grasps.json', 'w'), default=float)
    keep('cup', res)
    print('seconds', round(time.time() - t0))

# ---- the hammer: twist about the line between the fingers, and what two pads can hold
if do('twist'):
    m = 0.70
    x, y = np.meshgrid((np.arange(400) + 0.5) / 400 * 12 - 6, (np.arange(1000) + 0.5) / 1000 * 30 - 15)
    mean_r = float(np.hypot(x, y).mean())  # mm, pad 12 x 30 mm, uniform pressure
    hold = {str(f): 2 * 0.5 * f * mean_r / 1000 for f in (15, 30, 60, 80)}
    corner = math.hypot(6, 15)
    keep(
        'twist',
        dict(
            weight=m * G,
            far=m * G * 0.102,
            near=m * G * 0.013,
            mean_radius_mm=mean_r,
            hold=hold,
            hold_if_pressure_sits_in_the_corners={str(f): 2 * 0.5 * f * corner / 1000 for f in (15, 30, 60)},
            force_needed_far=m * G * 0.102 / (2 * 0.5 * mean_r / 1000),
        ),
    )

# ---- D1.3: drops, second tries, intervals
if do('picks'):
    p = 0.933
    lose = 1 - p

    def wilson(k, n, z=1.959964):
        q = k / n
        c = (q + z * z / (2 * n)) / (1 + z * z / n)
        h = z * math.sqrt(q * (1 - q) / n + z * z / (4 * n * n)) / (1 + z * z / n)
        return c - h, c + h

    keep(
        'picks',
        dict(
            failed_per_900=900 * lose,
            two_tries=1 - lose**2,
            left_of_900_after_two=900 * lose**2,
            wilson={f'{k}/{n}': wilson(k, n) for k, n in ((14, 15), (28, 30), (56, 60), (93, 100), (187, 200), (280, 300), (560, 600), (933, 1000), (48, 50), (43, 50))},
        ),
    )

# ---- D1.7: light at a wall of glass
if do('light'):
    n = 1.5
    one = ((n - 1) / (n + 1)) ** 2
    keep('light', dict(one_surface=one, one_wall=2 * one / (1 + one), two_walls=4 * one / (1 + 3 * one), water_glass=((1.5 - 1.33) / (1.5 + 1.33)) ** 2))


# ---- a small network that gives marks: D1_part2_numbers_net.py
from D1_part2_numbers_net import choose, dataset, feats, fitnet, label, new_things, out

if do('learn'):
    Xa, Ya = dataset(40000, 1)
    XN, YN, empty = new_things(300, 9)
    np.savez('/tmp/robotics/D1/learn_data.npz', Xa=Xa, Ya=Ya, XN=XN, YN=YN)
    res = dict(random_choice=float(YN.mean()), good_share_of_training=float(Ya.mean()), things=len(XN), things_without_a_good_grasp=empty, runs=10)
    six = []
    for i, t in enumerate(TT.THINGS):
        C = TT.candidates(t[3], t[4], 400, i)
        six.append((np.array([feats(t[3], g) for g in C]), np.array([label(g, [] if t[0] == 'puck' else t[3]) for g in C])))
    for n in (30, 100, 300, 1000, 3000, 10000, 40000):
        a, c6 = [], []
        for s in range(10):
            i = np.random.default_rng(s).permutation(len(Xa))[:n]
            net = fitnet(Xa[i], Ya[i], s)
            a.append(choose(net, XN, YN))
            c6.append(int(sum(y[out(net, x).argmax()] for x, y in six)))
        res[str(n)] = dict(mean=float(np.mean(a)), low=min(a), high=max(a), six=c6)
        print(n, np.round(a, 3), c6, flush=True)
    keep('learn', res)

if do('seen'):
    # trained on round things only, on things with straight sides only, on both: tested on both kinds
    kinds = dict(round=(1,), straight=(0, 2), both=(0, 1, 2))
    test = {k: new_things(200, 50, v)[:2] for k, v in kinds.items() if k != 'both'}
    res = {'random_choice': {k: float(v[1].mean()) for k, v in test.items()}}
    for k, v in kinds.items():
        X, Y = dataset(10000, 7, v)
        a = {t: [] for t in test}
        for s in range(5):
            net = fitnet(X, Y, s)
            for t, q in test.items():
                a[t].append(choose(net, *q))
        res[k] = {t: dict(mean=float(np.mean(q)), low=min(q), high=max(q)) for t, q in a.items()}
        print(k, res[k], flush=True)
    keep('seen', res)

# ---- render and compare with 100 random views instead of one
if do('rc'):
    from D1_shared_table_scene import *

    S = 100
    sp = mujoco.MjSpec()
    b = sp.worldbody
    cupm(sp, 'cupr')
    c0 = b.add_body(name='cup', pos=(0, 0, 0.0001))
    g(c0, meshname='cupr', rgba=(0.86, 0.20, 0.16, 1))
    sp.visual.map.znear = 0.02
    R = Robot(spec=sp, w=S, h=S, ss=1, fovy=20, amb=0.42)
    R.view([0, 0, 0], 0.55, 90, 0)
    ctr = np.array([0.008, 0, 0.045])

    def ren(Rm, t):
        setb(R, 'cup', np.array(t) - Rm @ ctr, Rm)
        mujoco.mj_kinematics(R.m, R.d)
        q = R.r
        q.update_scene(R.d, R.cam, R.opt)
        return q.render().copy()

    R.r.enable_depth_rendering()

    def qz(z):
        z = np.array(z, float) / np.linalg.norm(z)
        x = np.cross([0, 0, 1.0] if abs(z[2]) < 0.9 else [0, 1.0, 0], z)
        x /= np.linalg.norm(x)
        return np.stack([x, np.cross(z, x), z], 1)

    ph = (1 + 5**0.5) / 2
    V = []
    for i in range(42):
        zz = 1 - 2 * (i + 0.5) / 42
        f = 2 * pi * i / ph
        rr = (1 - zz * zz) ** 0.5
        V.append([rr * c_(f), rr * s_(f), zz])
    st = [(qz(v) @ rz(2 * pi * k / 12)).T for v in V for k in range(12)]
    Z = [ren(Rm, np.zeros(3)) for Rm in st]
    angle = lambda A, B: float(np.degrees(np.linalg.norm(Rot.from_matrix(A @ B.T).as_rotvec())))
    ring = []  # points of the handle, to see whether it is hidden
    for a in np.linspace(0, 2 * pi, 40, endpoint=False):
        ring.append([0.052 + 0.024 * c_(a), 0, 0.047 + 0.024 * s_(a)])
    ring = np.array([q for q in ring if q[0] > 0.050])
    res = []
    r = np.random.default_rng(4)
    for case in range(100):
        Rt = Rot.random(random_state=int(r.integers(1 << 30))).as_matrix()
        tt = r.normal(size=3) * 0.004
        Z0 = ren(Rt, tt)
        w = tt + (ring - ctr) @ Rt.T  # the middle of the handle ring, seen by the camera at y = -0.55 m
        dist = w[:, 1] + 0.55
        ix = np.clip(np.round(S / 2 - 0.5 + S / 2 / np.tan(np.radians(10)) * np.stack([-w[:, 2] / dist, w[:, 0] / dist])).astype(int), 0, S - 1)
        seen = float((Z0[ix[0], ix[1]] > dist - 0.009).mean())  # share of the handle that is not behind the cup
        Z0 = np.where(Z0 < 1, Z0 + r.normal(size=Z0.shape) * 0.0008, 5)
        M0 = Z0 < 1

        def diff(z):
            m = z < 1
            both = m & M0
            e = np.full(z.shape, 0.03)
            e[both] = np.minimum(np.abs(z - Z0)[both], 0.03)
            return 1000 * float(e[m | M0].mean())

        e0 = [diff(z) for z in Z]
        o = np.argsort(e0)
        kp = []
        for i in o:
            if all(angle(st[i], st[j]) > 25 for j in kp):
                kp.append(i)
            if len(kp) == 12:
                break
        H = [[st[i], np.zeros(3), e0[i], 0.35] for i in kp]
        for h in H:
            for _ in range(260):
                dR = Rot.from_rotvec(r.normal(size=3) * h[3]).as_matrix()
                t = h[1] + r.normal(size=3) * (0.004 * h[3] / 0.35 + 0.0004)
                e = diff(ren(dR @ h[0], t))
                if e < h[2]:
                    h[0], h[1], h[2] = dR @ h[0], t, e
                    h[3] = min(0.5, h[3] * 1.25)
                else:
                    h[3] = max(0.012, h[3] * 0.93)
        H.sort(key=lambda h: h[2])
        one = min(e0)
        first = [h for h in H if h[2] == min(q[2] for q in H)][0]
        res.append(dict(best=first[2], angle=angle(first[0], Rt), shift=1000 * float(np.linalg.norm(first[1] - tt)), start_angle=angle(st[o[0]], Rt), any=min(angle(h[0], Rt) for h in H), start=one, seen=seen))
        if case % 10 == 9:
            a = np.array([q['angle'] for q in res])
            print(case + 1, 'right within 5 degrees', (a < 5).sum(), flush=True)
    a = np.array([q['angle'] for q in res])
    keep(
        'rc',
        dict(
            cases=len(res),
            within5=int((a < 5).sum()),
            within10=int((a < 10).sum()),
            best_start_within5=int(sum(q['start_angle'] < 5 for q in res)),
            one_of_twelve_within5=int(sum(q['any'] < 5 for q in res)),
            median_angle_of_right=float(np.median(a[a < 5])),
            median_shift_of_right=float(np.median([q['shift'] for q in res if q['angle'] < 5])),
            error_mm_right=float(np.median([q['best'] for q in res if q['angle'] < 5])),
            error_mm_wrong=float(np.median([q['best'] for q in res if q['angle'] >= 5])) if (a >= 5).any() else None,
            all=[[round(q['angle'], 1), round(q['best'], 2), round(q['start_angle'], 1), round(q['any'], 1), round(q['seen'], 2)] for q in res],
        ),
    )
    R.r.close()


# ---- does the formula agree with a test in which the hand shakes the thing? 400 random grasps on the bottle, model in D1_part2_shake.py
if do('shake'):
    import itertools
    from multiprocessing import get_context

    import D1_part2_shake as S

    rows, blocked, source = [], 0, S.random_grasps()
    with get_context('fork').Pool(2) as pool:
        while len(rows) < 400:
            part = list(itertools.islice(source, 60))
            for par, r in zip(part, pool.map(S.one, part)):
                if len(rows) == 400:
                    break
                if r is None:  # the open hand already touches the bottle
                    blocked += 1
                    continue
                rows.append((*par, *S.by_line(par), r))
    ang, arm = np.array([q[3] for q in rows]), np.array([q[4] for q in rows])
    held = np.array([q[5]['held'] for q in rows])
    first = np.array([90 if q[5]['first'] is None else q[5]['first'] for q in rows])
    shift, turn_ = np.array([q[5]['closing_moved'] for q in rows]), np.array([q[5]['closing_turned'] for q in rows])
    res = dict(number=len(rows), blocked=blocked, cone=S.CONE, held=int(held.sum()), push=S.PUSH, friction=S.MU)
    for nm, good in (('cone', ang < S.CONE), ('cone_and_arm25', (ang < S.CONE) & (arm < 25)), ('first_touch', first < S.CONE)):
        res[nm] = dict(good_held=int((good & held).sum()), good_lost=int((good & ~held).sum()), bad_held=int((~good & held).sum()), bad_lost=int((~good & ~held).sum()))
    o = (ang >= S.CONE) & held
    res['outside_held'] = dict(number=int(o.sum()), first_touch_inside=int((o & (first < S.CONE)).sum()), moved_mm=float(np.median(shift[o])), turned=float(np.median(turn_[o])), turned_more_than_5=int((o & (turn_ > 5)).sum()), moved_or_turned=int((o & ((turn_ > 5) | (shift > 5))).sum()))
    i = (ang < S.CONE) & ~held
    res['inside_lost_arm'] = sorted(float(v) for v in arm[i])
    res['inside_lost_moved'] = [round(q[5]['moved']) for q, w in zip(rows, i) if w]
    res['by_angle'] = [[lo, int(((ang >= lo) & (ang < lo + 10)).sum()), int(((ang >= lo) & (ang < lo + 10) & held).sum())] for lo in range(0, 80, 10)]
    f = np.array([q[5]['closed_with'] for q in rows])  # when gravity comes on, by the clock
    two = f.min(1) > 0
    res['when_gravity_starts'] = dict(both_pads_touch=int(two.sum()), smallest_push=float(f[two].min()), largest_push=float(f[two].max()), fastest_finger_mm_s=max(q[5]['finger_speed'] for q, k in zip(rows, two) if k), held_of_the_others=int(held[~two].sum()))
    json.dump(rows, open('/tmp/robotics/D1/shake_rows.json', 'w'), default=float)
    keep('shake', res)

# ---- heaps: which share of the things can two fingers reach from above? 40 heaps for each number
if do('reach'):
    from multiprocessing import get_context
    from D1_part2_heaps import heap

    res = {}
    with get_context('fork').Pool(6) as p:
        for n in (1, 3, 6, 9, 12, 16, 20, 25):
            z = np.array(p.map(heap, [(n, 1000 * n + s) for s in range(40)]))
            free, top = z[:, 0], z[:, 1]
            res[str(n)] = dict(mean=float((free / n).mean()), low=float(np.percentile(free / n, 10)), high=float(np.percentile(free / n, 90)), none=int((free == 0).sum()), one_more=float(free.mean()))
            print(n, res[str(n)], flush=True)
    keep('reach', dict(heaps=40, by_number=res))
