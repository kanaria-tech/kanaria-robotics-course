"""All numbers of lecture C4, part 1: calculated here or measured by the scripts of this folder. Run it after a change and compare with the slides.

    python3 C4/C4_part1_numbers.py             prints every number (about one minute)
    python3 C4/C4_part1_numbers.py --measure   repeats the long measurements first (about 15 minutes) -> C4_part1_measured.json

It also writes the data of the charts in the slides -> C4_part1_chart_data.json"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C4']
from C4_part1_drawing import *
import C4_part1_particle_filter as PF, C4_part1_go_deeper as GD
import collections, json

FILE = ROOT + '/C4/C4_part1_measured.json'
P = lambda *a: print('  ', *a)
pc = lambda v: 100 / (1 + math.exp(-v))  # points -> per cent
RUNS = 200


# ---------- long measurements: 200 drives for each line ----------
WLD = None


def near(t, N, s, m=0.5, deg=15):
    """somebody enters the start by hand: typical error 0.5 m in each direction and 15 degrees. The guesses spread around this entry"""
    r = np.random.default_rng(1000 + s)
    e = np.array([m, m, math.radians(deg)])
    return t + r.normal(size=3) * e + r.normal(size=(N, 3)) * e


CASES = dict(
    # name: (guesses, steps of 30 cm, trust, near start, new guesses, carried after step, camera sees the dinosaur)
    any300=(300, 60, 0.1, 0, 0, 0, 0),
    any1200=(1200, 60, 0.1, 0, 0, 0, 0),
    any5000=(5000, 60, 0.1, 0, 0, 0, 0),
    any20000=(20000, 60, 0.1, 0, 0, 0, 0),
    near300=(300, 60, 0.1, 1, 0, 0, 0),
    all_beams_5000=(5000, 60, 1.0, 0, 0, 0, 0),
    third_5000=(5000, 60, 0.3, 0, 0, 0, 0),
    twentieth_5000=(5000, 60, 0.05, 0, 0, 0, 0),
    long1200=(1200, 110, 0.1, 0, 0, 0, 0),
    long1200_new=(1200, 110, 0.1, 0, 0.05, 0, 0),
    long1200_look=(1200, 110, 0.1, 0, 0, 0, 1),
    long1200_new_look=(1200, 110, 0.1, 0, 0.05, 0, 1),
    carried=(1200, 110, 0.1, 1, 0, 20, 0),
    carried_new=(1200, 110, 0.1, 1, 0.05, 20, 0),
)


def one(a):
    global WLD
    WLD = WLD or PF.World()
    k, s = a
    N, M, tr, nr, new, car, look = CASES[k]
    i0 = int(np.random.default_rng(s + 77).integers(len(WLD.route) - 1))
    kw = dict(i0=i0, M=M, trust=tr, new=new)
    if nr:
        kw['P'] = near(WLD.route[i0], N, s)
    if car:
        kw['carry'] = (car, (i0 + 300) % (len(WLD.route) - 1))
    if look:
        kw['look'] = ('dinosaur', 4.0)
    left = []  # share of the guesses less than 1 m from the true place when the dinosaur is seen for the first time

    def cb(k, P, v, t, z):
        if not left and PF.sees(WLD, t, 'dinosaur', 4.0)[1]:
            left.append((k, float((np.hypot(*(P[:, :2] - t[:2]).T) < 1).mean())))

    Q, e, sp, t = PF.run(WLD, N, s, cb=cb if k.startswith('long') else None, **kw)
    turn = abs(wrap(math.atan2(np.sin(Q[:, 2]).mean(), np.cos(Q[:, 2]).mean()) - t[2]))
    m, _ = PF.middle(Q)
    v = PF.verdict(e, sp)
    w = next((q for q in range(car, M + 1) if (e[q:] < 0.5).all()), None)
    return v, bool(v == 'wrong' and np.hypot(16 - t[0] - m[0], 10 - t[1] - m[1]) < 0.7), w, bool(v == 'right' and turn > math.radians(10)), left


def measure():
    from multiprocessing import Pool

    D = {}
    with Pool(5) as pool:
        for k in CASES:
            R = pool.map(one, [(k, s) for s in range(RUNS)], chunksize=4)
            c = collections.Counter(r[0] for r in R)
            t = sorted(r[2] - CASES[k][5] for r in R if r[0] == 'right' and r[2] is not None)
            D[k] = dict(right=c['right'], wrong=c['wrong'], open=c['open'], twin=sum(r[1] for r in R), way=round(0.3 * t[len(t) // 2], 1) if t else None, turned=sum(r[3] for r in R))
            if k.startswith('long'):
                S = [r[4][0] for r in R if r[4]]
                D[k]['dinosaur'] = dict(seen=len(S), at_start=sum(a == 0 for a, _ in S), right_place_lost=sum(b == 0 for _, b in S))
            print(k, D[k], flush=True)
        D['basin_m'] = [[d, v] for d, v in zip((0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0), pool.map(basin_m, (0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0)))]
        D['basin_deg'] = [[d, v] for d, v in zip((0, 10, 20, 30, 40, 60), pool.map(basin_deg, (0, 10, 20, 30, 40, 60)))]
        print(D['basin_m'], D['basin_deg'])
    json.dump(D, open(FILE, 'w'), indent=1)


def basin_m(d):
    def first(r):
        a = r.uniform(-pi, pi)
        return d * math.cos(a), d * math.sin(a), 0

    return GD.basin(first, 200)


def basin_deg(d):
    return GD.basin(lambda r: (0, 0, math.radians(d) * r.choice([-1, 1])), 200)


if __name__ == '__main__':
    if '--measure' in sys.argv:
        measure()
    D = json.load(open(FILE))
    q = tour()
    T, K, S, O, F, Z, X, E, n = (q[k] for k in 'T K S O F Z X E n'.split())
    away = lambda A: np.hypot(*(A - K)[:, :2].T)
    rms = lambda A: float(np.sqrt((away(A) ** 2).mean()))

    print('OPENING')
    P('tour', round((len(T) - 1) * 0.05, 1), 'm, places', n, 'way between them', round((n - 1) * 0.8, 1), 'm; laser: 90 beams, one every', 360 / 90, 'degrees; numbers in one scan', 90)
    z0 = S[0]
    P('first scan: beams with an answer', int((z0 == z0).sum()), 'of 90')

    print('C4.1 squares')
    seq = [0, 0.85, 1.7, 2.55] + [2.55 - 0.4 * i for i in range(1, 11)]
    P('points and per cent', [(round(v, 2), round(pc(v))) for v in seq])
    P('limit 4:', round(pc(4), 1), '% and', round(pc(-4), 1), '%; passes from +4 to below 0:', math.ceil(4 / 0.4) + 1, 'at 5 scans per second', round(11 / 5, 1), 's')
    m = 10 * 60 * 5
    P('without limit: 10 minutes at 5 scans per second', m, 'hits', m * 0.85, 'points, passes', m * 0.85 / 0.4, 'minutes', round(m * 0.85 / 0.4 / 5 / 60, 1))
    for c in (0.40, 0.10, 0.05, 0.01):
        P(f'cell {c} m: museum', f'{round(16/c)*round(10/c):,}', ' hall of 50 x 50 m', f'{round(50/c)**2:,}', ' errors: half a square', c / 2)
    CL = '/tmp/robotics/C4/cloud.npz'  # written by C4_shared_museum_point_cloud.py: 29 scans of a 3D laser with 40 lines
    if os.path.exists(CL):
        Q = np.load(CL)['P'][:, :3] + [0.03, -0.03, 0.03]
        for c in (0.20, 0.10, 0.05):
            box = np.round(np.array([16, 10, 2.6]) / c).astype(int)
            I = np.unique(np.clip(np.floor(Q / c).astype(int), 0, box - 1), axis=0)
            P(f'cubes of {c} m: all', f'{box.prod():,}', 'touched', f'{len(I):,}', round(100 * len(I) / box.prod(), 1), '%')
        B = np.unique(I // 8, axis=0)
        P('  5 cm: blocks of 8 x 8 x 8', len(B), 'of', 40 * 25 * 7, 'with', f'{len(B) * 512:,}', 'cubes; tree of the full cubes:', sum(len(np.unique(I >> l, axis=0)) for l in range(10)), 'nodes')
    way = {'Vase hall': 5.4, 'Pyramid': 4.93, 'Bench': 2.88, 'Rocket': 2.88, 'Statue': 4.72, 'Dinosaur': 5.31, 'Entrance': 5.0}
    P('metro: entrance, vase hall, pyramid, bench', 11 + 10 + 6, 's; the other way', 10 + 11 + 9 + 6, 's')
    P('one beam: free squares on 3 m', round(3 / 0.05))

    print('C4.2 the tour')
    dg = lambda A: math.degrees(wrap(A[-1, 2] - K[-1, 2]))
    P('end: wheels', round(away(O)[-1], 2), 'm', round(dg(O), 1), 'deg; matching', round(away(F)[-1], 2), 'm', round(dg(F), 1), 'deg; after the loop', round(away(X)[-1] * 100, 1), 'cm')
    P('typical (root mean square) error: wheels', round(rms(O), 2), 'matching', round(rms(F), 2), 'loop', round(rms(X), 2), 'm')
    R = np.array([rel(a, b) for a, b in zip(K[:-1], K[1:])])
    d = np.array(Z) - R
    g = np.array([rel(a, b) for a, b in zip(O[:-1], O[1:])]) - R
    P('one step of 80 cm: matching', round(np.hypot(d[:, 0], d[:, 1]).mean() * 100, 1), 'cm', round(np.degrees(np.abs(wrap(d[:, 2]))).mean(), 2), 'deg; wheels', round(np.hypot(g[:, 0], g[:, 1]).mean() * 100, 1), 'cm', round(np.degrees(np.abs(wrap(g[:, 2]))).mean(), 2), 'deg')
    A1, A2 = odometry(T, scale=1.015, bias=0, ns=0, nt=0), odometry(T, scale=1.0, bias=math.radians(1), ns=0, nt=0)
    e = [np.hypot(*(A - T)[:16 * 39 + 1, :2].T) for A in (A1, A2)]  # up to the last of the 40 places, as in the picture
    P('only the length wrong (1.5%): end', round(e[0][-1], 2), 'largest', round(e[0].max(), 2), 'm; only the angle wrong (1 deg per m): end', round(e[1][-1], 2), 'm')
    P('straight 10 m: 1.5% length', 10 * 0.015, 'm; 1 deg per m sideways', round(sum(math.sin(math.radians(k)) for k in np.arange(0.5, 10, 1)), 2), 'm')
    P('turning 60 deg/s, one turn of the laser 0.1 s:', 6, 'deg, at 5 m', round(5 * 2 * math.sin(math.radians(3)), 2), 'm')
    P('springs', len(E), 'places', n, 'sum of squares', round(sum(err(F, x) for x in E)), '->', round(sum(err(X, x) for x in E), 1), 'largest stretch', round(max(math.sqrt(err(X, x)) for x in E), 2), 'wrong spring', round(math.sqrt(err(X, WRONG))))
    Yb = optimise(F, E + [WRONG], it=40)
    P('wrong loop: places', round(float(np.hypot(*(K[7] - K[27])[:2])), 1), 'm apart; typical error', round(rms(X), 2), '->', round(rms(Yb), 2), 'm')
    h = []
    optimise(F, E, hist=h)
    P('Gauss-Newton: sum of squares after each step', [round(c, 2) for _, c in h[:-1]])

    print('C4.3 localisation')
    P('map file: 180 x 140 =', 180 * 140, 'squares, numbers 0, 205, 254; darkness of 205:', round((255 - 205) / 255, 4), 'of 254:', round(1 / 255, 4))
    P('pixel (100, 40): x', -0.5 + 100.5 * 0.05, 'y', -0.5 + 40.5 * 0.05)
    w = PF.World()
    t = w.route[420]
    z = w.scan(t, np.random.default_rng(0))
    G3 = np.array([[t[0] + 0.01, t[1] - 0.01, t[2] + 0.005], [16 - t[0], 10 - t[1], t[2] + pi], [2.9, 4.4, 1.2]])
    f, dd = PF.fit(w, G3, z)
    P('three guesses: mean distance cm', np.round(np.minimum(dd, PF.FAR).mean(1) * 100, 1), 'weights', np.round(PF.weigh(w, G3, z), 2), 'typical (rms) cm', np.round(np.sqrt((np.minimum(dd, PF.FAR) ** 2).mean(1)) * 100, 1))
    for k, v in D.items():
        P(k, v)
    P('two arrows', -0.8 + 6.0, 0.6 + 2.0)

    print('C4.4 costs, k = 3, robot radius 0.22')
    cost = lambda d, k=3.0: 252 * math.exp(-k * (d - RAD))
    P({d: round(cost(d), 1) for d in (0.22, 0.30, 0.40, 0.50, 0.60, 0.70)}, ' k = 10:', {d: round(cost(d, 10), 1) for d in (0.30, 0.50, 0.70)})
    P('foot 0.90 x 0.60: half of the diagonal', round(math.hypot(0.45, 0.30), 3), 'm; free door 0.80 m: angle up to', next(a for a in range(90) if 0.60 * math.cos(math.radians(a + 1)) + 0.90 * math.sin(math.radians(a + 1)) > 0.80), 'deg')
    P('motions: 65 x 25 points of time x 10 per second =', 65 * 25 * 10)

    print('GO DEEPER')
    out, _ = GD.quadtree(GD.museum_cells().L, 512)
    P('quadtree: block', 512**2, 'leaves', len(out), 'walls', sum(o[3] == 1 for o in out), 'smallest', sum(o[2] == 1 for o in out))
    for name, X_, E_, e_ in (('right loop before it is added', F, E[:-1], E[-1]), ('wrong loop before', F, E[:-1], WRONG), ('wrong loop after the right one', X, E, WRONG)):
        c2, sg = GD.chi_test(X_, E_, e_)
        P('chi-square', name, round(c2, 2), 'expected error', np.round(sg[:2], 2), 'm', round(math.degrees(sg[2]), 1), 'deg')
    from scipy.stats import chi2

    P('limits with 3 numbers, 95% and 99%:', np.round(chi2.ppf([0.95, 0.99], 3), 1))
    v = np.array([0.02, 0.05, 0.28, 0.17, 0.03, 0.01, 0.04, 0.24, 0.14, 0.02])
    P('effective number of the ten weights', round(PF.neff(v), 1))
    a, b = PF.fit(w, G3[:2], z)[0]
    P('trust: ratio of the weights of A and B with trust 0.1 and 1:', round(math.exp(0.05 * (b - a)), 2), round(math.exp(0.5 * (b - a)), 1), 'beams', int((z == z).sum()))
    P('hits and passes: visitor stands 20 s of 120 s at 5 scans per second', 100, 'of', 600, round(100 / 600, 2), '> 0.1 -> wall;  points: 100 hits up, 500 passes down, limit 4 -> free after 11')
    P('angle steps: 0.1 m x 0.1 m x 5 deg for 16 x 10 m', 160 * 100 * 72)
    kld = lambda k, z: math.ceil((k - 1) / (2 * 0.05) * (1 - 2 / (9 * (k - 1)) + math.sqrt(2 / (9 * (k - 1))) * z) ** 3)
    P('KLD: guesses for k boxes, error 0.05, 99%', {k: kld(k, 2.326) for k in (10, 50, 100)}, ' as AMCL, which puts pf_z = 0.99 into the formula as z:', {k: kld(k, 0.99) for k in (10, 50, 100)})

    # charts
    L = np.arange(0, 32)
    I = [int(min(len(T) - 1, m / 0.05)) for m in L]
    fine = lambda A: [round(float(np.interp(m, np.arange(n) * 0.8, away(A))) * 100, 1) for m in L]
    cd = np.arange(0.22, 1.0001, 0.02)
    C = dict(
        cell=dict(n=list(range(14)), p=[round(pc(v), 1) for v in seq]),
        drift=dict(s=L.tolist(), wheels=fine(O), scan=fine(F), loop=fine(X)),
        cost=dict(d=[round(float(x), 2) for x in cd], k3=[round(cost(x), 1) if x <= 0.701 else 0 for x in cd], k10=[round(cost(x, 10), 1) if x <= 0.701 else 0 for x in cd]),
        guesses=dict(N=[300, 1200, 5000, 20000], right=[D[k]['right'] for k in ('any300', 'any1200', 'any5000', 'any20000')]),
        trust=dict(t=[0.05, 0.1, 0.3, 1.0], right=[D[k]['right'] for k in ('twentieth_5000', 'any5000', 'third_5000', 'all_beams_5000')]),
        basin_m=D['basin_m'],
        basin_deg=D['basin_deg'],
    )
    json.dump(C, open(ROOT + '/C4/C4_part1_chart_data.json', 'w'))
