"""All numbers of lecture D5 that do not come from the exercise program itself.
   .venv/bin/python D5/D5_numbers.py [section ...]      -> D5/D5_numbers.json   (a few minutes)

30 robots everywhere (SEED 1 to 30 of the exercise): median, lowest, highest. Exact probabilities where a formula exists."""
import json
import math
import os
import random
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from D5_world import CUPS, K, MIDDLE, Nets, ROOM, STARTS, UNIT, WEEKS, cups, first_day, join, learn, load, many, spread  # noqa: E402

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'D5_numbers.json')
FIRST, SCHOOL, EXAM = first_day()
RED, BLUE = cups(1000, 900001), cups(1000, 900002, blue=1.0)
own = lambda number, seed, **how: many([cups(number, 10_000 * seed + s, **how) for s in range(1, STARTS + 1)])       # each robot meets other cups
part = lambda s, n: {k: v[:, :n] for k, v in s.items()}
S = range(STARTS)


def same():
    """The exercise program and these arrays give the same hand"""
    N = load('network')
    worst = 0
    for seed in (1, 2, 3):
        d = random.Random(seed)
        school, _ = [K.make_cup(d) for _ in range(400)], [K.make_cup(d) for _ in range(200)]
        n = N.Network(d)
        for _ in range(60 * 400):
            n.learn(d.choice(school))
        mine = FIRST.place(BLUE['X'][:50])[seed - 1]
        worst = max(worst, max(abs(n.place(list(x)) - m) for x, m in zip(BLUE['X'][:50], mine)))
    assert worst < 1e-6, worst
    return dict(largest_difference_mm=worst)


def changes():
    """What the network of the first day can still do when the world changes"""
    out = {}
    kinds = {'first day': {}, 'light 0.8': dict(light=.8), 'light 0.7': dict(light=.7), 'light 0.5': dict(light=.5), 'light 1.3': dict(light=1.3), 'moved 5': dict(moved=5.), 'moved 10': dict(moved=10.),
             'moved 15': dict(moved=15.), 'blue': dict(blue=1.), 'left': dict(places=(60, 160))}
    for name, how in kinds.items():
        c = cups(1000, 900003, **how)
        e = FIRST.error(c)
        out[name] = dict(share=spread(FIRST.share(c)), offset=spread(e.mean(1), 1), around=spread(e.std(1), 1))
    return out


def signals(weeks=200, checked=10):
    """Three signals look at one week of 100 cups. Each limit is set so that it rings in 1 of 100 quiet weeks. Which change do they notice within one week?"""
    s0 = SCHOOL['X'].reshape(STARTS, 400, 3, 16).mean((1, 3))
    s48 = SCHOOL['X'].mean(1)                                                                           # for comparison (D5.G2): each of the 48 numbers has its own average

    def week(seed, how):
        d = random.Random(seed)
        wet = 0.10 if d.random() < 1 / 6 else 0.01
        return K_pack([K.make_cup(d, wet=wet, **how) for _ in range(CUPS)])
    from D5_world import pack as K_pack
    kinds = {'nothing': {}, 'blue': dict(blue=1.), 'few blue': dict(blue=.05), 'light 0.8': dict(light=.8), 'light 1.3': dict(light=1.3), 'moved 15': dict(moved=15.), 'left': dict(places=(60, 160))}
    val = {}
    for name, how in kinds.items():
        W = many([week(700_000 + w, how) for w in range(weeks)])                                        # (weeks, 100, ...)
        X = W['X'].reshape(weeks * CUPS, 48)
        e = (FIRST.place(X) - W['t'].reshape(-1)).reshape(STARTS, weeks, CUPS)
        missed = ((np.abs(e) > ROOM) | W['wet'][None]).sum(2)
        m = W['X'].reshape(weeks, CUPS, 3, 16).mean((1, 3))                                             # average red, green, blue of the week
        picture = np.abs(m[None] - s0[:, None])                                                        # (robots, weeks, 3)
        hand = np.abs(e[:, :, :checked].mean(2))                                                        # a person measures ten cups
        val[name] = missed, picture, hand, np.abs(W['X'].mean(1)[None] - s48[:, None])                  # (robots, weeks, 48)
    q = val['nothing']
    scale = q[1].mean((0, 1))
    pic = {k: (v[1] / scale).max(2) for k, v in val.items()}
    lim = dict(missed=float(np.quantile(q[0], .99)), picture=float(np.quantile(pic['nothing'], .99)), hand=float(np.quantile(q[2], .99)))
    out = {'limit': lim, 'checked': checked}
    one = {k: (v[3] / q[3].mean((0, 1))).max(2) for k, v in val.items()}
    lim48 = float(np.quantile(one['nothing'], .99))
    out['48 averages, one for each number'] = dict(limit=round(lim48, 2), **{k: round(100 * float((v > lim48).mean()), 1) for k, v in one.items()})
    for k, v in val.items():
        out[k] = dict(missed=round(100 * float((v[0] > lim['missed']).mean()), 1), picture=round(100 * float((pic[k] > lim['picture']).mean()), 1), hand=round(100 * float((v[2] > lim['hand']).mean()), 1),
                      typical=[round(float(np.median(v[0])), 1), round(float(np.median(pic[k])), 1), round(float(np.median(v[2])), 1)])
    return out


# ------------------------------------------------------------------ alarms, calculated exactly
def binom(n, p):
    return np.array([math.comb(n, k) * p ** k * (1 - p) ** (n - k) for k in range(n + 1)])


QUIET = 5 / 6 * binom(100, 0.02) + 1 / 6 * binom(100, 0.11)               # a healthy robot: 2 of 100, in one of six weeks 11
FEW = 5 / 6 * binom(100, 0.067) + 1 / 6 * binom(100, 0.157)               # with a few blue cups


def run_length(pmf, ref, high, cap=100):
    """Average number of weeks until the sum S = max(0, S + min(missed, cap) - ref) is above high. high = 0 and cap = 100: a simple limit"""
    n = high + 1
    A = np.zeros((n, n))
    for s in range(n):
        for x, p in enumerate(pmf):
            t = max(0, s + min(x, cap) - ref)
            if t < n:
                A[s, t] += p
    if A.sum(1).min() > 1 - 1e-12:
        return float('inf')                                                 # it can never ring
    return float(np.linalg.solve(np.eye(n) - A, np.ones(n))[0])


def alarms():
    out = {'limits': {}, 'sums': []}
    for k in range(1, 26):
        out['limits'][k] = dict(false_per_year=round(WEEKS / run_length(QUIET, k, 0), 2), weeks_few=round(run_length(FEW, k, 0), 1),
                                noticed_in_10=round(100 * (1 - (1 - FEW[k + 1:].sum()) ** 10), 0))
    best = {}
    for cap in (6, 7, 8, 9, 10, 12, 100):
        for ref in range(3, min(9, cap)):
            for high in range(0, 41):
                f = WEEKS / run_length(QUIET, ref, high, cap)
                if f <= 0.5:
                    d = run_length(FEW, ref, high, cap)
                    if cap not in best or d < best[cap]['weeks_few']:
                        best[cap] = dict(cap=cap, ref=ref, high=high, false_per_year=round(f, 2), weeks_few=round(d, 1))
                    break
    out['best_sum_with_at_most_half_a_false_alarm_per_year'] = best
    out['best_limit'] = next((dict(limit=k, **v) for k, v in out['limits'].items() if v['false_per_year'] <= .5), None)
    # the trade-off curve: for each allowed number of false alarms the shortest wait
    curve = {'limit': [[v['false_per_year'], v['weeks_few']] for v in out['limits'].values()]}
    for cap in (8, 100):
        pts = []
        for ref in range(3, min(9, cap)):
            for high in range(0, 41):
                pts.append((WEEKS / run_length(QUIET, ref, high, cap), run_length(FEW, ref, high, cap)))
        pts.sort()
        front, low = [], 1e9
        for f, d in pts:
            if d < low and f < 25:
                low = d
                front.append([round(f, 2), round(d, 1)])
        curve[f'sum, cap {cap}'] = front
    out['curve'] = curve
    return out


def baseline():
    """The light fades. Rule A compares each week with the first eight weeks, rule B with the last four. Both ring above average + 10."""
    out = {}
    for speed in (.025, .01):
        rows, ring = [], {'first': [], 'last': []}
        for s in S:
            d, m = random.Random(50_000 + s), []
            for w in range(1, WEEKS + 1):
                c = [K.make_cup(d, light=max(.5, 1 - speed * max(0, w - 12)), wet=.01) for _ in range(CUPS)]
                m.append(int(((np.abs(FIRST_ONE(s, c)) > ROOM) | np.array([q.wet for q in c])).sum()))
            rows.append(m)
            ring['first'].append(next((w + 1 for w in range(12, WEEKS) if m[w] > np.mean(m[:8]) + 10), None))
            ring['last'].append(next((w + 1 for w in range(12, WEEKS) if m[w] > np.mean(m[w - 4:w]) + 10), None))
        o = out[f'{100 * speed:g} per week'] = dict(curve=[round(float(x), 1) for x in np.median(rows, 0)], one=rows[0], light_at_the_end=max(.5, 1 - speed * 28))
        for k, r in ring.items():
            o[k] = dict(rings_in=sum(x is not None for x in r), week=spread([x for x in r if x]) if any(r) else None, missed_then=spread([rows[i][x - 1] for i, x in enumerate(r) if x]) if any(r) else None)
        o['missed_at_the_end'] = spread([m[-1] for m in rows])
    return out


def FIRST_ONE(s, c):
    X = np.array([q.picture for q in c])
    H = np.maximum(0, X @ FIRST.W[s].T + FIRST.b[s])
    return MIDDLE + UNIT * (H @ FIRST.v[s] + FIRST.c[s]) - np.array([q.place for q in c])


# ------------------------------------------------------------------ learning again
def forget():
    """40 blue cups. What the robot can do with red and with blue cups while it learns, with 0, 40 or 400 old pictures"""
    new, out = own(40, 1, blue=1.), {}
    w = lambda n: (n.share(RED), n.share(BLUE))
    for old in (0, 40, 400):
        n, log = learn(FIRST.copy(), new, part(SCHOOL, old) if old else None, 8000, np.random.default_rng(1), watch=w, every=10)
        L = np.array(log)                                                 # (times, 2, robots), every 10 steps
        out[old] = dict(red=spread(L[-1, 0]), blue=spread(L[-1, 1]), curve_red=[round(float(x), 1) for x in np.median(L[:, 0], 1)][:101], curve_blue=[round(float(x), 1) for x in np.median(L[:, 1], 1)][:101])
        first = np.array([next(10 * i for i, x in enumerate(L[:, 0, r]) if x < 50) if (L[:, 0, r] < 50).any() else 10 ** 6 for r in S])
        out[old]['steps_until_half_of_red_is_lost'] = spread(first) if first.max() < 10 ** 6 else None
        n, log = learn(FIRST.copy(), new, part(SCHOOL, old) if old else None, 20, np.random.default_rng(1), watch=w, every=1)
        out[old]['the first steps, red'] = {k: spread(log[k][0]) for k in (0, 1, 2, 3, 5, 10, 20)}
    return out


def remedies():
    """Forgetting: how many old pictures, holding the numbers, averaging two versions, starting again"""
    new, out = own(40, 1, blue=1.), {}
    g = lambda n: dict(red=spread(n.share(RED)), blue=spread(n.share(BLUE)), both=spread((n.share(RED) + n.share(BLUE)) / 2))
    out['go on'] = {k: g(learn(FIRST.copy(), new, part(SCHOOL, k) if k else None, 8000, np.random.default_rng(1))) for k in (0, 5, 10, 20, 40, 100, 200, 400)}
    only = learn(FIRST.copy(), new, None, 8000, np.random.default_rng(1))
    avg = {}
    for a in (.25, .5, .75):
        n = FIRST.copy()
        for q in ('W', 'b', 'v', 'c'):
            setattr(n, q, (1 - a) * getattr(FIRST, q) + a * getattr(only, q))
        avg[a] = g(n)
    out['average of old and new'] = avg
    # EWC: how much each number matters for the red cups = average of the squared slope over the 400 old pictures
    F = FIRST.copy()
    F.W[:], F.b[:], F.v[:], F.c[:] = 0, 0, 0, 0
    for k in range(400):
        x, t = SCHOOL['X'][:, k], SCHOOL['t'][:, k]
        H = np.maximum(0, np.einsum('snk,sk->sn', FIRST.W, x) + FIRST.b)
        s = np.ones(STARTS)                                                # slope of the answer: Fisher information of a normal distribution with fixed spread
        back = FIRST.v * (H > 0)
        F.W += (back[:, :, None] * x[:, None, :]) ** 2 / 400
        F.b += back ** 2 / 400
        F.v += H ** 2 / 400
        F.c += s / 400
    ewc = {}
    for lam, rate, steps in ((0.1, .05, 8000), (1., .05, 8000), (3., .05, 8000), (10., .05, 8000), (30., .05, 8000), (30., .005, 80000), (100., .005, 80000), (300., .005, 80000)):
        P = F.copy()                                                       # a strong hold needs small steps, otherwise the numbers grow without end
        for q in ('W', 'b', 'v', 'c'):
            setattr(P, q, lam * getattr(F, q))
        ewc[f'{lam:g}, rate {rate:g}'] = g(learn(FIRST.copy(), new, None, steps, np.random.default_rng(1), pull=(P, FIRST), rate=rate))
    out['hold the numbers'] = ewc
    fresh = lambda s0: Nets([random.Random(s0 + s) for s in S])
    out['start again'] = {k: g(learn(fresh(5000), new, SCHOOL, k, np.random.default_rng(1))) for k in (8000, 24000)}
    out['go on, 24000'] = g(learn(FIRST.copy(), new, SCHOOL, 24000, np.random.default_rng(1)))
    many_new = own(400, 2, blue=1.)
    out['400 blue'] = dict(go_on=g(learn(FIRST.copy(), many_new, SCHOOL, 24000, np.random.default_rng(1))), start_again=g(learn(fresh(5000), many_new, SCHOOL, 24000, np.random.default_rng(1))))
    return out


def old_is_wrong():
    """The camera has moved by 15 mm: old pictures teach the old camera. 40 cups measured after the push"""
    new, out = own(40, 3, moved=15.), {}
    after = cups(1000, 900004, moved=15.)
    g = lambda n: dict(here=spread(n.share(after)), others=spread(n.share(RED)))
    out['nothing done'] = g(FIRST)
    out['old mixed in'] = g(learn(FIRST.copy(), new, SCHOOL, 8000, np.random.default_rng(1)))
    out['only new'] = g(learn(FIRST.copy(), new, None, 8000, np.random.default_rng(1)))
    one = {}
    for m in (1, 2, 3, 5, 10, 20, 40):
        n = FIRST.copy()
        n.c = n.c - FIRST.error(part(new, m)).mean(1) / UNIT
        one[m] = g(n)
    out['one number'] = one
    return out


def choice():
    """5 of 100 cups are blue. 400 cups of four weeks, the robot may keep 40. Which forty?"""
    pool, out = own(400, 4, blue=.05), {}
    team = [learn(Nets([random.Random(7000 + 100 * j + s) for s in S]), SCHOOL, None, 24000, np.random.default_rng(70 + j)) for j in range(4)]
    answers = np.array([FIRST.place(pool['X'])] + [t.place(pool['X']) for t in team])
    unsure = answers.std(0)
    d = np.random.default_rng(5)
    missed = np.abs(FIRST.error(pool)) > ROOM
    far = np.array([np.sqrt(((pool['X'][r][:, None] - SCHOOL['X'][r][None]) ** 2).sum(2)).min(1) for r in S])
    score = {'any': d.random((STARTS, 400)), 'missed first': missed + d.random((STARTS, 400)) * .5, 'five networks disagree': unsure, 'unusual picture': far, 'only grasped': ~missed + d.random((STARTS, 400)) * .5}
    for k, v in score.items():
        pick = np.argsort(-v, 1)[:, :40]
        sel = {q: np.take_along_axis(a, pick[:, :, None], 1) if a.ndim == 3 else np.take_along_axis(a, pick, 1) for q, a in pool.items()}
        n = learn(FIRST.copy(), sel, SCHOOL, 8000, np.random.default_rng(1))
        out[k] = dict(blue_in_40=spread(sel['blue'].sum(1)), blue=spread(n.share(BLUE)), red=spread(n.share(RED)))
    out['blue in 400'] = spread(pool['blue'].sum(1))
    out['nothing learned'] = dict(blue=spread(FIRST.share(BLUE)), red=spread(FIRST.share(RED)))
    return out


def loop():
    """The light fades by 2.5 of 100 per week, 20 weeks. Every week the robot learns from 40 cups of the week and from old pictures. Who gives the answer?"""
    out = {}
    tests = [cups(500, 800_000 + w, light=1 - .025 * w) for w in range(21)]
    for who in ('nobody', 'own answer', 'only old pictures', 'only grasped', 'a person'):
        n, dice, curve, book = FIRST.copy(), np.random.default_rng(3), [n0 for n0 in [FIRST.share(tests[0])]], None
        for w in range(1, 21):
            week = own(100, 100 + w, light=1 - .025 * w)
            if who != 'nobody':
                e = n.error(week)
                if who == 'only grasped':
                    order = np.argsort(np.abs(e) > ROOM, 1, kind='stable')[:, :40]
                else:
                    order = np.tile(np.arange(40), (STARTS, 1))
                sel = {q: np.take_along_axis(a, order[:, :, None], 1) if a.ndim == 3 else np.take_along_axis(a, order, 1) for q, a in week.items()}
                if who == 'own answer':
                    sel['t'] = n.place(sel['X'])
                book = sel if book is None else join(book, sel)
                n = learn(n, None if who == 'only old pictures' else book, SCHOOL, 2000, dice)
            curve.append(n.share(tests[w]))
        out[who] = dict(end=spread(curve[-1]), curve=[round(float(np.median(c)), 1) for c in curve])
    # a robot that chooses its way: two corridors, one bad day. Its list starts with one invented trip on each way (60 s and 75 s), every trip scatters by 5 s
    for name, look in (('always the best known', 0.), ('one trip in ten at random', .1)):
        lost, times = 0, []
        for s in range(2000):
            d = random.Random(s)
            sums, count, total = [60., 75.], [1, 1], 0.
            for trip in range(500):
                a = d.randrange(2) if d.random() < look else min((0, 1), key=lambda i: sums[i] / count[i])
                t = (60., 75.)[a] + d.gauss(0, 5) + (300. if a == 0 and d.random() < .02 else 0.)      # the short corridor is blocked once in 50 trips
                sums[a] += t
                count[a] += 1
                total += t
            lost += sums[0] / count[0] > sums[1] / count[1]                 # at the end its own list says: the long way is faster
            times.append(total / 500)
        out['ways, ' + name] = dict(robots_that_gave_up_the_short_way=round(100 * lost / 2000, 1), average_trip=round(float(np.mean(times)), 1))
    out['ways, short always'] = 60 + .02 * 300
    return out


# ------------------------------------------------------------------ exams for a new version
def gate():
    out = {}
    # the version after the alarm of experiment "mix in old pictures": learned from 40 cups of four weeks, 28 of 100 blue
    new = own(40, 6, blue=.7)
    n = learn(FIRST.copy(), new, SCHOOL, 8000, np.random.default_rng(1))
    exam = cups(1000, 900005, blue=.5)
    a, b = np.abs(FIRST.error(exam)) <= ROOM, np.abs(n.error(exam)) <= ROOM
    flips = lambda q: dict(old=spread(100 * a[:, q].mean(1)), new=spread(100 * b[:, q].mean(1)), repaired=spread(100 * (~a & b)[:, q].mean(1), 1), broken=spread(100 * (a & ~b)[:, q].mean(1), 1))
    out['flips, red'], out['flips, blue'] = flips(~exam['blue']), flips(exam['blue'])
    # one robot for the drawing: the one that is nearest to the middle of all thirty. Its own cups, as shares of 100 red and of 100 blue ones
    def table(r, q):
        A, B = a[r][q], b[r][q]
        v = 100 * np.array([(A & B).mean(), (~A & B).mean(), (A & ~B).mean(), (~A & ~B).mean()])
        w = np.floor(v)
        w[np.argsort(w - v)[:int(100 - w.sum())]] += 1                       # the four rounded numbers give 100
        return dict(zip(('both', 'gained', 'lost', 'neither'), map(int, w)))
    R, U = ~exam['blue'], exam['blue']
    sides = [100 * (~a & b)[:, U].mean(1), 100 * (a & ~b)[:, R].mean(1), 100 * a[:, U].mean(1), 100 * a[:, R].mean(1)]
    r = int(np.argmin(sum(np.abs(v - np.median(v)) for v in sides)))
    out['one robot'] = dict(robot=r + 1, red=table(r, R), blue=table(r, U))
    # two versions with a known truth: how often does an exam of m cups point to the better one? Independent exams, exact
    out['points to the better'] = {}
    for m in (20, 50, 100, 200, 500, 1000, 2000):
        row = {}
        for p, q in ((.90, .95), (.95, .90), (.95, .96)):
            A, B = pmf(m, p), pmf(m, q)
            row[f'{p}->{q}'] = round(100 * float(sum(B[k] * A[:k].sum() for k in range(m + 1))), 1)
        out['points to the better'][m] = row
    # non-inferiority: exam of m cups, new version really loses 5 points (95 -> 90) or nothing. Rule: at most 2 points lower
    out['may lose two points'] = {}
    for m in (50, 200, 1000, 3000):
        A = pmf(m, .95)
        lose = max(0, math.floor(.02 * m))
        ok = lambda q: round(100 * float(sum(A[k] * pmf(m, q)[max(0, k - lose):].sum() for k in range(m + 1) if A[k] > 1e-12)), 1)
        out['may lose two points'][m] = dict(equal=ok(.95), five_worse=ok(.90))
    # the same with the same cups for both versions. Equal: repairs 3 of 100 and loses 3. Worse: repairs none and loses 5
    out['may lose two points, same cups'] = {}
    for m in (50, 200, 1000):
        lose, d = max(0, math.floor(.02 * m)), pmf(m, .06)
        half = [sum(math.comb(k, x) for x in range(k + 1) if x - (k - x) <= lose) / 2 ** k for k in range(m + 1)]          # x lost of k differences
        out['may lose two points, same cups'][m] = dict(equal=round(100 * float(sum(x * y for x, y in zip(d, half))), 1), five_worse=round(100 * float(pmf(m, .05)[:lose + 1].sum()), 1))
    return out


def pmf(n, p):
    k = np.arange(n + 1)
    lg = np.array([math.lgamma(i + 1) for i in range(n + 1)])
    return np.exp(lg[n] - lg[k] - lg[n - k] + k * math.log(p) + (n - k) * math.log(1 - p))


def shadow(runs=4000):
    """The new version calculates beside the old one. Only cups on which exactly one of them is right count (McNemar). When is it sure?
    Truth: 5 of 100 repaired, 2 of 100 broken. Three ways to stop: fixed 2,000 cups; look every day and stop at p < 0.05; a sequential test (SPRT).
    p is two-sided (exact sign test), and only "the new one is better" is counted. For equal versions one look at the end gives this in fewer than 2.5%."""
    d = np.random.default_rng(8)
    out = {}
    n, day = 2000, 20
    for name, (r, b) in {'better 5:2': (.05, .02), 'equal 3:3': (.03, .03), 'worse 2:5': (.02, .05)}.items():
        u = d.random((runs, n))
        x = np.where(u < r, 1, np.where(u < r + b, -1, 0))
        up, dn = np.cumsum(x == 1, 1), np.cumsum(x == -1, 1)
        look = np.arange(day - 1, n, day)
        P = np.array([[signtest(int(up[i, j]), int(dn[i, j])) for j in look] for i in range(runs)])
        fixed = (P[:, -1] < .05) & (up[:, -1] > dn[:, -1])
        peek = (P < .05) & (up[:, look] > dn[:, look])
        # SPRT on the flips: share of repairs among the flips 1/2 against 5/7, error rates 0.05 and 0.1
        llr = up * math.log((5 / 7) / .5) + dn * math.log((2 / 7) / .5)
        hi, lo = math.log(.9 / .05), math.log(.1 / .95)
        first = np.where((llr >= hi).any(1), (llr >= hi).argmax(1), n + 1)
        last = np.where((llr <= lo).any(1), (llr <= lo).argmax(1), n + 1)
        out[name] = dict(fixed_says_better=round(100 * float(fixed.mean()), 1), peeking_says_better=round(100 * float(peek.any(1).mean()), 1), sprt_says_better=round(100 * float((first < last).mean()), 1),
                         sprt_says_not=round(100 * float((last < first).mean()), 1), sprt_cups=spread(np.minimum(first, last) + 1), sprt_open=round(100 * float(((first > n) & (last > n)).mean()), 1))
    return out


CACHE = {}


def signtest(u, v):
    if (u, v) not in CACHE:
        m = u + v
        CACHE[u, v] = CACHE[v, u] = 1. if m == 0 else min(1., 2 * float(sum(math.comb(m, k) for k in range(min(u, v) + 1))) / 2 ** m)
    return CACHE[u, v]


def recordings():
    """Yesterday's recordings as an exam: they hold the right place only for the cups that the old version has grasped"""
    out = {}
    pool = own(400, 9, blue=.3)
    n = learn(FIRST.copy(), own(40, 6, blue=.7), SCHOOL, 8000, np.random.default_rng(1))
    known = np.abs(FIRST.error(pool)) <= ROOM
    for name, v in (('old', FIRST), ('new', n)):
        ok = np.abs(v.error(pool)) <= ROOM
        out[name] = dict(all_cups=spread(100 * ok.mean(1)), only_recorded_ones=spread(100 * (ok & known).sum(1) / known.sum(1)))
    out['share of cups with a known place'] = spread(100 * known.mean(1))
    return out


def fleet():
    """The first group of ten robots: how probable is it that no canteen of a rare kind is in it? Exact, drawn without putting back"""
    out = {}
    for total, rare in ((1000, 20), (1000, 50), (1000, 100)):
        none = lambda g: math.comb(total - rare, g) / math.comb(total, g)
        out[f'{rare} of {total}'] = dict(seen_by_10=round(100 * (1 - none(10)), 1), seen_by_100=round(100 * (1 - none(100)), 1), size_for_95=next(g for g in range(1, total) if none(g) < .05))
    # all at once or in steps: how many robots stand still when the fault is noticed, one week after it has been sent to them
    d, groups = np.random.default_rng(12), (10, 50, 200, 1000)
    for rare in (20, 100):
        hurt, step = [], []
        for _ in range(20000):
            place = d.permutation(1000)[:rare]                                 # the places of the special robots in the row of all robots
            n = next(i for i, g in enumerate(groups) if (place < g).any())
            hurt.append((place < groups[n]).sum())
            step.append(n)
        out[f'in steps, {rare} of 1000'] = dict(groups=groups, stopped_robots=dict(all_at_once=rare, in_steps=spread(hurt), average=round(float(np.mean(hurt)), 1), at_most_5=round(100 * float(np.mean(np.array(hurt) <= 5)), 1)),
                                                noticed_in_step=[round(100 * float(np.mean(np.array(step) == i)), 1) for i in range(4)])
    return out


def federated():
    """Ten canteens, each with its own colours, 40 measured cups each. Pictures stay there, only the 401 numbers travel"""
    K.COLOURS.update(white=(0.92, 0.92, 0.90), green=(0.15, 0.60, 0.30))
    names = ['red'] * 4 + ['blue'] * 3 + ['white'] * 2 + ['green']

    def one(colour, number, seed):
        old = dict(K.COLOURS)
        K.COLOURS['blue'] = old[colour]
        try:
            return cups(number, seed, blue=1.)
        finally:
            K.COLOURS.update(old)
    data = [many([one(c, 40, 3_000_000 + 1000 * i + s) for s in S]) for i, c in enumerate(names)]
    test = {c: one(c, 500, 4_000_000) for c in ('red', 'blue', 'white', 'green')}
    g = lambda n: {c: spread(n.share(t)) for c, t in test.items()}
    whole = lambda n: spread(np.mean([n.share(test[c]) for c in names], 0))
    out = {'first day': dict(g(FIRST), ten=whole(FIRST))}
    alone = [learn(FIRST.copy(), d, None, 8000, np.random.default_rng(i)) for i, d in enumerate(data)]
    out['alone'] = dict(own=spread(np.mean([a.share(test[c]) for a, c in zip(alone, names)], 0)), other_colours=spread(np.mean([np.mean([a.share(test[q]) for q in names if q != c], 0) for a, c in zip(alone, names)], 0)),
                        nine_others=spread(np.mean([np.mean([a.share(test[q]) for j, q in enumerate(names) if j != i], 0) for i, a in enumerate(alone)], 0)))

    def mean(nets):
        n = nets[0].copy()
        for q in ('W', 'b', 'v', 'c'):
            setattr(n, q, np.mean([getattr(m, q) for m in nets], 0))
        return n
    once = mean(alone)
    out['averaged once at the end'] = dict(g(once), ten=whole(once))
    for local, rounds in ((40, 200), (400, 20)):
        n, curve = FIRST.copy(), []
        dice = [np.random.default_rng(50 + i) for i in range(10)]
        for r in range(rounds):
            n = mean([learn(n.copy(), d, None, local, q) for d, q in zip(data, dice)])
            curve.append(round(whole(n)[0], 1))
        out[f'{rounds} rounds of {local} steps'] = dict(g(n), ten=whole(n), curve=curve)
    pooled = {k: np.concatenate([d[k] for d in data], 1) for k in data[0]}
    p = learn(FIRST.copy(), pooled, None, 8000, np.random.default_rng(1))
    out['all pictures in one place, 8000 steps'] = dict(g(p), ten=whole(p))
    p = learn(FIRST.copy(), pooled, None, 80000, np.random.default_rng(1))
    out['all pictures in one place, 80000 steps'] = dict(g(p), ten=whole(p))
    return out


def best_sum():
    """Page's sum with the best weights: each week adds ln(FEW / QUIET) of its missed cups. On a grid of 0.002, so nearly exact. Beside it: the simple sum"""
    w = np.log(FEW[:61] / QUIET[:61])
    step = .002

    def length(pmf, h):
        n = int(round(h / step)) + 1
        A = np.zeros((n, n))
        s = np.arange(n)
        for x, p in enumerate(pmf[:61]):
            t = np.maximum(0, s + int(round(w[x] / step)))
            ok = t < n
            np.add.at(A, (s[ok], t[ok]), p)
        return float(np.linalg.solve(np.eye(n) - A, np.ones(n))[0])
    out = dict(weights=[round(float(v), 2) for v in w[:31]], KL=round(float((FEW[:61] * w).sum()), 3))
    out['curve'] = [dict(h=h, weeks_quiet=round(length(QUIET, h), 1), weeks_few=round(length(FEW, h), 2)) for h in (1, 1.5, 2, 2.5, 3, 3.5, 4, 5)]
    lo, hi = .5, 6.
    for _ in range(12):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if length(QUIET, m) < 100 else (lo, m)
    out['with 100 quiet weeks'] = dict(h=round(hi, 2), weeks_quiet=round(length(QUIET, hi), 1), weeks_few=round(length(FEW, hi), 2))
    def go(pmf, s):                                                           # one row of Q, and all jumps above 4 together as the alarm
        to = lambda x: max(0, s + min(x, 6) - 4)
        row = {v: float(sum(q for x, q in enumerate(pmf) if to(x) == v)) for v in range(5)}
        row['alarm'] = float(sum(q for x, q in enumerate(pmf) if to(x) > 4))
        assert abs(sum(row.values()) - 1) < 1e-9
        return {k: round(v, 3) for k, v in row.items()}
    out['jumps from 0, healthy'], out['jumps from 0, few blue'], out['jumps from 4, healthy'] = go(QUIET, 0), go(FEW, 0), go(QUIET, 4)
    out['limit 15'] = dict(weeks_quiet=round(run_length(QUIET, 15, 0), 1), weeks_few=round(run_length(FEW, 15, 0), 1))
    out['simple sum'] = dict(weeks_quiet=round(run_length(QUIET, 4, 4, 6), 1), weeks_few=round(run_length(FEW, 4, 4, 6), 2))
    # the longest wait for the least favourable start: sum = 0. After a long quiet time the sum is often above 0
    out['ln(100)/KL'] = round(math.log(100) / out['KL'], 1)
    # what the same rules do with other changes: 2 more, 10 more, everything lost
    for name, more in (('2 more', .02), ('10 more', .10), ('90 more', .90)):
        P = 5 / 6 * binom(100, min(.98, .02 + more)) + 1 / 6 * binom(100, min(.98, .11 + more))
        out[name] = dict(limit_15=round(run_length(P, 15, 0), 1), simple_sum=round(run_length(P, 4, 4, 6), 1))
    return out


def offset():
    """One number from a few measured cups: the average or the middle value of the differences"""
    out, r = {}, np.random.default_rng(5)
    e = FIRST.error(cups(3000, 900005, moved=15.))                             # (30 robots, 3000 cups)
    after = cups(1000, 900004, moved=15.)
    p = FIRST.error(after)
    for m in (1, 3, 5, 10, 20, 40):
        draws = [r.integers(3000, size=(30, m)) for _ in range(200)]          # both rules get the same cups
        for name, f in (('average', np.mean), ('middle value', np.median)):
            v = []
            for i in draws:
                shift = f(np.take_along_axis(e, i, 1), 1)
                v.append(100 * (np.abs(p - shift[:, None]) <= ROOM).mean(1))
            v = np.array(v).ravel()
            out[f'{name} of {m}'] = dict(median=round(float(np.median(v)), 1), one_in_20=round(float(np.quantile(v, .05)), 1), share_below_80=round(100 * float((v < 80).mean()), 1))
    out['errors of robot 1'] = dict(first_five=[round(float(q)) for q in e[0, :5]], middle=round(float(np.median(e)), 1), middle_half=[round(float(q), 1) for q in np.quantile(e, (.25, .75))], farther_than_30_from_the_middle=round(100 * float((np.abs(e[0] - np.median(e[0])) > 30).mean()), 2))
    q = np.abs(e - np.median(e, 1)[:, None])
    out['all robots'] = dict(farther_than_30_from_their_middle=round(100 * float((q > 30).mean()), 2), farther_than_30_from_the_cup=round(100 * float((np.abs(e) > 30).mean()), 2))
    return out


def parts():
    """How much of the network may change? Only the bias, the last layer (9 numbers), or all 401. 40 measured cups, 8,000 steps.
    273 numbers: all but the 128 weights of the green values. It shows that not each of the 401 is necessary"""
    out = {}
    for name, how, old in (('camera pushed, only new', dict(moved=15.), None), ('blue cups, old mixed in', dict(blue=1.), SCHOOL), ('blue cups, only new', dict(blue=1.), None)):
        new, test = own(40, 1 if 'blue' in how else 3, **how), cups(1000, 900002 if 'blue' in how else 900004, **how)
        row = {}
        for what, free in (('1 number', 'c'), ('9 numbers', 'vc'), ('273 numbers', 'Wbvc'), ('401 numbers', 'Wbvc')):
            n, dice = FIRST.copy(), np.random.default_rng(1)
            if what == '401 numbers':
                n = learn(n, new, old, 8000, dice)
                row[what] = dict(new=spread(n.share(test)), red=spread(n.share(RED)))
                continue
            fixed = {q: getattr(FIRST, q).copy() for q in 'Wbvc' if q not in free}
            a = np.arange(STARTS)
            for _ in range(8000):
                use_old = dice.random(STARTS) < .5 if old else np.zeros(STARTS, bool)
                i, j = dice.integers(40, size=STARTS), dice.integers(400, size=STARTS)
                x, t = new['X'][a, i].copy(), new['t'][a, i].copy()
                if old:
                    x[use_old], t[use_old] = old['X'][a, j][use_old], old['t'][a, j][use_old]
                n.step(x, t)
                for q, v in fixed.items():
                    getattr(n, q)[:] = v
                if what == '273 numbers':
                    n.W[:, :, 16:32] = FIRST.W[:, :, 16:32]
            row[what] = dict(new=spread(n.share(test)), red=spread(n.share(RED)))
        out[name] = row
    return out


def together():
    """A version has learned blue cups in good light and red cups in weak light. Can it grasp blue cups in weak light?"""
    weak, out = .6, {}
    new = join(own(40, 31, blue=1.), own(40, 32, light=weak))
    n = learn(FIRST.copy(), new, SCHOOL, 24000, np.random.default_rng(1))
    for name, how in (('red', {}), ('blue', dict(blue=1.)), ('red, weak light', dict(light=weak)), ('blue, weak light', dict(blue=1., light=weak))):
        c = cups(1000, 900020, **how)
        out[name] = dict(first_day=spread(FIRST.share(c)), new=spread(n.share(c)))
    change = np.round(n.share(EXAM) - FIRST.share(EXAM), 1)                    # exam 2 of the lecture: each robot's own 200 cups of the first day
    out['exam 2, first day'] = dict(change=spread(change, 1), passes=int((change >= -2).sum()), robots=STARTS)
    return out


SECTIONS = [same, changes, signals, alarms, baseline, forget, remedies, old_is_wrong, choice, loop, gate, shadow, recordings, fleet, federated, best_sum, offset, parts, together]

if __name__ == '__main__':
    out = json.load(open(OUT)) if os.path.exists(OUT) else {}
    for f in SECTIONS:
        if len(sys.argv) > 1 and f.__name__ not in sys.argv[1:]:
            continue
        out[f.__name__] = f()
        text = json.dumps(out[f.__name__])
        print(f.__name__, text[:3500], flush=True)
        json.dump(out, open(OUT, 'w'), indent=1)
