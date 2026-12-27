"""The way of one picture, measured on the laptop (Apple M5 Pro, one processor core): which part is slow?

    .venv/bin/python D4/D4_part2_pipeline_on_laptop.py versions     four versions of the same program, 200 pictures each, in mixed order
    .venv/bin/python D4/D4_part2_pipeline_on_laptop.py spread       2,000 runs of one network: median, 90%, 99%, worst
    .venv/bin/python D4/D4_part2_pipeline_on_laptop.py pipe         one picture after the other, or two stages at the same time
    .venv/bin/python D4/D4_part2_pipeline_on_laptop.py shrink       order and method of making the picture small: four combinations, time and quality
    .venv/bin/python D4/D4_part2_pipeline_on_laptop.py wall         versions 1 to 4 with the clock on the wall

Result: D4/D4_part2_pipeline_on_laptop.json. The first measurement (server with an Intel Xeon processor) stays in D4_part2_camera_pipeline.json.
Camera picture: 1,920 x 1,080 pixels as JPEG. The stages are measured with the processor time of this program."""

import json, os, queue, sys, threading, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4', ROOT + '/C3']
import start
import inspect
import cv2
import numpy as np
import D4_part1_detector_quantisation as Q
from D4_part1_detector_quantisation import *

cv2.setNumThreads(1)
# macOS: ask for a fast core, as the program in front of the user gets it. Without this line the system may use a slow core when other programs run.
if sys.platform == 'darwin':
    import ctypes

    ctypes.CDLL(None).pthread_set_qos_class_self_np(0x21, 0)
OUT = ROOT + '/D4/D4_part2_pipeline_on_laptop.json'
J = json.load(open(OUT)) if os.path.exists(OUT) else {}
# the functions slow_pre, fast_pre and slow_post are the ones of the first measurement
src = open(ROOT + '/D4/D4_part2_camera_pipeline.py').read()
exec(src[src.index('def slow_pre') : src.index('def run(')])
order = np.argsort([-len(truth(s)) for s in SE])[:20]                       # the 20 pictures with the most things


def jpeg(i):
    im = cv2.resize(IM[i], (1728, 1080), interpolation=cv2.INTER_CUBIC)
    im = cv2.copyMakeBorder(im, 0, 0, 96, 96, cv2.BORDER_REPLICATE)
    return cv2.imencode('.jpg', im[..., ::-1], [1, 90])[1]


JPG = [jpeg(i) for i in order]
STAGES = ('open the picture', 'prepare it', 'network', 'clean up the boxes', 'draw and save')


def one(jpg, net, pre_, post_, clock=time.process_time):
    t = [clock()]
    b = cv2.imdecode(jpg, 1)
    t.append(clock())
    x, r = pre_(b, net.S)
    t.append(clock())
    o = net.n.run(None, {'images': x})[0][0]
    t.append(clock())
    D = post_(o, net.S, r, 0.3)
    t.append(clock())
    c = b.copy()
    for _, _, q in D:
        cv2.rectangle(c, (int(q[0]), int(q[1])), (int(q[2]), int(q[3])), (46, 87, 228), 4)
    cv2.imencode('.jpg', cv2.resize(c, (960, 540)), [1, 80])
    t.append(clock())
    return np.diff(t) * 1e3, len(D)


def versions():
    s, t, q = Net(M + 'yolox_s.onnx'), Net(M + 'yolox_tiny.onnx'), Net(M + 'tiny_channel.onnx')
    VS = {
        '1 start': (s, slow_pre, slow_post),
        '2 smaller network': (t, slow_pre, slow_post),
        '3 boxes all at once': (t, slow_pre, dec),
        '4 shrink first': (t, fast_pre, dec),
        'x smaller network with 8 bits': (q, fast_pre, dec),
        'y only the code, network s': (s, fast_pre, dec),
    }
    T, D = {k: [] for k in VS}, {k: 0 for k in VS}
    r = np.random.default_rng(0)
    for rep in range(11):
        for k in r.permutation(list(VS)):
            for j in JPG:
                m, n = one(j, *VS[k])
                if rep:
                    T[k].append(m)
                    D[k] += n
    J['versions'] = dict(computer='Apple M5 Pro, macOS 26.5, one thread, ONNX Runtime ' + ort.__version__, date=time.strftime('%d %B %Y, %H:%M'), load=os.getloadavg()[0],
                         jpeg_kb=round(float(np.mean([len(j) for j in JPG])) / 1e3), stages=STAGES)
    for k, t in T.items():
        t = np.array(t)
        a = t.sum(1)
        J['versions'][k] = dict(stages=np.median(t, 0).round(1).tolist(), sum=round(float(np.median(a)), 1), p10=round(float(np.percentile(a, 10)), 1), p90=round(float(np.percentile(a, 90)), 1), pictures=len(t), boxes=D[k] / len(t))
        print(k, J['versions'][k], flush=True)
    save()


def spread():
    t = Net(M + 'yolox_tiny.onnx')
    x, _ = fast_pre(cv2.imdecode(JPG[0], 1), t.S)
    [t.n.run(None, {'images': x}) for _ in range(20)]
    w, c = [], []
    for _ in range(2000):
        a, b = time.perf_counter(), time.process_time()
        t.n.run(None, {'images': x})
        w.append((time.perf_counter() - a) * 1e3)
        c.append((time.process_time() - b) * 1e3)
    J['spread'] = dict(runs=2000, date=time.strftime('%d %B %Y, %H:%M'), load=os.getloadavg()[0], wall={k: round(float(np.percentile(w, p)), 1) for k, p in (('best', 0), ('median', 50), ('p90', 90), ('p99', 99), ('worst', 100))},
                       cpu={k: round(float(np.percentile(c, p)), 1) for k, p in (('best', 0), ('median', 50), ('p90', 90), ('p99', 99), ('worst', 100))}, mean=round(float(np.mean(w)), 1), over_33=sum(v > 33.3 for v in w))
    print(J['spread'])
    np.save(ROOT + '/D4/intermediate/wall_laptop.npy', np.array(w, np.float32))
    save()


def pipe():
    """Version 4 for 300 pictures as fast as possible: in one program part, and with the network in a second thread."""
    t = Net(M + 'yolox_tiny.onnx')
    clock = time.perf_counter
    X = [JPG[i % 20] for i in range(300)]

    def first(j):
        b = cv2.imdecode(j, 1)
        return (b, *fast_pre(b, t.S))

    def third(b, o, r):
        c = b.copy()
        for _, _, q in dec(o, t.S, r, 0.3):
            cv2.rectangle(c, (int(q[0]), int(q[1])), (int(q[2]), int(q[3])), (46, 87, 228), 4)
        cv2.imencode('.jpg', cv2.resize(c, (960, 540)), [1, 80])

    R = {}
    for rep in range(5):
        L = []
        a0 = clock()
        for j in X:
            a = clock()
            b, x, r = first(j)
            third(b, t.n.run(None, {'images': x})[0][0], r)
            L.append(clock() - a)
        R.setdefault('one after the other', []).append((300 / (clock() - a0), float(np.median(L)) * 1e3))
        q1, q2, L = queue.Queue(1), queue.Queue(1), []

        def cam():
            for j in X:
                a = clock()
                q1.put((a, *first(j)))
            q1.put(None)

        def net():
            while (z := q1.get()) is not None:
                q2.put((z[0], z[1], t.n.run(None, {'images': z[2]})[0][0], z[3]))
            q2.put(None)

        a0 = clock()
        th = [threading.Thread(target=f) for f in (cam, net)]
        [f.start() for f in th]
        while (z := q2.get()) is not None:
            third(*z[1:])
            L.append(clock() - z[0])
        [f.join() for f in th]
        R.setdefault('three stages at the same time', []).append((300 / (clock() - a0), float(np.median(L)) * 1e3))
    J['pipe'] = {k: dict(per_second=[round(min(a for a, _ in v), 1), round(float(np.median([a for a, _ in v])), 1), round(max(a for a, _ in v), 1)], ms=round(float(np.median([b for _, b in v])), 1)) for k, v in R.items()}
    J['pipe']['load'] = os.getloadavg()[0]
    print(J['pipe'])
    save()


def shrink():
    """Version 4 changed two things: the order (first small, then decimal numbers) and the method (4 neighbours instead of the mean of all pixels).
    Here all four combinations. Quality: the 300 views of D4_part2_many_rooms.py, enlarged like the camera pictures."""
    from D4_part2_many_rooms import rooms, truth_of, match

    t, S = Net(M + 'yolox_tiny.onnx'), 416

    def pre_of(decimal_first, how):
        def f(b, S):
            h, w = b.shape[:2]
            r = min(S / h, S / w)
            y = cv2.resize(b.astype(np.float64) if decimal_first else b, (int(w * r), int(h * r)), interpolation=how)
            o = np.full((S, S, 3), 114.0 if decimal_first else 114, np.float64 if decimal_first else np.uint8)
            o[: y.shape[0], : y.shape[1]] = y
            return o.transpose(2, 0, 1)[None].astype(np.float32), r

        return f

    C = {f'{a}, {b}': pre_of(a == 'decimal first', c) for a in ('decimal first', 'small first') for b, c in (('mean of all pixels', cv2.INTER_AREA), ('4 neighbours', cv2.INTER_LINEAR))}
    B = [cv2.imdecode(j, 1) for j in JPG]
    T, r = {k: [] for k in C}, np.random.default_rng(1)
    for rep in range(11):
        for k in r.permutation(list(C)):
            for b in B:
                a = time.process_time()
                C[k](b, S)
                if rep:
                    T[k].append((time.process_time() - a) * 1e3)
    V = rooms()
    J['shrink'] = {}
    for k, f in C.items():
        n = right = wrong = 0
        for im, se in zip(V['im'], V['se']):
            g = [(a, np.array(b) * 1080 / 500 + [96, 0, 96, 0], c) for a, b, c in truth_of(se)]
            b = cv2.copyMakeBorder(cv2.resize(im, (1728, 1080), interpolation=cv2.INTER_CUBIC), 0, 0, 96, 96, cv2.BORDER_REPLICATE)[..., ::-1].copy()
            x, q = f(b, S)
            m = match(dec(t.n.run(None, {'images': x})[0][0], S, q, 0.3), g)
            n, right, wrong = n + len(g), right + int(sum(a[1] for a in m)), wrong + sum(not a[1] for a in m)
        J['shrink'][k] = dict(ms=round(float(np.median(T[k])), 2), things=n, found=right, wrong=wrong)
        print(k, J['shrink'][k], flush=True)
    save()


def wall():
    s, t = Net(M + 'yolox_s.onnx'), Net(M + 'yolox_tiny.onnx')
    VS = {'1 start': (s, slow_pre, slow_post), '2 smaller network': (t, slow_pre, slow_post), '3 boxes all at once': (t, slow_pre, dec), '4 shrink first': (t, fast_pre, dec)}
    T, r = {k: [] for k in VS}, np.random.default_rng(2)
    for rep in range(11):
        for k in r.permutation(list(VS)):
            for j in JPG:
                m = one(j, *VS[k], clock=time.perf_counter)[0].sum()
                if rep:
                    T[k].append(m)
    J['wall'] = dict(load=os.getloadavg()[0], **{k: {n: round(float(np.percentile(v, p)), 1) for n, p in (('median', 50), ('p90', 90), ('p99', 99))} for k, v in T.items()})
    print(J['wall'])
    save()


def save():
    json.dump(J, open(OUT, 'w'), indent=1, default=float)


if __name__ == '__main__':
    for a in sys.argv[1:] or ('versions', 'spread', 'pipe', 'shrink', 'wall'):
        dict(versions=versions, spread=spread, pipe=pipe, shrink=shrink, wall=wall)[a]()
