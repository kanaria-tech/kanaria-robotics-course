"""300 random views of the room of lecture C3, with the true boxes, for the tests of D4 part 2 (picture size, blur, dirty lens).

    .venv/bin/python D4/D4_part2_many_rooms.py        makes /tmp/robotics/D4/rooms300.npz (needs about 2 minutes)

The 40 views of C3 stay as they are. Here the same rules choose other places of the camera (another random number).
from D4_part2_many_rooms import rooms, match, truth_of"""

import inspect, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4', ROOT + '/C3']
import start
import numpy as np

F = '/tmp/robotics/D4/rooms300.npz'
SEED, COUNT = 2026, 300


def rooms():
    if not os.path.exists(F):
        keep, sys.argv = sys.argv, ['x', 'nothing']
        import C3_part1_object_detection as O
        sys.argv = keep
        t = inspect.getsource(O.views)
        for a, b in (("'/tmp/robotics/C3/views.npz'", repr(F)), ('default_rng(5)', f'default_rng({SEED})'), ('< 40', f'< {COUNT}'),
                     ('q.depth().astype(np.float32)', 'np.array([np.median(q.depth()[L == k]) if (L == k).any() else 0 for k in range(4)], np.float32)')):
            assert t.count(a) == 1, a
            t = t.replace(a, b)
        exec(t, O.__dict__)
        O.views()
    return dict(np.load(F))


NAME = {0: 'chair', 1: 'chair', 2: 'dining table', 3: 'potted plant'}
KEEP = set(NAME.values())


def truth_of(L, minpx=700):
    """the rule of lecture C3: a thing counts if at least 700 of its pixels are visible"""
    o = []
    for k in range(4):
        ys, xs = np.where(L == k)
        if len(ys) >= minpx:
            o.append((NAME[k], [xs.min(), ys.min(), xs.max() + 1, ys.max() + 1], k))
    return o


def iou(a, b):
    w, h = min(a[2], b[2]) - max(a[0], b[0]), min(a[3], b[3]) - max(a[1], b[1])
    i = max(0, w) * max(0, h)
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i + 1e-9)


def match(D, T, limit=0.5):
    """list (score, right?, number of the true thing). A box is right from IoU 0.5 on, every thing counts only once, as in C3"""
    used, out = set(), []
    for n, p, b in sorted(D, key=lambda d: -d[1]):
        if n not in KEEP:
            continue
        c = [(iou(b, t[1]), i) for i, t in enumerate(T) if i not in used and t[0] == n]
        best = max(c, default=(0, -1))
        ok = best[0] >= limit
        used |= {best[1]} if ok else set()
        out.append((p, ok, T[best[1]][2] if ok else None))
    return out


if __name__ == '__main__':
    V = rooms()
    print(V['im'].shape, 'things', sum(len(truth_of(s)) for s in V['se']))
