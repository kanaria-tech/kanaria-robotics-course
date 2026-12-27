"""All numbers of lecture C8 that can be calculated exactly, and the simulations that check them. Writes C8/C8_numbers.json.
    .venv/bin/python C8/C8_numbers.py            everything (about 1 minute)
    .venv/bin/python C8/C8_numbers.py museum     only this part
The exploration of unknown buildings and the next best view have their own file: C8_explore.py"""
import json
import os
import sys
from functools import lru_cache
from math import comb, erf, exp, inf, log, log2, sqrt

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/C8', ROOT + '/C5']
from C8_model import ASK, EYE, H, LEAVE, LOOK, WRONG, Best, bayes, belief, fixed, follow, gain, limit, race  # noqa: E402

OUT = ROOT + '/C8/C8_numbers.json'
part = sys.argv[1:]
do = lambda n: not part or n in part
R = json.load(open(OUT)) if os.path.exists(OUT) else {}
r2 = lambda x, n=2: round(float(x), n)


def quantiles(dist, level=0.95):
    """mean, the bill that is not passed on `level` of the evenings, and the mean of the worst 1 - level (CVaR)"""
    d = sorted(dist.items())
    mean = sum(c * p for c, p in d)
    s, q = 0.0, None
    for c, p in d:
        s += p
        if q is None and s >= level - 1e-12:
            q = c
    left, tail = 1 - level, 0.0
    for c, p in reversed(d):
        t = min(p, left)
        tail += t * c
        left -= t
        if left <= 1e-15:
            break
    return mean, q, tail / (1 - level)


if do('museum'):
    M = R['museum'] = {}
    M['belief_by_lead'] = {k: r2(100 * belief(k), 3) for k in range(0, 7)}
    M['stop_at_lead'] = {k: dict(price=r2(p), wrong=r2(100 * e, 3), looks=r2(n)) for k in range(1, 8) for p, e, n in [race(k)]}
    M['fixed_number'] = {n: dict(price=r2(p), wrong=r2(100 * e, 2)) for n in range(1, 13, 2) for p, e in [fixed(n)]}
    B = Best()
    M['best'] = dict(price=r2(B.V[0]), borders=B.borders(), rounds=B.rounds, V={k: r2(B.V[k]) for k in range(-4, 5)}, now={k: r2(B.stop[k]) for k in range(-4, 5)})
    M['price_of_a_mistake'] = {m: dict(lead=min(range(1, 12), key=lambda k: race(k, wrong=m)[0]), price=r2(Best(wrong=m).V[0]), wrong=r2(100 * race(min(range(1, 12), key=lambda k: race(k, wrong=m)[0]), wrong=m)[1], 3),
                                       looks=r2(race(min(range(1, 12), key=lambda k: race(k, wrong=m)[0]), wrong=m)[2])) for m in (60, 120, 300, 600, 1200, 3000, 6000, 60000)}
    M['camera'] = {e: dict(best=r2(Best(eye=e).V[0]) if e > 0.5 else 300.0, bits=r2(gain(0.5, e), 3),
                           lead=(lambda q: q[1] + 1 if q else 0)(Best(eye=e).borders()) if e > 0.5 else 0) for e in (0.5, 0.55, 0.6, 0.65, 0.7, 0.75, 0.8, 0.85, 0.9, 0.95, 0.99)}
    M['prior'] = {s: dict(price=r2(Best(start=s).V[0]), first=Best(start=s).act(0)) for s in (0.5, 0.58, 0.8, 0.9, 0.95, 0.97, 0.98, 0.99)}
    # the exact border of the belief above which it goes at once: more() < now() on a fine grid of beliefs
    grid = [i / 1000 for i in range(500, 1000)]
    look_until = max(s for s in grid if Best(start=s, N=30).act(0) == 'look')
    M['looks_up_to_belief'] = look_until
    M['one_more_look'] = {k: dict(now=r2(min(belief(k), 1 - belief(k)) * WRONG),
                                  after=r2(sum(q * min(b, 1 - b) * WRONG for q, b in ((belief(k) * EYE + (1 - belief(k)) * (1 - EYE), belief(k + 1)), (belief(k) * (1 - EYE) + (1 - belief(k)) * EYE, belief(k - 1))))))
                          for k in (0, 1, 2, 3)}
    # asking
    M['ask_border'] = {m: r2(100 * (1 - ASK / m), 1) if m > ASK else None for m in (120, 300, 600, 1200, 9000)}
    M['ask_border_if_mistake_half_double'] = [r2(100 * (1 - ASK / m), 1) for m in (300, 1200)]
    M['give_up_border'] = r2(100 * (1 - LEAVE / WRONG), 1)
    M['camera_where_asking_wins'] = next(e / 1000 for e in range(500, 900) if Best(eye=e / 1000, exits=(ASK,)).V[0] < ASK - 1e-6)
    M['camera_where_looking_beats_giving_up'] = next(e / 1000 for e in range(501, 900) if Best(eye=e / 1000, exits=(LEAVE,), N=80).V[0] < LEAVE - 1e-6)
    # a plan with looks, asking and going: hint 80%, somebody answers in 50 s
    for name, st, ask in (('hint80_ask50', 0.8, 50), ('hint80_ask30', 0.8, 30), ('hint80_ask90', 0.8, 90), ('hint58_ask50', 0.58, 50)):
        b = Best(start=st, exits=(ask,))
        M[name] = dict(price=r2(b.V[0]), acts={k: b.act(k) for k in range(-6, 5)}, now=r2(b.stop[0]), belief={k: r2(100 * b.b[k], 1) for k in range(-3, 5)})
    # distributions
    for k in (1, 2, 3, 4, 5):
        d = follow(limit(belief(k) - 1e-9))
        mean, q, c = quantiles(d['dist'])
        M.setdefault('risk', {})[k] = dict(mean=r2(mean), q95=q, cvar95=r2(c), wrong=r2(100 * d['wrong'], 3), sd=r2(sqrt(sum(p * (x - mean) ** 2 for x, p in d['dist'].items()))),
                                           dist={int(x): r2(100 * p, 2) for x, p in sorted(d['dist'].items()) if p > 5e-4})
    # looks with a common mistake, a camera that is trusted too much
    M['same_place'] = {k: (lambda d: dict(price=r2(d['price']), wrong=r2(100 * d['wrong'], 2), says=r2(100 * belief(k), 2)))(follow(limit(belief(k) - 1e-9), misled=0.10)) for k in (2, 3, 4, 5)}
    M['trusted_too_much'] = {e: (lambda d: dict(price=r2(d['price']), wrong=r2(100 * d['wrong'], 2), best_with_the_true_number=r2(Best(eye=e).V[0])))(follow(limit(belief(3) - 1e-9), eye=e, trust=EYE)) for e in (0.6, 0.65, 0.7, 0.75, 0.8)}
    M['calibration_after_5_looks'] = {'says': [r2(100 * belief(k), 1) for k in (1, 3, 5)], 'right_if_70': [r2(100 * belief(k, 0.70), 1) for k in (1, 3, 5)], 'right_if_65': [r2(100 * belief(k, 0.65), 1) for k in (1, 3, 5)]}
    M['branches'] = {n: 2 ** n for n in (1, 2, 3, 5, 10, 20)}

if do('more'):
    # questions of the audit: may the robot ask after a fixed number of looks? Is it cheaper to mix two rules under a limit? Does the order of two looks matter?
    X = R['more'] = {}
    def bought(n, ask):
        """n looks in any case, then the cheapest end: go to the likelier hall, or ask"""
        s = n * LOOK
        for k in range(n + 1):
            p_n, p_s = 0.5 * comb(n, k) * EYE ** k * (1 - EYE) ** (n - k), 0.5 * comb(n, k) * (1 - EYE) ** k * EYE ** (n - k)
            s += min(WRONG * min(p_n, p_s), ask * (p_n + p_s))
        return s
    X['fixed_then_ask_or_go'] = {n: r2(bought(n, ASK), 1) for n in range(0, 10)}
    X['fixed_then_go'] = {n: r2(bought(n, inf), 1) for n in range(1, 12)}
    at_lead = {k: follow(limit(belief(k) - 1e-9)) for k in (3, 4, 5)}
    for d, k in ((0.01, 3), (0.001, 4)):
        a, b = at_lead[k], at_lead[k + 1]
        q = (d - b['wrong']) / (a['wrong'] - b['wrong'])                    # the share that uses the limit completely; a rounded share must be smaller
        low = int(100 * q) / 100
        X[f'limit_{d}'] = dict(share_of_the_smaller_lead=r2(q, 4), price=r2(q * a['price'] + (1 - q) * b['price']),
                               rounded_down=dict(share=low, wrong=r2(100 * (low * a['wrong'] + (1 - low) * b['wrong']), 4), price=r2(low * a['price'] + (1 - low) * b['price'])))
    # one look, then decide: its worth depends on what else the robot may do (belief 50% before the look)
    ends = {'must choose a side': (), 'or give up': (LEAVE,), 'or give up, or ask': (LEAVE, ASK)}
    X['worth_of_one_look'] = {n: dict(now=r2(min(0.5 * WRONG, *e, inf)), after=r2(min((1 - EYE) * WRONG, *e, inf))) for n, e in ends.items()}
    # a camera of 55%, nobody to ask: cheapest plan that ends at a side; cheapest plan with at least one look, if giving up is allowed afterwards
    w, l = Best(eye=0.55, N=120), Best(eye=0.55, exits=(LEAVE,), N=120)
    X['camera_55'] = dict(must_choose_a_side=r2(w.V[0]), at_least_one_look=r2(l.more(0, l.V)), best=r2(l.V[0]))
    X['camera_near_the_border'] = {e: r2(Best(eye=e, N=80).V[0]) for e in (0.72, 0.73)}
    X['best_lead_by_camera'] = {e: Best(eye=e, N=80).borders()[1] + 1 for e in (0.60, 0.65, 0.70, 0.75, 0.80)}

if do('where'):
    # looks of different kinds: exact dynamic program over the pair (answers of kind 1, of kind 2, of kind 3) as log odds
    kinds = {'from here': (0.80, 10), 'near the exhibit': (0.95, 25), 'round the corner': (0.99, 50)}

    def multi(kinds, depth=14, wrong=WRONG):
        ks = list(kinds.values())

        @lru_cache(None)
        def V(o, left):                          # o: odds as a tuple of leads per kind
            b = 1 / (1 + exp(-sum(n * log(e / (1 - e)) for n, (e, _) in zip(o, ks))))
            best, act = min(b, 1 - b) * wrong, 'go'
            if left:
                for i, (e, c) in enumerate(ks):
                    p = b * e + (1 - b) * (1 - e)
                    up, dn = (tuple(x + d * (j == i) for j, x in enumerate(o)) for d in (1, -1))
                    v = c + p * V(up, left - 1)[0] + (1 - p) * V(dn, left - 1)[0]
                    if v < best - 1e-12:
                        best, act = v, list(kinds)[i]
            return best, act
        return V

    W = R['where'] = {}
    W['alone'] = {n: dict(price=r2(Best(eye=e, look=c).V[0]), bits=r2(gain(0.5, e), 3), bits_per_second=r2(gain(0.5, e) / c, 4)) for n, (e, c) in kinds.items()}
    V = multi(kinds)
    W['mix'] = dict(price=r2(V((0, 0, 0), 14)[0]), rule={str(o): V(o, 14)[1] for o in ((0, 0, 0), (1, 0, 0), (2, 0, 0), (0, 1, 0), (1, 1, 0), (1, -1, 0), (2, 1, 0), (2, -1, 0))})
    W['mix_depth_12'] = r2(multi(kinds, 12)((0, 0, 0), 12)[0])
    W['mix_start_with'] = {n: r2(c + V(tuple(int(j == i) for j in range(3)), 13)[0], 4) for i, (n, (e, c)) in enumerate(kinds.items())}
    two = {k: kinds[k] for k in ('from here', 'near the exhibit')}
    W['here_and_near'] = r2(multi(two)((0, 0), 14)[0])
    # eight rooms that look the same: halve, or ask room by room
    W['eight_rooms'] = dict(halve=3, one_by_one=r2(sum(min(i, 7) for i in range(1, 9)) / 8, 3), bits_first_half=1.0, bits_first_room=r2(H((1 / 8, 7 / 8)), 3))
    p = (0.4, 0.4, 0.1, 0.1)
    W['four_places'] = dict(entropy=r2(H(p), 3), bits_one=r2(H((0.4, 0.6)), 3), bits_half=1.0, questions_one_first=r2(0.4 * 1 + 0.4 * 2 + 0.2 * 3, 2), questions_half_first=2.0)
    # much information, no help: a scan that tells at which of 8 places along the hall it stands
    W['no_help'] = dict(bits_place=3.0, bits_camera=r2(gain(0.5), 3), go_now=300.0, after_camera=r2(0.2 * WRONG))
    # the way can be a look. Door 90 cm, robot 50 cm (C3): 20 cm on each side
    touch = lambda s: 1 - erf(0.20 / s / sqrt(2))
    W['door'] = {s: r2(100 * touch(s), 3) for s in (0.05, 0.10, 0.20)}
    W['way'] = dict(straight=dict(time=20, sd=0.20, touch=r2(100 * touch(0.20), 1), price=r2(20 + 60 * touch(0.20), 1)), wall=dict(time=28, sd=0.05, touch=r2(100 * touch(0.05), 3), price=r2(28 + 60 * touch(0.05), 2)))
    # the short way may be closed
    W['closed'] = dict(short=r2(0.7 * 40 + 0.3 * (30 + 30 + 100)), long=100, look_first=r2(5 + 0.7 * 40 + 0.3 * 100), worth=r2(0.7 * 40 + 0.3 * 160 - (0.7 * 40 + 0.3 * 100)))

if do('shortcuts'):
    S = R['shortcuts'] = {}

    def ahead(n, eye, exits=()):
        """looks n steps ahead and then assumes that it has to decide"""
        def V(b, k):
            now = min(b, 1 - b) * WRONG
            now = min((now, *exits))
            if not k:
                return now
            p = b * eye + (1 - b) * (1 - eye)
            return min(now, LOOK + p * V(bayes(b, True, eye), k - 1) + (1 - p) * V(bayes(b, False, eye), k - 1))

        def rule(b, _):
            p = b * eye + (1 - b) * (1 - eye)
            go = {'right': (1 - b) * WRONG, 'left': b * WRONG}
            if exits:
                go['ask'] = exits[0]
            a = min(go, key=go.get)
            return 'look' if LOOK + p * V(bayes(b, True, eye), n - 1) + (1 - p) * V(bayes(b, False, eye), n - 1) < go[a] - 1e-9 else a
        return rule

    def most_likely(b, _):
        return 'right' if b >= 0.5 else 'left'

    def qmdp(b, _):
        """as if the hall became known after the next step: a look then costs 10 s, and nothing more"""
        go = {'right': (1 - b) * WRONG, 'left': b * WRONG, 'ask': ASK}
        a = min(go, key=go.get)
        return 'look' if LOOK < go[a] - 1e-9 else a

    for eye in (0.6, 0.7, 0.8, 0.9, 0.95):
        b = Best(eye=eye, exits=(ASK,))
        S[eye] = dict(best=r2(b.V[0]), most_likely=r2(follow(most_likely, eye=eye)['price']), qmdp=r2(follow(qmdp, eye=eye, most=2000)['price']),
                      **{f'ahead_{n}': r2(follow(ahead(n, eye, (ASK,)), eye=eye)['price']) for n in (1, 2, 3, 4)},
                      sure95=r2(follow(limit(0.95), eye=eye, most=2000)['price']))

if do('wald'):
    W = R['wald'] = {}
    # the same share of mistakes with a fixed number of looks, and with the test that stops by itself
    for k in (2, 3, 4, 5):
        p, e, n = race(k)
        m = next(m for m in range(1, 200, 2) if fixed(m)[1] <= e + 1e-12)
        W[k] = dict(wrong=r2(100 * e, 3), mean_looks=r2(n), fixed_looks=m, fixed_wrong=r2(100 * fixed(m)[1], 3))
    # Wald's formulas for the borders: A = (1 - beta) / alpha
    W['formula_1.54%'] = dict(border=r2(log((1 - 0.0153846) / 0.0153846), 4), step=r2(log(4), 4), lead=r2(log((1 - 0.0153846) / 0.0153846) / log(4), 3))
    # two different prices: "goes right although it is in the south" 600, "goes left although it is in the north" 6000
    b = Best(wrong=(600, 6000))
    W['two_prices'] = dict(price=r2(b.V[0]), borders=b.borders(), goes_right_at=r2(100 * belief(b.borders()[1] + 1), 2), goes_left_at=r2(100 - 100 * belief(b.borders()[0] - 1), 3))

if do('lines'):
    # value lines (alpha vectors) of the museum: every plan of n looks is one straight line over the belief
    def prune(L):
        """Lower envelope over b in [0, 1]. A line is (price if south, price if north): price(b) = a + (c - a) b.
        Sorted by slope, the steepest downhill line last; a line stays if it wins somewhere."""
        L = sorted(set((round(a, 9), round(c, 9)) for a, c in L), key=lambda l: (-(l[1] - l[0]), l[0]))
        out = []                                                   # (line, belief from which it wins)
        for l in L:
            if out and abs((l[1] - l[0]) - (out[-1][0][1] - out[-1][0][0])) < 1e-9:
                continue                                           # the same slope, not lower
            x = 0.0
            while out:
                a, c = out[-1][0]
                x = (l[0] - a) / ((c - a) - (l[1] - l[0]))         # from here on the new line is lower
                if x <= out[-1][1] + 1e-12:
                    out.pop()
                    x = 0.0
                else:
                    break
            if x < 1 - 1e-12:
                out.append((l, x))
        return [l for l, _ in out]

    e, base = EYE, [(WRONG, 0.0), (0.0, WRONG)]                  # go right: 600 in the south, 0 in the north
    L, W, FIRST = base, [], []
    for n in range(1, 13):
        new = [(LOOK + (1 - e) * u[0] + e * v[0], LOOK + e * u[1] + (1 - e) * v[1]) for u in L for v in L]      # after "statue" plan u, after "vase" plan v
        L = prune(base + new)
        W.append(len(L))
        FIRST.append([(r2(a), r2(c)) for a, c in L] if n <= 3 else None)
    at = lambda b: min(a * (1 - b) + c * b for a, c in L)
    R['lines'] = dict(number_after_n_looks=W, at_50=r2(at(0.5)), at_80=r2(at(0.8)), first=FIRST)

if do('search'):
    # Planning with samples: a Monte Carlo tree search on the museum (own program), compared with the exact rule
    rng = np.random.default_rng(8)

    def mcts(b0, sims, c=300.0, depth=12):
        """returns the action at belief b0. The tree is built on answers; hidden hall drawn from the belief"""
        tree = {}

        def rollout(north, b, d):
            """from here on: go to the likelier hall"""
            return (WRONG if (b >= 0.5) != north else 0.0)

        def play(h, b, north, d):
            node = tree.setdefault(h, {'n': 0, 'a': {a: [0, 0.0] for a in ('look', 'right', 'left')}})
            un = [a for a, v in node['a'].items() if v[0] == 0]
            if un:
                a = un[0]
            else:
                a = min(node['a'], key=lambda q: node['a'][q][1] - c * sqrt(log(node['n']) / node['a'][q][0]))
            if a == 'look' and d < depth:
                s = (rng.random() < EYE) == north
                nb = bayes(b, s)
                p = LOOK + (play(h + ('s' if s else 'v'), nb, north, d + 1) if (h + ('s' if s else 'v')) in tree or not un else rollout(north, nb, d))
                if un:
                    tree.setdefault(h + ('s' if s else 'v'), {'n': 0, 'a': {q: [0, 0.0] for q in ('look', 'right', 'left')}})
            else:
                p = LOOK + rollout(north, b, d) if a == 'look' else (0.0 if (a == 'right') == north else WRONG)
            node['n'] += 1
            v = node['a'][a]
            v[0] += 1
            v[1] += (p - v[1]) / v[0]
            return p
        for _ in range(sims):
            play('', b0, rng.random() < b0, 0)
        return min(tree['']['a'], key=lambda q: tree['']['a'][q][1])

    Q = R['search'] = {}

    def price_of(P):
        """exact price and share of mistakes of a robot that at lead k looks, goes right, goes left with the shares P[k]. Start 50%"""
        price, wrong = 0.0, 0.0
        for north in (True, False):
            S_ = {0: 0.5}
            for n in range(300):
                N = {}
                for k, q in S_.items():
                    pl, pr, pe = P[max(-6, min(6, k))]
                    bad = pe if north else pr
                    price += q * (bad * WRONG + pl * LOOK)
                    wrong += q * bad
                    for d, x in ((1, EYE if north else 1 - EYE), (-1, 1 - EYE if north else EYE)):
                        N[k + d] = N.get(k + d, 0) + q * pl * x
                S_ = {k: q for k, q in N.items() if q > 1e-12}
        return price, wrong

    # The search treats the two halls differently: "right" is tried before "left", and at 50% the evening is played to the end in the north.
    # So its choices are measured at each lead from -6 to 6, and not only on one side.
    for sims, reps in ((10, 4000), (100, 4000), (1000, 1000), (10000, 200), (100000, 100)):
        P = {k: np.array([[a == q for q in ('look', 'right', 'left')] for a in (mcts(belief(k), sims) for _ in range(reps))]).mean(0) for k in range(-6, 7)}
        price, wrong = price_of(P)
        # how much would these numbers change if the searches were repeated? Drawn again from the measured shares, 100 times
        again = [price_of({k: rng.multinomial(reps, p) / reps for k, p in P.items()})[0] for _ in range(100)]
        Q[sims] = dict(price=r2(price, 1), usual_error=r2(np.std(again), 1), wrong=r2(100 * wrong, 2), looks_at={k: r2(100 * P[k][0], 1) for k in range(-4, 5)}, repeated=reps)
        print('search', sims, Q[sims], flush=True)

if do('guard'):
    # one guard answers the questions of N robots (the queue of C6.G10). After each answer a robot works 30 minutes on average until its next
    # question; while it waits it has no new one. An answer takes 90 s on average; both times are random (exponential). Exact, and checked with a simulation
    think, serve = 1800.0, ASK

    def answer_time(N):
        p = [1.0]
        for k in range(1, N + 1):                                  # k robots are waiting or being answered
            p.append(p[-1] * (N - k + 1) * serve / think)
        s = sum(p)
        p = [x / s for x in p]
        inside = sum(k * x for k, x in enumerate(p))
        rate = (1 - p[0]) / serve                                   # answers per second
        return inside / rate, 1 - p[0]

    def simulate(N, calls=200000, seed=5):
        import heapq
        r = np.random.default_rng(seed)
        q = [(r.exponential(think), i) for i in range(N)]
        heapq.heapify(q)
        free, tot, m = 0.0, 0.0, 0
        for c in range(calls):
            t, i = heapq.heappop(q)
            free = max(free, t) + r.exponential(serve)
            if c > calls // 10:
                tot, m = tot + free - t, m + 1
            heapq.heappush(q, (free + r.exponential(think), i))
        return tot / m

    R['guard'] = {N: dict(answer=r2(answer_time(N)[0], 1), minutes_between_questions=r2((think + answer_time(N)[0]) / 60, 1), busy=r2(100 * answer_time(N)[1], 1), simulated=r2(simulate(N), 1)) for N in (1, 5, 10, 15, 20, 25, 30, 40)}
    R['guard']['more_than_giving_up_from'] = next(N for N in range(1, 99) if answer_time(N)[0] > LEAVE)

if do('sure'):
    # one evening in ten all looks from one place are wrong together; the single look stays right in 80%
    S = R['sure'] = {}
    good = EYE / 0.9

    def knows(n, m):
        """belief "north" after n answers "statue" and m answers "vase", if the robot knows about the reflection"""
        north = 0.9 * good ** n * (1 - good) ** m + (0.1 if n == 0 else 0.0)
        south = 0.9 * good ** m * (1 - good) ** n + (0.1 if m == 0 else 0.0)
        return north / (north + south)
    S['equal_answers'] = {n: dict(simple=r2(100 * belief(n), 1), knows=r2(100 * knows(n, 0), 1)) for n in range(1, 11)}
    # share of right answers in all pictures of all evenings together (stop at a lead of three). Bad evenings are short, so it is not 80%
    looks_, right_ = 0.0, 0.0
    for p_, w_ in ((good, 0.9), (0.0, 0.1)):
        D_ = {0: w_}
        while sum(D_.values()) > 1e-12:
            looks_, right_ = looks_ + sum(D_.values()), right_ + p_ * sum(D_.values())
            E_ = {}
            for k, q in D_.items():
                for d, x in ((1, p_), (-1, 1 - p_)):
                    if abs(k + d) < 3:
                        E_[k + d] = E_.get(k + d, 0) + q * x
            D_ = E_
    S['all_pictures_together'] = dict(looks=r2(looks_, 3), right=r2(100 * right_ / looks_, 2))
    S['mixed'] = {f'{n}:{m}': dict(simple=r2(100 * belief(n - m), 1), knows=r2(100 * knows(n, m), 1)) for n, m in ((2, 1), (3, 1), (4, 1), (1, 1))}
    # Brier score after five looks: mean squared distance between belief and truth, exact. The camera is right in 65%
    def brier(true, trust):
        s = 0.0
        for k in range(6):
            p = comb(5, k) * true ** k * (1 - true) ** (5 - k)      # k looks are right
            s += p * (1 - belief(2 * k - 5, trust)) ** 2
        return s
    S['brier'] = dict(true80_trust80=r2(brier(.8, .8), 4), true65_trust80=r2(brier(.65, .8), 4), true65_trust65=r2(brier(.65, .65), 4), always_50=0.25)
    # a rule with a chance limit: the share of alarms stays below ...
    S['chance_limit'] = {lim: next(k for k in range(1, 12) if race(k)[1] <= lim) for lim in (0.05, 0.01, 0.001)}

if do('wet'):
    # the wet floor of C5.G18 (C5/C5_part2_code_on_slides.py), solved in three ways, and with a deadline
    STAIRS = {(x, 4) for x in range(2, 9)}
    P = sorted({(x, y) for x in range(11) for y in range(6)} - STAIRS)
    goal, first, FALL = (9, 4), (1, 4), 100.0
    STEPS = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    I = {p: i for i, p in enumerate(P)}

    def result(p, a):
        """list of (probability, next place or None for a fall)"""
        out = []
        for w, m in ((0.8, a), (0.1, (-a[1], a[0])), (0.1, (a[1], -a[0]))):
            q = (p[0] + m[0], p[1] + m[1])
            out.append((w, None if q in STAIRS else q if q in I else p))
        return out

    # a fall costs 100 and the robot stands where it stood, exactly as in C5.G18: the price 100 ends the job there
    n = len(P)
    T = np.zeros((4, n, n))
    C = np.ones((4, n))
    for k, a in enumerate(STEPS):
        for p in P:
            for w, q in result(p, a):
                if q is None:
                    C[k, I[p]] += w * FALL
                else:
                    T[k, I[p], I[q]] += w
    g = I[goal]
    T[:, g] = 0
    C[:, g] = 0
    # 1 value iteration, all places at once
    V, rounds = np.zeros(n), 0
    while True:
        N = (C + T @ V).min(0)
        rounds += 1
        d = abs(N - V).max()
        V = N
        if d < 1e-6:
            break
    # 2 policy iteration
    pi, steps = np.zeros(n, int), 0
    pi[:] = [min(range(4), key=lambda k: abs(p[0] + STEPS[k][0] - goal[0]) + abs(p[1] + STEPS[k][1] - goal[1])) for p in P]
    while True:
        A = np.eye(n) - T[pi, np.arange(n)]
        U = np.linalg.solve(A, C[pi, np.arange(n)])
        steps += 1
        Q = C + T @ U
        new = np.where(Q.min(0) < U - 1e-9, Q.argmin(0), pi)
        if (new == pi).all():
            break
        pi = new
    # 3 linear program: the largest V with V <= price of every step
    from scipy.optimize import linprog
    lp = linprog(-np.ones(n), A_ub=np.vstack([np.eye(n) - T[k] for k in range(4)]), b_ub=C.reshape(-1), bounds=[(None, None)] * n, method='highs')
    # with a deadline: best chance to be there after at most t steps, without a fall
    G = np.zeros(n)
    G[g] = 1
    late, act, equal = {}, {}, {}
    for t_ in range(1, 41):
        Tg = T.copy()
        Tg[:, g, g] = 1
        q = Tg @ G
        act[t_] = STEPS[int(q[:, I[first]].argmax())]
        equal[t_] = [STEPS[k] for k in range(4) if q[k, I[first]] > q[:, I[first]].max() - 1e-9]
        G = q.max(0)
        late[t_] = r2(100 * G[I[first]], 1)
    R['wet'] = dict(price=r2(V[I[first]]), price_policy=r2(U[I[first]]), price_lp=r2(lp.x[I[first]]), rounds_value=rounds, rounds_policy=steps, places=n, conditions=4 * n,
                    deadline={k: late[k] for k in (8, 9, 10, 11, 12, 13, 14, 16, 18, 20, 21, 22, 25, 30, 40)}, first_step={k: equal[k] for k in range(9, 41)})
    # 4 linear program with a limit for the chance of a fall. Unknown: x(s, a), how often on average the robot takes step a in place s.
    # In each place except the goal: how often it leaves = how often it arrives, and the beginning counts as one arrival (b0)
    stay = np.array([p != goal for p in P])
    fall = C - np.where(stay, 1.0, 0.0)[None, :]                     # what a step costs without the 1 for itself: 100 x chance of a fall
    fall = np.where(C > 0, fall, 0.0) / FALL
    flow = np.hstack([np.eye(n)[:, :] - T[k].T for k in range(4)])
    keep = stay
    b0 = np.zeros(n)
    b0[I[first]] = 1
    steps_ = np.hstack([np.where(stay, 1.0, 0.0)] * 4)
    falls_ = np.hstack([fall[k] for k in range(4)])
    # with the price 20 for a fall the cheapest rule of C5.G18 falls often, so a limit changes something
    U_ = R['wet']['with_a_limit'] = {}
    for price_, limit_ in ((100, 1.0), (20, 1.0), (20, 0.05), (20, 0.01), (20, 0.001)):
        a = linprog(steps_ + price_ * falls_, A_ub=falls_[None, :], b_ub=[limit_], A_eq=flow[keep], b_eq=b0[keep], bounds=[(0, None)] * (4 * n), method='highs')
        x = a.x.reshape(4, n) if a.status == 0 else None
        U_[f'fall costs {price_}, limit {limit_}'] = None if x is None else dict(price=r2(a.fun, 3), steps=r2(steps_ @ a.x, 3), fall=r2(100 * falls_ @ a.x, 3), places_with_a_coin=int(((x[:, stay] > 1e-9).sum(0) > 1).sum()))
    R['wet']['first_step_best_average'] = STEPS[int(pi[I[first]])]

json.dump(R, open(OUT, 'w'), indent=1)
print(json.dumps({k: R[k] for k in (part or R) if k in R}, indent=0)[:14000])
