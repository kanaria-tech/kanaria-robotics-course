"""Numbers of the Go deeper items D1.G11 to D1.G20. Writes D1_part2_measured_deeper.json.   python D1/D1_part2_numbers_deeper.py [part ...]
parts: closure epsilon pads suction shifts scores coverage picks cable shape"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1', ROOT + '/webots_exercises/D1_2_hold_it/controllers/hold']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math
import numpy as np
import tools as TT
from D1_part2_code_force_closure import closure, wrenches

RESULT = ROOT + '/D1/D1_part2_measured_deeper.json'
PARTS = sys.argv[1:] or 'closure epsilon pads suction shifts scores coverage picks cable shape'.split()
do = lambda n: n in PARTS
G = 9.81
deg, rad = math.degrees, math.radians
MID = lambda g: -g.angle - g.arm
ROOM = lambda g: -g.angle - g.arm + 2 * min(g.room, 20)


def keep(name, value):
    J = json.load(open(RESULT)) if os.path.exists(RESULT) else {}
    J[name] = value
    json.dump(J, open(RESULT, 'w'), indent=1, default=float)
    print(name, json.dumps(value, default=float)[:3000], flush=True)


def radius(W):
    """epsilon: the largest ball around the origin inside the convex hull of the columns. 0 if the origin is outside"""
    from scipy.spatial import ConvexHull, QhullError

    try:
        h = ConvexHull(W.T, qhull_options='QJ')
    except QhullError:
        return 0.0
    return max(0.0, float(-h.equations[:, -1].max()))


# ---- G11: the same number of fingers, two results. Box 100 x 60 mm
if do('closure'):
    B = dict(
        two_opposite=([(0, 30), (0, -30)], [(0, -1), (0, 1)]),
        two_corner=([(50, 0), (0, -30)], [(-1, 0), (0, 1)]),
        two_shifted=([(20, 30), (-20, -30)], [(0, -1), (0, 1)]),
        two_shifted_more=([(-14, 30), (14, -30)], [(0, -1), (0, 1)]),
        three_around=([(-25, 30), (25, 30), (0, -30)], [(0, -1), (0, -1), (0, 1)]),
        three_one_side=([(-30, 30), (0, 30), (30, 30)], [(0, -1)] * 3),
        four_pairs=([(0, 30), (0, -30), (50, 0), (-50, 0)], [(0, -1), (0, 1), (-1, 0), (1, 0)]),
        four_shifted=([(20, 30), (-20, -30), (50, 12), (-50, -12)], [(0, -1), (0, 1), (-1, 0), (1, 0)]),
        four_shifted_other=([(20, 30), (-20, -30), (50, -12), (-50, 12)], [(0, -1), (0, 1), (-1, 0), (1, 0)]),
    )
    keep('closure', {k: {str(mu): bool(closure(wrenches(p, n, mu, 50))) for mu in (0.0, 0.1, 0.5, 0.8)} for k, (p, n) in B.items()})


# ---- G12: epsilon of a grasp with two soft pads, in six dimensions (three forces, three torques)
def soft_pair(g, middle, mu=0.5, twist=0.00424, size=0.05, edges=8, z=0.0, na=None, nb=None):
    """two pads; unit force of each finger into the surface; torques about the heavy middle, divided by 'size' (metres)"""
    W = []
    for p, n in ((g.a, na), (g.b, nb)):
        r = np.array([p[0] - middle[0], p[1] - middle[1], z]) / 1000
        n3 = np.array([n[0], n[1], 0.0])
        t1, t2 = np.array([-n[1], n[0], 0.0]), np.array([0, 0, 1.0])
        for k in range(edges):
            a = 2 * math.pi * k / edges
            f = n3 + mu * (math.cos(a) * t1 + math.sin(a) * t2)
            W.append(np.r_[f, np.cross(r, f) / size])
        for s in (-1, 1):
            W.append(np.r_[n3, (np.cross(r, n3) + s * mu * twist / 0.5 * n3) / size])
    return np.array(W).T


def normals(g, o):
    """inward normals at both points of contact"""
    N = []
    for p in (g.a, g.b):
        d = [(abs((q[0] - r[0]) * (r[1] - p[1]) - (r[0] - p[0]) * (q[1] - r[1])) / math.hypot(q[0] - r[0], q[1] - r[1]), r, q) for r, q in zip(o, o[1:] + o[:1])]
        ins = [k for k in d if min(k[1][0], k[2][0]) - 1e-6 <= p[0] <= max(k[1][0], k[2][0]) + 1e-6 and min(k[1][1], k[2][1]) - 1e-6 <= p[1] <= max(k[1][1], k[2][1]) + 1e-6]
        _, r, q = min(ins or d, key=lambda k: k[0])
        n = np.array([-(q[1] - r[1]), q[0] - r[0]])
        N.append(n / np.linalg.norm(n))
    return N


from D1_part2_robust import P_side, survive

if do('epsilon'):
    res = {}
    for i, t in enumerate(TT.THINGS):
        o, mid = t[3], t[4]
        C = TT.candidates(o, mid, 400, i)
        N = [normals(g, o) for g in C]
        row = {}
        for size in (0.02, 0.05, 0.10):
            e = np.array([radius(soft_pair(g, mid, size=size, na=n[0], nb=n[1])) for g, n in zip(C, N)])
            k = int(e.argmax())
            g = C[k]
            row[f'size{int(1000*size)}'] = dict(epsilon=float(e[k]), angle=g.angle, arm=g.arm, room=g.room, survive7=survive(g, o, 7), index=k)
            if size == 0.05:
                e50 = e
        for nm, f in (('mid', MID), ('room', ROOM)):
            k = int(np.argmax([f(g) for g in C]))
            g = C[k]
            row[nm] = dict(epsilon=float(e50[k]), angle=g.angle, arm=g.arm, room=g.room, survive7=survive(g, o, 7), index=k)
        res[t[0]] = row
        print(t[0], {k: {a: round(b, 3) for a, b in v.items()} for k, v in row.items()}, flush=True)
    m = {k: float(np.mean([res[t][k]['survive7'] for t in res])) for k in ('size20', 'size50', 'size100', 'mid', 'room')}
    keep('epsilon', dict(things=res, mean_survive7=m))

# ---- G13: what a soft pad holds. Uniform pressure, pad 12 x 30 mm; the pad slides about a centre (cx, 0) or turns about its middle
if do('pads'):
    x, y = np.meshgrid((np.arange(120) + 0.5) / 120 * 12 - 6, (np.arange(300) + 0.5) / 300 * 30 - 15)
    tmax = float(np.hypot(x, y).mean())  # mm per newton of friction
    def limit_curve(along):
        """share of the largest force, share of the largest twist, for many centres of rotation. along 1: force along the 30 mm, 0: along the 12 mm"""
        q = []
        for c in np.r_[0, np.geomspace(0.05, 400, 60), 1e6]:
            dx, dy = (x - c, y) if along else (x, y - c)
            L = np.hypot(dx, dy) + 1e-12
            fx, fy = -dy / L, dx / L
            q.append((abs(float((fy if along else fx).mean())), abs(float((x * fy - y * fx).mean())) / tmax))
        return sorted(q)

    curve, short = limit_curve(1), limit_curve(0)
    a, b = np.array(curve), np.array(short)
    ellipse = lambda q: np.sqrt(np.clip(1 - q[:, 0] ** 2, 0, 1))
    ell = ellipse(a)
    miss = ellipse(b) - b[:, 1]  # force along the short side: so much less twist than the ellipse says
    k, m_ = int(miss.argmax()), b[:, 0] < 0.98
    rel = miss[m_] / ellipse(b)[m_]
    load_share = np.hypot(b[:, 0], b[:, 1])  # force and twist grow together until the pad slides: 1 would be the ellipse
    short_side = dict(together=float(1 - load_share.min()), curve=short, largest_gap_share_of_twist=float(miss[k]), at_force=float(b[k, 0]), largest_gap_share_of_ellipse=float(rel.max()), at_force_relative=float(b[m_][int(rel.argmax()), 0]))
    mu, m = 0.5, 0.70

    def load(F, arm):
        f = m * G / 2 / (mu * F)
        t = m * G * arm / 2 / (mu * F * tmax / 1000)
        return f, t, math.hypot(f, t)

    limit = {str(F): 1000 * math.sqrt(1 - (m * G / 2 / (mu * F)) ** 2) * (mu * F * tmax / 1000) / (m * G / 2) for F in (10, 15, 30, 60, 120)}
    keep('pads', dict(mean_radius_mm=tmax, curve=curve, largest_difference_to_ellipse=float(np.abs(a[:, 1] - ell).max()), force_along_short_side=short_side, load={f'{F}N_{arm}mm': load(F, arm / 1000) for F, arm in ((15, 13), (15, 19), (15, 102), (60, 102))}, longest_arm_mm=limit))

# suction cup: ring of radius r presses on the surface; under pressure times area minus pull; edge opens where the line load is zero
if do('suction'):
    dp, r = 0.6e5, 0.02
    F = dp * math.pi * r * r
    out = dict(force=F)
    for m, a in ((1.0, 0.0), (1.0, 5.0), (3.0, 0.0), (3.0, 5.0)):
        T = m * (G + a)
        out[f'{m}kg_{a}'] = dict(pull=T, moment_limit=r * (F - T) / 2, offset_mm=1000 * r * (F - T) / 2 / T)
    # weight along the surface (box held from the side): friction of the ring, mu 0.5
    out['side_mass_limit'] = 0.5 * F / G
    keep('suction', out)

# ---- G14: choose the grasp by many random errors
if do('shifts'):
    res = {k: [] for k in ('mid', 'room', 'n1', 'n3', 'n10', 'n30', 'n100', 'best')}
    for seed in range(20):
        r = np.random.default_rng(seed)
        A = {k: [] for k in res}
        for i, t in enumerate(TT.THINGS):
            C = TT.candidates(t[3], t[4], 400, 1000 * seed + i)
            top = sorted(C, key=MID, reverse=True)[:60]  # good angle and arm first
            true = np.array([survive(g, t[3], 7) for g in top])
            A['mid'].append(true[0])
            A['room'].append(survive(max(C, key=ROOM), t[3], 7))
            A['best'].append(true.max())
            for n in (1, 3, 10, 30, 100):
                e = r.normal(size=n) * 7
                s = np.array([np.mean([P_side(g, t[3], v) for v in e]) for g in top])
                A[f'n{n}'].append(true[int(s.argmax())])
        for k in res:
            res[k].append(float(np.mean(A[k])))
        print(seed, {k: round(v[-1], 3) for k, v in res.items()}, flush=True)
    keep('shifts', {k: dict(mean=float(np.mean(v)), low=float(np.percentile(v, 10)), high=float(np.percentile(v, 90))) for k, v in res.items()})

# ---- G15: scores for poses, on three things of the breakfast table
if do('scores'):
    import trimesh
    from scipy.spatial import cKDTree
    from scene3d import cup_mesh

    can = trimesh.creation.cylinder(radius=0.033, height=0.12, sections=96)
    can.apply_translation([0, 0, 0.06])
    orange = trimesh.creation.icosphere(subdivisions=4, radius=0.036)
    orange.apply_translation([0, 0, 0.036])
    T = {'cup': cup_mesh(), 'can': can, 'orange': orange}
    P = {k: trimesh.sample.sample_surface(m, 4000, seed=0)[0] for k, m in T.items()}

    def rz(a):
        c, s = math.cos(rad(a)), math.sin(rad(a))
        return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1.0]])

    def add(p, R, t):
        return 1000 * float(np.linalg.norm(p @ R.T + t - p, axis=1).mean())

    def adds(p, R, t):
        return 1000 * float(cKDTree(p @ R.T + t).query(p)[0].mean())

    def largest(p, R, t):
        return 1000 * float(np.linalg.norm(p @ R.T + t - p, axis=1).max())

    def mssd(k, p, R, t):  # smallest over the symmetries (turns about z of the can; the orange: all turns, so only the shift of the middle counts)
        if k == 'can':
            return min(largest(p @ rz(a).T, R, t) if 0 else 1000 * float(np.linalg.norm(p @ (R @ rz(a)).T + t - p, axis=1).max()) for a in range(0, 360, 2))
        if k == 'orange':
            c = np.array([0, 0, 0.036])
            return 1000 * float(np.linalg.norm(R @ c + t - c))
        return largest(p, R, t)

    E = {'shift5': (np.eye(3), np.array([0.005, 0, 0])), 'turn10': (rz(10), np.zeros(3)), 'turn90': (rz(90), np.zeros(3)), 'turn180': (rz(180), np.zeros(3))}
    res = {k: {e: dict(add=add(P[k], *v), adds=adds(P[k], *v), largest=largest(P[k], *v), mssd=mssd(k, P[k], *v)) for e, v in E.items()} for k in T}
    from scipy.spatial.distance import pdist

    for k in T:
        res[k]['diameter'] = 1000 * float(pdist(P[k][:1500]).max())
    base = 1000 * float(cKDTree(P['can']).query(trimesh.sample.sample_surface(can, 4000, seed=1)[0])[0].mean())
    res['spacing_of_points'] = base
    keep('scores', res)

# ---- G16: act only if the mark is high. Precision and coverage of the small network of D1.3
if do('coverage'):
    from D1_part2_numbers_net import fitnet, out as score

    q = np.load('/tmp/robotics/D1/learn_data.npz')
    Xa, Ya, XN, YN = q['Xa'], q['Ya'], q['XN'], q['YN']
    res = {}
    for n in (300, 3000, 40000):
        prec, act = [], []
        for s in range(5):
            i = np.random.default_rng(s).permutation(len(Xa))[:n]
            net = fitnet(Xa[i], Ya[i], s)
            z = np.array([score(net, x) for x in XN])
            k = z.argmax(1)
            ok = YN[np.arange(len(k)), k]
            order = np.argsort(-z.max(1))
            prec.append(np.cumsum(ok[order]) / np.arange(1, len(ok) + 1))
            # reliability of the mark: chance 1/(1+exp(-z)) against the measured share, all candidates
        a = np.array(prec)
        res[str(n)] = dict(all=float(a[:, -1].mean()), half=float(a[:, 149].mean()), quarter=float(a[:, 74].mean()), curve=a.mean(0)[9::10].tolist(), low=a.min(0)[9::10].tolist(), high=a.max(0)[9::10].tolist())
        p = 1 / (1 + np.exp(-z.ravel()))
        y = YN.ravel()
        res[str(n)]['bins'] = [[float(p[(p >= lo) & (p < lo + 0.2)].mean()), float(y[(p >= lo) & (p < lo + 0.2)].mean()), int(((p >= lo) & (p < lo + 0.2)).sum())] for lo in (0, 0.2, 0.4, 0.6, 0.8)]
    keep('coverage', res)

# ---- G17: second tries. Two worlds with the same 93.3%
if do('picks'):
    p = 0.933
    cyc = 4.0
    hard = {}
    for share in (0.0, 0.05):  # share of things that this hand can never hold; the others so that the first try gives 93.3%
        q = p / (1 - share)
        hard[str(share)] = dict(easy=q, after=[1 - share - (1 - share) * (1 - q) ** k for k in range(1, 6)])
    keep('picks', dict(cycle=cyc, worlds=hard, per_hour_if_all_tries_take_4s=3600 / cyc * p, tries_per_thing=1 / p))

# ---- G19: a small model of a cable. n straight pieces with bending springs between them, both ends held by hands
if do('cable'):
    from D1_part2_cable import EXAMPLE, bending_length, hang, overhang, radius_min

    q, EI = EXAMPLE['q'], EXAMPLE['EI']
    res = dict(q=q, EI=EI, bending_length_mm=1000 * bending_length(q, EI), sag_formula_100mm=1000 * q * 0.1**4 / (8 * EI))
    res['sag_model'] = {str(L): 1000 * overhang(L, q, EI) for L in (0.05, 0.10, 0.15, 0.20)}
    res['sag_formula'] = {str(L): 1000 * q * L**4 / (8 * EI) for L in (0.05, 0.10, 0.15, 0.20)}
    for nm, k in (('soft', EI / 50), ('cable', EI), ('stiff', EI * 20)):
        P = hang(0.40, 0.30, q, k)
        res[nm] = dict(sag=float(-1000 * P[:, 1].min()), smallest_radius=1000 * radius_min(P))
    # chain without any stiffness: catenary of the same length
    a = 1.0
    lo, hi = 0.01, 10.0
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 2 * a * math.sinh(0.15 / a) > 0.40 else (lo, a)
    res['catenary_sag'] = 1000 * a * (math.cosh(0.15 / a) - 1)
    keep('cable', res)

# ---- G20: bring a cable on the table into a wanted shape, without a model
if do('shape'):
    from D1_part2_cable import shape_control

    keep('shape', shape_control())
