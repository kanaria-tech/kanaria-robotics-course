"""Every number of C5, part 2, computed again. All parts: python C5/C5_part2_numbers_all.py
One part: python C5/C5_part2_numbers_all.py curves lots ...      Parts: see "if do(" below.
Results are printed and kept in C5_part2_numbers_all.json. The Webots numbers come from C5_part2_webots_experiments.py.
Statements about a method use many random cases. Three numbers in a list mean: a tenth of the cases lies below the first,
half below the second (median), nine tenths below the third."""

import sys, json, os, time, math

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from C5_part2_car_models_and_hybrid_a_star import *
from C5_part2_smooth_paths import *
import C5_part1_planners as P1
from C5_shared_planning_library import astar, lib

OUT = ROOT + '/C5/C5_part2_numbers_all.json'
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
cv = lambda v: v.item() if hasattr(v, 'item') else v.tolist()


def put(name, value):
    j = json.load(open(OUT)) if os.path.exists(OUT) else {}
    j[name] = value
    json.dump(j, open(OUT, 'w'), indent=1, default=cv)
    print('\n#', name, '\n', json.dumps(value, default=cv)[:2500], flush=True)


pct = lambda v, q=(10, 50, 90): [round(float(x), 3) for x in np.percentile(v, q)]


def pool(f, jobs, n=2):
    """the same function for many cases, on n cores"""
    import multiprocessing as mp

    with mp.get_context('fork').Pool(n, maxtasksperchild=10) as p:  # new processes after ten cases: the memory stays small
        return p.map(f, jobs, chunksize=1)


# ═════════════ C5.4 cars
if do('curves'):
    # two metres to the left
    d, r = dubins((0, 0, 0), (0, 2, 0)), rs((0, 0, 0), (0, 2, 0))
    # an independent test of the curve lengths: a detour over any third pose is never shorter
    q = np.random.default_rng(1)
    worst = 0
    for sc in (1, 5, 12):
        for _ in range(60000):
            a, b = [(q.uniform(-sc, sc), q.uniform(-sc, sc), q.uniform(-pi, pi)) for _ in range(2)]
            c = (a[0] + math.cos(a[2]) * b[0] - math.sin(a[2]) * b[1], a[1] + math.sin(a[2]) * b[0] + math.cos(a[2]) * b[1], a[2] + b[2])
            L = [rs_word(*z, RMIN, 1.0, 0.0)[0] for z in (a, b, c)]
            worst = max(worst, L[2] - L[0] - L[1])
    # length for a sideways shift
    # just beside 0 the length only forwards jumps; at 4 radii the pattern of three arcs ends, without a jump
    sh = [0, 1e-6, 0.05, 0.1, 0.25, 0.5, 1, 2, 3, 4, 5, 6, 7, 8, 10, 11, 11.4, 12, 13, 14, 15, 4 * RMIN, 16, 17, 18]
    # the largest length only forwards, and the place where a pattern of three arcs takes over
    top_ = max((dubins((0, 0, 0), (0, x, 0))[0], x) for x in np.arange(11.3, 11.6, 0.0005))
    three_ = [round(float(x), 3) for x in np.arange(0.5, 25, 0.005) if dubins((0, 0, 0), (0, x, 0))[1] in ('LRL', 'RLR')]
    tab = [(x, dubins((0, 0, 0), (0, x, 0))[0], rs((0, 0, 0), (0, x, 0))[0]) for x in sh]
    # random goals within 15 m
    P = [(q.uniform(-15, 15), q.uniform(-15, 15), q.uniform(-pi, pi)) for _ in range(20000)]
    Rl = np.array([rs((0, 0, 0), p)[0] for p in P])
    Dl = np.array([dubins((0, 0, 0), p)[0] for p in P])
    st = np.array([math.hypot(p[0], p[1]) for p in P])
    near = st < 5
    put(
        'curves',
        dict(
            radius=RMIN, radius_other={a: L_ / math.tan(math.radians(a)) for a in (20, 25, 30, 35, 40)}, far_point=FAR,
            two_metres=dict(dubins=d[0], word=d[1], seg=d[2], rs=r[0], rs_word=r[1], rs_seg=r[2]),
            detour_test=dict(cases=180000, worst=worst), shift=tab, shift_largest=top_, three_arcs_from_to=[three_[0], three_[-1]], four_radii=4 * RMIN,
            random=dict(n=len(P), ratio_dubins_to_rs=pct(Dl / Rl), near_n=int(near.sum()), near_ratio=pct(Dl[near] / Rl[near]), rs_minus_straight=pct(Rl - st), equal=float(np.mean(Dl < Rl + 1e-6))),
        ),
    )

if do('lotpic'):  # the car park of the pictures
    W, cars, g = lot()
    s = (3.2, 7.6, 0.0)
    out = {}
    for nm, m in (('straight', 1), ('flat', 2), ('car', 4), ('both', 6)):
        p, E, c = solve(W, s, g, m)
        out[nm] = dict(places=len(E), cost=c, m_back_changes=measure(p))
    p, E, c = solve(W, s, g, 6, ds=0.01)
    nb = [math.ceil(v / 0.4 - 1e-9) for v in W[:2]]
    t0 = []
    for _ in range(9):
        t = time.perf_counter()
        hybrid(*W, s, g, 6)
        t0.append(time.perf_counter() - t)
    put('lotpic', out | dict(boxes=[*nb, 72, nb[0] * nb[1] * 72], smallest_gap=closest(p, W), ms=1000 * float(np.median(t0))))


def _lot(seed):
    W, cars, s, g = random_lot(np.random.default_rng(seed))
    o = []
    for m in (1, 2, 4, 6):
        q = hybrid(*W, s, g, m)
        o.append((len(q[5]), q[0]))
    pr = []
    for a, b in ((1.0, 0.0), (1.5, 2.0), (1.0, 3.0), (1.0, 25.0)):
        p, E, c = solve(W, s, g, 6, pr=a, psw=b)
        pr.append((*measure(p), len(E)) if p else None)
    q = hybrid(*W, s, g, 6, Q=0.2, NA=144, step=0.4)
    sol = solve(W, s, g, 6, ds=0.02)[0]
    return o, pr, (len(q[5]), q[0]), closest(sol, W) if sol else None


def _yard(seed):
    W, s, g = random_yard(np.random.default_rng(seed))
    return [(lambda q: (len(q[5]), q[0]))(hybrid(*W, s, g, m)) for m in (1, 2, 4, 6)]


def _compare(R):
    A = np.array(R, float)
    ok = (A[..., 1] < 1e17).all(1)
    return dict(
        cases=len(A), solved=[int(v) for v in (A[..., 1] < 1e17).sum(0)], solved_with_all_four=int(ok.sum()), places={n: pct(A[ok, i, 0]) for i, n in enumerate(('straight', 'flat', 'car', 'both'))},
        straight_over_both=pct(A[ok, 0, 0] / A[ok, 3, 0]), best_factor=float((A[ok, 0, 0] / A[ok, 3, 0]).max()),
        cost_above_best={n: pct(A[ok, i, 1] / A[ok, :, 1].min(1), (50, 90, 100)) for i, n in enumerate(('straight', 'flat', 'car', 'both'))},
    )


if do('lots'):
    R = pool(_lot, range(300))
    out = _compare([r[0] for r in R])
    A = [r for r in R if all(r[1])]
    for i, n in enumerate(('changes free', 'standard', 'change = 3 m', 'change = 25 m')):
        v = np.array([r[1][i] for r in A], float)
        out['price ' + n] = dict(metres=pct(v[:, 0]), back=pct(v[:, 1]), changes=pct(v[:, 2]), changes_mean=float(v[:, 2].mean()), changes_max=int(v[:, 2].max()), no_change=float(np.mean(v[:, 2] == 0)))
    c, f = np.array([r[0][3][1] for r in R]), np.array([r[2][1] for r in R])
    b = (c < 1e17) & (f < 1e17)
    out['finer boxes'] = dict(
        solved_normal=int((c < 1e17).sum()), solved_finer=int((f < 1e17).sum()), only_finer=int(((c > 1e17) & (f < 1e17)).sum()), only_normal=int(((c < 1e17) & (f > 1e17)).sum()),
        cost_normal_over_finer=pct(c[b] / f[b], (10, 50, 90, 100)), places_finer=pct([r[2][0] for r in R]),
    )
    out['finer boxes'] |= dict(both_solved=int(b.sum()), places_normal_both=pct([r[0][3][0] for r, k in zip(R, b) if k]), places_finer_both=pct([r[2][0] for r, k in zip(R, b) if k]))
    out['smallest_gap_m'] = min(r[3] for r in R if r[3] is not None)
    put('lots', out)

if do('yards'):
    put('yards', _compare(pool(_yard, range(200))))

def _safe(job):
    """along a finished way: is a guess ever longer than the rest of the way in metres? Returns places, largest guess minus rest"""
    kind, seed = job
    r = np.random.default_rng(seed)
    W, s, g = (lambda q: (q[0], q[2], q[3]))(random_lot(r)) if kind == 'lot' else random_yard(r)
    p, _, _ = solve(W, s, g, 6, ds=0.05)
    if p is None:
        return 0, 0.0, 0.0
    a = np.array(p)
    ch, dt = np.hypot(np.diff(a[:, 0]), np.diff(a[:, 1])), np.abs(np.diff(a[:, 2]))
    l = np.where(dt > 1e-9, ch * (dt / 2) / np.sin(np.maximum(dt / 2, 1e-12)), ch)
    rest = np.r_[np.cumsum(l[::-1])[::-1], 0]
    F_ = flat(*W, tuple(map(float, g)), 0.4)
    m = [F_[int(q[0] / 0.4), int(q[1] / 0.4)] for q in p]
    c = [rs(q[:3], g)[0] for q in p]
    return len(p), float((np.array(m) - rest).max()), float((np.array(c) - rest).max())


if do('safe'):
    R = [q for q in pool(_safe, [('lot', i) for i in range(300)] + [('yard', i) for i in range(200)]) if q[0]]
    put('safe', dict(ways=len(R), places=sum(q[0] for q in R), map_guess_minus_rest_m=max(q[1] for q in R), car_guess_minus_rest_m=max(q[2] for q in R)))

if do('street'):  # turn round in a street: 7.4 m between the kerbs, the wide place is 20 m away
    W = (35.0, 15.0, np.array([(10.3, 1.9, 0, 10.3, 1.9), (10.3, 13.1, 0, 10.3, 1.9)]))
    s, g = (6.0, 5.9, 0.0), (8.5, 9.1, pi)
    out = {}
    for ps in (0.0, 1.0, 3.0, 10.0, 25.0):
        p, E, c = solve(W, s, g, 6, pr=1.0, psw=ps)
        out[ps] = dict(m_back_changes=measure(p), places=len(E))
    put('street', out)

# ═════════════ testing the whole movement (C5.4 and Go deeper)
SEGL = 0.7


def body_gap(q, o):
    """distance from a point to the body of the car at the pose q"""
    c, s = math.cos(q[2]), math.sin(q[2])
    u, v = c * (o[0] - q[0]) + s * (o[1] - q[1]), -s * (o[0] - q[0]) + c * (o[1] - q[1])
    a, b = max(-REAR - u, u - (LEN - REAR)), max(-WID / 2 - v, v - WID / 2)
    return math.hypot(max(a, 0), max(b, 0)) + min(max(a, b), 0)


def at(l, st):
    """pose after l metres with the steering st, start (0, 0, 0)"""
    k = math.tan(st * SMAX) / L_
    return (l, 0.0, 0.0) if k == 0 else (math.sin(k * l) / k, (1 - math.cos(k * l)) / k, k * l)


def advance(o, r, L, st, tol=0.001):
    """conservative advancement: the free distance tells how far the car may drive without any further test.
    Returns way at the contact or None, and the list (way, distance)"""
    k = abs(math.tan(st * SMAX) / L_)
    mu = math.hypot(1 + k * WID / 2, k * (LEN - REAR)) if k else 1.0  # fastest point of the body per metre of the rear axle
    l, log = 0.0, []
    while True:
        d = body_gap(at(l, st), o) - r
        log.append((l, d))
        if d < tol:
            return l, log, mu
        if d > mu * (L - l):  # nothing can touch before the end, and nothing touches at the end
            return None, log, mu
        l = min(L, l + d / mu)


if do('sweep'):
    r = np.random.default_rng(3)
    rad = 0.05  # thin posts, 10 cm across
    miss = {n: 0 for n in (1, 2, 4, 7)}
    fat = {n: [0, 0] for n in (1, 2, 4, 7)}
    hits = clear = refused = overlooked = 0
    tests, worst = [], 0
    n_all = 40000
    for _ in range(n_all):
        st = r.choice([-1, -0.5, 0, 0.5, 1])
        o = (r.uniform(-1.5, 5.5), r.uniform(-2, 2.5))
        if body_gap((0, 0, 0), o) - rad < 0.0:
            continue
        true = min(body_gap(at(l, st), o) for l in np.linspace(0, SEGL, 141)) - rad < 0
        k = abs(math.tan(st * SMAX) / L_)
        mu = math.hypot(1 + k * WID / 2, k * (LEN - REAR)) if k else 1.0
        a = advance(o, rad, SEGL, st)
        if (a[0] is not None) != true:
            fine = min(body_gap(at(l, st), o) for l in np.linspace(0, SEGL, 14001)) - rad  # every 0.05 mm
            worst = max(worst, abs(fine))
            refused += a[0] is not None and fine >= 0
            overlooked += a[0] is None
        tests.append(len(a[1]))
        for n in miss:
            g = min(body_gap(at(SEGL * (i + 1) / n, st), o) for i in range(n)) - rad  # the start is known to be free
            pad = mu * SEGL / n / 2
            g0 = min(g, body_gap((0, 0, 0), o) - rad)
            if true:
                miss[n] += g >= 0
                fat[n][0] += g0 >= pad
            else:
                fat[n][1] += g0 < pad
        hits += true
        clear += not true
    put('sweep', dict(
        cases=hits + clear, touched=hits, missed={n: [v, 100 * v / hits] for n, v in miss.items()}, missed_with_fatter_body={n: v[0] for n, v in fat.items()},
        false_alarm_percent={n: 100 * v[1] / clear for n, v in fat.items()}, advancement_differs_only_if_gap_below_mm=1000 * worst, advancement_overlooked=overlooked, advancement_refused_free=[refused, 100 * refused / clear], advancement_tests=pct(tests), advancement_mean=float(np.mean(tests)), tests_max=max(tests),
    ))

if do('post'):
    # one example for the slides: a piece of 2.8 m in the smallest circle. Post of 10 cm where the test at both ends sees nothing
    LP = 2.8
    best = None
    for x in np.arange(-0.8, 4.5, 0.02):
        for y in np.arange(0.95, 2.6, 0.02):
            e = min(body_gap(at(0, 1), (x, y)), body_gap(at(LP, 1), (x, y))) - 0.05
            if e < 0.06:
                continue
            m = min((body_gap(at(l, 1), (x, y)) - 0.05, l) for l in np.linspace(0, LP, 57))
            if best is None or m[0] < best[0]:
                best = (m[0], m[1], float(x), float(y), body_gap(at(0, 1), (x, y)) - 0.05, body_gap(at(LP, 1), (x, y)) - 0.05)
    o = best[2:4]
    a = advance(o, 0.05, LP, 1)
    from shapely.geometry import Polygon
    from shapely.ops import unary_union

    P = [Polygon(box(*at(l, 1))) for l in np.linspace(0, LP, 281)]
    U = unary_union(P)
    put('post', dict(post=o, deepest_cm=100 * best[0], at_m=best[1], gap_start_cm=100 * best[4], gap_end_cm=100 * best[5], steps=a[1], contact=a[0], speed_bound=a[2],
                     area_body=P[0].area, area_two_ends=unary_union([P[0], P[-1]]).area, area_swept=U.area, area_hull=unary_union([P[0], P[-1]]).convex_hull.area, hull_misses=U.difference(unary_union([P[0], P[-1]]).convex_hull).area))

# ═════════════ C5.5 smooth paths and speeds
LIBB = P1.LIB[:, 1:]
in_lib = lambda p: dist_boxes(p, LIBB, P1.LDIM)
GRIDWAY = P1.metres(astar(lib(), P1.A, P1.B)[0])
STRING = P1.pull(P1.LIB, P1.LDIM, GRIDWAY, P1.ROBOT)
TOP, SIDE, GAS, BRAKE = 1.0, 0.5, 0.6, 0.6  # the limits of B1.7: m/s, m/s2 to the side, m/s2 along the path
SPIN = 90.0  # degrees per second when the robot turns on the spot


def smooth_library(steps=3000, rec=None, n=201):
    s = Smoother(n, plen(STRING), in_lib, k1=1.0, k2=0.3, k3=60.0, D0=0.45)
    p0 = resample(STRING, n)
    return s, p0, s.run(p0, steps, rec)


def with_corners(q):
    """a robot that stops at every corner and turns on the spot: metres, corners, degrees, seconds"""
    q = np.asarray(q, float)
    d = np.diff(q, axis=0)
    seg = [[float(np.hypot(*d[0])), math.atan2(d[0][1], d[0][0])]]
    turn = 0.0
    for v in d[1:]:
        t = math.atan2(v[1], v[0])
        dt = abs((t - seg[-1][1] + pi) % (2 * pi) - pi)
        if dt < 1e-6:
            seg[-1][0] += float(np.hypot(*v))
        else:
            turn += math.degrees(dt)
            seg.append([float(np.hypot(*v)), t])
    T = sum(l / TOP + TOP / GAS if l >= TOP * TOP / GAS else 2 * math.sqrt(l / GAS) for l, _ in seg)
    return dict(metres=sum(l for l, _ in seg), corners=len(seg) - 1, degrees=turn, drive_s=T, turn_s=turn / SPIN, seconds=T + turn / SPIN)


if do('smooth'):
    rec = []
    s, p0, p = smooth_library(rec=rec)
    C = np.array([s.cost(q) for q in rec])
    ks = [0, 1, 3, 10, 30, 100, 300, 1000, 3000]
    X, S, k = dense(p)
    v, lim = profile(S, k, TOP, SIDE, GAS, BRAKE)
    gap = lambda q: P1.path_clear(P1.LIB, P1.LDIM, [tuple(z) for z in q])
    low = [i for i in range(1, len(v) - 1) if v[i] <= v[i - 1] and v[i] < v[i + 1] and v[i] < 0.97]
    put('smooth', dict(
        points=len(p), start=dict(m=plen(p0), gap=gap(p0), cost=C[0].sum()), end=dict(m=S[-1], gap_curve=gap(X[::5]), gap_points=float(in_lib(p)[0].min()), cost=C[-1].sum(), radius=float(1 / abs(k).max())),
        cost={i: [float(C[i].sum()), float(plen(rec[i])), float(in_lib(rec[i])[0].min())] for i in ks},
        speed=dict(T=duration(S, v), lowest_in_bends=float(lim.min()), dips=[(round(float(S[i]), 2), round(float(v[i]), 3)) for i in low], share_at_top=float(np.mean(v > TOP - 1e-6))),
        curve=dict(s=[round(float(a), 2) for a in [*S[::25], S[-1]]], lim=[round(float(a), 3) for a in [*lim[::25], lim[-1]]], v=[round(float(a), 3) for a in [*v[::25], v[-1]]]),
        bend=dict(s=[round(float(a), 2) for a in S[600:801:5]], lim=[round(float(a), 3) for a in lim[600:801:5]], v=[round(float(a), 3) for a in v[600:801:5]]),  # the first bend, 6 to 8 m
        corners_string=with_corners(STRING), corners_grid=with_corners(GRIDWAY),
    ))


def jerk_profile(S, k, jerk, dt=0.05, rounds=80):
    """speeds with a limit for the change of the acceleration, too. Time steps of 0.05 s, the speed is a straight line between
    them. The limit of the speed depends on the place, and the places follow from the speeds. So a linear program is solved
    again and again with the places of the last round. Two parts: how many steps does the way need at least, and then a profile
    that ends exactly at the goal. Returns the time, places, speeds, and by how much the speed is above its limit at any place,
    tested at 20 places in every time step"""
    from scipy.optimize import linprog
    from scipy.sparse import lil_matrix, vstack, hstack, diags, csr_matrix

    lim = np.minimum(TOP, np.sqrt(SIDE / np.maximum(abs(k), 1e-9)))
    L = S[-1]
    way = lambda v: np.r_[0, np.cumsum((v[1:] + v[:-1]) / 2 * dt)]

    def rules(n):  # v[0..n], v0 = vn = 0, a = dv/dt limited, da/dt limited; start and end without acceleration
        D = diags([-np.ones(n), np.ones(n)], [0, 1], shape=(n, n + 1)) / dt
        J = lil_matrix((n + 1, n))
        J[0, 0] = 1
        J[n, n - 1] = -1
        for i in range(1, n):
            J[i, i - 1], J[i, i] = -1, 1
        J = (J.tocsr() / dt) @ D
        return vstack([D, -D, J, -J]).tocsr(), np.r_[np.full(n, GAS), np.full(n, BRAKE), np.full(2 * (n + 1), jerk)]

    def far(n):  # the longest way in n steps
        A, b = rules(n)
        s = np.linspace(0, L, n + 1)
        for r in range(rounds):
            ub = np.interp(np.minimum(s, L), S, lim)
            ub[0] = ub[-1] = 0
            v = linprog(-np.ones(n + 1), A_ub=A, b_ub=b, bounds=np.c_[np.zeros(n + 1), ub], method='highs').x
            s2 = way(v)
            if abs(s2 - s).max() < 1e-3:
                break
            s = 0.5 * s + 0.5 * s2
        return s2[-1], s2

    def exact(n, s):  # exactly the way L in n steps, as far below the speed limits as possible
        A, b = rules(n)
        A = hstack([A, csr_matrix((A.shape[0], 1))]).tocsr()
        w = np.r_[np.full(n + 1, dt), 0]
        w[0] = w[n] = dt / 2
        s = s * L / s[-1]
        for r in range(rounds):
            ub = np.interp(np.clip(s, 0, L), S, lim)
            B = hstack([diags([np.ones(n + 1)], [0]), csr_matrix(ub[:, None])]).tocsr()  # v <= ub (1 - r), r is the last variable
            q = linprog(np.r_[np.zeros(n + 1), -1], A_ub=vstack([A, B]), b_ub=np.r_[b, ub], A_eq=w[None], b_eq=[L],
                        bounds=[(0, 0), *[(0, None)] * (n - 1), (0, 0), (-1, 1)], method='highs')
            if q.x is None:
                return None
            v = q.x[:-1]
            s2 = way(v)
            if abs(s2 - s).max() < 1e-6:
                break
            s = 0.5 * s + 0.5 * s2
        u = np.linspace(0, 1, 21)[:, None]
        vf = v[:-1] * (1 - u) + v[1:] * u
        sf = s2[:-1] + dt * (v[:-1] * u + (v[1:] - v[:-1]) * u**2 / 2)
        return s2, v, float((vf - np.interp(sf, S, lim)).max())

    lo, hi = int(20 / dt), int(60 / dt)
    while hi - lo > 1:
        m = (lo + hi) // 2
        lo, hi = (m, hi) if far(m)[0] < L else (lo, m)
    while True:
        q = exact(hi, far(hi)[1])
        if q and q[2] <= 1e-9:
            return hi * dt, *q
        hi += 1


if do('limits'):  # which model of the limits? Same path, 24.9 m
    s, p0, p = smooth_library()
    X, S, k = dense(p)
    o = {}
    v, lim = profile(S, k, TOP, SIDE, GAS, BRAKE)
    o['separate limits'] = duration(S, v)
    a = np.gradient(v**2 / 2, S)
    use = np.hypot(a / GAS, v**2 * k / SIDE)
    o['grip used at most, separate'] = float(use[5:-5].max())
    o['share of the path above the shared grip'] = float(np.mean(use[5:-5] > 1.02))
    vc, _ = profile(S, k, TOP, SIDE, GAS, BRAKE, circle=True)
    a = np.gradient(vc**2 / 2, S)
    o['shared grip'] = duration(S, vc)
    o['grip used at most, shared'] = float(np.hypot(a / GAS, vc**2 * k / SIDE)[5:-5].max())

    # between the points: the speed squared is a straight line between two points, the bend is that of the smooth curve
    from scipy.interpolate import CubicSpline

    u = np.r_[0, np.cumsum(np.hypot(*np.diff(np.asarray(p, float), axis=0).T))]
    curve = CubicSpline(u, p)
    t_ = np.linspace(0, u[-1], 1000001)
    d1, d2 = curve(t_, 1), curve(t_, 2)
    s_ = np.r_[0, np.cumsum(np.hypot(*np.diff(curve(t_), axis=0).T))]
    k_ = (d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]) / np.hypot(d1[:, 0], d1[:, 1]) ** 3
    s_ *= S[-1] / s_[-1]
    for name, vv in (('separate', v), ('shared', vc)):
        z = np.interp(s_, S, vv**2)
        side = z * abs(k_)
        n_ = np.clip(np.searchsorted(S, s_, side='right') - 1, 0, len(S) - 2)
        along = np.diff(vv**2)[n_] / 2 / np.diff(S)[n_]
        q_ = side / SIDE if name == 'separate' else np.hypot(along / GAS, side / SIDE)
        o[f'between the points, {name}'] = dict(largest_side_acceleration=float(side.max()), at_m=float(s_[q_.argmax()]), largest_part_of_the_limit=float(q_.max()))

    # a motor whose force falls with the speed: gas = 0.6 (1 - v / 1.25)
    vt = lim.copy()
    vt[0] = vt[-1] = 0
    ds = S[1]
    for i in range(1, len(vt)):
        q = GAS * ds / 1.25  # the limit at the end of the step counts, because the force falls with the speed
        vt[i] = min(vt[i], math.sqrt(q * q + vt[i - 1] ** 2 + 2 * GAS * ds) - q)
    for i in range(len(vt) - 2, -1, -1):
        vt[i] = min(vt[i], math.sqrt(vt[i + 1] ** 2 + 2 * BRAKE * ds))
    o['motor weaker at speed'] = duration(S, vt)
    for j in (4.0, 1.0, 0.5):
        T, sj, vj, e = jerk_profile(S, k, j)
        a_ = np.diff(vj) / 0.05
        o[f'jerk at most {j}'] = dict(seconds=T, speed_above_its_limit=e, end_minus_goal_m=float(sj[-1] - S[-1]), largest_acceleration=float(abs(a_).max()), largest_jerk=float(abs(np.diff(np.r_[0, a_, 0])).max() / 0.05))
        print(j, o[f'jerk at most {j}'], flush=True)
    put('limits', o)


# ───────── many tries in many rooms
ROOM = np.array([12.4, 6.0])
GOAL = np.array([[0.7, 3.0], [11.7, 3.0]])
SAFE = 0.12  # radius of the robot in these rooms


def room(seed, n=12):
    """n round tables at random places. Every room has at least one way for this robot (tested on a fine grid)"""
    import cv2

    r = np.random.default_rng(seed)
    while True:
        C = np.array([(r.uniform(1.6, 10.8), r.uniform(0.2, 5.8), r.uniform(0.35, 0.95)) for _ in range(n)])
        q = 0.02
        m = np.ones((300, 620), np.uint8)
        yy, xx = np.mgrid[0:300, 0:620] * q
        for x, y, a in C:
            m[np.hypot(xx - x, yy - y) < a + SAFE] = 0
        m[: int(SAFE / q)] = m[-int(SAFE / q) :] = 0
        _, lab = cv2.connectedComponents(m)
        a, b = [lab[int(y / q), int(x / q)] for x, y in GOAL]
        if a and a == b:
            return C


def first_guess(r, n=61):
    """a random wavy line from start to goal"""
    u = np.linspace(0, 1, n)[:, None]
    w = sum(r.normal() * 1.5 / k**1.1 * np.sin(pi * k * u) for k in (1, 2, 3, 4))
    p = GOAL[0] + (GOAL[1] - GOAL[0]) * u + np.concatenate([0 * u, w], 1)
    p[:, 1] = np.clip(p[:, 1], 0.2, 5.8)
    return p


SHRINK = 20  # stages with ever smaller steps. With one large step the points jump to and fro between two tables for ever


def smoothers(C):
    """the program that improves one way in the room C: 100 large steps, then 19 stages of 20 steps, each step 0.6 times the last"""
    return [Smoother(61, 11.0, lambda p: dist_discs(p, C, ROOM), k1=0.5, k2=0.05, k3=60, D0=0.32, eta=0.01 * 0.6**k) for k in range(SHRINK)]


def improve_guess(S, p, rec=None):
    for k, s in enumerate(S):
        p = s.run(p, 20 if k else 100, rec)
        if rec is not None and k < SHRINK - 1:
            rec.pop()  # the end of a stage is the start of the next one
    return p


def _room(seed, tries=200):
    C = room(seed)
    dist = lambda p: dist_discs(p, C, ROOM)
    S = smoothers(C)
    r = np.random.default_rng([seed, 1])
    ok, m = [], []
    for i in range(tries):
        p = improve_guess(S, first_guess(r))
        X = resample(p, 600)
        ok.append(bool(dist(X)[0].min() >= SAFE))
        m.append(plen(p))
    return ok, m


if do('tries'):
    R = pool(_room, range(200))
    ok = np.array([r[0] for r in R])
    m = np.array([r[1] for r in R])
    p = ok.mean(1)
    o = dict(rooms=200, tries_each=ok.shape[1], one_try=float(p.mean()), share_by_room=pct(p), never=int((p == 0).sum()))
    for n in (1, 2, 4, 8, 16, 24, 50, 100, 200):
        g = ok[:, : ok.shape[1] // n * n].reshape(200, -1, n).any(2)
        o[f'solved with {n}'] = [float(g.mean()), 1 - (1 - float(p.mean())) ** n]
    b = [m[i, :24][ok[i, :24]].min() / m[i][ok[i]].min() for i in range(200) if ok[i, :24].any()]
    o['best of 24 over best of 200'] = pct(b)
    w = [m[i][ok[i]].max() / m[i][ok[i]].min() for i in range(200) if ok[i].any()]
    o['longest over shortest free way'] = pct(w)
    put('tries', o)

def small_change(z, eps, u=np.linspace(0, 1, 61)[:, None]):
    """a random small change of a way with 61 points: a few waves, or a few points. The largest movement is eps metres"""
    if z.random() < 0.6:
        d = sum(z.normal(size=2) * np.sin(pi * k * u) for k in range(1, z.integers(2, 14)))
    else:
        w = z.uniform(0.01, 0.15)
        d = z.normal(size=2) * np.exp(-(((u - z.random()) / w) ** 2))
    d = d * np.minimum(1, 10 * np.minimum(u, 1 - u))
    return d * eps / np.abs(d).max()


def settle(C, p, most=400):
    """go to the bottom of the valley in which the way p lies, exactly. The price has edges: between two tables the nearest one
    changes, and there a step along the gradient jumps to and fro. So every round solves a quadratic program: "short" and "few
    bends" are quadratic, and for every point and every table near it the distance is replaced by its tangent. The true distance
    is never below the tangent. So the price can only fall, and at the end no direction leads downhill"""
    from scipy.linalg import cholesky, solve_triangular
    from scipy.optimize import nnls

    s = smoothers(C)[0]
    n, w = len(p), s.k3 * s.L / s.n
    m = n - 2
    A = s.A[1:-1, 1:-1]
    side = s.A[1:-1, [0]] * p[0] + s.A[1:-1, [-1]] * p[-1]
    H = np.zeros((3 * m, 3 * m))  # x of all points, y of all points, the missing distance z of all points
    H[:m, :m] = H[m : 2 * m, m : 2 * m] = A
    H[2 * m :, 2 * m :] = 2 * w * np.eye(m)
    f = np.r_[side[:, 0], side[:, 1], np.zeros(m)]
    U = cholesky(H)
    c = sum(s.cost(p))
    for _ in range(most):
        rows, rhs = [], []
        for i in range(m):
            q = p[i + 1]
            walls = [((1, 0), q[0]), ((0, 1), q[1]), ((-1, 0), ROOM[0] - q[0]), ((0, -1), ROOM[1] - q[1])]
            for x, y, r in C:
                e = math.hypot(q[0] - x, q[1] - y)
                walls.append((((q[0] - x) / e, (q[1] - y) / e), e - r))
            for g, d in walls:
                if d < s.D0 + 0.5:  # z >= D0 - d - g (new place - q)
                    r_ = np.zeros(3 * m)
                    r_[i], r_[m + i], r_[2 * m + i] = g[0], g[1], 1
                    rows.append(r_)
                    rhs.append(s.D0 - d + g[0] * q[0] + g[1] * q[1])
        G, h = np.array(rows), np.array(rhs)
        # least distance programming (Lawson and Hanson 1974, chapter 23), solved with nnls
        Gy = solve_triangular(U, G.T, trans='T').T
        y0 = solve_triangular(U, f, trans='T')
        hy = h + Gy @ y0
        E = np.vstack([Gy.T, hy])
        u, _ = nnls(E, np.r_[np.zeros(3 * m), 1.0], maxiter=20000)
        r_ = E @ u - np.r_[np.zeros(3 * m), 1.0]
        z = solve_triangular(U, -r_[:-1] / r_[-1] - y0)
        q = p.copy()
        q[1:-1, 0], q[1:-1, 1] = z[:m], z[m : 2 * m]
        v = sum(s.cost(q))
        if v > c - 1e-14:
            break
        p, c = q, v
    return p


if do('stuck'):  # is the end of a stuck try really a local minimum? Every coordinate, 4,000 random small changes of each size, and 100 new beginnings beside it
    C = room(0)
    S = smoothers(C)
    r = np.random.default_rng([0, 1])
    E_ = [improve_guess(S, first_guess(r)) for _ in range(24)]
    gap = lambda p: float(dist_discs(resample(p, 600), C, ROOM)[0].min())
    price = lambda p: sum(S[0].cost(p))
    i = next(i for i, p in enumerate(E_) if gap(p) < SAFE)
    z = np.random.default_rng(5)
    p = settle(C, E_[i])
    c0 = price(p)
    axis, res = {}, {}
    for eps in (1e-6, 1e-5, 1e-4, 1e-3, 1e-2):  # one point, one direction
        v = []
        for a in range(1, len(p) - 1):
            for b in (0, 1):
                for g in (-eps, eps):
                    q = p.copy()
                    q[a, b] += g
                    v.append(price(q) - c0)
        axis[f'{1000 * eps:g} mm'] = [int(np.sum(np.array(v) < 0)), float(min(v))]
    for eps in (0.0001, 0.0005, 0.001, 0.005, 0.02, 0.05):
        v = [price(p + small_change(z, eps)) - c0 for _ in range(4000)]
        res[f'{1000 * eps:g} mm'] = [int(np.sum(np.array(v) < 0)), float(min(v))]
    back = [settle(C, p + small_change(z, 0.01), 60) for _ in range(100)]  # begin 1 cm beside it and go down again
    put('stuck', dict(try_number=i + 1, free=sum(gap(p) >= SAFE for p in E_), price_after_steps=price(E_[i]), price=c0, gap_m=gap(p), moved_m=float(np.abs(p - E_[i]).max()), one_coordinate=axis, better_among_4000=res,
                      new_beginnings=dict(n=100, lowest_price_minus_price=min(price(q) for q in back) - c0, farthest_end_m=max(float(np.abs(q - p).max()) for q in back)),
                      best_price=min(price(q) for q in E_ if gap(q) >= SAFE), way=p.round(9).tolist()))

# ═════════════ C5.6 cover the whole floor. The exercise itself, without Webots: same program, same numbers
def _clean(job):
    """run the program of the exercise with other settings and another start of the random numbers"""
    import io, re, contextlib

    settings, seed = job
    os.environ['DT'] = '40'  # milliseconds, the time step of the world clean_the_room.wbt
    if ROOT + '/C5/C5_fake_webots' not in sys.path:
        sys.path.insert(0, ROOT + '/C5/C5_fake_webots')
        sys.path.insert(1, ROOT + '/webots_exercises/C5_2_clean_the_room/controllers/clean')
    import tools as TT

    src = open(ROOT + '/webots_exercises/C5_2_clean_the_room/controllers/clean/clean.py').read().replace('cleaner.wait()', '')
    for n, x in dict(settings, LUCK=seed).items():
        src, k = re.subn(rf'(?m)^{n} = \S+', f'{n} = {x}', src)
        assert k == 1
    log = []
    step = TT.Cleaner.step

    def st(s):
        step(s)
        if hasattr(s, 'count') and s.steps % 250 == 0:
            log.append((round(s.time), len(s.count), s.driven))

    TT.Cleaner.step = st
    line, missed = TT.Cleaner.line, []
    place, brush, lane, beside, strokes = TT.Cleaner.wrong_place, TT.Cleaner.brush, [None], [0.0], []

    def wp(s, a, b):  # the lane as it was planned, before the error is added
        lane[0] = (a, b, None)
        p, q = place(s, a, b)
        lane[0] = (a, b, q)
        return p, q

    def off(s):  # how far is the robot beside the planned lane?
        (x0, y0), (x1, y1), _ = lane[0]
        return abs((x1 - x0) * (s.y - y0) - (y1 - y0) * (s.x - x0)) / math.dist((x0, y0), (x1, y1))

    def ln(s, p):
        mine = lane[0] is not None and p == lane[0][2]
        if mine:
            beside[0] = max(beside[0], off(s))
        line(s, p)
        if mine:
            beside[0] = max(beside[0], off(s))
        if math.dist((s.x, s.y), p) > 1e-5 and s.alive():  # something was in the way: this must not happen
            missed.append(p)

    def br(s, d):  # the straight strokes of the brush, for the exact area
        brush(s, d)
        x, y = s.x - d * math.cos(s.a), s.y - d * math.sin(s.a)
        if strokes and strokes[-1][4] == s.a and math.dist(strokes[-1][2:4], (x, y)) < 1e-9:
            strokes[-1][2:4] = [s.x, s.y]
        else:
            strokes.append([x, y, s.x, s.y, s.a])

    TT.Cleaner.line, TT.Cleaner.wrong_place, TT.Cleaner.brush = ln, wp, br
    g = {}
    o = io.StringIO()
    with contextlib.redirect_stdout(o):
        exec(src, g)
    TT.Cleaner.step, TT.Cleaner.line, TT.Cleaner.wrong_place, TT.Cleaner.brush = step, line, place, brush
    c = g['cleaner']
    n = len(c.free)
    middle = {q for q in c.free if TT.clearance((q[0] + 0.5) * TT.S, (q[1] + 0.5) * TT.S) > 0.32}
    gap = None
    if 'random' not in str(settings.get('PLAN', 'random')):  # the same middle of the room as an exact area, without squares
        from shapely.geometry import LineString, box as area
        from shapely.ops import unary_union

        k = TT.MIDDLE
        room = area(k, k, TT.SIZE[0] - k, TT.SIZE[1] - k).difference(unary_union([area(*t).buffer(k, 64) for t in TT.THINGS]))
        swept = unary_union([LineString([(s[0], s[1]), (s[2], s[3])]).buffer(TT.BRUSH / 2, cap_style=2) for s in strokes])
        gap = 1e4 * room.difference(swept).area
    return dict(clean=100 * len(c.count) / n, time=c.time, metres=c.driven, turns=c.turns, ninety=c.ninety, twice=100 * sum(1 for k in c.count.values() if k > 1) / n,
                stripes=1e4 * TT.S**2 * len(middle - set(c.count)), gap=gap, beside_mm=1000 * beside[0], log=[(a, 100 * b / n, d) for a, b, d in log], area=n * TT.S**2, missed=len(missed), text=o.getvalue())


BASE_ = {'PLAN': '"nearest"', 'SECONDS': 1200}
if do('chance'):  # cleaning by chance, 200 different starts of the random numbers
    R = pool(_clean, [({'PLAN': '"random"', 'SECONDS': 1200}, s) for s in range(200)], 2)
    at_ = lambda r, t: min(r['log'], key=lambda l: abs(l[0] - t))
    a300, a1200 = [at_(r, 300)[1] for r in R], [r['clean'] for r in R]
    n90 = [r['ninety'] or 9999 for r in R]
    law = [100 * (1 - math.exp(-0.30 * at_(r, 300)[2] / r['area'])) for r in R]
    L = _clean((BASE_ | {'DIRECTION': 0, 'EDGES': 'True'}, 4))  # experiment 4 of the exercise
    put('chance', dict(
        starts=200, time_step_ms=40, area=R[0]['area'], metres_300=pct([at_(r, 300)[2] for r in R]), law_90_seconds=R[0]['area'] * math.log(10) / (0.30 * float(np.median([at_(r, 300)[2] for r in R])) / 300), after_300=pct(a300), after_300_all=[min(a300), max(a300)], after_1200=pct(a1200), after_1200_all=[min(a1200), max(a1200)],
        ninety=pct(n90), ninety_all=[min(n90), max(n90)], never_90=int(sum(v == 9999 for v in n90)), law_at_300=pct(law),
        curve=[[t, *pct([at_(r, t)[1] for r in R]), float(np.mean([100 * (1 - math.exp(-0.30 * at_(r, t)[2] / r['area'])) for r in R]))] for t in range(50, 1201, 50)],
        lanes={k: L[k] for k in ('clean', 'time', 'metres', 'turns', 'ninety', 'twice')} | dict(curve=[(a, b) for a, b, _ in L['log']] + [(L['time'], L['clean'])]),
    ))

if do('error'):  # lanes with a wrong position, 200 different random errors for each setting
    for name, di in (('error', 90), ('error, direction 0', 0)):  # direction 0, as in experiments 5 and 6, is on the slide and in the chapter
        out = {}
        for e in (0.02, 0.04, 0.10):
            for sp in (0.30, 0.26, 0.22) if e == 0.04 else (0.30, round(0.30 - 2 * e, 2)):
                R = pool(_clean, [(BASE_ | {'DIRECTION': di, 'SPACING': sp, 'POSITION_ERROR': e}, s) for s in range(200)], 2)
                out[f'error {e}, spacing {sp:.2f}'] = dict(
                    clean=pct([r['clean'] for r in R]), stripes_cm2=pct([r['stripes'] for r in R]), stripes_all=[min(r['stripes'] for r in R), max(r['stripes'] for r in R)],
                    no_stripes=int(sum(r['stripes'] < 1 for r in R)), gaps_cm2=pct([r['gap'] for r in R]), no_gap=int(sum(r['gap'] < 0.01 for r in R)),  # exact area; below 1 mm2 is rounding
                    gap_not_seen=[int(sum(r['stripes'] < 1 and r['gap'] >= 0.01 for r in R)), max([r['gap'] for r in R if r['stripes'] < 1] or [0])], beside_mm=max(r['beside_mm'] for r in R), seconds=pct([r['time'] for r in R]), metres=pct([r['metres'] for r in R]),
                    points_not_reached=int(sum(r['missed'] for r in R)))
        for sp in (0.30, 0.26, 0.22):
            r = _clean((BASE_ | {'DIRECTION': di, 'SPACING': sp}, 4))
            out[f'no error, spacing {sp:.2f}'] = {k: r[k] for k in ('clean', 'stripes', 'gap', 'time', 'metres')}
        put(name, out)

# ───────── lanes on a field
from shapely.geometry import Polygon, LineString
from shapely import affinity

FIELD = Polygon([(4, 8), (60, 3), (112, 14), (118, 52), (70, 60), (10, 50)])  # metres, the field of the pictures


def field_lanes(P, ang, sp, first=0.5):
    """parallel lanes with the spacing sp in the direction ang; the lanes are centred on the field. Every row of the field gets
    its lane, also a short one in a corner: for a field without inner corners the number is the width divided by sp, rounded up"""
    R = affinity.rotate(P, -ang, origin=(0, 0))
    x0, y0, x1, y1 = R.bounds
    n = max(1, math.ceil((y1 - y0) / sp - 1e-9))
    o = []
    for i in range(n):
        y = (y0 + y1) / 2 + (i - (n - 1) / 2) * sp
        g = R.intersection(LineString([(x0 - 5, y), (x1 + 5, y)]))
        for q in [g] if g.geom_type == 'LineString' else list(getattr(g, 'geoms', [])):
            if q.length > 1e-9:
                o.append([affinity.rotate(LineString([c, c]), ang, origin=(0, 0)).coords[0] for c in (q.coords[0], q.coords[-1])])
    return o


WORK, VTR, TTURN = 6.0, 2.5, 18.0  # working width m, speed m/s, seconds for one turn


def field_time(L):
    m = sum(math.dist(*l) for l in L)
    return len(L), m, (m / VTR + (len(L) - 1) * TTURN) / 60


def random_field(r):
    """convex field with 5 to 8 corners, 0.5 to 3 hectares"""
    from shapely.geometry import MultiPoint

    while True:
        n = r.integers(5, 12)
        a, b = r.uniform(50, 130), r.uniform(35, 100)
        t = r.uniform(0, 2 * pi, n)
        P = MultiPoint([(a * math.cos(v), b * math.sin(v)) for v in t]).convex_hull
        if P.geom_type == 'Polygon' and 5000 < P.area < 30000 and 5 <= len(P.exterior.coords) - 1 <= 8:
            return P


def width(P, ang):
    x0, y0, x1, y1 = affinity.rotate(P, -ang, origin=(0, 0)).bounds
    return y1 - y0


if do('field'):
    T = [(a, *field_time(field_lanes(FIELD, a, WORK))) for a in range(180)]
    b, w = min(T, key=lambda q: q[3]), max(T, key=lambda q: q[3])
    r = np.random.default_rng(5)
    rat, near, sides, met = [], [], [], []
    for _ in range(300):
        P = random_field(r)
        q = [(a, *field_time(field_lanes(P, a, WORK))) for a in range(180)]
        t = [v[3] for v in q]
        c = list(P.exterior.coords)
        ed = [(math.dist(u, v), math.degrees(math.atan2(v[1] - u[1], v[0] - u[0])) % 180) for u, v in zip(c, c[1:])]
        longest = max(ed)[1]
        flat = min((width(P, a), a) for _, a in ed)[1]
        rat.append(max(t) / min(t))
        met.append(max(v[2] for v in q) / min(v[2] for v in q))
        near.append(field_time(field_lanes(P, longest, WORK))[2] / min(t))
        sides.append(field_time(field_lanes(P, flat, WORK))[2] / min(t))
    put('field', dict(area_ha=FIELD.area / 1e4, best=b, worst=w, random=dict(
        n=300, worst_over_best_time=pct(rat), worst_over_best_metres=pct(met), along_longest_side=pct(near), along_side_with_smallest_width=pct(sides), max_smallest_width=max(sides), max_longest=max(near))))


# ───────── round trips
def _hk():
    from numba import njit

    @njit(cache=True)
    def held_karp(D):
        n = len(D)
        m = n - 1
        N = 1 << m
        C = np.full((N, m), np.float32(1e9), np.float32)
        for j in range(m):
            C[1 << j, j] = D[0, j + 1]
        for s in range(1, N):
            for j in range(m):
                c = C[s, j]
                if c > 1e8 or not (s >> j) & 1:
                    continue
                for k in range(m):
                    if not (s >> k) & 1:
                        v = c + D[j + 1, k + 1]
                        z = s | (1 << k)
                        if v < C[z, k]:
                            C[z, k] = v
        b = 1e9
        for j in range(m):
            b = min(b, C[N - 1, j] + D[j + 1, 0])
        return b

    return held_karp


def tour_len(P, o):
    return sum(math.dist(P[a], P[b]) for a, b in zip(o, o[1:] + o[:1]))


def nearest_first(P):
    o, left = [0], set(range(1, len(P)))
    while left:
        k = min(left, key=lambda i: math.dist(P[i], P[o[-1]]))
        o.append(k)
        left.remove(k)
    return o


def two_opt(P, o):
    """always take the exchange of two lines that saves most, until none saves anything. Returns all stages"""
    H = [list(o)]
    n = len(o)
    d = lambda a, b: math.dist(P[a], P[b])
    while True:
        b = (-1e-9, None)
        for i in range(n - 1):
            for j in range(i + 2, n):
                a1, a2, b1, b2 = o[i], o[i + 1], o[j], o[(j + 1) % n]
                if a1 == b2:
                    continue
                g = d(a1, b1) + d(a2, b2) - d(a1, a2) - d(b1, b2)
                if g < b[0]:
                    b = (g, (i, j))
        if b[1] is None:
            return H
        i, j = b[1]
        o = o[: i + 1] + o[i + 1 : j + 1][::-1] + o[j + 1 :]
        H.append(list(o))


def places(r, n, gap=9.5):
    P = []
    while len(P) < n:
        q = r.random(2) * (114, 50) + 5
        if all(math.dist(q, p) > gap for p in P):
            P.append(tuple(float(v) for v in q))
    return P


if do('tour'):
    hk = _hk()
    n = 20
    rows = []
    first = None
    for s in range(200):
        r = np.random.default_rng(s)
        P = places(r, n)
        D = np.array([[math.dist(a, b) for b in P] for a in P], np.float32)
        o = nearest_first(P)
        H = two_opt(P, o)
        e = float(hk(D))
        rnd = np.mean([tour_len(P, list(r.permutation(n))) for _ in range(200)])
        rows.append((tour_len(P, o), tour_len(P, H[-1]), e, rnd, len(H) - 1))
        if first is None:
            first = dict(random=rnd, nearest=rows[0][0], improved=rows[0][1], exact=e, exchanges=len(H) - 1)
    A = np.array(rows)
    put('tour', dict(
        places=n, sets=200, first_set=first, orders=math.factorial(n - 1) / 2, nearest_over_exact=pct(A[:, 0] / A[:, 2]), improved_over_exact=pct(A[:, 1] / A[:, 2]), random_over_exact=pct(A[:, 3] / A[:, 2]),
        nearest_worst=float((A[:, 0] / A[:, 2]).max()), improved_worst=float((A[:, 1] / A[:, 2]).max()), improved_is_exact=int(np.sum(A[:, 1] / A[:, 2] < 1.0005)), nearest_is_exact=int(np.sum(A[:, 0] / A[:, 2] < 1.0005)), exchanges=pct(A[:, 4]), metres_exact=pct(A[:, 2]), metres_nearest=pct(A[:, 0])))

if do('small'):  # small calculations of C5.6
    put('small', dict(
        drone_width=2 * 30 * math.tan(math.radians(35)), drone_step_70=0.3 * 2 * 30 * math.tan(math.radians(35)),
        lanes_5m={s: math.ceil(5 / s) for s in (0.30, 0.26, 0.22)}, metres_per_m2={s: 1 / s for s in (0.30, 0.26, 0.22, 0.20)}, more_way_26=0.30 / 0.26 - 1, more_way_22=0.30 / 0.22 - 1,
        law={x: 100 * (1 - math.exp(-x)) for x in (0.5, 1, 2, 3)}))

# ═════════════ C5.7 long distances
if do('routes'):
    from C5_part2_road_networks import HN, HE, dij, back

    out = {}
    DOOR = 9.0  # seconds that a robot waits at a door
    A1, A2 = {}, {}
    for a, b, dr, v in HE:
        L = math.dist(HN[a], HN[b])
        for x, q in ((A1, L), (A2, L / v + DOOR * dr)):
            x.setdefault(a, []).append((b, q))
            x.setdefault(b, []).append((a, q))
    for n, A in (('shortest', A1), ('quickest', A2)):
        D, P, o = dij(A, 'Pharmacy', 'WardB')
        p = back(P, 'Pharmacy', 'WardB')
        out[n] = dict(way=p, metres=sum(math.dist(HN[a], HN[b]) for a, b in zip(p, p[1:])), seconds=sum(dict(A2[a])[b] for a, b in zip(p, p[1:])),
                      doors=sum(dr for a, b in zip(p, p[1:]) for u, w, dr, v in HE if {u, w} == {a, b}))
    out |= dict(nodes=len(HN), edges=len(HE), cells=round(62 * 30 / 0.05**2))
    put('routes', out)


def _city(job):
    from C5_part2_road_networks import city, adj, dij, CH

    n, seed, q = job
    P, E = city(n, 20, 3, 0.25, seed, 5)
    A = adj(E)
    t = time.time()
    C = CH(E)
    t = time.time() - t
    r = np.random.default_rng(seed)
    comp = sorted(max((set(dij(A, s)[2]) for s in list(A)[:3]), key=len))
    z, wrong = [], 0
    for _ in range(q):
        s, g = [int(v) for v in r.choice(comp, 2, replace=False)]
        D, _, o = dij(A, s, g)
        d, dn = C.query(s, g)
        wrong += abs(d - D[g]) > 1e-6
        z.append((len(o), len(dn[0]) + len(dn[1])))
    return dict(crossings=len(A), streets=len(E), shortcuts=sum(len(v[1]) for v in C.log), prepare_s=t, wrong=wrong, dijkstra=pct([v[0] for v in z]), dijkstra_mean=float(np.mean([v[0] for v in z])), ch=pct([v[1] for v in z]), ch_mean=float(np.mean([v[1] for v in z])))


if do('shortcuts'):
    R = pool(_city, [(50, s, 300) for s in range(20)] + [(n, 100 + n, 200) for n in (25, 35, 71, 100)], 6)
    c = R[:20]
    put('shortcuts', dict(cities=20, questions=6000, wrong=sum(r['wrong'] for r in c), crossings=pct([r['crossings'] for r in c]), streets=pct([r['streets'] for r in c]), shortcuts=pct([r['shortcuts'] for r in c]),
                          dijkstra_mean=pct([r['dijkstra_mean'] for r in c]), ch_mean=pct([r['ch_mean'] for r in c]), first=c[0], sizes=R[20:], wrong_sizes=sum(r['wrong'] for r in R[20:])))

if do('campus'):  # the exercise in the head
    from C5_part2_road_networks import dij, back, CE

    out = {}

    def ask(ok, s, g):
        A = {}
        for a, b, w, t in CE:
            if ok(a, b, t):
                A.setdefault(a, []).append((b, w))
                if t != 'one way':
                    A.setdefault(b, []).append((a, w))
        D, P, o = dij(A, s, g)
        return D[g], back(P, s, g)

    out['person to the office'] = ask(lambda a, b, t: True, 'Gate', 'Office')
    out['robot to the office'] = ask(lambda a, b, t: t != 'stairs', 'Gate', 'Office')
    out['person back'] = ask(lambda a, b, t: True, 'Office', 'Gate')
    out['robot back'] = ask(lambda a, b, t: t != 'stairs', 'Office', 'Gate')
    out['robot, dorm to office closed'] = ask(lambda a, b, t: t != 'stairs' and {a, b} != {'Dorm', 'Office'}, 'Gate', 'Office')
    put('campus', out)

# ═════════════ C5.8 can a network learn to plan?
if do('arrows'):  # an arrow for every place, round by round (map of the picture)
    W, H = 20, 10
    f = np.ones((H, W), bool)
    for x, y, w, h in ((4, 0, 1, 6), (8, 4, 1, 6), (12, 2, 4, 2), (12, 6, 1, 4), (16, 6, 4, 1)):
        f[y : y + h, x : x + w] = False
    from C5_part2_learned_planning import DX, DY

    V = np.full((H, W), 1e9)
    V[8, 18] = 0
    n = 0
    seen = [0]  # the goal has no arrow
    while True:
        U = V.copy()
        for y, x in np.argwhere(f):
            for k in range(8):
                a, b = x + DX[k], y + DY[k]
                if 0 <= a < W and 0 <= b < H and f[b, a] and (not (DX[k] and DY[k]) or (f[y, a] and f[b, x])):
                    U[y, x] = min(U[y, x], V[b, a] + math.hypot(DX[k], DY[k]))
        if np.allclose(U, V):
            break
        V = U
        n += 1
        seen.append(int((V[f] < 1e8).sum()) - 1)
    put('arrows', dict(rounds=n, places=int(f.sum()) - 1, longest=float(V[f].max()), with_arrow=seen))


def wet(slip, stairs=100.0, W=11, H=6):
    """value iteration beside a staircase. slip: share of the steps that go to one of the two sides. Returns steps wanted,
    expected cost, chance to fall (exact), all of the best plan and of the short plan on the same floor"""
    ST = {(x, 4) for x in range(2, 9)}
    s0, g0 = (1, 4), (9, 4)
    D4 = ((1, 0), (0, 1), (-1, 0), (0, -1))
    go = lambda x, y, k: (x + D4[k][0], y + D4[k][1]) if 0 <= x + D4[k][0] < W and 0 <= y + D4[k][1] < H else (x, y)
    par = lambda k: ((k, 1 - slip), ((k + 1) % 4, slip / 2), ((k + 3) % 4, slip / 2))
    C = [(x, y) for x in range(W) for y in range(H) if (x, y) != g0 and (x, y) not in ST]
    V = {c: 0.0 for c in C} | {g0: 0.0} | {c: stairs for c in ST}
    n = 0
    while True:
        n += 1
        U = dict(V)
        A = {}
        for c in C:
            q = [sum(p * (1 + V[go(*c, m)]) for m, p in par(k)) for k in range(4)]
            A[c] = int(np.argmin(np.round(q, 9)))
            U[c] = min(q)
        e = max(abs(U[c] - V[c]) for c in C)
        V = U
        if e < 1e-10:
            break
    return V[s0], A, n, C, ST, go, par, s0, g0


def judge(A, slip, C, ST, go, par, s0, g0):
    """follow the plan A on a floor with this slip: mean number of steps until the end, chance to fall"""
    ix = {c: i for i, c in enumerate(C)}
    M_ = np.eye(len(C))
    fall = np.zeros(len(C))
    for c in C:
        for m, p in ((A[c], 1 - slip), ((A[c] + 1) % 4, slip / 2), ((A[c] + 3) % 4, slip / 2)):
            z = go(*c, m)
            if z in ST:
                fall[ix[c]] += p
            elif z != g0:
                M_[ix[c], ix[z]] -= p
    return float(np.linalg.solve(M_, np.ones(len(C)))[ix[s0]]), float(np.linalg.solve(M_, fall)[ix[s0]])


if do('wet'):
    d = wet(0.0)
    w = wet(0.2)

    def steps(z):
        c, n = z[7], 0
        while c != z[8]:
            c = z[5](*c, z[1][c])
            n += 1
        return n

    other = {}
    for price in (5.0, 20.0, 1000.0):
        z = wet(0.2, price)
        other[price] = dict(first_step=('right', 'down', 'left', 'up')[z[1][z[7]]], steps_and_fall=judge(z[1], 0.2, *z[3:]))
    put('wet', dict(other_prices=other, dry_steps=steps(d), wet_steps=steps(w), wet_cost=w[0], rounds_dry=d[2], rounds_wet=w[2],
                    dry_plan_on_wet_floor=judge(d[1], 0.2, *w[3:]), wet_plan_on_wet_floor=judge(w[1], 0.2, *w[3:])))


def _walk(seed):
    from C5_part2_learned_planning import load, task, boxes, rooms, library, walk

    net = load('walker', seed)
    out = {}
    for name, mk, n in (('same kind', boxes, 1000), ('long walls', rooms, 1000), ('library', library, 1000)):
        r = np.random.default_rng([777, n])
        c = dict(arrived=0, hits=0, circles=0, steps=0)
        ex = []
        for _ in range(n):
            f, s, g, D = task(r, mk)
            st, p = walk(net, f, s, g)
            c[st] += 1
            if st == 'arrived':
                ex.append(sum(math.dist(a, b) for a, b in zip(p, p[1:])) / D[s[1], s[0]] - 1)
        out[name] = {k: 100 * v / n for k, v in c.items()} | dict(longer=pct(100 * np.array(ex)) if ex else None)
    f = library()
    out['A to B'] = (lambda q: (q[0], len(q[1])))(walk(net, f, (2, 2), (44, 22)))
    return out


def _guess(seed):
    from C5_part2_learned_planning import load, task, boxes, rooms, octile, learned_guess, search, N

    net = load('guesser', seed)
    out = {}
    for name, mk in (('same kind', lambda r: boxes(r, N, 17)), ('long walls', rooms)):
        r = np.random.default_rng([99, 5])
        R = {}
        for _ in range(1000):
            f, s, g, D = task(r, mk)
            L = D[s[1], s[0]]
            oc = octile(f, g).astype(float)
            lg = learned_guess(net, f, g).astype(float)
            for k, h in (('Dijkstra', 0 * oc), ('straight', oc), ('straight x 1.2', 1.2 * oc), ('learned', lg), ('learned, at most 1.2 x straight', np.minimum(lg, 1.2 * oc)), ('perfect', D)):
                n, l = search(f, *s, *g, h)
                R.setdefault(k, []).append((n, l / L - 1))
        for k, v in R.items():
            v = np.array(v)
            out[name + ': ' + k] = dict(squares=float(v[:, 0].mean()), squares_median=float(np.median(v[:, 0])), longer_mean=100 * float(v[:, 1].mean()), longer_max=100 * float(v[:, 1].max()), exact=float(np.mean(v[:, 1] < 1e-9)))
    return out


if do('learned'):
    from C5_part2_learned_planning import SEEDS, load, MAPS_W, MAPS_G

    W, G = pool(_walk, range(SEEDS), 5), pool(_guess, range(SEEDS), 5)
    a, b = load('walker', 0), load('guesser', 0)
    put('learned', dict(
        trainings=SEEDS, walker=dict(maps=MAPS_W, examples=a.examples, numbers=sum(w.size for w in a.W + a.B)), guesser=dict(maps=MAPS_G, examples=b.examples, numbers=sum(w.size for w in b.W + b.B)),
        walk={k: {m: [w[k][m] for w in W] for m in ('arrived', 'hits', 'circles', 'steps', 'longer')} for k in ('same kind', 'long walls', 'library')}, a_to_b=[w['A to B'] for w in W],
        guess={k: {m: [g[k][m] for g in G] for m in G[0][k]} for k in G[0]}))
