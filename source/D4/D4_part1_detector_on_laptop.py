"""The three YOLOX detectors with 32 and 8 bits again, on the laptop on which the course was finished (Apple M5 Pro, one core).

    .venv/bin/python D4/D4_part1_detector_on_laptop.py quant      makes the files with 8 bits (D4/models/<name>_<kind>.onnx) and the scores
    .venv/bin/python D4/D4_part1_detector_on_laptop.py time       times: 10 rounds of 30 pictures per network, in mixed order
    .venv/bin/python D4/D4_part1_detector_on_laptop.py fuse       YOLOX-tiny with and without the graph changes of ONNX Runtime
    .venv/bin/python D4/D4_part1_detector_on_laptop.py memory     largest memory for intermediate results of YOLOX-nano, multiplications
    .venv/bin/python D4/D4_part1_detector_on_laptop.py cause      which rounded layers make YOLOX-nano blind (only weights rounded)
    .venv/bin/python D4/D4_part1_detector_on_laptop.py chance     how uncertain are the scores and their differences? Drawing the 30 pictures again, 2,000 times
    .venv/bin/python D4/D4_part1_detector_on_laptop.py boxes      what the blind network answers: all boxes, also of other kinds of object
    .venv/bin/python D4/D4_part1_detector_on_laptop.py sizes      which picture sizes fit to the layers of YOLOX-nano

Result: D4/D4_part1_detector_on_laptop.json. The first measurement (server with an Intel Xeon processor, 25 December 2026) stays in
D4_part1_detector_quantisation.json. Pictures: C3/C3_part1_object_detection.py writes /tmp/robotics/C3/views.npz."""

import json, os, sys, time

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT + '/lib', ROOT + '/D4', ROOT + '/C3']
import start
import numpy as np

import D4_part1_detector_quantisation as Q
from D4_part1_detector_quantisation import *

OUT = ROOT + '/D4/D4_part1_detector_on_laptop.json'
J = json.load(open(OUT)) if os.path.exists(OUT) else {}
TMP = os.environ.get('D4_TMP', '/tmp/robotics/D4')
os.makedirs(TMP, exist_ok=True)
cal, ev = list(range(0, 40, 4)), [i for i in range(40) if i % 4]


def save():
    json.dump(J, open(OUT, 'w'), indent=1)


def quant():
    for m in ('nano', 'tiny', 's'):
        f = M + f'yolox_{m}.onnx'
        g = onnx.load(f)
        W = {i.name: onnx.numpy_helper.to_array(i) for i in g.graph.initializer}
        n = Net(f)
        a = dict(weights=int(sum(w.size for w in W.values() if w.dtype == np.float32)), mb=round(os.path.getsize(f) / 1e6, 2), float=score(n, ev))
        p = f'{TMP}/pre_{m}.onnx'
        onnx.save(onnx.version_converter.convert_version(onnx.load(f), 13), f'{TMP}/o13_{m}.onnx')
        shape_inference.quant_pre_process(f'{TMP}/o13_{m}.onnx', p, skip_symbolic_shape=True)
        for tag, pc in (('tensor', False), ('channel', True)):
            q = f'{ROOT}/D4/models/{m}_{tag}.onnx'
            quantize_static(p, q, CD(cal, n.S), quant_format=QuantFormat.QDQ, per_channel=pc, activation_type=QuantType.QUInt8,
                            weight_type=QuantType.QInt8, calibrate_method=CalibrationMethod.MinMax)
            r = score(Net(q), ev)
            r['mb'] = round(os.path.getsize(q) / 1e6, 2)
            a[tag] = r
        [a[k].pop('ms') for k in ('float', 'tensor', 'channel')]
        # the layer with the largest difference between its filters
        best = []
        for x in g.graph.node:
            if x.op_type == 'Conv':
                w = W[x.input[1]]
                b = abs(w).reshape(len(w), -1).max(1)
                best.append((float(b.max() / b.min()), list(w.shape), float(b.max()), float(b.min()), int((b < b.max() / 127 / 2).sum())))
        best.sort(key=lambda z: -z[0])
        a['filters'] = best[:3]
        a['lost_filters'] = sum(z[4] for z in best)
        a['all_filters'] = sum(z[1][0] for z in best)
        J[m] = {**J.get(m, {}), **a}
        print(m, a, flush=True)
        save()


def times():
    nets = {(m, k): Net(M + (f'yolox_{m}.onnx' if k == 'float' else f'{m}_{k}.onnx')) for m in ('nano', 'tiny', 's') for k in ('float', 'channel')}
    T = {k: [] for k in nets}
    X = {S: [pre(IM[i], S)[0] for i in ev] for S in {n.S for n in nets.values()}}
    r = np.random.default_rng(0)
    for rep in range(11):
        for k in r.permutation(len(nets)):
            key = list(nets)[k]
            n = nets[key]
            t = []
            for x in X[n.S]:
                a = time.process_time()
                n.n.run(None, {'images': x})
                t.append((time.process_time() - a) * 1e3)
            if rep:
                T[key].append(t)
    J['times'] = dict(computer='Apple M5 Pro, macOS 26.5, one thread, ONNX Runtime ' + ort.__version__, rounds=10, pictures=len(ev))
    for (m, k), t in T.items():
        t = np.array(t)
        J['times'][f'{m} {k}'] = dict(median=round(float(np.median(t)), 2), p10=round(float(np.percentile(t, 10)), 2), p90=round(float(np.percentile(t, 90)), 2),
                                      worst=round(float(t.max()), 2), medians_of_rounds=[round(float(v), 2) for v in np.sort(np.median(t, 1))[[0, -1]]])
        print(m, k, J['times'][f'{m} {k}'], flush=True)
    save()


def fuse():
    f = M + 'yolox_tiny.onnx'
    A = {}
    nets = {}
    for name, level in (('off', ort.GraphOptimizationLevel.ORT_DISABLE_ALL), ('on', ort.GraphOptimizationLevel.ORT_ENABLE_ALL)):
        o = ort.SessionOptions()
        o.intra_op_num_threads = o.inter_op_num_threads = 1
        o.graph_optimization_level = level
        o.optimized_model_filepath = f'{TMP}/fused_{name}.onnx'
        nets[name] = ort.InferenceSession(f, o, providers=['CPUExecutionProvider'])
        g = onnx.load(o.optimized_model_filepath).graph
        c = {}
        for x in g.node:
            c[x.op_type] = c.get(x.op_type, 0) + 1
        A[name] = dict(steps=len(g.node), kinds=c, t=[])
    X = [pre(IM[i], 416)[0] for i in ev]
    out = {k: n.run(None, {'images': X[0]})[0] for k, n in nets.items()}
    J['fuse_difference'] = float(abs(out['on'] - out['off']).max())
    for rep in range(10):
        for k, n in nets.items():
            for x in X:
                a = time.process_time()
                n.run(None, {'images': x})
                A[k]['t'].append((time.process_time() - a) * 1e3)
    for k in A:
        t = np.array(A[k].pop('t'))
        A[k].update(median=round(float(np.median(t)), 2), p10=round(float(np.percentile(t, 10)), 2), p90=round(float(np.percentile(t, 90)), 2), worst=round(float(t.max()), 2))
    J['fuse'] = A
    print(A, J['fuse_difference'])
    save()


def peak(nodes, size, first, results):
    """Largest number of values that are alive at the same time. nodes: (kind, inputs, outputs) in the order of the file."""
    last = {y: i for i, (_, ins, _) in enumerate(nodes) for y in ins}
    last.update({y: len(nodes) for y in results})
    alive, big, where = {first: size[first]}, 0, None
    for i, (kind, _, outs) in enumerate(nodes):
        alive.update({y: size.get(y, 0) for y in outs})
        if sum(alive.values()) > big:
            big, where = sum(alive.values()), (i, kind, [k for k in alive if alive[k] > 1e4])
        alive = {k: v for k, v in alive.items() if last.get(k, -1) > i}
    return big, where


def fused(nodes):
    """The same steps, but "sigmoid, then multiply" is one step, as an engine does it: the result of the sigmoid needs no room."""
    use, made = {}, {y: i for i, (_, _, outs) in enumerate(nodes) for y in outs}
    for _, ins, _ in nodes:
        for y in ins:
            use[y] = use.get(y, 0) + 1
    out, gone = list(nodes), set()
    for i, (kind, ins, outs) in enumerate(nodes):
        for y in ins if kind == 'Mul' else ():
            k = made.get(y)
            if k is not None and nodes[k][0] == 'Sigmoid' and use[y] == 1 and nodes[k][1][0] in ins:
                out[i] = ('Sigmoid and multiply', nodes[k][1], outs)
                gone.add(k)
    return [x for i, x in enumerate(out) if i not in gone]


def memory():
    for m in ('nano', 'tiny', 's'):
        g = onnx.shape_inference.infer_shapes(onnx.load(M + f'yolox_{m}.onnx')).graph
        shp = {v.name: [d.dim_value for d in v.type.tensor_type.shape.dim] for v in list(g.value_info) + list(g.input) + list(g.output)}
        W = {i.name: onnx.numpy_helper.to_array(i) for i in g.initializer}
        size = {k: int(np.prod(v)) for k, v in shp.items() if k not in W}
        nodes = [(x.op_type, list(x.input), list(x.output)) for x in g.node]
        first, results = g.input[0].name, [y.name for y in g.output]
        big, where = peak(nodes, size, first, results)
        big2, where2 = peak(fused(nodes), size, first, results)
        conv = [x for x in g.node if x.op_type == 'Conv']
        mac = sum(int(np.prod(shp[x.output[0]][2:])) * W[x.input[1]].size for x in conv)
        cw = sum(W[x.input[1]].size for x in conv)
        J[f'memory {m}'] = dict(input=size[first], peak_values=big, where=str((where[0], where[1], {k: shp[k] for k in where[2]})),
                                peak_values_fused=big2, where_fused=str((where2[1], [shp[k] for k in where2[2]])), multiplications=mac,
                                no_shape=sum(y not in size for _, _, outs in nodes for y in outs),
                                weights=int(sum(w.size for w in W.values() if w.dtype == np.float32)), weights_of_convolutions=int(cw), uses_of_each_weight=round(mac / cw, 1))
        print(m, J[f'memory {m}'])
    save()


def sizes():
    """The file is made for 416 x 416 pixels. Which other sizes would fit to the layers, if the network is exported again?"""
    J['sizes nano'] = {}
    for S in (104, 128, 192, 208, 224):
        m = onnx.load(M + 'yolox_nano.onnx')
        for d in (2, 3):
            m.graph.input[0].type.tensor_type.shape.dim[d].dim_value = S
        del m.graph.value_info[:]
        for o in m.graph.output:
            o.type.tensor_type.ClearField('shape')
        try:
            onnx.shape_inference.infer_shapes(m, strict_mode=True)
            J['sizes nano'][str(S)] = dict(fits=True, peak_values=3 * 16 * (S // 2) ** 2)
        except Exception as e:
            J['sizes nano'][str(S)] = dict(fits=False, why=str(e).split('\n')[0][-110:])
        print(S, J['sizes nano'][str(S)])
    save()


def boxes():
    J['boxes'] = {}
    for f in ('yolox_nano', 'nano_tensor', 'nano_channel'):
        n, c, top, seen = Net(M + f + '.onnx'), {}, 0, 0
        for i in ev:
            d = n(IM[i], 0.3)
            seen += bool(d)
            for name, p, _ in d:
                c[name], top = c.get(name, 0) + 1, max(top, p)
        J['boxes'][f] = dict(boxes=sum(c.values()), kinds=c, highest=round(top, 3), pictures_with_a_box=seen, pictures=len(ev))
        print(f, J['boxes'][f])
    save()


def answers(net):
    """For every picture: (score, correct) of all boxes of our three kinds, and the number of objects. The same rules as in score()."""
    o = []
    for i in ev:
        T, used, P = truth(SE[i]), set(), []
        for nm, p, b in [d for d in net(IM[i], 0.02) if d[0] in ('chair', 'dining table', 'potted plant')]:
            j = next((j for j, t in enumerate(T) if j not in used and t[0] == nm and iou(t[1], b) > 0.45), None)
            used |= {j} if j is not None else set()
            P.append((p, j is not None))
        o.append((P, len(T)))
    return o


def precision(o, pick):
    """Average precision of the pictures 'pick' (a picture can come more than once), 0 to 100."""
    P = sorted((q for k in pick for q in o[k][0]), key=lambda a: -a[0])
    if not P:
        return 0.0
    tp = np.cumsum([a[1] for a in P])
    pr, rc = tp / np.arange(1, len(P) + 1), tp / sum(o[k][1] for k in pick)
    best = np.maximum.accumulate(pr[::-1])[::-1]  # the best precision at this recall or a higher one
    k = np.searchsorted(rc, np.linspace(0, 1, 101) - 1e-12)
    return float(np.mean(np.where(k < len(P), best[np.minimum(k, len(P) - 1)], 0)) * 100)


def chance():
    """Draw 30 of the 30 pictures with replacement, the same ones for both versions, and calculate the average precision again."""
    r = np.random.default_rng(0)
    draws = r.integers(0, len(ev), (2000, len(ev)))
    J['chance'] = dict(pictures=len(ev), draws=len(draws))
    for m in ('nano', 'tiny', 's'):
        a, b = answers(Net(M + f'yolox_{m}.onnx')), answers(Net(M + f'{m}_channel.onnx'))
        A, B = np.array([(precision(a, d), precision(b, d)) for d in draws]).T
        low = lambda v: [round(float(q), 1) for q in np.percentile(v, [2.5, 97.5])]
        J['chance'][m] = dict(bits32=round(precision(a, range(len(ev))), 1), bits8=round(precision(b, range(len(ev))), 1), bits32_95=low(A), bits8_95=low(B),
                              difference=round(precision(b, range(len(ev))) - precision(a, range(len(ev))), 1), difference_95=low(B - A), worse=round(float((B < A).mean()), 3))
        print(m, J['chance'][m], flush=True)
    save()


def cause():
    """Which rounded weights make YOLOX-nano blind? Only weights are rounded here (8 bits), the values between the layers stay exact."""
    f = M + 'yolox_nano.onnx'
    base = onnx.load(f)
    conv = [x for x in base.graph.node if x.op_type == 'Conv']
    W = {i.name: onnx.numpy_helper.to_array(i) for i in base.graph.initializer}
    group = lambda x: next((a.i for a in x.attribute if a.name == 'group'), 1)
    deep = [x for x in conv if group(x) > 1]
    dead = lambda w: int((abs(w).reshape(len(w), -1).max(1) < abs(w).max() / 254).sum())
    one = next(x for x in deep if abs(abs(W[x.input[1]]).max() - 11.3708) < 1e-3)

    def run(name, layers, per_filter=False):
        g = onnx.load(f)
        T = {i.name: i for i in g.graph.initializer}
        lost = 0
        for x in layers:
            w = W[x.input[1]]
            big = abs(w).reshape(len(w), -1).max(1).reshape(-1, *[1] * (w.ndim - 1)) if per_filter else abs(w).max()
            s = big / 127
            T[x.input[1]].CopyFrom(onnx.numpy_helper.from_array((np.round(w / s) * s).astype(np.float32), x.input[1]))
            lost += 0 if per_filter else dead(w)
        q = f'{TMP}/cause.onnx'
        onnx.save(g, q)
        r = score(Net(q), ev)
        J.setdefault('cause', {})[name] = dict(ap=r['ap'], found=r['found'], layers=len(layers), lost_filters=lost)
        print(name, J['cause'][name], flush=True)

    run('nothing rounded', [])
    run('all layers, one scale per layer', conv)
    run('only depthwise layers, one scale per layer', deep)
    run('only the other layers, one scale per layer', [x for x in conv if x not in deep])
    run('only the layer of the slide', [one])
    run('all layers, one scale per filter', conv, True)
    each = []
    for x in deep:
        run('single ' + x.name, [x])
        each.append((J['cause'].pop('single ' + x.name)['ap'], x.name, dead(W[x.input[1]]), len(W[x.input[1]])))
    J['cause_single_depthwise_layers'] = sorted(each)[:8]
    print(J['cause_single_depthwise_layers'], len(deep))
    save()


if __name__ == '__main__':
    for a in sys.argv[1:] or ('quant', 'time', 'fuse', 'memory', 'cause', 'chance', 'boxes', 'sizes'):
        dict(quant=quant, time=times, fuse=fuse, memory=memory, cause=cause, chance=chance, boxes=boxes, sizes=sizes)[a]()
