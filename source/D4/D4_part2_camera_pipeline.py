import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from D4_part1_detector_quantisation import *
import glob

i = int(np.argmax([len(truth(s)) for s in SE]))
im = cv2.resize(IM[i], (1728, 1080), interpolation=cv2.INTER_CUBIC)
im = cv2.copyMakeBorder(im, 0, 0, 96, 96, cv2.BORDER_REPLICATE)
jpg = cv2.imencode('.jpg', im[..., ::-1], [1, 90])[1]
print('jpeg kB', len(jpg) / 1e3, im.shape)
R = dict(jpeg_kb=len(jpg) / 1e3)


def slow_pre(b, S):  # correct but wasteful: everything as float64 at full size first
    x = b.astype(np.float64)
    h, w = b.shape[:2]
    r = min(S / h, S / w)
    y = cv2.resize(x, (int(w * r), int(h * r)), interpolation=cv2.INTER_AREA)
    o = np.full((S, S, 3), 114.0)
    o[: y.shape[0], : y.shape[1]] = y
    return o.transpose(2, 0, 1)[None].astype(np.float32), r


def fast_pre(b, S):
    h, w = b.shape[:2]
    r = min(S / h, S / w)
    o = np.full((S, S, 3), 114, np.uint8)
    o[: int(h * r), : int(w * r)] = cv2.resize(b, (int(w * r), int(h * r)), interpolation=cv2.INTER_LINEAR)
    return o.transpose(2, 0, 1)[None].astype(np.float32), r


def slow_post(o, S, r, conf=0.3):  # one box after the other in Python
    G = [(x, y, st) for st in (8, 16, 32) for y in range(S // st) for x in range(S // st)]
    c = []
    for q, (x, y, st) in zip(o, G):
        cl = max(range(80), key=lambda k: q[5 + k])
        p = float(q[4] * q[5 + cl])
        if p > conf:
            w, h = math.exp(q[2]) * st / r, math.exp(q[3]) * st / r
            a, b = (q[0] + x) * st / r, (q[1] + y) * st / r
            c.append((p, cl, [a - w / 2, b - h / 2, a + w / 2, b + h / 2]))
    c.sort(key=lambda t: -t[0])
    out = []
    for t in c:
        if all(t[1] != u[1] or iou(t[2], u[2]) < 0.45 for u in out):
            out.append(t)
    return [(NAMES[k], p, b) for p, k, b in out]


import math


def run(net, pre_, post_, n=12):
    T = []
    ts = time.process_time
    for _ in range(n):
        t = [ts()]
        b = cv2.imdecode(jpg, 1)
        t.append(ts())
        x, r = pre_(b, net.S)
        t.append(ts())
        o = net.n.run(None, {'images': x})[0][0]
        t.append(ts())
        D = post_(o, net.S, r, 0.3)
        t.append(ts())
        c = b.copy()
        [cv2.rectangle(c, (int(q[0]), int(q[1])), (int(q[2]), int(q[3])), (46, 87, 228), 4) for _, _, q in D]
        s = cv2.resize(c, (960, 540))
        e = cv2.imencode('.jpg', s, [1, 80])[1]
        t.append(ts())
        T.append(np.diff(t) * 1e3)
    return np.min(T, 0).tolist(), [(d[0], round(d[1], 2)) for d in D], len(e)


s = Net(M + 'yolox_s.onnx')
t = Net(M + 'yolox_tiny.onnx')
q = Net(M + 'tiny_channel.onnx')
VS = (
    ('1 start', (s, slow_pre, slow_post)),
    ('2 small int8 network', (q, slow_pre, slow_post)),
    ('3 boxes in one step', (q, slow_pre, dec)),
    ('4 shrink first', (q, fast_pre, dec)),
)
B = {}
for rd in range(9):
    for nm, a in VS:
        r = run(*a, n=3 if nm[0] == '1' else 5)
        B.setdefault(nm, []).append(r[0])
        R[nm] = [None, r[1], r[2]]
for nm, _ in VS:
    R[nm][0] = np.min(B[nm], 0).round(1).tolist()
    print(nm, R[nm][0], round(sum(R[nm][0]), 1), R[nm][1])
# distribution on the busy machine: wall time against processor time
x, r = fast_pre(cv2.imdecode(jpg, 1), q.S)
w = []
c = []
for _ in range(600):
    a, b = time.perf_counter(), time.process_time()
    q.n.run(None, {'images': x})
    w.append((time.perf_counter() - a) * 1e3)
    c.append((time.process_time() - b) * 1e3)
R['wall'] = [float(np.percentile(w, p)) for p in (50, 90, 99, 100)]
R['cpu'] = [float(np.percentile(c, p)) for p in (50, 90, 99, 100)]
R['first'] = w[0]
print('wall', np.round(R['wall'], 1), 'cpu', np.round(R['cpu'], 1))
np.save((ROOT + '/D4/intermediate/wall.npy'), w)
for nm in ('yolox_tiny', 'tiny_channel'):
    n = Net(M + nm + '.onnx', prof=True)
    [n.n.run(None, {'images': x}) for _ in range(20)]
    f = n.n.end_profiling()
    P = json.load(open(f))
    os.remove(f)
    o = {}
    for e in P:
        if e.get('cat') == 'Node' and e['name'].endswith('kernel_time'):
            k = e['args']['op_name']
            o.setdefault(k, [0, 0])
            o[k][0] += e['dur']
            o[k][1] += 1
    T = sum(v[0] for v in o.values())
    R['ops_' + nm] = sorted([(k, round(100 * v[0] / T, 1), v[1] // 20) for k, v in o.items()], key=lambda a: -a[1])[:8]
    print(nm, R['ops_' + nm])
for nm in ('nano', 'tiny'):
    for lv, L in (('off', ort.GraphOptimizationLevel.ORT_DISABLE_ALL), ('all', ort.GraphOptimizationLevel.ORT_ENABLE_ALL)):
        o = ort.SessionOptions()
        o.intra_op_num_threads = 1
        o.graph_optimization_level = L
        o.optimized_model_filepath = f'/tmp/robotics/D4/opt_{nm}_{lv}.onnx'
        z = ort.InferenceSession(M + f'yolox_{nm}.onnx', o, providers=['CPUExecutionProvider'])
        g = onnx.load(o.optimized_model_filepath)
        T = []
        for _ in range(12):
            a = time.process_time()
            z.run(None, {'images': x})
            T.append((time.process_time() - a) * 1e3)
        import collections

        R[f'graph_{nm}_{lv}'] = (len(g.graph.node), round(float(np.median(T)), 1), collections.Counter(q_.op_type for q_ in g.graph.node).most_common(6))
        print(nm, lv, R[f'graph_{nm}_{lv}'])
json.dump(R, open((ROOT + '/D4/D4_part2_camera_pipeline.json'), 'w'), indent=1)
