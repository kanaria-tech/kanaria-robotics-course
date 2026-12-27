"""The numbers of E1, part 2: tables of three robots, large halls, auctions, routes, lift, batteries, lost messages.
Every number that comes from chance is an average of many random starts and has its spread.
   .venv/bin/python E1/E1_part2_numbers.py          about two minutes -> E1_part2_numbers.json"""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import heapq, itertools, json, math, random, time
import numpy as np
from scipy.optimize import linear_sum_assignment as lsa

J = {}
stat = lambda v: [round(float(np.mean(v)), 3), round(float(np.percentile(v, 5)), 3), round(float(np.percentile(v, 95)), 3), round(float(np.min(v)), 3), round(float(np.max(v)), 3)]

# ---------------------------------------------------------------- 1. three robots, three boxes
TABLE = np.array([[4, 5, 9], [5, 12, 13], [8, 9, 10]])


def smallest_first(C):
    """Always the smallest number of the table that is still possible."""
    C, s, pairs = C.astype(float).copy(), 0, []
    for _ in range(min(C.shape)):
        i, j = np.unravel_index(C.argmin(), C.shape)
        s += C[i, j]
        pairs.append((int(i), int(j)))
        C[i], C[:, j] = 1e9, 1e9
    return s, pairs


def in_turn(C):
    """Robot 1 takes its nearest box, then robot 2, then robot 3 and so on."""
    s, free = 0, list(range(C.shape[1]))
    for i in range(len(C)):
        j = min(free, key=lambda j: C[i, j])
        s += C[i, j]
        free.remove(j)
    return s


sums = {p: int(sum(TABLE[i, p[i]] for i in range(3))) for p in itertools.permutations(range(3))}
print('3 x 3: smallest first', smallest_first(TABLE), '| all six', sorted(sums.values()), '| best', min(sums, key=sums.get), min(sums.values()))


def hungarian_by_hand(C):
    """The steps of the Go deeper slides: subtract from rows, from columns, then repair. Returns every table on the way."""
    C = np.array(C)
    u, v = C.min(1), (C - C.min(1)[:, None]).min(0)
    steps, n = [C - u[:, None], C - u[:, None] - v], len(C)
    while True:
        Z = C - u[:, None] - v
        best = max(itertools.permutations(range(n)), key=lambda p: sum(Z[i, p[i]] == 0 for i in range(n)))
        if all(Z[i, best[i]] == 0 for i in range(n)):
            assert (u[:, None] + v <= C).all() and u.sum() + v.sum() == sum(C[i, best[i]] for i in range(n)) == min(sum(C[i, p[i]] for i in range(n)) for p in itertools.permutations(range(n)))
            return steps, best, u.tolist(), v.tolist(), int(u.sum() + v.sum())
        # the smallest set of rows and columns that covers all zeros
        for k in range(1, n):
            cover = [(r, c) for a in range(k + 1) for r in itertools.combinations(range(n), a) for c in itertools.combinations(range(n), k - a) if all(i in r or j in c for i in range(n) for j in range(n) if Z[i, j] == 0)]
            if cover:
                break
        r, c = cover[0]
        d = min(Z[i, j] for i in range(n) for j in range(n) if i not in r and j not in c)
        u = u + np.array([0 if i in r else d for i in range(n)])
        v = v - np.array([d if j in c else 0 for j in range(n)])
        steps.append((r, c, int(d)))
        steps.append(C - u[:, None] - v)


for C in (TABLE, [[4, 5, 9], [5, 12, 13], [8, 14, 15]]):
    s_, b_, u_, v_, total = hungarian_by_hand(C)
    print('by hand', [x.tolist() if hasattr(x, 'tolist') else x for x in s_], 'best', b_, 'robots pay', u_, 'boxes pay', v_, 'together', total)
J['table'] = dict(greedy=int(smallest_first(TABLE)[0]), best=min(sums.values()), all=sorted(sums.values()))
print('10! =', math.factorial(10), '| 20! =', f'{math.factorial(20):.2e}', '| at 1e9 per second', round(math.factorial(20) / 1e9 / 3600 / 24 / 365.25, 1), 'years')

# ---------------------------------------------------------------- 2. halls of 50 m x 30 m, as many boxes as robots
g = np.random.default_rng(1)
for n in (3, 5, 10, 20, 50):
    R = []
    for _ in range(2000):
        a, b = g.random((n, 2)) * [50, 30], g.random((n, 2)) * [50, 30]
        C = np.abs(a[:, None] - b[None]).sum(2)
        r, c = lsa(C)
        R.append((C[range(n), g.permutation(n)].mean(), in_turn(C) / n, smallest_first(C)[0] / n, C[r, c].mean()))
    R = np.array(R)
    J[f'halls{n}'] = dict(mean=R.mean(0).round(2).tolist(), turn=stat(R[:, 1] / R[:, 3]), greedy=stat(R[:, 2] / R[:, 3]), same=float((R[:, 2] < R[:, 3] + 1e-9).mean()))
    print(n, 'robots: any box, in turn, smallest first, best [m per robot]', R.mean(0).round(1), '| in turn / best', J[f'halls{n}']['turn'], '| smallest first / best', J[f'halls{n}']['greedy'],
          '| the same in', round(100 * J[f'halls{n}']['same']), '%')
for n in (100, 1000, 3000):
    t_ = []
    for _ in range(5):
        C = g.random((n, n))
        t = time.perf_counter()
        lsa(C)
        t_.append(time.perf_counter() - t)
    J[f'time{n}'] = float(np.median(t_))
    print('best assignment with SciPy,', n, 'robots:', round(J[f'time{n}'], 4), 's')

# ---------------------------------------------------------------- 3. several boxes for each robot: auction against the best of all splits


def lengths(s, P):
    """Shortest open tour from s through every subset of P (all tried, with a table)."""
    n = len(P)
    D = np.full((1 << n, n), 1e9)
    dd = np.linalg.norm(P[:, None] - P[None], axis=2)
    ds = np.linalg.norm(P - s, axis=1)
    for i in range(n):
        D[1 << i, i] = ds[i]
    for m in range(1, 1 << n):
        for k in range(n):
            if not m >> k & 1:
                D[m | 1 << k, k] = min(D[m | 1 << k, k], (D[m] + dd[:, k]).min())
    L = D.min(1)
    L[0] = 0
    return L, D, dd


def splits(L):
    """Smallest total, and earliest finish, over every way to share the boxes among three robots."""
    n = int(math.log2(len(L[0])))
    full = (1 << n) - 1
    bs, bm = (1e9,), (1e9, 1e9)
    for a in range(1 << n):
        rest = full & ~a
        b = rest
        while True:
            v = (L[0][a], L[1][b], L[2][rest & ~b])
            s, x = sum(v), max(v)
            if s < bs[0] - 1e-9:
                bs = (s, v, (a, b, rest & ~b))
            if (x, s) < bm[:2]:
                bm = (x, s, v, (a, b, rest & ~b))
            if b == 0:
                break
            b = (b - 1) & rest
    return bs, bm


def auction(L, rule):
    """All boxes are free. In every round each robot names its price for every box; the lowest price of all wins one box."""
    n = int(math.log2(len(L[0])))
    have = [0, 0, 0]
    while sum(have) < (1 << n) - 1:
        left = [k for k in range(n) if not sum(have) >> k & 1]
        price = (lambda r, k: L[r][have[r] | 1 << k] - L[r][have[r]]) if rule == 'sum' else (lambda r, k: L[r][have[r] | 1 << k])
        _, r, k = min((price(r, k), r, k) for r in range(3) for k in left)
        have[r] |= 1 << k
    v = [L[r][have[r]] for r in range(3)]
    return sum(v), max(v)


g = np.random.default_rng(5)
A = []
for _ in range(300):
    S, P = g.random((3, 2)) * [50, 30], g.random((9, 2)) * [50, 30]
    L = [lengths(s, P)[0] for s in S]
    bs, bm = splits(L)
    A.append((bs[0], max(bs[1]), bm[1], bm[0], *auction(L, 'sum'), *auction(L, 'max')))
A = np.array(A)
J['auction'] = dict(best_sum=A[:, :2].mean(0).tolist(), best_max=A[:, 2:4].mean(0).tolist(), auction_sum=A[:, 4:6].mean(0).tolist(), auction_max=A[:, 6:8].mean(0).tolist(),
                    ratio_sum=stat(A[:, 4] / A[:, 0]), ratio_max=stat(A[:, 7] / A[:, 3]), wrong_rule=stat(A[:, 5] / A[:, 3]), sum_price=stat(A[:, 2] / A[:, 0]), max_price=stat(A[:, 1] / A[:, 3]))
print('3 robots, 9 boxes, 300 halls [total m, longest m]:', {k: np.round(x, 2).tolist() for k, x in J['auction'].items()})
# the example with nine boxes on the slide "A small total, or an early finish?"
g = np.random.default_rng(12)
S, P = [(8, 4), (14, 3), (11, 8)], []
while len(P) < 9:
    q = (float(g.uniform(3, 58)), float(g.uniform(2, 30)))
    if all(math.dist(q, z) > 7 for z in P):
        P.append(q)
T3 = [lengths(np.array(s, float), np.array(P)) for s in S]
bs, bm = splits([t[0] for t in T3])


def order(r, m):
    """The best order of the boxes in the set m for robot r."""
    D, dd, o = T3[r][1], T3[r][2], []
    if not m:
        return o
    k = int(D[m].argmin())
    while True:
        o.append(k)
        m2 = m & ~(1 << k)
        if not m2:
            return o[::-1]
        k, m = int((D[m2] + dd[:, k]).argmin()), m2


J['routes'] = dict(S=S, P=P, A=[order(r, bs[2][r]) for r in range(3)], B=[order(r, bm[3][r]) for r in range(3)], La=[float(x) for x in bs[1]], Lb=[float(x) for x in bm[2]])
print('example: smallest total', round(bs[0], 1), np.round(bs[1], 1), J['routes']['A'], '| earliest finish', round(bm[0], 1), 'total', round(bm[1], 1), np.round(bm[2], 1), J['routes']['B'])


# ---------------------------------------------------------------- 4. the lift: robots come at random times, one ride takes 90 s
def lift(rate, ride=90, hours=200, seed=1, lifts=1):
    r, t, free, W = random.Random(seed), 0, [0.0] * lifts, []
    while t < 3600 * hours:
        t += r.expovariate(rate / 3600)
        if t >= 3600 * hours:  # this robot would come after the end of the day
            break
        i = min(range(lifts), key=lambda i: free[i])
        s = max(t, free[i])
        W.append(s - t)
        free[i] = s + ride
    return W


theory = lambda rate, ride=90: (lambda p: p * ride / (2 * (1 - p)))(rate * ride / 3600)
J['lift'] = []
for rate in (5, 10, 15, 20, 25, 30, 32, 34, 36, 38):
    M = [np.mean(lift(rate, seed=s)) for s in range(1, 41)]  # 40 times 200 hours
    day = [np.mean(lift(rate, hours=8, seed=s)) for s in range(1, 401)]  # 400 working days of eight hours
    J['lift'].append([rate, round(theory(rate), 1), round(float(np.mean(M)), 1), round(float(np.percentile(day, 5)), 1), round(float(np.percentile(day, 95)), 1)])
    print('lift', rate, 'rides an hour, busy', round(rate * 90 / 36), '% | wait by the formula', round(theory(rate)), 's | simulated', round(np.mean(M)), 's | one day', stat(day)[:3])
J['two_lifts'] = stat([np.mean(lift(36, seed=s, lifts=2)) for s in range(1, 41)])
print('36 rides an hour, two lifts', J['two_lifts'], 's | half the rides, one lift', round(theory(18)), 's')


# ---------------------------------------------------------------- 5. twelve robots: 60 min of driving, 20 min at the charger, three chargers
def charge(first, rule, n=12, chargers=3, drive=60, load=20, minutes=960):
    """first: minutes of driving left at the start. rule 'empty': drive until the battery is at the limit."""
    left, st, q, W = list(first), ['d'] * n, [], []
    for _ in range(minutes):
        for i in range(n):
            if st[i] == 'd':
                left[i] -= 1
                if left[i] <= 0:
                    st[i] = 'q'
                    q.append(i)
            elif st[i] == 'c':
                left[i] -= 1
                if left[i] <= 0:
                    st[i], left[i] = 'd', drive
        while q and st.count('c') < chargers:
            i = q.pop(0)
            st[i], left[i] = 'c', load
        W.append((st.count('d'), st.count('q'), st.count('c')))
    return np.array(W)


full = charge([60] * 12, 'empty')
spread = charge([5 * (i + 1) for i in range(12)], 'empty')
R = [charge(np.random.default_rng(s).integers(1, 61, 12).tolist(), 'empty') for s in range(300)]
for name, w in dict(full=full, spread=spread).items():
    J['charge_' + name] = dict(curve=w[:361].tolist(), working=float(w[:480, 0].mean()), low=int(w[:480, 0].min()), waiting=float(w[:480, 1].mean()))
    print('batteries', name, 'driving on average', round(w[:480, 0].mean(), 2), 'at least', w[:480, 0].min(), 'waiting', round(w[:480, 1].mean(), 2))
J['charge_random'] = dict(working=stat([w[:480, 0].mean() for w in R]), low=stat([w[:480, 0].min() for w in R]))
print('batteries, 300 random starts: driving', J['charge_random'])

# ---------------------------------------------------------------- 6. an answer gets lost: the same order twice
g = random.Random(3)
for loss in (0.01, 0.02, 0.05):
    twice = []
    for _ in range(400):
        n = 0
        for _ in range(1000):
            done = 0
            while True:
                if g.random() < loss:  # the order is lost: send again
                    continue
                done += 1
                if g.random() >= loss:  # the answer arrives
                    break
            n += done > 1
        twice.append(n)
    J[f'twice{loss}'] = stat(twice)
    print(f'{loss:.0%} of the messages lost, 1,000 orders: executed more than once', J[f'twice{loss}'])

# ---------------------------------------------------------------- 7. how far the released part must reach: braking and one late message
for v, a, late in ((1.0, 0.5, 0.5), (1.5, 0.5, 0.5), (2.0, 0.5, 0.5)):
    print(f'{v} m/s: braking {v * v / 2 / a:.2f} m + {late} s of delay {v * late:.2f} m = {v * v / 2 / a + v * late:.2f} m')
json.dump(J, open('E1/E1_part2_numbers.json', 'w'))
