"""Two robots, one narrow corridor with a niche in the middle. A wants to go right, B left. Learning with tables (Q-learning).

Each robot has its own table: for every pair of places (mine, yours) the value of four actions. It never sees the action of
the other one. One round ends when both have arrived, or after 40 steps.
Reward for both, exactly one number in each step: +10 if both have arrived now, -3 for a bump (nobody moves), otherwise -1.
So the best way, 8 steps without a bump, gives 7 x (-1) + 10 = 3.

    python3 E1/E1_part1_corridor_learning.py       about 2 minutes, writes E1_part1_corridor_learning.json

What is calculated, each with 200 repetitions (other dice): two separate learners; one learner for both (16 joint actions);
partners that never met; what helps with strangers; a common rule that is given before the training; what happens with other
rewards. A test without random moves follows after round 1, 51, 101 ...: the curves write 0, 50, 100 ... for these.
"""

import json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
import numpy as np
from numba import njit

NICHE, GOAL_A, GOAL_B, STEPS = 7, 6, 0, 40  # cells 0..6 in a row, cell 7 = niche beside cell 3


def _next(s, a):  # 0 stay, 1 left, 2 right, 3 into or out of the niche
    if a == 1 and 0 < s < 7:
        return s - 1
    if a == 2 and s < 6:
        return s + 1
    if a == 3:
        return 7 if s == 3 else 3 if s == 7 else s
    return s


_one = np.array([[_next(s, a) for a in range(4)] for s in range(8)])
NX = np.array([_one, _one])  # robot, place, action -> new place
RULE = NX.copy()  # the common rule "A gives way": B may not go into the niche
RULE[1, 3, 3] = 3
REWARD = np.array([-1.0, -3.0, 10.0])  # ordinary step, bump, both arrived: a step gets exactly one of the three


@njit(cache=True)
def step(p, q, a, b, NX, W):
    n, m = NX[0, p, a], NX[1, q, b]
    if p == 6:
        n = 6  # who has arrived stays there
    if q == 0:
        m = 0
    if n == m or (n == q and m == p):
        return p, q, W[1], False
    d = n == 6 and m == 0
    return n, m, (W[2] if d else W[0]), d


@njit(cache=True)
def best(v):
    k = 0
    for i in range(1, len(v)):
        if v[i] > v[k]:
            k = i
    return k


@njit(cache=True)
def ep(QA, QB, eps, al, g, la, lb, NX, W, tr):
    """one round; la, lb: does A, does B learn? The way is written into tr. Returns arrived, steps, bumps"""
    p, q, bumps = 0, 6, 0
    tr[0, 0], tr[0, 1] = p, q
    for t in range(40):
        a = np.random.randint(4) if np.random.random() < eps * la else best(QA[p, q])
        b = np.random.randint(4) if np.random.random() < eps * lb else best(QB[p, q])
        n, m, r, d = step(p, q, a, b, NX, W)
        bumps += (n == p and m == q and r == W[1])
        if la:
            QA[p, q, a] += al * (r + (0 if d else g * QA[n, m].max()) - QA[p, q, a])
        if lb:
            QB[p, q, b] += al * (r + (0 if d else g * QB[n, m].max()) - QB[p, q, b])
        p, q = n, m
        tr[t + 1, 0], tr[t + 1, 1] = p, q
        if d:
            return True, t + 1, bumps
    return False, 40, bumps


@njit(cache=True)
def train(seed, E, NX, W, al=0.2, g=0.97):
    np.random.seed(seed)
    QA, QB = np.random.random((8, 8, 4)) * 0.01, np.random.random((8, 8, 4)) * 0.01
    tr = np.zeros((41, 2), np.int64)
    c = np.zeros((E // 50, 2))
    for e in range(E):
        ep(QA, QB, max(0.02, 1 - e / (0.6 * E)), al, g, 1, 1, NX, W, tr)
        if e % 50 == 0:
            d, t, _ = ep(QA, QB, 0.0, al, g, 0, 0, NX, W, tr)
            c[e // 50, 0], c[e // 50, 1] = 1.0 if d else 0.0, t
    return QA, QB, c


@njit(cache=True)
def joint(seed, E, NX, W, al=0.2, g=0.97):
    np.random.seed(seed)
    Q = np.random.random((8, 8, 16)) * 0.01
    c = np.zeros(E // 50)
    for e in range(E):
        for test in range(2 if e % 50 == 0 else 1):
            eps = 0.0 if test else max(0.02, 1 - e / (0.6 * E))
            p, q = 0, 6
            for t in range(40):
                a = np.random.randint(16) if np.random.random() < eps else best(Q[p, q])
                n, m, r, d = step(p, q, a // 4, a % 4, NX, W)
                if not test:
                    Q[p, q, a] += al * (r + (0 if d else g * Q[n, m].max()) - Q[p, q, a])
                p, q = n, m
                if d:
                    if test:
                        c[e // 50] = 1
                    break
    return c


@njit(cache=True)
def train_with(partners, seed, E, NX, W, al=0.2, g=0.97):
    """A learns with a different, finished partner B in every round"""
    np.random.seed(seed)
    QA = np.random.random((8, 8, 4)) * 0.01
    tr = np.zeros((41, 2), np.int64)
    for e in range(E):
        k = np.random.randint(len(partners))
        ep(QA, partners[k], max(0.02, 1 - e / (0.6 * E)), al, g, 1, 0, NX, W, tr)
    return QA


@njit(cache=True)
def population(seed, n, E, NX, W, al=0.2, g=0.97):
    """n robots A and n robots B; in every round chance decides who meets whom"""
    np.random.seed(seed)
    QA, QB = np.random.random((n, 8, 8, 4)) * 0.01, np.random.random((n, 8, 8, 4)) * 0.01
    tr = np.zeros((41, 2), np.int64)
    for e in range(E * n):
        ep(QA[np.random.randint(n)], QB[np.random.randint(n)], max(0.02, 1 - e / (0.6 * E * n)), al, g, 1, 1, NX, W, tr)
    return QA, QB


def meet(QA, QB, W=REWARD, NX=NX):
    tr = np.zeros((41, 2), np.int64)
    d, t, b = ep(QA, QB, 0.0, 0.0, 1.0, 0, 0, NX, W, tr)
    return bool(d), int(t), int(b), [tuple(map(int, x)) for x in tr[: t + 1]]


gives_way = lambda way: 'A' if any(p == NICHE for p, q in way) else 'B' if any(q == NICHE for p, q in way) else '-'


def shortest():
    """the best possible number of steps, by looking at all pairs of places"""
    seen, now, t = {(0, 6)}, [(0, 6)], 0
    while now:
        t += 1
        new = []
        for p, q in now:
            for a in range(4):
                for b in range(4):
                    n, m, r, d = step(p, q, a, b, NX, REWARD)
                    if d:
                        return t
                    if (n, m) not in seen:
                        seen.add((n, m))
                        new.append((n, m))
        now = new


if __name__ == '__main__':
    S, E = 200, 3000
    out = dict(repetitions=S, shortest=shortest())
    T = [train(s, E, NX, REWARD) for s in range(S)]
    fin = [meet(a, b) for a, b, _ in T]
    who = [gives_way(f[3]) for f in fin]
    ok = [f[0] for f in fin]
    curve = np.mean([c[:, 0] for *_, c in T], 0)
    jc = np.mean([joint(s, E, NX, REWARD) for s in range(S)], 0)
    first = lambda c, z: int(50 * next(i for i in range(len(c)) if (c[i:] >= z).all()))
    out.update(ind=curve.tolist(), joint=jc.tolist(), ok=sum(ok), steps={int(k): int(v) for k, v in zip(*np.unique([f[1] for f in fin if f[0]], return_counts=True))}, way={k: who.count(k) for k in 'AB-'}, who=who)
    out['rounds95'] = dict(ind=first(curve, 0.95), joint=first(jc, 0.95))
    print('best possible', out['shortest'], '| arrived', out['ok'], 'of', S, 'steps', out['steps'], 'gives way', out['way'], '| 95 % from round', out['rounds95'], flush=True)

    # partners that never met: every A with every foreign B
    Mt = [[None] * S for _ in range(S)]
    same, diff, kinds = [], [], dict(wait=0, bump=0, other=0)
    for i in range(S):
        for j in range(S):
            if i == j or '-' in (who[i], who[j]):
                continue
            d, t, b, w = meet(T[i][0], T[j][1])
            (same if who[i] == who[j] else diff).append(d)
            if not d:
                tail = w[-11:]
                still = all(x == tail[0] for x in tail)
                kinds['bump' if b >= 10 else 'wait' if still else 'other'] += 1
    out['strangers'] = dict(all=float(np.mean(same + diff)), same=float(np.mean(same)), different=float(np.mean(diff)), pairs=[len(same), len(diff)], failures=kinds)
    print('strangers', out['strangers'], flush=True)
    # spread: 20 groups of 10 trainings
    g_same, g_diff = [], []
    for g in range(0, S, 20):
        a, b = [], []
        for i in range(g, g + 20):
            for j in range(g, g + 20):
                if i != j:
                    (a if who[i] == who[j] else b).append(meet(T[i][0], T[j][1])[0])
        g_same.append(np.mean(a)), g_diff.append(np.mean(b))
    print('   ten groups of 20 trainings: same custom %.2f to %.2f, different %.2f to %.2f' % (min(g_same), max(g_same), min(g_diff), max(g_diff)))
    # in how many of the 199 meetings with strangers does each single robot arrive?
    M = np.array([[meet(T[i][0], T[j][1])[0] for j in range(S)] for i in range(S)])
    np.fill_diagonal(M, False)
    out['strangers']['single'] = dict(A=[int(M.sum(1).min()), int(np.median(M.sum(1))), int(M.sum(1).max())], B=[int(M.sum(0).min()), int(np.median(M.sum(0))), int(M.sum(0).max())])
    print('   single robots: arrives with so many of 199 strangers (worst, middle, best)', out['strangers']['single'])
    out['strangers']['groups'] = [float(min(g_same)), float(max(g_same)), float(min(g_diff)), float(max(g_diff))]

    # what helps? tested with 100 strangers (trainings 100 to 199) that were not used in training
    test = [T[j][1] for j in range(100, S)]
    score = lambda QA: [meet(QA, b)[0] for b in test]
    out['help'] = {}
    for n in (1, 2, 5, 20):
        r = np.random.default_rng(n)
        q = [np.mean(score(train_with(np.array([T[j][1] for j in r.choice(100, n, replace=False)]), 1000 + k, 6000, NX, REWARD))) for k in range(60)]
        out['help'][f'{n} partners'] = [float(np.mean(q)), float(min(q)), float(max(q))]
        print('   A trained with', n, 'finished partners, then 100 strangers: %.2f (%.2f to %.2f)' % tuple(out['help'][f'{n} partners']), flush=True)
    # a team of ten and ten that always change partners: do they find ONE custom?
    P = [population(5000 + k, 10, E, NX, REWARD) for k in range(60)]
    inside, one, strangers = [], 0, []
    for QA, QB in P:
        w = [[meet(a, b) for b in QB] for a in QA]
        inside.append(np.mean([x[0] for r in w for x in r]))
        c = {gives_way(x[3]) for r in w for x in r if x[0]}
        one += len(c) == 1
    out['population'] = dict(inside=float(np.mean(inside)), lo=float(min(inside)), one_custom=one, runs=len(P))
    print('   ten and ten with changing partners:', out['population'], flush=True)
    # a rule for everybody: "A gives way". B may not go into the niche, in the training and in the test
    R = [train(s, E, RULE, REWARD) for s in range(S)]
    q = [meet(R[i][0], R[i][1], NX=RULE)[0] for i in range(S)]
    z = [meet(R[i][0], R[j][1], NX=RULE)[0] for i in range(S) for j in range(S) if i != j]
    g = [float(np.mean([meet(R[i][0], R[j][1], NX=RULE)[0] for i in range(k, k + 20) for j in range(k, k + 20) if i != j])) for k in range(0, S, 20)]
    out['rule'] = dict(own=float(np.mean(q)), strangers=float(np.mean(z)), pairs=len(z), groups=[min(g), max(g)])
    print('   trained with the rule "A gives way":', out['rule'])
    # another test: only A has learned with the rule. The 100 strangers of the test above do not know it
    q = [np.mean(score(R[i][0])) for i in range(60)]
    out['rule']['only_a'] = [float(np.mean(q)), float(min(q)), float(max(q))]
    print('   A knows the rule, the 100 strangers do not: %.2f (%.2f to %.2f)' % tuple(out['rule']['only_a']))
    # the same custom, found by chance: all pairs of trainings in which A (B) had learned to give way
    out['custom'] = {}
    for c in 'AB':
        k = [i for i in range(S) if who[i] == c]
        q = [meet(T[i][0], T[j][1])[0] for i in k for j in k if i != j]
        out['custom'][c] = dict(trainings=len(k), pairs=len(q), arrive=float(np.mean(q)))
    print('   both trainings had found the same custom:', out['custom'])
    # two robots from trainings with different customs: what do they do?
    out['mixture'] = {}
    for c, name in (('A', 'both had learned to give way'), ('B', 'both had learned to go first')):
        o = dict(arrive=0, wait=0, bump=0, other=0)
        for i in range(S):
            for j in range(S):
                if who[i] == c and who[j] not in (c, '-'):
                    d, t, b, w = meet(T[i][0], T[j][1])
                    o['arrive' if d else 'bump' if b >= 10 else 'wait' if len(set(w[-11:])) == 1 else 'other'] += 1
        out['mixture'][name] = o
    print('   different customs:', out['mixture'], flush=True)

    # other rewards. What do they learn?
    out['rewards'] = {}
    for name, W in dict(normal=REWARD, only_bumps=np.array([0.0, -3.0, 0.0]), hard_bumps=np.array([0.0, -100.0, 1.0]), no_step_cost=np.array([0.0, -3.0, 10.0])).items():
        q = [meet(*train(s, E, NX, W)[:2], W) for s in range(S)]
        still = np.mean([len(set(f[3][-11:])) == 1 for f in q])  # for the last ten steps
        never = np.mean([len(set(f[3])) == 1 for f in q])
        out['rewards'][name] = dict(arrive=float(np.mean([f[0] for f in q])), bumps=float(np.mean([f[2] for f in q])), stand_still=float(still), never_moved=float(never), steps=float(np.mean([f[1] for f in q])))
        print('   reward', name, W.tolist(), out['rewards'][name], flush=True)
    json.dump(out, open(ROOT + '/E1/E1_part1_corridor_learning.json', 'w'))
