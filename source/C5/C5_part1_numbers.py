import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C5']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys

sys.path[:0] = [ROOT + '/C5']
from C5_shared_planning_library import *
import json

for Z in (1, 3):
    F = np.kron(lib(), np.ones((Z, Z), bool))
    m = lambda v: (v[0] * Z + Z // 2, v[1] * Z + Z // 2)
    for nm, cells, s, g, ahead in (('door', [(20, y) for y in (22, 23, 24)], (2, 27), (44, 22), 4), ('trolley', None, (2, 27), (44, 22), 3)):
        s, g = m(s), m(g)
        d = DLite(F, s, g)
        d.compute()
        n1 = len(d.order)
        p = d.path()
        bad = [v for v in d.order if not F[v[1], v[0]]]
        if cells:
            k = next(i for i, v in enumerate(p) if v[0] >= 16 * Z)
            ch = [(x * Z + a, y * Z + b) for x, y in cells for a in range(Z) for b in range(Z)]
        else:
            k = next(i for i, v in enumerate(p) if v[0] >= 22 * Z)
            q = p[k + ahead * Z]
            ch = [(q[0] + a, q[1] + b) for a in range(Z) for b in range(-Z, 2 * Z) if F[q[1] + b, q[0] + a]]
        r = p[k]
        d.move(r)
        d.change(ch, False)
        d.compute()
        n2 = len(d.order)
        p2 = d.path()
        F2 = F.copy()
        for x, y in ch:
            F2[y, x] = False
        pa, oa, _ = astar(F2, r, g)
        print(Z, nm, 'first', n1, 'repair', n2, 'new', len(oa), round(plen(p2) / 2 / Z, 2), round(plen(pa) / 2 / Z, 2), 'blocked in order', len(bad))
