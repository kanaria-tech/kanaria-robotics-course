"""real detector (YOLOX, Apache-2.0) on 40 rendered room pictures: float, int8, per tensor, per channel, head in float. one core."""

import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys, os, json, time, numpy as np, cv2, warnings

warnings.filterwarnings('ignore')
sys.path[:0] = [(ROOT + '/C3'), (ROOT + '/lib')]
import onnx, onnx.version_converter, onnxruntime as ort, logging

logging.disable(logging.WARNING)
from onnxruntime.quantization import quantize_static, CalibrationDataReader, QuantFormat, QuantType, CalibrationMethod, shape_inference

M = ROOT + '/D4/models/'
V = np.load('/tmp/robotics/C3/views.npz')
IM, SE = V['im'], V['se']
ort.set_default_logger_severity(3)
NAMES = "person,bicycle,car,motorcycle,airplane,bus,train,truck,boat,traffic light,fire hydrant,stop sign,parking meter,bench,bird,cat,dog,horse,sheep,cow,elephant,bear,zebra,giraffe,backpack,umbrella,handbag,tie,suitcase,frisbee,skis,snowboard,sports ball,kite,baseball bat,baseball glove,skateboard,surfboard,tennis racket,bottle,wine glass,cup,fork,knife,spoon,bowl,banana,apple,sandwich,orange,broccoli,carrot,hot dog,pizza,donut,cake,chair,couch,potted plant,bed,dining table,toilet,tv,laptop,mouse,remote,keyboard,cell phone,microwave,oven,toaster,sink,refrigerator,book,clock,vase,scissors,teddy bear,hair drier,toothbrush".split(
    ','
)
CL = {0: 'chair', 1: 'chair', 2: 'dining table', 3: 'potted plant'}


def truth(L, minpx=700):
    o = []
    for k in range(4):
        ys, xs = np.where(L == k)
        if len(ys) >= minpx:
            o.append((CL[k], [xs.min(), ys.min(), xs.max() + 1, ys.max() + 1]))
    return o


def pre(rgb, S):
    h, w = rgb.shape[:2]
    r = min(S / h, S / w)
    im = np.full((S, S, 3), 114, np.uint8)
    rs = cv2.resize(rgb, (int(w * r), int(h * r)), interpolation=cv2.INTER_LINEAR)
    im[: rs.shape[0], : rs.shape[1]] = rs
    return im[..., ::-1].transpose(2, 0, 1)[None].astype(np.float32), r


def iou(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    i = max(0, x1 - x0) * max(0, y1 - y0)
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i + 1e-9)


def dec(o, S, r, conf):
    G = []
    St = []
    for st in (8, 16, 32):
        n = S // st
        yy, xx = np.mgrid[0:n, 0:n]
        G.append(np.stack([xx.ravel(), yy.ravel()], 1))
        St.append(np.full((n * n, 1), st))
    G, St = np.concatenate(G), np.concatenate(St)
    sc = o[:, 4:5] * o[:, 5:]
    k = sc.argmax(1)
    p = sc.max(1)
    q = p > conf
    c = (o[q, :2] + G[q]) * St[q] / r
    wh = np.exp(np.minimum(o[q, 2:4], 8)) * St[q] / r
    b = np.concatenate([c - wh / 2, c + wh / 2], 1)
    p, k = p[q], k[q]
    od = np.argsort(-p)
    out = []
    for i in od:
        if all(k[i] != k[j] or iou(b[i], b[j]) < 0.45 for j in out):
            out.append(i)
    return [(NAMES[k[i]], float(p[i]), b[i].tolist()) for i in out]


class Net:
    def __init__(s, f, prof=False, opt=True):
        o = ort.SessionOptions()
        o.intra_op_num_threads = 1
        o.inter_op_num_threads = 1
        o.enable_profiling = prof
        o.profile_file_prefix = '/tmp/robotics/D4/prof'
        if not opt:
            o.graph_optimization_level = ort.GraphOptimizationLevel.ORT_DISABLE_ALL
        s.n = ort.InferenceSession(f, o, providers=['CPUExecutionProvider'])
        s.S = s.n.get_inputs()[0].shape[2]
        s.t = []

    def __call__(s, rgb, conf=0.3):
        x, r = pre(rgb, s.S)
        t = time.process_time()
        o = s.n.run(None, {'images': x})[0][0]
        s.t.append((time.process_time() - t) * 1e3)
        return dec(o, s.S, r, conf)


def score(net, idx, conf=0.3):
    P = []
    n = 0
    for i in idx:
        T = [t for t in truth(SE[i])]
        n += len(T)
        used = set()
        for nm, p, b in [d for d in net(IM[i], 0.02) if d[0] in ('chair', 'dining table', 'potted plant')]:
            j = next((j for j, t in enumerate(T) if j not in used and t[0] == nm and iou(t[1], b) > 0.45), None)
            used |= {j} if j is not None else set()
            P.append((p, j is not None))
    P.sort(key=lambda a: -a[0])
    tp = np.cumsum([a[1] for a in P])
    fp = np.cumsum([not a[1] for a in P])
    pr = tp / (tp + fp)
    rc = tp / n
    ap = np.mean([max(pr[rc >= x], default=0) for x in np.linspace(0, 1, 101)]) if len(P) else 0
    k = sum(a[0] > conf for a in P)
    return dict(
        ap=round(float(ap) * 100, 1), found=int(tp[k - 1]) if k else 0, false=int(fp[k - 1]) if k else 0, objects=n, ms=round(float(np.median(net.t[2:])), 1)
    )


class CD(CalibrationDataReader):
    def __init__(s, idx, S):
        s.it = iter([{'images': pre(IM[i], S)[0]} for i in idx])

    def get_next(s):
        return next(s.it, None)


if __name__ == '__main__':
    R = {}
    cal = list(range(0, 40, 4))
    ev = [i for i in range(40) if i % 4]
    for m in sys.argv[1:] or ('nano', 'tiny', 's'):
        f = M + f'yolox_{m}.onnx'
        g = onnx.load(f)
        W = {i.name: onnx.numpy_helper.to_array(i) for i in g.graph.initializer}
        np_ = sum(w.size for w in W.values() if w.ndim > 1)
        last = [n.name for n in g.graph.node if n.op_type in ('Sigmoid', 'Concat', 'Reshape', 'Transpose')]
        n = Net(f)
        S = n.S
        a = dict(
            weights=int(sum(w.size for w in W.values() if w.dtype == np.float32)),
            mb=round(os.path.getsize(f) / 1e6, 2),
            nodes=len(g.graph.node),
            conv=sum(x.op_type == 'Conv' for x in g.graph.node),
        )
        a['float'] = score(n, ev)
        print(m, a, flush=True)
        h = [x for x in g.graph.node]
        ds = [x.name for x in h if x.op_type in ('Sigmoid', 'Concat', 'Reshape', 'Transpose')]
        heads = []
        out = {o: x for x in h for o in x.output}

        def back(name, d=0):
            x = out.get(name)
            if x is None:
                return
            if x.op_type == 'Conv':
                heads.append(x.name)
                return
            heads.append(x.name)
            [back(i, d + 1) for i in x.input]

        back(g.graph.output[0].name)
        heads = list(set(heads))
        p = '/tmp/robotics/D4/pre.onnx'
        onnx.save(onnx.version_converter.convert_version(onnx.load(f), 13), '/tmp/robotics/D4/o13.onnx')
        shape_inference.quant_pre_process('/tmp/robotics/D4/o13.onnx', p, skip_symbolic_shape=True)
        names = {x.name for x in onnx.load(p).graph.node}
        for tag, pc, ex in (
            ('tensor', False, []),
            ('channel', True, []),
            ('channel+head', True, [x for x in heads if x in names]),
            ('tensor+head', False, [x for x in heads if x in names]),
        ):
            q = f'{ROOT}/D4/models/{m}_{tag}.onnx'
            quantize_static(
                p,
                q,
                CD(cal, S),
                quant_format=QuantFormat.QDQ,
                per_channel=pc,
                activation_type=QuantType.QUInt8,
                weight_type=QuantType.QInt8,
                calibrate_method=CalibrationMethod.MinMax,
                nodes_to_exclude=ex,
            )
            r = score(Net(q), ev)
            r['mb'] = round(os.path.getsize(q) / 1e6, 2)
            a[tag] = r
            print(' ', tag, len(ex), r, flush=True)
        R[m] = a
    f = ROOT + '/D4/D4_part1_detector_quantisation.json'
    J = json.load(open(f)) if os.path.exists(f) else {}
    J.update(R)
    json.dump(J, open(f, 'w'), indent=1)
