"""Two questions of topic D3.6, answered with the toy model of part 1 (D3_shared_toy_vla.py) and twelve trainings each.

    where should the 50 demonstrations be recorded?   1 place x 50, 5 x 10, 10 x 5, 50 x 1   (slide "Many places or many repetitions?")
    does a small error on the recordings mean success?  25 demonstrations, 1,500 steps; error on them, error on 50 others, success

The protocol is the one of part 1 (D3_part1_toy_vla_seeds.py): each of the six robots is the new one once, two sets of demonstrations.
Success: the hand ends less than 3 cm beside the named object, 300 new pictures.

    python3 D3/D3_part2_toy_vla_seeds.py run 0 2 4      new robot = 0, 2, 4 (one process); 1 3 5 in a second one
    python3 D3/D3_part2_toy_vla_seeds.py table          -> D3_part2_toy_vla_seeds.json
"""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start
from D3_shared_toy_vla import *

OUT = ROOT + '/D3/D3_part2_toy_vla_seeds.json'
PART = lambda k: f'{ROOT}/D3/intermediate/toy2_seeds_{k}.json'
B = [Body(i) for i in range(6)]
PLACES = (1, 5, 10, 50)
STEPS = (1, 25, 50, 100, 150, 200, 300, 400, 600, 800, 1000, 1250, 1500)
T0 = time.time()
test = [scene(np.random.default_rng(900 + i), 300, B[i]) for i in range(6)]
ok = lambda p, i: float((err(p, test[i], i) < 3).mean() * 100)
data = lambda i: scene(np.random.default_rng(10 + i), 1000, B[i])[:3]


def at_places(rr, k, body, n=50):
    """n pictures: the named object stands at one of k places (each 0.9 cm more or less), the others anywhere"""
    q = PX @ np.linalg.inv(body.Rc).T
    c = [rr.uniform([-0.62, -0.42], [0.62, 0.42]) for _ in range(k)]
    X, w, Y = [], [], []
    for i in range(n):
        ps = [c[i % k] + rr.normal(size=2) * 0.03]
        m = rr.integers(2, 5)
        cs = rr.permutation(NW)[:m]
        while len(ps) < m:
            z = rr.uniform([-0.62, -0.42], [0.62, 0.42])
            if all(np.hypot(*(z - o)) > 0.26 for o in ps):
                ps.append(z)
        im = (np.broadcast_to(body.table, (H, W, 3)) * (1 + 0.10 * rr.normal())).copy()
        for cc, z in zip(cs, ps):
            u = q - body.shift - z
            d = np.maximum(np.abs(u[..., 0]), np.abs(u[..., 1])) if cc % 2 else np.hypot(u[..., 0], u[..., 1])
            al = np.clip((0.115 - d) * 18 + 0.5, 0, 1)[..., None]
            im = im * (1 - al) + COL[cc] * al
        X.append((np.clip(im * body.tint * rr.uniform(0.85, 1.12) + rr.normal(size=im.shape) * 0.025, 0, 1) * 255).astype(np.uint8))
        w.append(cs[0])
        Y.append((body.A @ ps[0]).astype(np.float32))
    return np.stack(X), np.array(w), np.stack(Y)


if sys.argv[1] == 'run':
    for new in map(int, sys.argv[2:]):
        R = json.load(open(PART(new))) if os.path.exists(PART(new)) else {}

        def do(key, f):
            if key not in R:
                R[key] = f()
                json.dump(R, open(PART(new), 'w'), indent=0)
                print(new, key, np.round(R[key], 1).tolist(), f'[{time.time() - T0:.0f} s]', flush=True)

        P = fit([(*data(i), i) for i in range(6) if i != new], 2600, init(20 + new, 6), seed=20 + new, bs=48)  # the same practice as in part 1
        for s in range(2):
            for k in PLACES:
                do(f'place_{k}_{s}', lambda: ok(fit([(*at_places(np.random.default_rng(300 + 10 * new + s), k, B[new]), new)], 400, P, seed=s, bs=32), new))

            def f():
                pool = scene(np.random.default_rng(700 + 10 * new + s), 200, B[new])
                D = (*[a[:25] for a in pool[:3]], new)
                V = [a[100:150] for a in pool[:3]]
                _, h = fit([D], 1500, P, seed=s, bs=32, log=STEPS)
                b = np.full(50, new)
                return [[t, l, float(loss(q, V[0], V[1], b, V[2])), ok(q, new)] for t, l, q in h]

            do(f'loss_{s}', f)

if sys.argv[1] == 'table':
    L = [json.load(open(PART(k))) for k in range(6)]
    st = lambda v: dict(mean=round(float(np.mean(v)), 1), lo=round(float(np.min(v)), 1), hi=round(float(np.max(v)), 1), n=len(v))
    O = {f'place_{k}': st([r[f'place_{k}_{s}'] for r in L for s in range(2)]) for k in PLACES}
    A = np.array([r[f'loss_{s}'] for r in L for s in range(2)])  # run x step x (step, on the 25, on 50 others, success)
    # the loss is the mean of |error| of the two numbers, in units of 15 cm
    O['loss'] = [
        dict(step=int(A[0, j, 0]), train_cm=round(A[:, j, 1].mean() * 15, 2), other_cm=round(A[:, j, 2].mean() * 15, 2), success=round(A[:, j, 3].mean(), 1),
             lo=round(A[:, j, 3].min(), 1), hi=round(A[:, j, 3].max(), 1))
        for j in range(A.shape[1])
    ]
    O['loss_runs'] = np.round(A[:, :, 1:], 4).tolist()
    json.dump(O, open(OUT, 'w'), indent=0)
    [print(k, v) for k, v in O.items() if k not in ('loss', 'loss_runs')]
    [print(q) for q in O['loss']]
