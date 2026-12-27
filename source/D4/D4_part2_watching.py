"""How does a detector get worse, and which cheap signals notice it? Many random cases instead of one lucky one.

    .venv/bin/python D4/D4_part2_watching.py curves     blur, dirt and darkness in steps, 300 views each
    .venv/bin/python D4/D4_part2_watching.py nights     which signal notices which fault, from 50 pictures of one evening
    .venv/bin/python D4/D4_part2_watching.py size       other picture sizes: time on this laptop, things found, by distance
    .venv/bin/python D4/D4_part2_watching.py kinds      the same found things, split by kind and distance (after size)
    .venv/bin/python D4/D4_part2_watching.py which      which boxes stand behind the numbers: all kinds, or only chairs, tables and plants
    .venv/bin/python D4/D4_part2_watching.py pairs      40 dirty lenses, each on the same 300 views as the clean lens; false alarms of four signals together

Detector: YOLOX-tiny (32 bits, 416 pixels), score above 0.3, a box is right from IoU 0.5 on. Pictures: D4_part2_many_rooms.py (one
computer-made room, 300 random places of the camera). Result: D4/D4_part2_watching.json.
Dirt: smudges on the lens at random places. Every robot gets its own lens; 40 lenses for each step.
Right and wrong boxes are counted only for chairs, tables and plants, because only their true places are known. The signals use the boxes of all kinds,
as the robot has to.
Signals of one picture: mean score of the boxes, number of boxes, sharpness (variance of the Laplacian), brightness (mean of all pixels)."""

import json, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4', ROOT + '/C3']
import start
import cv2
import numpy as np
from D4_part1_detector_quantisation import Net, M
from D4_part2_many_rooms import rooms, truth_of, match

OUT = ROOT + '/D4/D4_part2_watching.json'
J = json.load(open(OUT)) if os.path.exists(OUT) else {}
V = rooms()
IM, T = V['im'], [truth_of(s) for s in V['se']]
Z = V['z']
N = len(IM)
H, W = IM[0].shape[:2]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)


def save():
    json.dump(J, open(OUT, 'w'), indent=1, default=float)


def blur(im, s):
    return cv2.GaussianBlur(im, (0, 0), s) if s else im


def lens(seed, k):
    """k smudges at random places, as a map from 0 (clean) to 0.93 (dirty)"""
    r = np.random.default_rng(seed)
    m = np.zeros((H, W), np.float32)
    for _ in range(k):
        x, y, s = r.uniform(0, W), r.uniform(0, H), r.uniform(25, 80)
        m = np.maximum(m, np.exp(-((((xx - x) ** 2 + (yy - y) ** 2) / s**2) ** 2)))
    return m[..., None] * 0.93


def dirty(im, m):
    b = cv2.GaussianBlur(im, (0, 0), 9).astype(np.float32) * 0.55 + 95 * 0.45
    return (im * (1 - m) + b * m).astype(np.uint8)


def dark(im, g, r):
    return np.clip(im.astype(np.float32) * g + r.normal(size=im.shape) * 4, 0, 255).astype(np.uint8)


def signals(net, im, t):
    """what the robot can know (score, boxes, sharpness, brightness), and what only we know (found, wrong)"""
    D = net(im, 0.3)
    q = match(D, t)
    g = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)
    return [sum(p for _, p, _ in D), len(D), float(cv2.Laplacian(g, cv2.CV_64F).var()), float(im.mean()), sum(a[1] for a in q), sum(not a[1] for a in q), len(t)]


def total(A):
    A = np.array(A, float)
    return dict(found=int(A[:, 4].sum()), things=int(A[:, 6].sum()), wrong=int(A[:, 5].sum()), score=round(A[:, 0].sum() / max(1, A[:, 1].sum()), 3),
                boxes=round(A[:, 1].mean(), 2), sharp=round(A[:, 2].mean(), 1), bright=round(A[:, 3].mean(), 1), pictures=len(A))


def curves():
    net = Net(M + 'yolox_tiny.onnx')
    r = np.random.default_rng(1)
    J['blur'] = []
    for s in (0, 1, 2, 3, 4, 5, 6, 8, 10, 12):
        A = [signals(net, blur(im, s), t) for im, t in zip(IM, T)]
        o = total(A)
        # spread: 1,000 times 40 pictures at random, as in the first version of this test
        A = np.array(A, float)
        f = [A[j, 4].sum() / A[j, 6].sum() for j in (r.choice(N, 40, replace=False) for _ in range(1000))]
        o['share_40'] = [round(float(v), 3) for v in np.percentile(f, (2.5, 50, 97.5))]
        J['blur'].append((s, o))
        print('blur', s, o, flush=True)
    J['dirt'] = []
    for k in (0, 3, 6, 9, 12, 18, 24):
        per = []
        for q in range(40 if k else 1):
            m = lens(1000 + q, k)
            I = range(N) if not k else r.choice(N, 50, replace=False)
            per.append(total([signals(net, dirty(IM[i], m) if k else IM[i], T[i]) for i in I]))
        o = {a: round(float(np.mean([p[a] for p in per])), 3) for a in ('score', 'boxes', 'sharp', 'bright')}
        sh = [p['found'] / p['things'] for p in per]
        o.update(share=round(sum(p['found'] for p in per) / sum(p['things'] for p in per), 3), worst=round(min(sh), 3), best=round(max(sh), 3), lenses=len(per))
        J['dirt'].append((k, o))
        print('dirt', k, o, flush=True)
    J['dark'] = []
    for g in (1, 0.7, 0.5, 0.35, 0.25, 0.15, 0.1):
        o = total([signals(net, dark(im, g, r) if g < 1 else im, t) for im, t in zip(IM, T)])
        J['dark'].append((g, o))
        print('dark', g, o, flush=True)
    save()


def nights():
    """One evening = 50 pictures. A signal gives an alarm if its mean is outside the range of 99 of 100 healthy evenings."""
    net, rough = Net(M + 'yolox_tiny.onnx'), Net(M + 'tiny_tensor.onnx')
    r = np.random.default_rng(7)
    good = np.array([signals(net, im, t) for im, t in zip(IM, T)], float)
    F = {
        'healthy': lambda: good,
        'out of focus (4 pixels)': lambda: np.array([signals(net, blur(im, 4), t) for im, t in zip(IM, T)], float),
        'out of focus (6 pixels)': lambda: np.array([signals(net, blur(im, 6), t) for im, t in zip(IM, T)], float),
        'evening light (0.25)': lambda: np.array([signals(net, dark(im, 0.25, r), t) for im, t in zip(IM, T)], float),
        'red and blue exchanged': lambda: np.array([signals(net, im[..., ::-1], t) for im, t in zip(IM, T)], float),
        'camera upside down': lambda: np.array([signals(net, im[::-1, ::-1], [(a, [W - b[2], H - b[3], W - b[0], H - b[1]], k) for a, b, k in t]) for im, t in zip(IM, T)], float),
        '8 bits, one ruler per layer': lambda: np.array([signals(rough, im, t) for im, t in zip(IM, T)], float),
    }
    X = {k: f() for k, f in F.items()}
    lenses = []
    for q in range(40):
        m = lens(1000 + q, 12)
        I = r.choice(N, 60, replace=False)
        lenses.append(np.array([signals(net, dirty(IM[i], m), T[i]) for i in I], float))
    X['dirty lens (12 spots)'] = lenses

    def evening(A, n):
        A = A[r.integers(len(A))] if isinstance(A, list) else A
        a = A[r.integers(0, len(A), n)]
        return [a[:, 0].sum() / max(1, a[:, 1].sum()), a[:, 1].mean(), a[:, 2].mean(), a[:, 3].mean()], a[:, 4].sum() / a[:, 6].sum()

    J['nights'] = {}
    for n in (10, 50, 200):
        base = np.array([evening(good, n)[0] for _ in range(5000)])
        lo, hi = np.percentile(base, (0.5, 99.5), axis=0)
        for k, A in X.items():
            e = [evening(A, n) for _ in range(2000)]
            a = np.array([q[0] for q in e])
            J['nights'].setdefault(k, {})[n] = dict(zip(('score', 'boxes', 'sharp', 'bright'), [round(float(v), 3) for v in ((a < lo) | (a > hi)).mean(0)]), found=round(float(np.mean([q[1] for q in e])), 3))
        J['nights'].setdefault('range', {})[n] = [lo.round(3).tolist(), hi.round(3).tolist()]
    for k in J['nights']:
        print(k, J['nights'][k])
    J['night_means'] = {k: total(np.concatenate(A) if isinstance(A, list) else A) for k, A in X.items()}
    print(J['night_means'])
    save()


def size():
    import ctypes, onnx
    from D4_part1_detector_quantisation import pre

    J['size'] = {}
    nets, X = {}, {}
    for S in (160, 224, 320, 416, 544, 640):
        g = onnx.load(M + 'yolox_tiny.onnx')
        for t in list(g.graph.input) + list(g.graph.output):
            d = t.type.tensor_type.shape.dim
            if t.name == 'images':
                d[2].dim_value = d[3].dim_value = S
            else:
                d[1].dim_param = 'n'
        del g.graph.value_info[:]
        f = f'/tmp/robotics/D4/size{S}.onnx'
        onnx.save(g, f)
        nets[S] = Net(f)
        X[S] = [pre(IM[i], S)[0] for i in range(30)]
    if sys.platform == 'darwin':
        ctypes.CDLL(None).pthread_set_qos_class_self_np(0x21, 0)         # a fast core, as in D4_part2_pipeline_on_laptop.py
    ms = {S: [] for S in nets}
    r = np.random.default_rng(0)
    for rep in range(11):
        for S in r.permutation(list(nets)):
            for x in X[S]:
                a = time.process_time()
                nets[S].n.run(None, {'images': x})
                if rep:
                    ms[S].append((time.process_time() - a) * 1e3)
    for S, net in nets.items():
        got = {k: [0, 0] for k in ('near', 'middle', 'far')}
        wrong = 0
        for i in range(N):
            q = match(net(IM[i], 0.3), T[i])
            wrong += sum(not a[1] for a in q)
            hit = {a[2] for a in q if a[1]}
            for _, _, k in T[i]:
                d = 'near' if Z[i][k] < 2 else 'middle' if Z[i][k] < 3 else 'far'
                got[d][1] += 1
                got[d][0] += k in hit
        t = np.array(ms[S])
        J['size'][str(S)] = dict(ms=round(float(np.median(t)), 2), p10=round(float(np.percentile(t, 10)), 2), p90=round(float(np.percentile(t, 90)), 2),
                                 runs=len(t), found=sum(v[0] for v in got.values()), things=sum(v[1] for v in got.values()), wrong=wrong, by_distance=got)
        print(S, J['size'][str(S)], flush=True)
    save()


def kinds():
    """the found things of size() again, split by kind and distance, and by hidden or free (needs the networks that size() writes)"""
    se = V['se']
    for S in (160, 224, 320, 416, 544, 640):
        net, k3, hid = Net(f'/tmp/robotics/D4/size{S}.onnx'), {}, {}
        for i in range(N):
            hit = {a[2] for a in match(net(IM[i], 0.3), T[i]) if a[1]}
            for n, _, k in T[i]:
                z = Z[i][k]
                d = 'near' if z < 2 else 'middle' if z < 3 else 'far'
                m = se[i] == k
                edge = np.zeros_like(m)
                for ax, s in ((0, 1), (0, -1), (1, 1), (1, -1)):
                    edge |= np.roll(m, s, ax)
                edge &= ~m
                covered = sum((edge & (se[i] == j)).sum() for j in range(4) if j != k and Z[i][j] < z) / edge.sum()
                for D, key in ((k3, (n, d)), (hid, 'partly hidden' if covered > 0.05 else 'free')):
                    key = key if isinstance(key, str) else ' '.join(key)
                    D.setdefault(key, [0, 0])
                    D[key][0] += int(k in hit)
                    D[key][1] += 1
        J['size'][str(S)].update(by_kind=k3, by_hidden=hid)
        assert sum(v[0] for v in k3.values()) == J['size'][str(S)]['found'], S
        print(S, k3, hid)
    net, r = Net(M + 'yolox_tiny.onnx'), np.random.default_rng(3)
    J['changed_by_kind'] = {}
    for name, f in (('clean', lambda x: x), ('blur 6', lambda x: blur(x, 6)), ('light 0.25', lambda x: dark(x, 0.25, r))):
        k1 = {}
        for i in range(N):
            hit = {a[2] for a in match(net(f(IM[i]), 0.3), T[i]) if a[1]}
            for n, _, k in T[i]:
                k1.setdefault(n, [0, 0])
                k1[n][0] += int(k in hit)
                k1[n][1] += 1
        J['changed_by_kind'][name] = k1
        print(name, {n: f'{a / b:.1%}' for n, (a, b) in k1.items()}, f'{sum(a for a, _ in k1.values()) / sum(b for _, b in k1.values()):.1%}')
    save()


def which():
    """How many boxes stand behind the numbers? The signals (score, number of boxes) use all kinds; right and wrong only chairs, tables and plants."""
    from D4_part2_many_rooms import KEEP

    net, r = Net(M + 'yolox_tiny.onnx'), np.random.default_rng(3)
    J['which_boxes'] = {}
    for name, f in (('clean', lambda x: x), ('blur 6', lambda x: blur(x, 6)), ('light 0.25', lambda x: dark(x, 0.25, r))):
        every, three, right = [], [], 0
        for im, t in zip(IM, T):
            D = net(f(im), 0.3)
            every += [p for _, p, _ in D]
            three += [p for n, p, _ in D if n in KEEP]
            right += sum(a[1] for a in match(D, t))
        J['which_boxes'][name] = dict(all_boxes=len(every), three_kinds=len(three), right=right, wrong=len(three) - right,
                                      mean_score_all=round(100 * float(np.mean(every)), 1), mean_score_three_kinds=round(100 * float(np.mean(three)), 1))
        print(name, J['which_boxes'][name], flush=True)
    save()


def pairs():
    """Every dirty lens sees the same 300 views as the clean one, so the difference comes from the dirt and not from other views."""
    net = Net(M + 'yolox_tiny.onnx')
    good = np.array([signals(net, im, t) for im, t in zip(IM, T)], float)
    n = good[:, 6].sum()
    J['pairs'] = dict(clean=dict(found=round(good[:, 4].sum() / n, 3), wrong=int(good[:, 5].sum())))
    for k in (12, 24):
        f, w = [], []
        for q in range(40):
            m = lens(1000 + q, k)
            A = np.array([signals(net, dirty(im, m), t) for im, t in zip(IM, T)], float)
            f.append(A[:, 4].sum() / n)
            w.append(int(A[:, 5].sum()))
        J['pairs'][str(k)] = dict(mean=round(float(np.mean(f)), 3), worst=round(min(f), 3), best=round(max(f), 3), worse_than_clean=int(sum(v < good[:, 4].sum() / n for v in f)), wrong_mean=float(np.mean(w)), lenses=40)
        print(k, J['pairs'], flush=True)
    r = np.random.default_rng(11)

    def evening():
        a = good[r.integers(0, N, 50)]
        return [a[:, 0].sum() / max(1, a[:, 1].sum()), a[:, 1].mean(), a[:, 2].mean(), a[:, 3].mean()]

    base = np.array([evening() for _ in range(20000)])
    for name, p in (('limit 1 in 100 each', 0.5), ('limit 1 in 400 each', 0.125)):
        lo, hi = np.percentile(base, (p, 100 - p), axis=0)
        J['pairs']['any of four signals, ' + name] = round(float(((base < lo) | (base > hi)).any(1).mean()), 4)
    print(J['pairs'])
    save()


if __name__ == '__main__':
    for a in sys.argv[1:] or ('curves', 'nights', 'size', 'kinds', 'which', 'pairs'):
        dict(curves=curves, nights=nights, size=size, kinds=kinds, which=which, pairs=pairs)[a]()
