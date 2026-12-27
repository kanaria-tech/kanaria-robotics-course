"""Every number of lecture D1, part 1, calculated again: many runs instead of one lucky one, with the share that fails.
    python3 D1/D1_part1_numbers.py [part ...]     parts: school ransac refit groups boxes mask words icp2 icp3 turn sure he hesys angles shiftturn ask fixed flat pcd voxels
Writes D1_part1_measured.json. The exercise is measured by D1_part1_webots_measurements.py, the word detector by D1_part1_open_words_model.py.
All of it is simulation: depth noise 1.5 mm at 1 m (growing with the square of the distance), corners 0.3 pixels, arm 0.2 mm and 0.3 mrad."""

import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D1']
_args, sys.argv = sys.argv[1:], [sys.argv[0], 'nothing']  # the figure scripts below shall draw nothing
import start
from D1_shared_table_scene import *
from scipy.spatial import cKDTree

OUT = ROOT + '/D1/D1_part1_measured.json'
WORDS = os.environ.get('D1_WORDS', ROOT + '/../work/tmp/D1_1/words/')
M = json.load(open(OUT)) if os.path.exists(OUT) else {}
do = lambda n: not _args or n in _args


def keep(name, value):
    global M
    M = json.load(open(OUT)) if os.path.exists(OUT) else {}
    M[name] = value
    json.dump(M, open(OUT, 'w'), indent=1, default=float)


pc = lambda a, q: float(np.percentile(a, q))
TOL = 0.006
R_ = dict(mug=0.075, mug2=0.075, cereal=0.09, can=0.04, orange=0.04, banana=0.11, sugar=0.05)
SIZE = dict(cereal=(160.4, 56.4, 250), can=(66.6, 66.6, 120), orange=(72, 72, 72), sugar=(70, 50, 60), mug=(121, 80, 90), mug2=(121, 80, 90))  # the handle reaches 81 mm from the axis. The can is widest at its white band


def random_table(seed, spare=0.0):
    """seven things at random places, not closer to each other than their radii"""
    r = np.random.default_rng(500 + seed)
    sp = breakfast(mujoco.MjSpec())
    while True:
        p = {n: np.r_[r.uniform(-0.38, 0.38), r.uniform(-0.22, 0.28)] for n in NAMES}
        if all(np.linalg.norm(p[a] - p[b]) > R_[a] + R_[b] + spare for a in NAMES for b in NAMES if a < b):
            break
    for b in sp.bodies:
        if b.name in p:
            b.pos = [*p[b.name], 0]
            b.quat = quat(rz(r.uniform(-3.14, 3.14)))
    return sp


def table_cloud(sp=None, seed=0):
    S = Scene(640, 480, 44, ss=1, spec=sp)
    S.look(EYE, TGT)
    P, B, C, uv = S.cloud(noise=0.0015, seed=seed)
    k = P[:, 2] > -0.03
    ids = {n: S.bid(n) for n in NAMES}
    S.R.r.close()
    return P[k], B[k], uv[k], ids


# ── school mathematics on the slides
if do('school'):
    f = 240 / math.tan(math.radians(22))
    q = dict(
        focal=f,
        point_right_m=(480 - 320) * 0.90 / 594,
        pixels=640 * 480,
        deg={str(d): {str(x): 1000 * x * math.tan(math.radians(d)) for x in (0.2, 0.4, 0.5, 0.6, 0.7, 0.8, 1.0)} for d in (0.5, 1, 2, 3)},
        chance={str(w): {str(n): 100 * (1 - (1 - w**3) ** n) for n in (1, 2, 3, 5, 10, 15, 35, 50, 100, 170)} for w in (0.79, 0.5, 0.3)},
        tries99={str(w): math.ceil(math.log(0.01) / math.log(1 - w**3)) for w in (0.79, 0.6, 0.5, 0.3, 0.1)},
        quiz=dict(right=(400 - 320) * 1.2 / 600, w06=0.6**3, w06_10=1 - (1 - 0.6**3) ** 10, deg2_80=800 * math.tan(math.radians(2))),
        right_triangle=dict(errors_mm=[5, 5, 1], added=11, root=math.sqrt(51)),
    )
    print(json.dumps(q, indent=1))
    keep('school', q)

# ── RANSAC: share of 2,000 searches that fail, against the formula, for a table that fills 79, 50 and 30% of the cloud
if do('ransac') or do('refit'):
    P, B, uv, ids = table_cloud()
    P, B = P[:, :], B
    T = ~np.isin(B, list(ids.values())) & (np.abs(P[:, 2]) < 0.02)
    true_share = float(T.mean())
    print('cloud', len(P), 'true table points', true_share, 'on z=0 within 6 mm', float((np.abs(P[:, 2]) < TOL).mean()))

corners4 = np.array([[x, y, 0] for x in (-0.48, 0.48) for y in (-0.34, 0.38)])


def plane_error(n, d):
    """largest height error of the plane at the four corners of the table, metres (true table: z = 0)"""
    if abs(n[2]) < 0.2:
        return 1.0
    z = (d - corners4[:, :2] @ n[:2]) / n[2]
    return float(np.abs(z).max())


if do('ransac'):
    res = dict(points=len(P), table_share=100 * true_share, within_6mm=100 * float((np.abs(P[:, 2]) < TOL).mean()))
    r = np.random.default_rng(1)
    Pt, Po = P[T], P[~T]
    # how good is ONE guess?  good = at least 90% of the true table points lie closer than 6 mm to the guessed plane
    # a search keeps the guess with the most friends; it fails if this winner is not good (tilted, or another plane)
    for w in (0.79, 0.50, 0.30):
        k = min(len(Po), int(len(Pt) * (1 - w) / w))
        Q = np.vstack([Pt[r.permutation(len(Pt))[: int(k * w / (1 - w))]], Po[r.permutation(len(Po))[:k]]])
        tab = np.r_[np.ones(len(Q) - k, bool), np.zeros(k, bool)]
        sub, stab = Q[r.integers(0, len(Q), 3000)], Q[tab][r.integers(0, tab.sum(), 1500)]
        G, S3, F = [], [], []
        N = 20000
        for _ in range(N):
            i = r.integers(0, len(Q), 3)
            a, b, c = Q[i]
            n = np.cross(b - a, c - a)
            L = np.linalg.norm(n)
            if L < 1e-9:
                n, L = np.array([0, 0, 1.0]), 1
            n = n / L * (1 if n[2] > 0 else -1)
            S3.append(bool(tab[i].all()))
            F.append(float((np.abs((sub - a) @ n) < TOL).mean()))
            G.append(float((np.abs((stab - a) @ n) < TOL).mean()))
        G, F, S3 = np.array(G), np.array(F), np.array(S3)
        good = G > 0.9
        ans = dict(three_table_points=100 * S3.mean(), formula=100 * w**3, good_guess=100 * good.mean(), good_if_three=100 * good[S3].mean(), friends_of_best=100 * float(F.max()), friends_of_best_wrong=100 * float(F[G < 0.5].max()))
        # a search of n guesses fails if none of its guesses is good
        for n in (1, 3, 5, 10, 15, 20, 30, 50, 100, 170, 300):
            idx = r.integers(0, N, (5000, n))
            best = idx[np.arange(5000), F[idx].argmax(1)]
            ans[f'fail_{n}'] = 100 * float((~good[best]).mean())
            ans[f'formula_fail_{n}'] = 100 * (1 - w**3) ** n
        res[str(w)] = ans
        print(w, {k: round(v, 3) for k, v in ans.items()})
    keep('ransac', res)

if do('refit'):
    # the best guess, the same plane fitted once more to its friends, and least squares through everything
    e1, e2, e3 = [], [], []
    for s in range(300):
        r = np.random.default_rng(s)
        best = (0, None, None)
        sub = P[r.integers(0, len(P), 3000)]
        for _ in range(50):
            a, b, c = P[r.integers(0, len(P), 3)]
            n = np.cross(b - a, c - a)
            L = np.linalg.norm(n)
            if L < 1e-9:
                continue
            n = n / L * (1 if n[2] > 0 else -1)
            f = (np.abs((sub - a) @ n) < TOL).mean()
            if f > best[0]:
                best = (f, n, n @ a)
        _, n, d = best
        e1.append(1000 * plane_error(n, d))
        F = P[np.abs(P @ n - d) < TOL]
        c = F.mean(0)
        n2 = np.linalg.eigh(np.cov((F - c).T))[1][:, 0]
        n2 = n2 if n2[2] > 0 else -n2
        e2.append(1000 * plane_error(n2, n2 @ c))
    c = P.mean(0)
    n3 = np.linalg.eigh(np.cov((P - c).T))[1][:, 0]
    n3 = n3 if n3[2] > 0 else -n3
    q = dict(best_guess_mm=[pc(e1, 50), pc(e1, 90)], refit_mm=[pc(e2, 50), pc(e2, 90)], all_points_mm=1000 * plane_error(n3, n3 @ c), all_points_tilt_deg=math.degrees(math.acos(min(1, n3[2]))), runs=300)
    print(q)
    keep('refit', q)

# ── groups: 100 random tables, how often is every one of the seven things one group of its own?
GAPS = (2, 3, 4, 5, 7, 9, 12, 15, 20, 25, 30, 35, 40, 50, 60, 70, 80)
if do('groups') or do('boxes'):
    tables = [table_cloud()] + [table_cloud(random_table(s), seed=s) for s in range(100)]
if do('groups'):
    res = {str(g): dict(right=0, split=0, merged=0) for g in GAPS}
    first, visible = {}, 0
    near = []
    for t, (P, B, uv, ids) in enumerate(tables):
        n, d, _ = ransac(P, TOL, 50, seed=t)
        up = P @ n - d > TOL
        Q, L = P[up], B[up]
        k = np.random.default_rng(t).permutation(len(Q))
        cnt = {x: int((L == i).sum()) for x, i in ids.items()}
        full = min(cnt.values()) > 300
        if t and not full:
            continue  # a thing is hidden behind another one: the camera cannot find seven
        visible += t > 0
        tr = {x: cKDTree(Q[L == i]) for x, i in ids.items()}
        near.append(1000 * min(tr[a].query(Q[L == ids[b]])[0].min() for a in ids for b in ids if a < b))
        for g in GAPS:
            lab, K = clusters(Q, g / 1000, 60)
            who = [set(np.unique(lab[L == i])) - {-1} for i in ids.values()]
            # main groups of a thing: those that hold more than 3% of its points
            main = [[j for j in w if (lab[L == i] == j).mean() > 0.03] for w, i in zip(who, ids.values())]
            split = any(len(m) != 1 for m in main)
            flat = [m[0] for m in main if m]
            merged = len(set(flat)) < len(flat)
            if t == 0:
                first[str(g)] = [int((lab == j).sum()) for j in range(K)]
                if g == 9:
                    print('groups at 9 mm', [(int((lab == j).sum()), Q[lab == j].mean(0).round(3).tolist(), int(np.bincount(L[lab == j] + 1).argmax()) - 1) for j in range(K)], ids)
            else:
                res[str(g)]['split'] += split
                res[str(g)]['merged'] += merged
                res[str(g)]['right'] += (not split) and (not merged)
    res = {g: {k: 100 * v / visible for k, v in x.items()} for g, x in res.items()}
    print('visible', visible, 'breakfast', first)
    [print(g, x) for g, x in res.items()]
    print('smallest distance between two things: breakfast', near[0], 'random median', np.median(near[1:]))
    keep('groups', dict(tables=visible, breakfast=first, shares=res, nearest_breakfast_mm=near[0], nearest_random_mm=[pc(near[1:], q) for q in (10, 50, 90)]))

# ── boxes: how wrong are length, width, height and middle, over the same tables
if do('boxes'):
    err = {x: [] for x in SIZE}
    ex = {}
    for t, (P, B, uv, ids) in enumerate(tables):
        n, d, _ = ransac(P, TOL, 50, seed=t)
        h = P @ n - d
        if t:
            sp = random_table(t - 1)
            pos = {b.name: np.array(b.pos) for b in sp.bodies if b.name in NAMES}
        else:
            pos = {b.name: np.array(b.pos) for b in breakfast(mujoco.MjSpec()).bodies if b.name in NAMES}
        for x in SIZE:
            k = (B == ids[x]) & (h > TOL)
            if k.sum() < 1200:
                continue
            q = P[k][:, :2]
            m = q.mean(0)
            ev = np.linalg.eigh(np.cov((q - m).T))[1]
            loc = (q - m) @ ev
            lo, hi = np.percentile(loc, 0.5, 0), np.percentile(loc, 99.5, 0)
            side = 1000 * (hi - lo)
            c = m + ev @ ((lo + hi) / 2)
            row = [side.max() - SIZE[x][0], side.min() - SIZE[x][1], 1000 * np.percentile(h[k], 99.5) - SIZE[x][2], 1000 * np.linalg.norm(c - pos[x][:2]), 1000 * np.linalg.norm(m - pos[x][:2])]
            if t == 0:
                ex[x] = dict(points=int(k.sum()), length=side.max(), width=side.min(), height=1000 * np.percentile(h[k], 99.5), middle_box_mm=row[3], middle_mean_mm=row[4])
            else:
                err[x].append(row)
    out = {x: dict(n=len(v), median=np.median(v, 0).round(1).tolist(), worst=np.abs(np.array(v)).max(0).round(1).tolist()) for x, v in err.items()}
    print('breakfast', json.dumps(ex, indent=0, default=float))
    [print(x, v) for x, v in out.items()]
    keep('boxes', dict(columns='length width height middle_of_box middle_of_mean (mm)', breakfast=ex, random=out))

# ── a mask that is a little too large or too small: what happens to the place of the red cup?
if do('mask'):
    S = Scene(640, 480, 44, ss=1)
    S.look(EYE, TGT)
    z, bid, _ = S.raw()
    m0 = bid == S.bid('mug')
    f = 240 / math.tan(math.radians(22))
    v, u = np.mgrid[0:480, 0:640]
    Zn = z + np.random.default_rng(0).normal(size=z.shape) * 0.0015 * z**2
    PT = S.P.c + ((u + 0.5 - 320) / f * Zn)[..., None] * S.P.r - ((v + 0.5 - 240) / f * Zn)[..., None] * S.P.u + Zn[..., None] * S.P.f
    base = PT[m0]
    out = dict(pixels=int(m0.sum()))
    for k in (-3, -2, -1, 0, 1, 2, 3, 5):
        e = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3))
        m = m0.astype(np.uint8)
        m = (cv2.dilate if k > 0 else cv2.erode)(m, e, iterations=abs(k)).astype(bool) if k else m0
        q = PT[m]
        out[str(k)] = dict(
            pixels=int(m.sum()),
            wrong_share=100 * float((m & ~m0).sum() / m.sum()),
            deepest_mm=1000 * float(((q - S.P.c) @ S.P.f).max() - ((base - S.P.c) @ S.P.f).max()),
            mean_moves_mm=1000 * float(np.linalg.norm(q.mean(0) - base.mean(0))),
            median_moves_mm=1000 * float(np.linalg.norm(np.median(q, 0) - np.median(base, 0))),
            length_mm=1000 * float((q.max(0) - q.min(0)).max()),
        )
        print(k, {a: round(b, 1) for a, b in out[str(k)].items()})
    keep('mask', out)

# ── from the words "a red cup" to a place, with the real networks on 40 random tables
if do('words'):
    A = json.load(open(ROOT + '/D1/D1_part1_open_words.json'))
    MS = np.load(ROOT + '/D1/D1_part1_open_words.npz')
    res = []
    for t in range(40):
        name = f'random{t:02d}'
        q = np.load(f'{WORDS}{name}.npz')
        z, lab, names, pos = q['z'], q['lab'], [str(x) for x in q['names']], q['pos']
        H, W = z.shape
        c, r_, u_, f_ = q['cam']
        k = H / 2 / math.tan(math.radians(22))
        m0 = np.unpackbits(MS[f'{name}|a red cup'])[: H * W].reshape(H, W).astype(bool)
        i = names.index('mug')
        truth = pos[i][:2]
        noise = np.random.default_rng(t).normal(size=z.shape) * 0.0015 * z**2
        v, u = np.mgrid[0:H, 0:W]
        Zn = z + noise
        PT = c + ((u + 0.5 - W / 2) / k * Zn)[..., None] * r_ - ((v + 0.5 - H / 2) / k * Zn)[..., None] * u_ + Zn[..., None] * f_

        def place(m):
            """the program that slide and chapter print: points of the mask above the table, highest 6 mm without the single points above them, smallest circle.
            Known exactly here: the height of the table (0) and the camera. can_reach is always true. The error is measured horizontally."""
            P = PT[m]
            P = P[P[:, 2] > 0.006]
            top = np.percentile(P[:, 2], 99)
            rim = P[(P[:, 2] > top - 0.006) & (P[:, 2] <= top)][:, :2]
            (x, y), r = cv2.minEnclosingCircle(rim.astype(np.float32))
            return P, top, np.array([x, y]), r, len(rim)

        shrink = lambda n_: cv2.erode(m0.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=n_).astype(bool)
        own = lab == i + 1
        near = z < 3  # farther away a depth camera gives no value
        raw, m = m0 & near, shrink(2) & near
        P, top, rim_c, rim_r, rim_n = place(m)
        away = lambda q_: 1000 * float(np.linalg.norm(PT[q_].mean(0) - PT[own].mean(0))) if own.any() else 0.0
        edge = dict(raw_wrong=100 * float((raw & ~own).sum() / raw.sum()), shrunk_wrong=100 * float((m & ~own).sum() / m.sum()), raw_mean_moves=away(raw), shrunk_mean_moves=away(m))
        a = A[name]['answers']['a red cup'][0]
        res.append(
            dict(
                score=a[0],
                iou=A[name]['mask_iou']['a red cup'].get('mug', 0.0),
                pixels=A[name]['true']['mug']['pixels'],
                height=1000 * float(top),
                radius=1000 * float(rim_r),
                median_mm=1000 * float(np.linalg.norm(np.median(P, 0)[:2] - truth)),
                rim_mm=1000 * float(np.linalg.norm(rim_c - truth)),
                rim_points=rim_n,
                edge=edge,
                others={w: A[name]['answers'][w][0][0] for w in ('a white cup',)},
            )
        )
        print(name, {k: (round(v, 2) if not isinstance(v, dict) else v) for k, v in res[-1].items()})
    ok = [x for x in res if x['iou'] > 0.5]
    keep('words', dict(tables=40, right=len(ok), median_mm=[pc([x['median_mm'] for x in ok], p) for p in (50, 90, 100)], rim_mm=[pc([x['rim_mm'] for x in ok], p) for p in (50, 90, 100)], height=[min(x['height'] for x in ok), max(x['height'] for x in ok)], radius=[min(x['radius'] for x in ok), max(x['radius'] for x in ok)], edge={q: [pc([x['edge'][q] for x in ok], p) for p in (50, 90, 100)] for q in ok[0]['edge']}, shrinking_helped=sum(x['edge']['shrunk_mean_moves'] < x['edge']['raw_mean_moves'] for x in ok), rim_points=[min(x['rim_points'] for x in ok), max(x['rim_points'] for x in ok)], not_the_cup=[dict(score=x['score'], height=x['height'], radius=x['radius']) for x in res if x['iou'] <= 0.5], runs=res))
    print({k: v for k, v in M['words'].items() if k != 'runs'})

# ── ICP, flat example with the spanner; and the cup in space
if do('icp2') or do('icp3') or do('sure') or do('turn'):
    import D1_part1_pose_estimation_icp as I

    I.scan  # the old script gives shapes and the simple functions
if do('icp2'):
    SP = I.spanner()
    TS = cKDTree(SP)
    good = lambda e, d: e < math.radians(3) and d < 1.6
    out = dict(runs=200, start={})
    for lim, nm in ((18, 'both_sides'), (6, 'one_side')):
        out['start'][nm] = {}
        for a in range(0, 181, 15):
            ok, bad = 0, []
            for s in range(200):
                r = np.random.default_rng(1000 * a + s)
                Q, e, d, k = I.run2(*I.start(I.seen(SP, lim), a, 10, r), SP, TS)
                ok += good(e, d)
                if not good(e, d):
                    bad.append(d)
            out['start'][nm][str(a)] = [100 * ok / 200, float(np.median(bad)) if bad else None]
        # nothing known: eight starts, 45 degrees apart, keep the end with the smallest distance
        for n in (1, 4, 8):
            ok, margin = 0, []
            for s in range(200):
                r = np.random.default_rng(77 + s)
                Q0, a0 = I.start(I.seen(SP, lim), r.uniform(0, 180), 10, r)
                best = (9e9,)
                for j in range(n):
                    b = 2 * pi * j / n
                    Rj = np.array([[c_(b), -s_(b)], [s_(b), c_(b)]])
                    mm = Q0.mean(0)
                    Q, e, d, k = I.run2((Q0 - mm) @ Rj.T + mm, a0 + b, SP, TS)
                    if d < best[0]:
                        best = (d, e)
                ok += good(best[1], best[0])
            out[f'{nm}_{n}_starts'] = 100 * ok / 200
        print(nm, {k: (round(v[0]), v[1] and round(v[1], 1)) for k, v in out['start'][nm].items()}, {n: out[f'{nm}_{n}_starts'] for n in (1, 4, 8)})
    # the course of the distance, 200 starts like the one in the animation: turned by 48 degrees, 30 mm away
    E = []
    for s in range(200):
        r = np.random.default_rng(s)
        Q, _ = I.start(I.seen(SP, 18), 48, 30, r, 70)
        e = []
        for k in range(31):
            d, i = TS.query(Q)
            e.append(d.mean())
            dR, dt = I.fit(Q, SP[i])
            Q = Q @ dR.T + dt
        E.append(e)
    E = np.array(E)
    first = np.array([int(np.argmax(e < 1.0)) if (e < 1.0).any() else 99 for e in E])
    out['course'] = dict(median=np.median(E, 0).tolist(), p90=np.percentile(E, 90, 0).tolist(), rounds_to_1mm=[pc(first, 50), pc(first, 90), int((first == 99).sum())], below_1mm_by_round={str(k): int((first <= k).sum()) for k in range(8, 31)})
    print('rounds to 1 mm', out['course']['rounds_to_1mm'], 'runs below 1 mm by round', out['course']['below_1mm_by_round'])
    print('course', np.round(out['course']['median'], 1), 'p90', np.round(out['course']['p90'], 1))
    keep('icp2', out)

if do('icp3') or do('sure') or do('turn'):
    MF, fi = trimesh.sample.sample_surface(I.M_, 60000, seed=2)
    MF, NF = np.array(MF), I.M_.face_normals[fi]
    TF = cKDTree(MF)
    SC = {}
    for nm, y in (('visible', I.YV), ('hidden', I.YH)):
        sp = mujoco.MjSpec()
        g(sp.worldbody, BX, [0.48, 0.36, 0.02], (0, 0.02, -0.02), (0.6, 0.5, 0.4, 1))
        mesh(sp, 'mug3', I.mug3())
        b = sp.worldbody.add_body(name='mug', pos=(0, 0, 0), quat=quat(rz(y)))
        g(b, meshname='mug3', rgba=(0.86, 0.2, 0.16, 1))
        s = Scene(640, 480, 30, ss=1, spec=sp)
        s.look((0, -0.62, 0.50), (0, 0, 0.04))
        P0, B0, _, _ = s.cloud(noise=0.0)
        zc = (P0 - s.P.c) @ s.P.f
        k = B0 == s.bid('mug')
        SC[nm] = (P0[k], zc[k], (P0[k] - s.P.c) / zc[k][:, None], y)
        s.R.r.close()

    def scan_of(nm, r, n=900, noise=0.0015, which=False):
        P0, zc, ray, y = SC[nm]
        i = r.permutation(len(P0))[:n]
        if which:
            return P0[i], ray[i], zc[i]
        return P0[i] + ray[i] * (r.normal(size=len(i)) * noise * zc[i] ** 2)[:, None]

    def icp3(S, R, t, n=60, plane=True):
        for k in range(n):
            Q = S @ R.T + t
            d, i = TF.query(Q)
            if plane:
                N = NF[i]
                A = np.hstack([np.cross(Q, N), N])
                x = np.linalg.lstsq(A, -((Q - MF[i]) * N).sum(1), rcond=None)[0]
                dR, dt = Rot.from_rotvec(x[:3]).as_matrix(), x[3:]
            else:
                dR, dt = I.fit(Q, MF[i])
            R, t = dR @ R, dR @ t + dt
            if np.linalg.norm(dt) + 0.05 * np.linalg.norm(dR - np.eye(3)) < 1e-6:
                break
        d, _ = TF.query(S @ R.T + t)
        return R, t, 1000 * float(np.sqrt((d**2).mean())), k + 1

    # error of the pose of the cup: scan->model is the inverse of model->scan; at the truth R = Rz(-y), t = 0
    def errors(R, t, y):
        E = (R @ rz(y)).T
        return math.degrees(math.atan2(E[1, 0], E[0, 0])), math.degrees(math.acos(min(1, E[2, 2]))), 1000 * float(np.linalg.norm(-E @ t))

    good3 = lambda e: abs(e[0]) < 3 and e[1] < 3 and e[2] < 3

    def turn_curve():
        """turn the model around its axis, everything else in place: mean distance of the points, as in the charts of the spanner.
        (The distances that icp3 returns are the root of the mean SQUARED distance, as in the program icp of D1.G6.)"""
        c = {}
        for nm in ('visible', 'hidden'):
            S, y = scan_of(nm, np.random.default_rng(0), 3000), SC[nm][3]
            c[nm] = [1000 * float(TF.query(S @ rz(-y + math.radians(a)).T)[0].mean()) for a in range(-180, 181, 5)]
            print(nm, np.round(c[nm], 2))
        return c

if do('turn') and not do('icp3'):
    keep('icp3', {**M['icp3'], 'turn_curve': turn_curve()})

if do('icp3'):
    out = dict(runs=100, rule='turn and tilt within 3 degrees, middle within 3 mm, shift of the start 15 mm')
    for nm in ('visible',):
        y = SC[nm][3]
        for pl in (False, True):
            tab = {}
            for a in (0, 10, 20, 30, 40, 60, 90, 135, 180):
                ok, its, rms = 0, [], []
                for s in range(100):
                    r = np.random.default_rng(100 * a + s)
                    S = scan_of(nm, r)
                    t0 = r.normal(size=3) * [1, 1, 0]
                    t0 *= 0.015 / np.linalg.norm(t0)
                    R, t, d, k = icp3(S, rz(-y + r.choice([-1, 1]) * math.radians(a)), t0, 60, pl)
                    ok += good3(errors(R, t, y))
                    its.append(k)
                    rms.append(d)
                tab[str(a)] = [ok, float(np.median(its)), float(np.median(rms))]
            out['plane' if pl else 'point'] = tab
            print('plane' if pl else 'point', tab)
        # nothing known about the turn: n starts around the vertical axis, the smallest distance wins
        for n in (1, 6, 12, 24):
            ok, best_rms, second = 0, [], []
            for s in range(100):
                r = np.random.default_rng(5000 + s)
                S = scan_of(nm, r)
                a0 = r.uniform(0, 2 * pi)
                t0 = np.r_[r.uniform(-0.015, 0.015, 2), 0]
                e = []
                for j in range(n):
                    R, t, d, k = icp3(S, rz(a0 + 2 * pi * j / n), t0, 40, True)
                    e.append((d, good3(errors(R, t, y))))
                e.sort(key=lambda q: q[0])
                ok += e[0][1]
                best_rms.append(e[0][0])
            out[f'{n}_starts'] = [ok, float(np.median(best_rms))]
            print(n, 'starts', out[f'{n}_starts'])
    out['turn_curve'] = turn_curve()
    # rounds until the end, and the course of one run
    course = {}
    for pl in (False, True):
        E = []
        for s in range(100):
            r = np.random.default_rng(900 + s)
            S = scan_of('visible', r)
            y = I.YV
            t0 = r.normal(size=3) * [1, 1, 0]
            t0 *= 0.015 / np.linalg.norm(t0)
            R, t = rz(-y + r.choice([-1, 1]) * math.radians(15)), t0
            e = []
            for k in range(31):
                Q = S @ R.T + t
                E3 = (R @ rz(y)).T
                e.append(1000 * float(np.linalg.norm((MF[::60] - t) @ R - MF[::60] @ rz(y).T, axis=1).mean()))
                R, t, _, _ = icp3(S, R, t, 1, pl)
            E.append(e)
        course['plane' if pl else 'point'] = np.median(E, 0).tolist()
        print('course: mean distance of the model from its true place', np.round(course['plane' if pl else 'point'], 2))
    out['course'] = course
    keep('icp3', out)

if do('sure'):
    out = {}
    for nm in ('visible', 'hidden'):
        y = SC[nm][3]
        E, far = [], []
        # 200 pictures from the same place: always the same 900 points, each time with new noise
        P1, ray1, z1 = scan_of(nm, np.random.default_rng(0), which=True)
        for s in range(200):
            S = P1 + ray1 * (np.random.default_rng(s).normal(size=len(P1)) * 0.0015 * z1**2)[:, None]
            # start at the truth: what differs from run to run is only the noise of the camera
            R, t, d, k = icp3(S, rz(-y), np.zeros(3), 60, True)
            G = (R @ rz(y)).T  # small motion of the cup in its own frame of the table
            p = -G @ t
            E.append([math.degrees(math.atan2(G[1, 0], G[0, 0])), *(1000 * p)])
        # one scan, 60 starts anywhere: where does the turn end, and how well does it fit there? The same for 20 scans
        many = []
        for s in range(20):
            r = np.random.default_rng(3000 + s)
            S = scan_of(nm, r)
            ends = []
            for _ in range(60):
                a0 = r.uniform(-180, 180)
                R, t, d, k = icp3(S, rz(-y + math.radians(a0)), np.zeros(3), 60, True)
                E3 = R @ rz(y)
                ends.append([a0, math.degrees(math.atan2(E3[1, 0], E3[0, 0])), d])
            q = np.array(ends)
            ok = q[:, 2] < q[:, 2].min() + 0.1
            ang = np.sort(q[ok, 1] % 360)
            gap = np.max(np.diff(np.r_[ang, ang[0] + 360])) if len(ang) > 1 else 360.0
            many.append(dict(good=int(ok.sum()), arc_deg=float(360 - gap), best_mm=float(q[:, 2].min()), good_near_truth=int((np.abs(q[ok, 1]) < 3).sum())))
            if s == 0:
                far = ends
        # prediction for the same 900 points, with the same normals that icp3 uses: how much does the distance grow if the model is moved a little?
        S, ray_, z_ = scan_of(nm, np.random.default_rng(0), which=True)
        S, ray_ = S @ rz(-y).T, ray_ @ rz(-y).T
        d, i = TF.query(S)
        N = NF[i]
        A = np.hstack([np.cross(S, N), N])
        sig_i = 0.0015 * z_**2 * np.abs((N * ray_).sum(1))  # noise of each point, seen along the normal of the surface
        sig = float(np.sqrt((sig_i**2).mean()))
        Hm = A.T @ A
        L = 0.04
        scale = np.array([L, L, L, 1, 1, 1])
        w = np.linalg.eigvalsh(Hm / np.outer(scale, scale) * 1.0)
        Jp_ = np.linalg.pinv(A, rcond=1e-6)
        cov = (Jp_ * sig_i**2) @ Jp_.T
        out[nm] = dict(
            measured_turn_deg=float(np.std([e[0] for e in E])),
            measured_xyz_mm=np.std(np.array(E)[:, 1:], 0).tolist(),
            predicted_turn_deg=math.degrees(math.sqrt(cov[2, 2])),
            predicted_xyz_mm=(1000 * np.sqrt(np.diag(cov)[3:])).tolist(),
            eigenvalues=w.tolist(),
            sigma_mm=1000 * sig,
            points=900,
            turn_range_deg=[float(np.min([e[0] for e in E])), float(np.max([e[0] for e in E]))],
            any_start=far,
            scans=many,
        )
        print(nm, json.dumps({k: v for k, v in out[nm].items() if k not in ('any_start', 'scans')}))
        print('   20 scans, 60 starts each: good ends', sorted(m['good'] for m in many), 'arc', sorted(round(m['arc_deg'], 2) for m in many), 'near the truth', sorted(m['good_near_truth'] for m in many))
        q = np.array(far)
        print('   any start: distance', np.percentile(q[:, 2], [5, 50, 95]).round(2), 'turn moved by', np.percentile(np.abs((q[:, 1] - q[:, 0] + 180) % 360 - 180), [50, 90]).round(1), 'ends within 3 degrees of the truth', float((np.abs(q[:, 1]) < 3).mean()))
    # from which angles would the camera not see the handle? The hidden cup against the cup turned by other angles, without noise
    def look_at(y):
        sp = mujoco.MjSpec()
        g(sp.worldbody, BX, [0.48, 0.36, 0.02], (0, 0.02, -0.02), (0.6, 0.5, 0.4, 1))
        mesh(sp, 'mug3', I.mug3())
        b = sp.worldbody.add_body(name='mug', pos=(0, 0, 0), quat=quat(rz(y)))
        g(b, meshname='mug3', rgba=(0.86, 0.2, 0.16, 1))
        s = Scene(640, 480, 30, ss=1, spec=sp)
        s.look((0, -0.62, 0.50), (0, 0, 0.04))
        z, bid, _ = s.raw()
        q = bid == s.bid('mug')
        s.R.r.close()
        return np.where(q, z, 0)

    ref = look_at(I.YH)
    seen = {a: int((np.abs(look_at(I.YH + math.radians(a)) - ref) > 0.005).sum()) for a in range(-60, 61, 4)}
    print('pixels that change if the hidden cup is turned', seen)
    out['handle_pixels'] = seen
    keep('sure', out)

# ── hand-eye calibration
if do('he') or do('hesys'):
    import D1_part1_hand_eye_calibration as HE
if do('he'):
    out = dict(runs=500, pictures={})
    for n in (3, 4, 5, 6, 8, 10, 12, 15, 20, 30):
        e = np.array([HE.calib([HE.lookpose(r) for _ in range(n)], r) for r in (np.random.default_rng(10000 * n + s) for s in range(500))])
        out['pictures'][str(n)] = dict(turn_deg=[pc(e[:, 0], 50), pc(e[:, 0], 90)], shift_mm=[pc(e[:, 1], 50), pc(e[:, 1], 90), float(e[:, 1].max())], worse_than_2mm=100 * float((e[:, 1] > 2).mean()))
        print(n, out['pictures'][str(n)])
    for mode in ('shift', 'spin', 'rich'):
        e, sv = [], []
        for s in range(200):
            r = np.random.default_rng(s)
            e.append(HE.calib([HE.lookpose(r, mode) for _ in range(12)], r))
            G = HE.calib.last[0]
            e[-1] = [*e[-1], *(1000 * (HE.X[:3, :3].T @ (HE.calib.last[3] - HE.X[:3, 3])))]
            Lm = np.vstack([(HE.inv(G[j]) @ G[i])[:3, :3] - np.eye(3) for i in range(12) for j in range(i)])
            sv.append(np.linalg.svd(Lm, compute_uv=False) / math.sqrt(len(Lm) / 3))
        e = np.array(e, float)
        out[mode] = dict(turn_deg=[pc(e[:, 0], 50), pc(e[:, 0], 90)], shift_mm=[pc(e[:, 1], 50), pc(e[:, 1], 90)], within_5mm=100 * float((e[:, 1] < 5).mean()), side_mm=pc(np.hypot(e[:, 2], e[:, 3]), 50), along_axis_mm=pc(np.abs(e[:, 4]), 50), singular_values=np.median(sv, 0).tolist())
        print(mode, out[mode])
    keep('he', out)

if do('hesys'):
    # the same calculation, but something is wrong that no number of pictures repairs
    out = {}

    def series(n, r, board_scale=1.0, focal=1.0, joint=0.0):
        Gs, Os = [], []
        while len(Gs) < n:
            C = HE.lookpose(r)
            G = C @ HE.inv(HE.X)
            if joint:
                q, er = HE.ik(HE.Q0, G[:3, 3], G[:3, :3])
                if er > 1e-5:
                    continue
                q[2] += math.radians(joint)
                p, Rm = HE.fk(q)
                G = HE.T4(Rm, p)
            G = G @ HE.T4(Rot.from_rotvec(r.normal(size=3) * 0.0003).as_matrix(), r.normal(size=3) * 0.0002)
            B = HE.T4(np.eye(3), HE.BC + [0, 0, 0.0066])
            Mx = HE.inv(C) @ B
            p = (Mx[:3, :3] @ (HE.corners * board_scale).T + Mx[:3, 3:]).T
            uv = (p[:, :2] / p[:, 2:]) * HE.F * focal + [480, 320] + r.normal(size=(len(p), 2)) * 0.3
            ok, rv, tv = cv2.solvePnP(HE.corners.astype(np.float64), uv.astype(np.float64), HE.K, None)
            Gs.append(G)
            Os.append(HE.T4(cv2.Rodrigues(rv)[0], tv.ravel()))
        R, t = HE.handeye(Gs, Os)
        return 1000 * np.linalg.norm(t - HE.X[:3, 3]), math.degrees(np.linalg.norm(Rot.from_matrix(R @ HE.X[:3, :3].T).as_rotvec()))

    for nm, kw in (('noise only', {}), ('board printed 1% too large', dict(board_scale=1.01)), ('focal length 1% wrong', dict(focal=1.01)), ('one joint reads 0.2 degrees wrong', dict(joint=0.2))):
        out[nm] = {}
        for n in (5, 10, 20, 40):
            e = np.array([series(n, np.random.default_rng(s), **kw) for s in range(60)])
            out[nm][str(n)] = [pc(e[:, 0], 50), pc(e[:, 1], 50)]
        print(nm, out[nm])
    keep('hesys', out)

if do('angles'):
    import D1_part1_hand_eye_calibration as HE

    # A = X B X^-1: hand and camera turn by the same angle. How far do noisy pairs that belong together differ, and two exchanged pictures?
    ang = lambda T: math.degrees(np.linalg.norm(Rot.from_matrix(T[:3, :3]).as_rotvec()))
    q = dict(right=[], exchanged=[])
    for s in range(200):
        r = np.random.default_rng(s)
        HE.calib([HE.lookpose(r) for _ in range(12)], r)
        G, O = HE.calib.last[:2]
        for nm, C in (('right', O), ('exchanged', [*O[:3], O[4], O[3], *O[5:]])):
            q[nm].append(max(abs(ang(HE.inv(G[j]) @ G[i]) - ang(C[j] @ HE.inv(C[i]))) for i in range(12) for j in range(i)))
    out = {nm: [min(v), pc(v, 50), max(v)] for nm, v in q.items()}
    print('largest difference of the 66 pairs, degrees (smallest, typical, largest of 200 data sets)', out)
    keep('angles', out)

if do('shiftturn'):
    import D1_part1_hand_eye_calibration as HE

    # with shifts only, A X = X B becomes t_A = R_X t_B: the turn of the camera can be found, its place cannot
    e = []
    for s in range(200):
        r = np.random.default_rng(s)
        HE.calib([HE.lookpose(r, 'shift') for _ in range(12)], r)
        G, O = HE.calib.last[0], HE.calib.last[1]
        AB = [((HE.inv(G[j]) @ G[i])[:3, 3], (O[j] @ HE.inv(O[i]))[:3, 3]) for i in range(12) for j in range(i)]
        W = sum(np.outer(b, a) for a, b in AB)
        U, _, Vt = np.linalg.svd(W)
        R = Vt.T @ np.diag([1, 1, np.linalg.det(Vt.T @ U.T)]) @ U.T
        e.append(math.degrees(np.linalg.norm(Rot.from_matrix(R @ HE.X[:3, :3].T).as_rotvec())))
    print('turn of the mounting from shifts only, degrees', pc(e, 50), pc(e, 90))
    keep('shiftturn', dict(turn_deg=[pc(e, 50), pc(e, 90)]))

# ── the breakfast cloud as a file for the Open3D program on the slide
if do('pcd'):
    P = table_cloud()[0].astype('<f4')
    head = '\n'.join(['# .PCD v0.7', 'VERSION 0.7', 'FIELDS x y z', 'SIZE 4 4 4', 'TYPE F F F', 'COUNT 1 1 1', f'WIDTH {len(P)}', 'HEIGHT 1', 'VIEWPOINT 0 0 0 1 0 0 0', f'POINTS {len(P)}', 'DATA binary', ''])
    open(ROOT + '/D1/D1_part1_breakfast.pcd', 'wb').write(head.encode() + P.tobytes())
    print('breakfast.pcd', len(P))

# ── how often was the word detector right? 40 random tables, every thing with at least 400 visible pixels counts as visible
if do('ask'):
    A = json.load(open(ROOT + '/D1/D1_part1_open_words.json'))
    RT = [k for k in A if k.startswith('random')]

    def iou(a, b):
        w, h = max(0, min(a[2], b[2]) - max(a[0], b[0])), max(0, min(a[3], b[3]) - max(a[1], b[1]))
        return w * h / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - w * h)

    def who(box, true):
        return max((iou(box, t['box']), n) for n, t in true.items() if t['box'])

    see = lambda k, n: A[k]['true'][n]['pixels'] >= 400
    out = dict(tables=len(RT), words={}, thresholds={}, relations={})
    for w, ok in {**A['ask'], **A['turkish']}.items():
        r = dict(visible=0, right=0, absent=0)
        sc, sa = [], []
        for k in RT:
            a = A[k]['answers'][w]
            i, n = who(a[0][1], A[k]['true']) if a else (0, None)
            if any(see(k, o) for o in ok):
                r['visible'] += 1
                g_ = i > 0.5 and n in ok
                r['right'] += g_
                sc.append(a[0][0] if a else 0)
            else:
                r['absent'] += 1
                sa.append(a[0][0] if a else 0)
        out['words'][w] = {**r, 'score': [min(sc), float(np.median(sc)), max(sc)], 'score_if_hidden': sa}
        print(w, out['words'][w])
    for w in A['absent']:
        out['words'][w] = dict(best_score=max((A[k]['answers'][w] or [[0]])[0][0] for k in RT))
        print(w, out['words'][w])
    Q = [w for w in A['ask'] if w != 'something to eat']
    for th in [round(0.02 * i, 2) for i in range(1, 36)]:
        tp = n = fp = ab = 0
        for k in RT:
            T = A[k]['true']
            for w in Q:
                got = set()
                for s_c, b in A[k]['answers'][w]:
                    if s_c < th:
                        continue
                    i, x = who(b, T)
                    if i > 0.5 and x in A['ask'][w] and x not in got:
                        got.add(x)
                    else:
                        fp += 1
                vis = {x for x in A['ask'][w] if see(k, x)}
                n += len(vis)
                tp += len(got & vis)
            ab += sum(s_c >= th for w in A['absent'] for s_c, b in A[k]['answers'][w])
        # the same for the word "a red cup" alone
        rt = rn = rf = 0
        for k in RT:
            v = see(k, 'mug')
            rn += v
            hit = False
            for s_c, b in A[k]['answers']['a red cup']:
                if s_c >= th:
                    i, x = who(b, A[k]['true'])
                    if i > 0.5 and x == 'mug':
                        hit = True
                    else:
                        rf += 1
            rt += hit and v
        out['thresholds'][str(th)] = dict(found=tp, of=n, wrong=fp, wrong_absent=ab, red_found=rt, red_of=rn, red_wrong=rf)
    for t in ('0.1', '0.2', '0.3', '0.4', '0.5', '0.6'):
        print(t, out['thresholds'][t])
    for w, left in (('the cup to the left of the can', True), ('the cup to the right of the can', False)):
        n = r_ = can = 0
        for k in RT:
            T = A[k]['true']
            if not all(see(k, q) for q in ('mug', 'mug2', 'can')):
                continue
            c = {q: (T[q]['box'][0] + T[q]['box'][2]) / 2 for q in ('mug', 'mug2', 'can')}
            side = [q for q in ('mug', 'mug2') if (c[q] < c['can']) == left]
            if len(side) != 1:
                continue
            n += 1
            x = who(A[k]['answers'][w][0][1], T)[1]
            r_ += x == side[0]
            can += x == 'can'
        out['relations'][w] = dict(tables=n, right=r_, marks_the_can=can)
        print(w, out['relations'][w])
    # which score does each thing on the breakfast table get for each word?
    mat = {}
    for w in ('a red cup', 'a white cup', 'an orange', 'a banana', 'a can', 'a cup', 'a cereal box'):
        mat[w] = {n: max([s_c for s_c, b in A['table']['answers'][w] if iou(b, A['table']['true'][n]['box']) > 0.5] or [0]) for n in NAMES}
        print(w, {n: round(v, 2) for n, v in mat[w].items()})
    out['matrix'] = mat
    out['printed'] = {w: A['printed']['answers'][w][:4] for w in ('a cup', 'a mug')}
    out['seconds'] = dict(box=float(np.median(A['box_seconds'])), mask=float(np.median(A['mask_seconds'])))
    print(out['seconds'])
    keep('ask', out)

# ── the detector of lecture C3 with its fixed list of 80 names, on the same pictures
if do('fixed'):
    sys.path.insert(0, ROOT + '/C3')
    from C3_part1_yolox_detector import Yolox

    A = json.load(open(ROOT + '/D1/D1_part1_open_words.json'))
    net = Yolox('s')
    out = dict(model='YOLOX-S, 80 names of COCO', table=None, found={})
    cnt = {n: [0, 0] for n in NAMES}
    lab = {}
    for k in ['table'] + [f'random{i:02d}' for i in range(40)]:
        im = cv2.imread(f'{WORDS}{k}.png')[..., ::-1]
        L = net(im, 0.25)
        T = A[k]['true']

        def iou(a, b):
            w, h = max(0, min(a[2], b[2]) - max(a[0], b[0])), max(0, min(a[3], b[3]) - max(a[1], b[1]))
            return w * h / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - w * h)

        q = []
        for n_, p, b in L:
            i, x = max((iou(b, t['box']), n) for n, t in T.items() if t['box'])
            q.append((n_, round(p, 2), x if i > 0.5 else None))
            if i > 0.5 and k != 'table':
                lab.setdefault(x, {}).setdefault(n_, 0)
                lab[x][n_] += 1
        if k == 'table':
            out['table'] = q
            print(q)
    out['names_given'] = lab
    print(json.dumps(lab, indent=0))
    keep('fixed', out)

# ── a printed cup or a real one?  share of the points closer than 5 mm to the best plane
if do('flat'):
    P, B, uv, ids = table_cloud()
    out = {}
    r = np.random.default_rng(3)
    for name in ('mug', 'mug2', 'can', 'orange'):
        Q = P[B == ids[name]]
        most = 0
        for _ in range(500):
            a, b, c = Q[r.integers(0, len(Q), 3)]
            n = np.cross(b - a, c - a)
            if np.linalg.norm(n) > 1e-9:
                most = max(most, float((np.abs((Q - a) @ (n / np.linalg.norm(n))) < 0.005).mean()))
        out[name] = 100 * most
    # the front of the cereal box carries the printed cup
    Q = P[(B == ids['cereal']) & (P[:, 2] > 0.05) & (P[:, 2] < 0.2)]
    most = 0
    for _ in range(500):
        a, b, c = Q[r.integers(0, len(Q), 3)]
        n = np.cross(b - a, c - a)
        if np.linalg.norm(n) > 1e-9:
            most = max(most, float((np.abs((Q - a) @ (n / np.linalg.norm(n))) < 0.005).mean()))
    out['front_of_cereal_box'] = 100 * most
    # the same with what the network really marked: asking for "a cup" on the table with the printed cup
    A = json.load(open(ROOT + '/D1/D1_part1_open_words.json'))
    MS = np.load(ROOT + '/D1/D1_part1_open_words.npz')
    q = np.load(f'{WORDS}printed.npz')
    z, lab, names = q['z'], q['lab'], [str(x) for x in q['names']]
    H, W = z.shape
    c, r_, u_, f_ = q['cam']
    k = H / 2 / math.tan(math.radians(22))
    v, u = np.mgrid[0:H, 0:W]
    Zn = z + np.random.default_rng(0).normal(size=z.shape) * 0.0015 * z**2
    PT = c + ((u + 0.5 - W / 2) / k * Zn)[..., None] * r_ - ((v + 0.5 - H / 2) / k * Zn)[..., None] * u_ + Zn[..., None] * f_
    out['masks'] = []
    for j, (score, box) in enumerate(A['printed']['answers']['a cup'][:4]):
        key = 'printed|a cup' + (f'|{j}' if j else '')
        if key not in MS.files:
            continue
        m = np.unpackbits(MS[key])[: H * W].reshape(H, W).astype(bool)
        m = cv2.erode(m.astype(np.uint8), np.ones((3, 3), np.uint8), iterations=2).astype(bool)
        Q = PT[m]
        on = (['table', *names])[np.bincount(lab[m]).argmax()]
        most = 0
        for _ in range(500):
            a, b, c3 = Q[r.integers(0, len(Q), 3)]
            n = np.cross(b - a, c3 - a)
            if np.linalg.norm(n) > 1e-9:
                most = max(most, float((np.abs((Q - a) @ (n / np.linalg.norm(n))) < 0.005).mean()))
        out['masks'].append(dict(score=score, on=on, points=len(Q), flat=100 * most))
    print(out)
    keep('flat', out)

# ── fewer points: the supplied cloud, thinned out with cubes
if do('voxels'):
    b = open(ROOT + '/D1/D1_part1_breakfast.pcd', 'rb').read()
    P = np.frombuffer(b[b.index(b'DATA binary\n') + 12:], '<f4').reshape(-1, 3).astype(float)
    out = {'all': len(P), **{str(v): len(np.unique(np.floor(P / (v / 1000)), axis=0)) for v in (5, 10, 20)}}
    print('voxels', out)
    keep('voxels', out)
