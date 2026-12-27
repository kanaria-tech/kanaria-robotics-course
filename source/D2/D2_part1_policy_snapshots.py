import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D2']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, json, copy, random, math, numpy as np

sys.path.insert(0, (ROOT + '/webots_exercises/D2_1_too_weak/controllers/swing_up'))
import practice as P
from practice import *

src = open(P.__file__).read().replace("    for n in range(rounds):\n", "    for n in range(rounds):\n        SNAP(n, table)\n")


def life(seed, every=10, **k):
    S = {}
    g = {'__name__': 'p', 'SNAP': lambda n, t: S.__setitem__(n, copy.deepcopy(t.q)) if n % every == 0 else None}
    exec(src, g)
    a = dict(rounds=1000, cur=0.1, pat=0.95, kind='height', fg=0.0)
    a.update(k)
    T = g['Table'](a['fg'])
    c = g['practise'](T, a['rounds'], a['cur'], a['pat'], a['kind'], 1.2, seed)
    S[a['rounds']] = T.q
    return np.array(sorted(S)), np.array([S[k] for k in sorted(S)], dtype=np.float32), np.array(c)


n, q, c = life(5)
print('seed5 exams', c.round(2)[::5])
sp = life(5, 1000, kind='speed')[1][-1]
tp = life(5, 1000, kind='top')[1][-1]
pt = life(5, 1000, pat=0.3)[1][-1]
fg = life(5, 1000, fg=-20)[1][-1]
np.savez_compressed('D2/intermediate/e8.npz', n=n, q=q, c=c, speed=sp, top=tp, pat=pt, fg=fg)


def run(Q, T=200, q0=-math.pi / 2):
    a, w = q0, 0.0
    o = []
    for t in range(T):
        row = Q[P.Table.cell(None, a, w)]
        k = int(np.argmax(row))
        u = MOVES[k]
        o.append((a, w, u, float(max(row))))
        a, w = move(a, w, u, 1.2)
    return np.array(o)


Q = q[-1]
L = run(Q)
print('value at start', Q[P.Table.cell(None, -math.pi / 2, 0.0)])
r = [(math.sin(x) - 1) / 2 for x in L[1:, 0]]
print('true discounted', sum(0.95**i * x for i, x in enumerate(r)))
for t in range(6, 12):
    a, w, u, v = L[t]
    c0 = P.Table.cell(None, a, w)
    print(
        t,
        'deg from down',
        round(math.degrees(a) + 90, 1),
        'w',
        round(w, 2),
        'u',
        u,
        'cell',
        divmod(c0, 25),
        'Q',
        Q[c0].round(2),
        'r next',
        round(r[t], 2),
        'max next',
        round(L[t + 1, 3], 2),
    )
for nm, QQ in (('speed', sp), ('top', tp), ('pat', pt), ('fg', fg)):
    l = run(QQ, 400)
    print(nm, 'turns', round((l[-1, 0] - l[0, 0]) / 6.283, 1), 'up', np.mean(np.sin(l[:, 0]) > 0.87))
