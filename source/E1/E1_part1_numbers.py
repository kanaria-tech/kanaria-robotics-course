"""All numbers of deck E1_1 that do not come from a larger simulation. Results: E1_part1_numbers.json

    python3 E1/E1_part1_numbers.py               everything (about 3 minutes)
    python3 E1/E1_part1_numbers.py cons liar     only these parts

The larger simulations have their own scripts: E1_part1_mowing_team.py, E1_part1_exploration_offices.py,
E1_part1_corridor_learning.py, E1_part1_measure_exercise.py (Webots).
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/E1']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import json, math, random
from collections import deque
from math import comb
import numpy as np

FILE = 'E1/E1_part1_numbers.json'
J = json.load(open(FILE)) if os.path.exists(FILE) else {}
do = lambda n: len(sys.argv) < 2 or n in sys.argv[1:]
r2 = lambda v, k=2: [round(float(a), k) for a in v]
rng = lambda s=3: np.random.default_rng(s)
X0 = np.array([16, 14, 12, 18, 20, 25, 23, 21, 19, 22.0])  # the ten thermometers of the lecture, mean 19.0. Robots 1 to 4 stand in the shade


def graph(P, r):
    D = np.linalg.norm(P[:, None] - P[None], axis=2)
    return (D < r) & (D > 0)


def hops(A, s=0):
    d = np.full(len(A), -1)
    d[s] = 0
    q = deque([s])
    while q:
        u = q.popleft()
        for v in np.where(A[u])[0]:
            if d[v] < 0:
                d[v] = d[u] + 1
                q.append(v)
    return d


def ring(n, k=1):
    A = np.zeros((n, n), int)
    for i in range(n):
        for d in range(1, k + 1):
            A[i, (i + d) % n] = A[(i + d) % n, i] = 1
    return A


lap = lambda A: np.diag(A.sum(1)) - A


# ════════ E1.1
if do('broken'):  # each robot works on 98 of 100 days
    p = 0.98
    atleast = lambda n, k: sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1))
    J['broken'] = dict(all={n: p**n for n in (1, 10, 20, 50, 100)}, any18of20=atleast(20, 18), any8of10=atleast(10, 8), boss=p * atleast(10, 8), two_bosses=(1 - (1 - p) ** 2) * atleast(10, 8))
    print('broken', {k: (r2(v.values(), 4) if isinstance(v, dict) else round(v, 5)) for k, v in J['broken'].items()})
    print('   days in a year on which the team cannot work: boss %.1f, two bosses %.1f, no boss %.1f' % tuple(365 * (1 - J['broken'][k]) for k in ('boss', 'two_bosses', 'any8of10')))

if do('radio'):  # one call per time slot and place. Whisper: 3 m. Two speakers are at least 6 m apart, so nobody hears two at once
    REACH = 3.0

    def slots(P, m, seed=0):
        """in every slot: whoever has waited longest speaks, then the next one that is far enough from all speakers"""
        g = rng(seed)
        far = np.linalg.norm(P[:, None] - P[None], axis=2) >= 2 * REACH
        last, out = np.zeros(len(P)), []
        for s in range(m):
            ch = []
            for i in sorted(range(len(P)), key=lambda i: (last[i], g.random())):
                if all(far[i, j] for j in ch):
                    ch.append(i)
            last[ch] = s + 1
            out.append(ch)
        return out

    def field(g, n=26, size=(13, 11)):
        P = []
        while len(P) < n:
            q = g.random(2) * size
            if all(np.linalg.norm(q - z) > 1.65 for z in P):
                P.append(q)
        return np.array(P)

    J['radio'] = {}
    g = rng(12)
    first = field(rng(12))
    for n, size in ((26, (13, 11)), (104, (26, 22)), (416, (52, 44))):
        N, H, F = [], [], []
        for k in range(200 if n < 400 else 12):
            P = field(g, n, size)
            S = slots(P, 120, k)
            N.append(sum(map(len, S)) / 120)
            A = graph(P, REACH)
            H.append(np.mean([A[i].sum() for s in S for i in s]))
            heard = set()  # after how many slots has every robot had its first turn?
            for t, s in enumerate(S):
                heard |= set(s)
                if len(heard) == n:
                    break
            F.append(t + 1)
        # wait: robots divided by calls per slot. This is only an average over all calls. A robot in the middle has fewer turns than one at
        # the edge, so it is NOT the number of slots after which all have spoken. That is all_spoken
        J['radio'][str(n)] = dict(speak=float(np.mean(N)), wait=n / float(np.mean(N)), listeners=float(np.mean(H)), all_spoken=[float(np.mean(F)), int(min(F)), int(max(F))])
        print('radio', n, 'robots:', {a: np.round(b, 2).tolist() for a, b in J['radio'][str(n)].items()}, 'loud: everybody waits', n, 'slots')
    S = slots(first, 12)
    J['radio']['example'] = dict(field=first.tolist(), slots=[list(map(int, s)) for s in S], calls=sum(map(len, S)))
    print('   the field of the animation: calls in 12 slots', J['radio']['example']['calls'], [len(s) for s in S], 'robots that have spoken', len({i for s in S for i in s}))

if do('gossip'):  # news from robot 0; in every round every robot that knows it says it once to all in range; each message lost with p
    out = []
    for p in (0, 0.2, 0.4, 0.6, 0.8, 0.9):
        g = rng(5)
        T, drawn = [], 0
        for s in range(2000):
            while True:  # only fields in which the net is in one piece: otherwise the news can never reach all
                A = graph(g.random((40, 2)) * 10, 3.0)
                drawn += 1
                if (hops(A) >= 0).all():
                    break
            K = np.zeros(40, bool)
            K[0] = True
            t = 0
            while not K.all():
                K |= ((g.random((40, 40)) >= p) & A & K[:, None]).any(0)
                t += 1
            T.append(t)
        out.append([p, float(np.mean(T)), int(np.percentile(T, 5)), int(np.percentile(T, 95))])
    J['gossip'] = out
    J['gossip_connected'] = 2000 / drawn
    print('gossip', out, 'part of the fields in one piece: %.3f' % (2000 / drawn))

if do('conn'):  # robots at random places in 10 x 10 m: how often is the net in one piece?
    g = rng(3)
    o = {}
    for n in (20, 60):
        o[n] = [[float(r), float(np.mean([(hops(graph(g.random((n, 2)) * 10, r)) >= 0).all() for _ in range(3000)]))] for r in np.arange(1, 6.01, 0.25)]
    J['conn'] = {str(k): v for k, v in o.items()}
    f = lambda n, q: float(np.interp(q, [b for a, b in o[n]], [a for a, b in o[n]]))
    J['conn_half'] = {str(n): f(n, 0.5) for n in (20, 60)}
    J['conn_formula'] = {str(n): 10 * math.sqrt(math.log(n) / (math.pi * n)) for n in (20, 60)}
    print('conn', {n: [(a, round(b, 2)) for a, b in v] for n, v in o.items()})
    print('   half at', J['conn_half'], 'formula sqrt(ln n / (pi n)) * 10 m', J['conn_formula'])

if do('elect'):  # signs of life 5 times per second, each lost with p. False alarm: k in a row are lost
    out = {}
    for p in (0.1, 0.3, 0.5, 0.8):
        # chance for a run of k losses in one hour (18,000 messages), exactly by a Markov chain
        def hour(k, n=18000):
            v = np.zeros(k + 1)
            v[0] = 1
            for _ in range(n):
                w = np.zeros(k + 1)
                w[0] = (1 - p) * v[:k].sum()
                w[1:k] = p * v[: k - 1]
                w[k] = v[k] + p * v[k - 1]
                v = w
            return v[k]

        need = next(k for k in range(1, 200) if hour(k) < 0.01)
        out[str(p)] = dict(one_second=float(hour(5)), three_seconds=float(hour(15)), need=need, seconds=need / 5)
    J['elect'] = out
    print('elect: false alarm within one hour; need = losses in a row until it is below 1 %', out)
    # five members wait a random time, spread over w seconds, before they ask for votes. One message needs 20 ms. Probability
    # that a second one asks before the call of the first has arrived. Then the votes CAN be split
    J['votes'] = {str(w): 1 - (1 - 0.02 / w) ** 5 for w in (0.1, 0.3, 1.0)}
    print('   a second candidate before the first call has arrived, waiting times spread over', J['votes'])

# ════════ E1.2
if do('cons'):
    n = 10
    nets = dict(line=ring(n), ring=ring(n), ring2=ring(n, 2), full=1 - np.eye(n, dtype=int))
    nets['line'][0, -1] = nets['line'][-1, 0] = 0

    def rounds(A, eps, x0=X0, tol=0.1, most=5000):
        x, k = x0.copy(), 0
        while np.abs(x - x0.mean()).max() > tol and k < most:
            x = x - eps * lap(A) @ x
            k += 1
        return k

    r = {}
    for nm, A in nets.items():
        w = np.linalg.eigvalsh(lap(A))
        eps = 2 / (w[1] + w[-1])
        r[nm] = dict(l2=float(w[1]), ln=float(w[-1]), best=float(eps), rounds=rounds(A, eps), safe=1 / (A.sum(1).max() + 1), rounds_safe=rounds(A, 1 / (A.sum(1).max() + 1)), limit=float(2 / w[-1]))
    tr = lambda A, e, m: [(x := X0.copy()).tolist()] + [(x := x - e * lap(A) @ x).tolist() for _ in range(m)]
    J['cons'] = dict(rounds=r, good=tr(nets['ring'], 0.25, 40), bad=tr(nets['ring'], 0.52, 30), rounds_quarter=rounds(nets['ring'], 0.25), rounds_third=rounds(nets['ring'], 1 / 3))
    for k, v in r.items():
        print('cons', k, {a: round(b, 3) for a, b in v.items()})
    print('   ring, step 0.25:', J['cons']['rounds_quarter'], 'rounds; step 1/3:', J['cons']['rounds_third'], '; after 1 round', r2(J['cons']['good'][1]), '; mean', X0.mean())
    print('   step 0.52, largest error after 10, 24, 30 rounds', [round(float(np.abs(np.array(J['cons']['bad'][k]) - 19).max()), 1) for k in (10, 24, 30)])
    # other starting values: averages over 1000 teams, all with the safe step 1 / (most neighbours + 1)
    g = rng(2)
    many = {nm: [rounds(A, r[nm]['safe'], g.uniform(12, 26, n)) for _ in range(1000)] for nm, A in nets.items()}
    J['cons']['many'] = {k: [float(np.mean(v)), int(np.percentile(v, 5)), int(np.percentile(v, 95))] for k, v in many.items()}
    print('   safe step, 1000 other starts (mean, 5 %, 95 %)', J['cons']['many'])
    many = {nm: float(np.mean([rounds(A, r[nm]['best'], g.uniform(12, 26, n)) for _ in range(1000)])) for nm, A in nets.items()}
    print('   the step that is best in the long run', many)
    J['cons']['third'] = tr(nets['ring'], 1 / 3, 30)
    J['cons']['third_error'] = [float(np.abs(np.array(v) - 19).max()) for v in J['cons']['third']]
    print('   average of three: largest error after 0, 1, 5, 10, 20, 29 rounds', [round(J['cons']['third_error'][k], 2) for k in (0, 1, 5, 10, 20, 29)])
    print('   average of three, first rounds', [r2(J['cons']['third'][k]) for k in (1, 2, 4, 8)])
    # rounds against the size of the ring: grows with the square
    J['cons']['size'] = {m: float(np.mean([rounds(ring(m), 1 / 3, g.uniform(12, 26, m)) for _ in range(200)])) for m in (10, 20, 40, 80)}
    print('   ring of 10, 20, 40, 80 robots', J['cons']['size'])
    # late news in the ring: the values of the neighbours are d rounds old. own = my own value is new; both = it is equally old.
    # Every wave along the ring is independent: x(k+1) = x(k) + eps (a x(k-d) - 2 x(k or k-d)) with a = 2 cos(2 pi j / 10).
    # The values agree if all roots of the characteristic polynomial, without the constant part, lie inside the unit circle.
    def largest_root(eps, d, both):
        big = 0
        for a in 2 * np.cos(2 * math.pi * np.arange(n) / n):
            c = np.zeros(d + 2)
            c[0], c[1] = 1, -1
            c[d + 1] -= eps * a
            c[d + 1 if both else 1] += 2 * eps
            z = np.roots(c)
            if a > 1.999:  # the common value itself has the root 1
                z = np.delete(z, np.argmin(abs(z - 1)))
            big = max([big, *abs(z)])
        return big

    J['cons']['late'], J['cons']['late_rounds'], A = {}, [], nets['ring']
    for d in range(5):
        for both in (False, True):
            lo, hi = 0.001, 1.0
            for _ in range(40):
                m = (lo + hi) / 2
                lo, hi = (m, hi) if largest_root(m, d, both) < 1 - 1e-12 else (lo, m)
            J['cons']['late'][f"{'both old' if both else 'own new'} {d}"] = lo
        H, k = [X0.copy()] * (d + 1), 0  # before the first message everybody uses the first value
        while np.abs(H[-1] - 19).max() > 0.1:
            H.append(H[-1] + (A @ H[-1 - d] - 2 * H[-1]) / 3)
            k += 1
        J['cons']['late_rounds'].append([d, k, float(H[-1].mean())])
    # these are LIMITS: at the limit itself the values swing for ever, so the step has to be smaller. The slide rounds them down
    print('   the step has to be smaller than this when news is d rounds old, ring of ten', {k: round(v, 4) for k, v in J['cons']['late'].items()})
    print('   average of three with old values of the neighbours: delay, rounds, common value', J['cons']['late_rounds'])

if do('liar'):  # robot 6 always says 60 and never listens. New value = mean of my own and my four neighbours' values; with trim: without the highest and the lowest of the five
    A = ring(10, 2)

    def run(x0, bad, say, trim, m=60):
        x = x0.copy()
        good = [i for i in range(10) if i not in bad]
        out = []
        for k in range(m + 1):
            for b in bad:
                x[b] = say
            out.append(x[good].copy())
            y = x.copy()
            for i in good:
                v = sorted([x[j] for j in range(10) if A[i, j]] + [x[i]])
                y[i] = np.mean(v[trim : len(v) - trim])
            x = y
        return np.array(out), float(x0[good].mean())

    a, true = run(X0, [5], 60, 0)
    b, _ = run(X0, [5], 60, 1)
    J['liar'] = dict(mean=a.mean(1).tolist(), trim=b.mean(1).tolist(), true=true, trim_spread=float(np.ptp(b[-1])))
    print('liar: mean rule after 10, 30, 60 rounds', r2(a.mean(1)[[10, 30, 60]], 1), 'trimmed', r2(b.mean(1)[[10, 30, 60]], 2), 'spread', round(np.ptp(b[-1]), 3), 'true mean of the nine', round(true, 2))
    g = rng(4)
    e, wide, inside, two = [], [], 0, []
    for _ in range(3000):
        x0 = g.uniform(12, 26, 10)
        z, t = run(x0, [int(g.integers(10))], 60, 1, 100)
        e.append(z[-1].mean() - t)
        wide.append(np.ptp(z[-1]))
        inside += z[-1].max() <= 26 and z[-1].min() >= 12
    for apart in (1, 2, 5):
        q = [run(g.uniform(12, 26, 10), [0, apart], 60, 1, 200)[0][-1] for _ in range(300)]
        two.append([apart, float(np.mean([v.mean() for v in q])), float(np.max([v.max() for v in q]))])
    J['liar'].update(err_mean=float(np.mean(e)), err_abs=float(np.mean(np.abs(e))), err_max=float(np.max(np.abs(e))), agree=float(np.max(wide)), inside=inside / 3000, two=two)
    print('   3000 other teams: error of the trimmed rule: mean %.2f, size %.2f, largest %.2f; largest disagreement %.3f; inside the range %.3f' % (np.mean(e), np.mean(np.abs(e)), np.max(np.abs(e)), np.max(wide), inside / 3000))
    print('   two liars, 1, 2 or 5 places apart: mean of the healthy, highest healthy', two)

if do('stuck'):  # ten robots in a circle drive east together: 0.6 m/s, five rounds per second. After 10 s robot 1 stops for ever
    A = ring(10, 2)
    off = np.array([[2.2 * math.cos(2 * math.pi * i / 10), 2.2 * math.sin(2 * math.pi * i / 10)] for i in range(10)])
    J['stuck'] = {}
    for name, forget in (('others still use its last message', False), ('silent for 2 s: does not count any more', True)):
        x = off.copy()
        for k in range(5 * 130):
            t = k / 5
            B = A.copy()
            if forget and t > 12:
                B[0] = B[:, 0] = 0
            d = x[None] - x[:, None] - (off[None] - off[:, None])
            v = 0.10 * (d * B[..., None]).sum(1) + [0.12, 0]
            if t >= 10:
                v[0] = 0
            x = x + v
        J['stuck'][name] = [float(x[1:, 0].mean() - x[0, 0]), float(np.linalg.norm(x[1:] - x[1:].mean(0) - off[1:] + off[1:].mean(0), axis=1).max())]
        print('stuck:', name, ': after 120 s the nine are on average %.1f m in front of the broken one (72 m would be the full way); largest error in the circle %.2f m' % tuple(J['stuck'][name]))

if do('directed'):
    # one-way connections. (1) a ring of four in which 2 hears two others: the weights are not equal
    n = 10
    x = X0.copy()
    L_ = lap(ring(n)).astype(float)
    L_[0] = 0  # robot 1 speaks, but does not listen
    for k in range(2000):
        x = x - 0.25 * L_ @ x
    print('directed: robot 1 does not listen (it has 14):', r2(x[[0, 4, 9]]))
    A = np.array([[0, 0, 0, 1], [1, 0, 1, 0], [0, 1, 0, 0], [0, 0, 1, 0]])  # A[i, j] = 1: i hears j
    v = np.array([10, 20, 30, 40.0])
    L4 = np.diag(A.sum(1)) - A
    w, V = np.linalg.eig(L4.T.astype(float))
    q = np.real(V[:, np.argmin(np.abs(w))])
    q = q / q.sum()
    y = v.copy()
    for _ in range(4000):
        y = y - 0.25 * L4 @ y
    J['directed'] = dict(weights=q.tolist(), end=float(y[0]), mean=float(v.mean()))
    print('   four robots, 2 hears two:', 'weights', r2(q, 3), 'end', y.round(3), 'weights times values', round(float(q @ v), 3), 'mean', v.mean())

    # push-sum on the same net: everybody shares its value and its weight equally among itself and those who hear it
    s, u = v.copy(), np.ones(4)
    P = np.zeros((4, 4))
    for j in range(4):
        to = [j] + [i for i in range(4) if A[i, j]]
        for i in to:
            P[i, j] = 1 / len(to)
    H = []
    for k in range(40):
        H.append((s / u).copy())
        s, u = P @ s, P @ u
    J['directed']['push'] = [h.tolist() for h in H]
    print('   push-sum after 5, 10, 20 rounds', [r2(H[k]) for k in (5, 10, 20)], 'first rounds within 0.1:', next(k for k in range(40) if np.abs(H[k] - v.mean()).max() < 0.1))

    # (2) losses: each direction is lost on its own. The ten thermometers still agree, but not exactly on 19.0
    g = rng(6)
    J['lossy'] = {}
    for p in (0.0, 0.3, 0.5, 0.8):
        end, T = [], []
        for _ in range(2000):
            x, k = X0.copy(), 0
            while np.ptp(x) > 0.1:
                got = ring(n) * (g.random((n, n)) >= p)
                x = x + (got @ x - got.sum(1) * x) / 3  # average of three; the weight of a missing value stays with me
                k += 1
            end.append(x.mean())
            T.append(k)
        J['lossy'][str(p)] = dict(mean=float(np.mean(end)), sd=float(np.std(end)), lo=float(np.percentile(end, 2.5)), hi=float(np.percentile(end, 97.5)), rounds=float(np.mean(T)))
        print('   loss', p, {a: round(b, 2) for a, b in J['lossy'][str(p)].items()})

    # (3) connections that come and go: two halves that are never connected inside one round, but every half round meets
    odd, even = np.zeros((n, n), int), np.zeros((n, n), int)
    for i in range(0, n, 2):
        odd[i, (i + 1) % n] = odd[(i + 1) % n, i] = 1
        even[(i + 1) % n, (i + 2) % n] = even[(i + 2) % n, (i + 1) % n] = 1
    pieces = lambda A: len({tuple(sorted(np.where(hops(A, i) >= 0)[0])) for i in range(n)})
    x, k, tr = X0.copy(), 0, [X0.tolist()]
    while np.abs(x - 19).max() > 0.1:
        x = x - 0.5 * lap(odd if k % 2 == 0 else even) @ x
        k += 1
        tr.append(x.tolist())
    J['switch'] = dict(rounds=k, pieces=[pieces(odd), pieces(even)], trace=tr)
    print('   pairs that change:', pieces(odd), 'pieces in every round, still agreed after', k, 'rounds')
    T = []
    for _ in range(2000):  # in every round one pair of neighbours in the ring meets, drawn by chance
        x, k = X0.copy(), 0
        while np.abs(x - 19).max() > 0.1:
            i = int(g.integers(n))
            j = (i + 1) % n
            x[i] = x[j] = (x[i] + x[j]) / 2
            k += 1
        T.append(k)
    J['switch']['one_pair'] = [float(np.mean(T)), int(np.percentile(T, 5)), int(np.percentile(T, 95))]
    print('   one random pair of the ring in each round:', J['switch']['one_pair'], 'meetings')

if do('chain'):  # eight robots in a row: the first one brakes for a moment; each one looks only at the one in front, with delay

    def chain(n=8, look='front', dt=0.05, T=60, delay=0.5, k1=0.3, k2=1.0, dip=0.4):
        m = int(T / dt)
        g = 2.0
        x = np.array([-g * i for i in range(n)], float)
        v = np.ones(n)
        H = [(x.copy(), v.copy())]
        Xs = []
        D = int(delay / dt)
        for k in range(m):
            t = k * dt
            ox, ov = H[max(0, len(H) - 1 - D)]
            a = np.zeros(n)
            v[0] = 1 - dip * math.exp(-(((t - 6) / 1.2) ** 2))
            for i in range(1, n):
                a[i] = k1 * (ox[i - 1] - ox[i] - g) + k2 * (ov[i - 1] - ov[i])
                if look == 'leader':
                    a[i] = 0.5 * a[i] + 0.5 * (k1 * (ox[0] - ox[i] - g * i) + k2 * (ov[0] - ov[i]))
            v[1:] += a[1:] * dt
            v[1:] = np.maximum(v[1:], 0)
            x = x + v * dt
            H.append((x.copy(), v.copy()))
            Xs.append((t, x.copy(), v.copy()))
        return Xs

    for look in ('front', 'leader'):
        S = chain(look=look)
        V = np.array([s[2] for s in S])
        Xx = np.array([s[1] for s in S])
        gap = Xx[:, :-1] - Xx[:, 1:]
        print('chain', look, 'min speed', r2(V.min(0)), 'min gap (front to front)', r2(gap.min(0)))
        J['chain_' + look] = dict(vmin=V.min(0).tolist(), gap=gap.min(0).tolist(), V=V[::10].tolist())
    # how strongly one robot passes on a wave of the frequency w: |G|
    w = np.linspace(0.01, 4, 4000)
    G = lambda d, k1=0.3, k2=1.0: (lambda z: z / ((1j * w) ** 2 + z))((k2 * 1j * w + k1) * np.exp(-1j * w * d))
    J['string'] = {}
    for d in (0.0, 0.25, 0.5):
        q = np.abs(G(d))
        half = q / 2  # with the message of the first robot: X_i = G (X_front + X_first) / 2
        J['string'][str(d)] = dict(peak=float(q.max()), at=float(w[q.argmax()]), period=float(2 * math.pi / w[q.argmax()]), after7=float(q.max() ** 7), half=float(half.max()))
        print('   delay', d, 's: one robot makes the wave', J['string'][str(d)])
    J['string']['w'] = w[::20].tolist()
    J['string']['front'] = np.abs(G(0.5))[::20].tolist()
    H, Hi = [], np.ones_like(w, complex)
    for i in range(7):
        Hi = G(0.5) * (Hi + 1) / 2
        H.append(float(np.abs(Hi).max()))
    J['string']['leader_peaks'] = H
    print('   with the first robot: largest factor for robot 2 to 8', r2(H))

if do('ants'):  # the simulation of the animation, 1000 times. L: steps of the two ways

    def ants(seed, fade=0.985, T=420, L=(30, 60), N=40, more=0):
        """after T steps the short way is blocked in the middle: who takes it must turn round and leaves no scent. Returns the share
        on the short way at T, and how many steps later 90 % of the ants are on the long way (None: not within 'more' steps)"""
        g = random.Random(seed)
        ph, A, share, at = [1.0, 1.0], [], [], None
        for t in range(T + more):
            if t % 3 == 0 and len(A) < N:
                A.append([0, 0, True])
            for a in A:
                if a[1] == 0:
                    p0, p1 = (ph[0] + 0.6) ** 2, (ph[1] + 0.6) ** 2
                    a[0] = 0 if g.random() < p0 / (p0 + p1) else 1
                    a[2] = t < T or a[0] == 1  # does it get through?
                a[1] += 1
                if a[1] >= L[a[0]]:
                    ph[a[0]] += 0.35 if a[2] else 0
                    a[1] = 0
            ph = [max(p * fade, 0.02) for p in ph]
            s = sum(a[0] == 0 for a in A) / len(A)
            if t < T:
                share.append(s)
            elif s <= 0.1:
                return float(np.mean(share[-24:])), t - T
        return float(np.mean(share[-24:])), None

    J['ants'] = {}
    for f in (0.985, 0.997, 1.0):
        q = [ants(s, f, more=4000) for s in range(1000 if f != 1.0 else 200)]
        a, b = np.array([v[0] for v in q]), [v[1] for v in q]
        c = [v for v in b if v is not None]
        J['ants'][str(f)] = dict(short=float((a > 0.9).mean()), long=float((a < 0.1).mean()), change=float(np.mean(c)) if c else None, changed=len(c) / len(b))
        print('ants, scent kept per step', f, J['ants'][str(f)])

if do('show') and os.path.exists('/tmp/robotics/E1/show.npz'):  # the light show: who flies where?
    from scipy.optimize import linear_sum_assignment as lsa

    Z = np.load('/tmp/robotics/E1/show.npz')
    Pa, Pb = Z['Pa'] * 0.21, Z['Pb'] * 0.21
    n = len(Pa)
    D = np.linalg.norm(Pa[:, None] - Pb[None], axis=2)
    pair = lambda Q: float((np.linalg.norm(Q[:, None] - Q[None], axis=2) + np.eye(n) * 99).min())

    def gap(idx):  # exact: the smallest distance of two points that move on straight lines at the same time
        a = Pa[:, None] - Pa[None]
        b = (Pb[idx][:, None] - Pb[idx][None]) - a
        u = np.clip(-(a * b).sum(2) / np.maximum((b * b).sum(2), 1e-12), 0, 1)
        return float((np.linalg.norm(a + u[..., None] * b, axis=2) + np.eye(n) * 99).min())

    g = rng(0)
    R = [(D[range(n), q].mean(), D[range(n), q].max(), gap(q)) for q in (g.permutation(n) for _ in range(300))]
    _, best = lsa(D**2)
    _, short = lsa(D)
    f = lambda q: dict(mean=float(D[range(n), q].mean()), longest=float(D[range(n), q].max()), gap=gap(q))
    J['show'] = dict(chance=dict(mean=float(np.mean([a[0] for a in R])), longest=float(np.mean([a[1] for a in R])), gap=float(np.mean([a[2] for a in R])), gap_most=float(max(a[2] for a in R))), squares=f(best), lengths=f(short), still=[pair(Pa), pair(Pb)], size=[float(np.ptp(Pa, 0).max()), float(np.ptp(Pb, 0).max())])
    print('show', json.dumps(J['show']))

if do('robust'):  # is the ring with four neighbours robust enough? r-robust: of two groups without a common member, at least one has a member with r neighbours outside its group
    from itertools import product

    def robust(A):
        n, best = len(A), 99
        M = [sum(1 << j for j in range(n) if A[i, j]) for i in range(n)]
        for z in product((0, 1, 2), repeat=n):
            g = [sum(1 << i for i in range(n) if z[i] == k) for k in (1, 2)]
            if g[0] and g[1]:
                best = min(best, max(max(bin(M[i] & ~q).count('1') for i in range(n) if q >> i & 1) for q in g))
        return best

    J['robust'] = dict(two=robust(ring(10)), four=robust(ring(10, 2)), six=robust(ring(10, 3)))
    print('robust: ring with 2, 4, 6 neighbours', J['robust'])
    A = ring(10, 3)  # two liars, 1 value is thrown away on each side, or 2
    g = rng(5)

    def spread(A, bad, trim, m=200):
        x0 = g.uniform(12, 26, 10)
        x = x0.copy()
        for k in range(m):
            x[bad] = 60
            y = x.copy()
            for i in range(10):
                if i not in bad:
                    v = sorted([x[j] for j in range(10) if A[i, j]] + [x[i]])
                    y[i] = np.mean(v[trim : len(v) - trim])
            x = y
        return max(x[i] for i in range(10) if i not in bad)

    def wmsr(k, a, f, m=200):  # the rule of LeBlanc et al.: my own value always stays, of the others at most f higher and f lower ones go
        A, bad = ring(10, k), [0, a]
        x = g.uniform(12, 26, 10)
        for _ in range(m):
            x[bad] = 60
            y = x.copy()
            for i in range(10):
                if i not in bad:
                    v = [x[j] for j in range(10) if A[i, j]]
                    up, down = sorted(q for q in v if q > x[i]), sorted(q for q in v if q < x[i])
                    keep = [x[i]] + [q for q in v if q == x[i]] + up[: max(0, len(up) - f)] + down[f:]
                    y[i] = np.mean(keep)
            x = y
        q = [x[i] for i in range(10) if i not in bad]
        return max(q), max(q) - min(q)

    J['robust']['two_liars_paper'] = {}
    for k, f in ((2, 1), (3, 1), (3, 2), (4, 2)):
        z = [wmsr(k, a, f) for a in range(1, 6) for _ in range(100)]
        J['robust']['two_liars_paper'][f'{2 * k} neighbours, f = {f}'] = [float(max(q[0] for q in z)), float(max(q[1] for q in z))]
    print('   rule of the paper, two liars: highest healthy value, largest disagreement', J['robust']['two_liars_paper'])
    # the same rule, one wrong robot, four neighbours: the 3,000 teams of the part 'liar', so that both rules can be compared
    def paper(x0, bad, f=1, m=100):
        A, x = ring(10, 2), x0.copy()
        for _ in range(m):
            x[bad] = 60
            y = x.copy()
            for i in range(10):
                if i not in bad:
                    v = [x[j] for j in range(10) if A[i, j]]
                    up, down = sorted(q for q in v if q > x[i]), sorted(q for q in v if q < x[i])
                    y[i] = np.mean([x[i]] + [q for q in v if q == x[i]] + up[: max(0, len(up) - f)] + down[f:])
            x = y
        good = [i for i in range(10) if i not in bad]
        return x[good], x0[good]

    dice, e, inside = rng(4), [], 0
    for _ in range(3000):
        x0 = dice.uniform(12, 26, 10)
        x, start_ = paper(x0, [int(dice.integers(10))])
        e.append(abs(x.mean() - start_.mean()))
        inside += x.max() <= start_.max() + 1e-9 and x.min() >= start_.min() - 1e-9
    J['robust']['paper_3000'] = dict(err_abs=float(np.mean(e)), err_max=float(max(e)), inside=inside / 3000)
    J['robust']['paper_ten'] = float(paper(X0, [5], m=200)[0].mean())
    dice = rng(6)
    J['robust']['paper_opposite'] = float(np.mean([paper(dice.uniform(12, 26, 10), [0, 5], m=200)[0].mean() for _ in range(300)]))
    print('   rule of the paper, one wrong robot, 3,000 teams: error, largest error, inside', J['robust']['paper_3000'], '| ten thermometers', J['robust']['paper_ten'],
          '| two wrong robots opposite each other, 300 teams: average of the healthy', J['robust']['paper_opposite'])
    # two groups of three, everybody hears the whole other group: the simple rule swaps the values for ever, the rule of the paper agrees
    v = np.array([0, 0, 0, 1, 1, 1.0])
    print('   two groups of three, simple rule, one round:', [float(np.mean(sorted([v[i], *v[[j for j in range(6) if (j < 3) != (i < 3)]]])[1:-1])) for i in range(6)])
    J['robust']['two_liars'] = {f'{2 * k} neighbours, trim {q}': float(max(spread(ring(10, k), [0, a], q) for a in range(1, 6) for _ in range(100))) for k, q in ((2, 1), (3, 1), (3, 2), (4, 2))}
    print('   two liars, highest healthy value (the healthy began between 12 and 26):', J['robust']['two_liars'])

if do('robust2'):  # (r, s)-robustness of LeBlanc et al. (2013). For a net that does not change, with at most f wrong robots in the whole net
    # that tell ALL their neighbours the same value: trimming f values works exactly if the net is (f+1, f+1)-robust (theorem 1).
    # If a wrong robot can tell each neighbour another value: exactly if the net of the healthy robots alone is (f+1)-robust (theorem 4)
    from itertools import product

    def largest_s(A, r):
        n, s = len(A), len(A)
        M = [sum(1 << j for j in range(n) if A[i, j]) for i in range(n)]
        for z in product((0, 1, 2), repeat=n):
            q = [sum(1 << i for i in range(n) if z[i] == k) for k in (1, 2)]
            if q[0] and q[1]:
                a, b = [sum(bin(M[i] & ~u).count('1') >= r for i in range(n) if u >> i & 1) for u in q]
                if a < bin(q[0]).count('1') and b < bin(q[1]).count('1'):
                    s = min(s, a + b)
        return s

    J['robust2'] = {str(2 * k): {str(r): largest_s(ring(10, k), r) for r in (2, 3)} for k in (1, 2, 3)}
    print('robust2: neighbours, then for r = 2 and 3 the largest s with which the net is (r, s)-robust', J['robust2'])

    def r_robust(A):
        n, best = len(A), 99
        M = [sum(1 << j for j in range(n) if A[i, j]) for i in range(n)]
        for z in product((0, 1, 2), repeat=n):
            q = [sum(1 << i for i in range(n) if z[i] == k) for k in (1, 2)]
            if q[0] and q[1]:
                best = min(best, max(max(bin(M[i] & ~u).count('1') for i in range(n) if u >> i & 1) for u in q))
        return best

    healthy = lambda A, bad: A[np.ix_([i for i in range(10) if i not in bad], [i for i in range(10) if i not in bad])]
    J['byzantine'] = {}
    for k, f in ((1, 1), (2, 1), (3, 1), (3, 2), (4, 2)):
        worst = min(r_robust(healthy(ring(10, k), bad)) for bad in ([(0,)] if f == 1 else [(0, a) for a in range(1, 6)]))
        J['byzantine'][f'{2 * k} neighbours, f = {f}'] = [worst, worst >= f + 1]
    print('   wrong robots that tell each neighbour another value: robustness of the healthy net, enough?', J['byzantine'])
    # the example for the notes: six neighbours, f = 2, robots 1 and 6 tell every neighbour what it already believes
    x = np.array([9, 0, 0, 0, 0, 9, 1, 1, 1, 1.0])
    A = ring(10, 3)
    for _ in range(500):
        y = x.copy()
        for i in (1, 2, 3, 4, 6, 7, 8, 9):
            v = [x[i] if j in (0, 5) else x[j] for j in range(10) if A[i, j]]
            up, down = sorted(q for q in v if q > x[i]), sorted(q for q in v if q < x[i])
            y[i] = np.mean([x[i]] + [q for q in v if q == x[i]] + up[: max(0, len(up) - 2)] + down[2:])
        x = y
    print('   six neighbours, f = 2, two robots that tell each side something else: after 500 rounds', x[[1, 2, 3, 4, 6, 7, 8, 9]].tolist())

if do('chords'):  # a ring of 40 robots with a few random long links, rule with Metropolis weights
    g = rng(21)
    J['chords'] = {}
    for extra in (0, 2, 4, 8):
        out = []
        for _ in range(1000):
            A = ring(40).astype(float)
            while A.sum() / 2 < 40 + extra:
                i, j = g.integers(0, 40, 2)
                if i != j:
                    A[i, j] = A[j, i] = 1
            d = A.sum(1)
            W = np.where(A > 0, 1 / (1 + np.maximum.outer(d, d)), 0)
            W += np.diag(1 - W.sum(1))
            x = g.uniform(12, 26, 40)
            m, k = x.mean(), 0
            while abs(x - m).max() > 0.1:
                x, k = W @ x, k + 1
            out.append(k)
        J['chords'][str(extra)] = [float(np.mean(out)), int(np.percentile(out, 5)), int(np.percentile(out, 95))]
    print('chords: ring of 40 and random links, rounds (mean, 5%, 95%)', J['chords'])

if do('torus'):  # connectivity without edges of the field, and with more robots, against the formula of Gupta and Kumar
    g = rng(10)
    J['torus'] = {}
    for n in (20, 60, 200, 600):
        f = lambda c: 10 * math.sqrt((math.log(n) + c) / (math.pi * n))
        half = f(-math.log(math.log(2)))
        res = []
        for wrap in (False, True):
            lo, hi = 0.5 * half, 2.2 * half
            for _ in range(9):
                r, ok = (lo + hi) / 2, 0
                M = 400 if n < 300 else 150
                for _ in range(M):
                    P = g.random((n, 2)) * 10
                    d = np.abs(P[:, None] - P[None])
                    d = np.minimum(d, 10 - d) if wrap else d
                    D = np.sqrt((d**2).sum(2))
                    ok += (hops((D < r) & (D > 0)) >= 0).all()
                lo, hi = (r, hi) if ok < M / 2 else (lo, r)
            res.append((lo + hi) / 2)
        J['torus'][str(n)] = [half, *map(float, res)]
        print('torus: n', n, 'range for one half: formula %.2f, field %.2f, field without edges %.2f' % tuple(J['torus'][str(n)]), flush=True)

if do('meet'):  # how well does one meeting put the map of B into place? A measures B with 5 cm and 2 degrees. Two meetings: 10 m apart
    g = rng(11)
    M = 20000
    E1, E2 = [], []
    room = np.array([30.0, 0.0])
    for _ in range(M):
        th = g.normal(0, math.radians(2))
        E1.append(np.linalg.norm([30 * math.cos(th) - 30 + g.normal(0, 0.05), 30 * math.sin(th) + g.normal(0, 0.05)]))
        # two meetings at (0, 0) and (10, 0): the angle now follows from the two places
        a, b = g.normal(0, 0.05, 2), np.array([10.0, 0]) + g.normal(0, 0.05, 2)
        d = b - a
        th = math.atan2(d[1], d[0])
        w = [1 / (math.sqrt(2) * 0.05 / 10) ** 2, 1 / math.radians(2) ** 2, 1 / math.radians(2) ** 2]
        th = (w[0] * th + w[1] * g.normal(0, math.radians(2)) + w[2] * g.normal(0, math.radians(2))) / sum(w)
        m = (a + b) / 2
        E2.append(np.linalg.norm(m + 25 * np.array([math.cos(th), math.sin(th)]) - room))
    rms = lambda v: float(np.sqrt(np.mean(np.square(v))))
    J['meet'] = dict(one=rms(E1), two=rms(E2), formula=[math.hypot(math.sqrt(2) * 0.05, 30 * math.radians(2))])
    print('meet: error of a room 30 m away, one meeting %.2f m, two meetings %.2f m' % (J['meet']['one'], J['meet']['two']), J['meet']['formula'])

if do('shapley'):  # 10 boxes: 4 only A can carry, 3 only B, 1 only D, 2 can be carried by C or D
    from itertools import permutations

    v = lambda S: 4 * ('A' in S) + 3 * ('B' in S) + ('D' in S) + 2 * ('C' in S or 'D' in S)
    sh = {k: 0.0 for k in 'ABCD'}
    for q in permutations('ABCD'):
        S = ''
        for k in q:
            sh[k] += (v(S + k) - v(S)) / 24
            S += k
    J['shapley'] = dict(all=v('ABCD'), without={k: v('ABCD'.replace(k, '')) for k in 'ABCD'}, difference={k: v('ABCD') - v('ABCD'.replace(k, '')) for k in 'ABCD'}, shapley=sh)
    print('shapley', J['shapley'])

# ════════ E1.5
if do('maps'):
    J['maps'] = dict(angle={d: 30 * math.sin(math.radians(d)) for d in (1, 2, 5)}, scan=360 * 2, print=512 * 4, way=1000 * 24, picture=640 * 480, grid=2000 * 2000)
    print('maps', J['maps'], 'picture / fingerprint', 640 * 480 / 2048)
    o = [math.log(0.7 / 0.3) * k for k in range(1, 6)]
    print('   echo', [round(v, 2) for v in o], [round(100 / (1 + math.exp(-v)), 1) for v in o])

if do('team'):  # n robots measure one place. Every robot has its own error (1 m) and all share one error (1 m), for example the same shifted map
    J['team'] = [[n, 1 / math.sqrt(n), math.sqrt(1 / n + 0), math.sqrt(1 + 1 / n), math.sqrt(2 / n)] for n in (1, 2, 5, 10, 20, 50, 100)]
    print('team: n, claimed if all errors were independent (1.41/sqrt n), true')
    for n, _, _, true, claim in J['team']:
        print('  ', n, round(claim, 2), round(true, 2))
    g = rng(8)
    q = (g.normal(0, 1, (100000, 1)) + g.normal(0, 1, (100000, 10)).copy()).mean(1)
    print('   checked with 100,000 teams of ten:', round(float(q.std()), 3))

if do('ci'):  # two robots fuse what they know, although a part of it is the same
    # (1) two ellipses that cross: covariance intersection for different correlations
    Pa, Pb = np.array([[4.0, 0.0], [0.0, 0.5]]), np.array([[0.7, 0.4], [0.4, 3.0]])
    inv = np.linalg.inv
    ci = lambda w: inv(w * inv(Pa) + (1 - w) * inv(Pb))
    W = np.linspace(0, 1, 1001)
    wt = W[int(np.argmin([np.trace(ci(w)) for w in W]))]
    wd = W[int(np.argmin([np.linalg.det(ci(w)) for w in W]))]
    C = ci(wt)
    naive = inv(inv(Pa) + inv(Pb))
    La, Lb = np.linalg.cholesky(Pa), np.linalg.cholesky(Pb)
    worst, bad = -9, 0
    g = rng(9)
    for _ in range(20000):  # any correlation that is possible: cross covariance La K Lb^T with |K| <= 1
        U, _, Vt = np.linalg.svd(g.normal(size=(2, 2)))
        X = La @ (U @ np.diag(g.choice([1.0, g.random()], 2)) @ Vt) @ Lb.T
        Ka, Kb = C @ (wt * inv(Pa)), C @ ((1 - wt) * inv(Pb))
        true = Ka @ Pa @ Ka.T + Kb @ Pb @ Kb.T + Ka @ X @ Kb.T + Kb @ X.T @ Ka.T
        worst = max(worst, np.linalg.eigvalsh(true - C).max())
        Na, Nb = naive @ inv(Pa), naive @ inv(Pb)
        t2 = Na @ Pa @ Na.T + Nb @ Pb @ Nb.T + Na @ X @ Nb.T + Nb @ X.T @ Na.T
        bad += np.linalg.eigvalsh(t2 - naive).max() > 1e-9
    J['ci'] = dict(Pa=Pa.tolist(), Pb=Pb.tolist(), w_trace=float(wt), w_det=float(wd), C=C.tolist(), naive=naive.tolist(), worst=float(worst), naive_too_small=bad / 20000)
    print('ci: weight (trace)', wt, '(det)', wd, 'trace A, B, CI, naive', *(round(float(np.trace(M)), 2) for M in (Pa, Pb, C, naive)), 'largest eigenvalue of true - CI over 20,000 correlations', round(worst, 6), 'naive too small in', bad / 20000)
    # (2) ten robots in a ring, one place (one number). Everybody measures once (1 m). Then they fuse with both neighbours, round after round
    # Both rules give the plain average of the three estimates, because all claims are equal. So the real error after k rounds is
    # exactly the length of one row of W^k. Only the claims differ: divided by the root of 3 in every round, or always 1 m
    # (covariance intersection of three with equal weights; for equal matrices all weights give the same claim, but not the same estimate: the real error below belongs to equal weights)
    W = (np.eye(10) + ring(10)) / 3
    real = [float(np.linalg.norm(np.linalg.matrix_power(W, k)[0])) for k in range(31)]
    team = lambda rule: [(3 ** (-k / 2) if rule == 'naive' else 1.0, real[k]) for k in range(31)]

    J['echo'] = dict(naive=team('naive'), ci=team('ci'), best=1 / math.sqrt(10))
    for k in (0, 1, 2, 5, 10, 20):
        print('   round', k, 'naive: claims %.4f, is wrong by %.3f' % J['echo']['naive'][k], '| CI: claims %.3f, is wrong by %.3f' % J['echo']['ci'][k])
    print('   best possible', round(1 / math.sqrt(10), 3))
    # (3) labels: every measurement carries the number of the robot. In a ring everybody has all ten after 5 rounds
if do('vote'):  # log-odds with weights: the same trick for a cell of a map
    l = math.log(0.7 / 0.3)
    p = lambda v: round(100 / (1 + math.exp(-v)), 1)
    print('vote: two robots with 70 %: added', p(2 * l), 'weighted (0.5, 0.5)', p(l), '; 70 % and 90 %, weights 0.5:', p(0.5 * l + 0.5 * math.log(9)), 'added', p(l + math.log(9)))

json.dump(J, open(FILE, 'w'))
