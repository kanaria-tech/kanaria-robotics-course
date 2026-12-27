import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, pickle
from D3_shared_toy_vla import *

F = ROOT + '/D3/D3_shared_toy_vla_results.json'
J = json.load(open(F)) if os.path.exists(F) else {}
sv = lambda: json.dump(J, open(F, 'w'), indent=0)
B = [Body(i) for i in range(6)]
NEW = 5
T0 = time.time()
r = np.random.default_rng(1)
do = sys.argv[1:]
BS = 32
test = [scene(np.random.default_rng(900 + i), 300, B[i]) for i in range(6)]
ok = lambda p, i, h=None: float((err(p, test[i], i if h is None else h) < 3).mean() * 100)
sets = [(*scene(np.random.default_rng(10 + i), 1000, B[i])[:3], i) for i in range(5)]  # five old bodies
if 'pre' in do:
    p = fit(sets, 2600, init(0, 6), bs=48)
    pickle.dump(jax.tree.map(np.asarray, p), open((ROOT + '/D3/intermediate/toy_pre.pkl'), 'wb'))
    J['pre'] = [ok(p, i) for i in range(6)]
    print('pre', J['pre'], time.time() - T0)
    sv()
if len(do) == 1 and do[0] == 'pre':
    sys.exit()
P = pickle.load(open((ROOT + '/D3/intermediate/toy_pre.pkl'), 'rb'))
pool = [scene(np.random.default_rng(50 + s), 200, B[NEW]) for s in range(3)]
if 'n' in do:
    R = J.setdefault('n', {})
    for n in (5, 10, 25, 50, 100, 200):
        for s in range(3):
            D = [(*[a[:n] for a in pool[s][:3]], NEW)]
            for nm, p0 in (('pre', P), ('scratch', init(s + 7, 6))):
                k = f'{nm}_{n}_{s}'
                if k in R:
                    continue
                R[k] = ok(fit(D, 400, p0, seed=s, bs=BS), NEW)
                print(k, round(R[k]), round(time.time() - T0), flush=True)
                sv()
if 'kind' in do:
    R = J.setdefault('kind', {})
    D = (*[a[:50] for a in pool[0][:3]], NEW)
    old = lambda p: float(np.mean([ok(p, i) for i in range(5)]))
    R['before'] = [ok(P, NEW), old(P)]
    for nm, kw, S in (
        ('all', {}, [D]),
        ('head', dict(freeze=('c', 'b', 'film', 'h')), [D]),
        ('all+old', {}, [(*D, 1.0)] + [(*[a[:200] for a in q[:3]], q[3], 0.2) for q in sets]),
    ):
        if nm not in R:
            p = fit(S, 600, P, seed=0, bs=BS, **kw)
            R[nm] = [ok(p, NEW), old(p)]
            print(nm, R[nm], round(time.time() - T0), flush=True)
            sv()
if 'loss' in do:
    D = [(*[a[:25] for a in pool[1][:3]], NEW)]
    p, h = fit(D, 1500, P, seed=1, bs=BS, log=(1, 25, 50, 100, 150, 200, 300, 400, 600, 800, 1000, 1250, 1500))
    J['loss'] = [[t, l, ok(q, NEW)] for t, l, q in h]
    print(J['loss'])
    sv()
if 'place' in do:
    R = J.setdefault('place', {})
    for nm, k in (('1 place', 1), ('5 places', 5), ('10 places', 10), ('50 places', 50)):
        for s in range(3):
            if f'{nm}_{s}' in R:
                continue
            rr = np.random.default_rng(300 + s)
            body = B[NEW]
            c = np.stack([rr.uniform([-0.62, -0.42], [0.62, 0.42]) for _ in range(k)])
            X = []
            w = []
            Y = []
            # the named object stands at one of k places (+- 1 cm), the others anywhere
            import types

            for i in range(50):
                while 1:
                    a = scene(rr, 1, body)
                    if 1:
                        tgt = c[i % k] + rr.normal(size=2) * 0.03
                        # redraw with chosen place: build by hand
                        q = PX @ np.linalg.inv(body.Rc).T
                        n = rr.integers(2, 5)
                        cs = rr.permutation(NW)[:n]
                        ps = [tgt]
                        while len(ps) < n:
                            z = rr.uniform([-0.62, -0.42], [0.62, 0.42])
                            if all(np.hypot(*(z - o)) > 0.26 for o in ps):
                                ps.append(z)
                        im = np.broadcast_to(body.table, (H, W, 3)) * (1 + 0.10 * rr.normal())
                        im = im.copy()
                        for cc, z in zip(cs, ps):
                            u = q - body.shift - z
                            d = np.maximum(np.abs(u[..., 0]), np.abs(u[..., 1])) if cc % 2 else np.hypot(u[..., 0], u[..., 1])
                            al = np.clip((0.115 - d) * 18 + 0.5, 0, 1)[..., None]
                            im = im * (1 - al) + COL[cc] * al
                        X.append((np.clip(im * body.tint * rr.uniform(0.85, 1.12) + rr.normal(size=im.shape) * 0.025, 0, 1) * 255).astype(np.uint8))
                        w.append(cs[0])
                        Y.append((body.A @ tgt).astype(np.float32))
                        break
            p = fit([(np.stack(X), np.array(w), np.stack(Y), NEW)], 400, P, seed=s, bs=BS)
            R[f'{nm}_{s}'] = ok(p, NEW)
            print(nm, s, round(R[f'{nm}_{s}']), round(time.time() - T0), flush=True)
            sv()
