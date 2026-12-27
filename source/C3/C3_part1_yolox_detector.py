import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import onnxruntime as ort, numpy as np, cv2, time

NAMES = "person,bicycle,car,motorcycle,airplane,bus,train,truck,boat,traffic light,fire hydrant,stop sign,parking meter,bench,bird,cat,dog,horse,sheep,cow,elephant,bear,zebra,giraffe,backpack,umbrella,handbag,tie,suitcase,frisbee,skis,snowboard,sports ball,kite,baseball bat,baseball glove,skateboard,surfboard,tennis racket,bottle,wine glass,cup,fork,knife,spoon,bowl,banana,apple,sandwich,orange,broccoli,carrot,hot dog,pizza,donut,cake,chair,couch,potted plant,bed,dining table,toilet,tv,laptop,mouse,remote,keyboard,cell phone,microwave,oven,toaster,sink,refrigerator,book,clock,vase,scissors,teddy bear,hair drier,toothbrush".split(
    ','
)


class Yolox:
    def __init__(s, name='s', th=1):
        o = ort.SessionOptions()
        o.intra_op_num_threads = th
        s.n = ort.InferenceSession(f'{ROOT}/C3/net/yolox_{name}.onnx', o, providers=['CPUExecutionProvider'])
        s.S = s.n.get_inputs()[0].shape[2]

    def raw(s, rgb):
        S = s.S
        h, w = rgb.shape[:2]
        r = min(S / h, S / w)
        im = np.full((S, S, 3), 114, np.uint8)
        rs = cv2.resize(rgb, (int(w * r), int(h * r)), interpolation=cv2.INTER_LINEAR)
        im[: rs.shape[0], : rs.shape[1]] = rs
        x = im[..., ::-1].transpose(2, 0, 1)[None].astype(np.float32)
        t = time.process_time()
        o = s.n.run(None, {s.n.get_inputs()[0].name: x})[0][0]
        s.t = (time.process_time() - t) * 1000
        G = []
        St = []
        for st in (8, 16, 32):
            n = S // st
            yy, xx = np.mgrid[0:n, 0:n]
            G.append(np.stack([xx.ravel(), yy.ravel()], 1))
            St.append(np.full((n * n, 1), st))
        G, St = np.concatenate(G), np.concatenate(St)
        c = (o[:, :2] + G) * St / r
        wh = np.exp(o[:, 2:4]) * St / r
        sc = o[:, 4:5] * o[:, 5:]
        k = sc.argmax(1)
        return np.concatenate([c - wh / 2, c + wh / 2], 1), sc.max(1), k

    def __call__(s, rgb, conf=0.3, iou=0.45, nms=True):
        b, p, k = s.raw(rgb)
        q = p > conf
        b, p, k = b[q], p[q], k[q]
        o = np.argsort(-p)
        b, p, k = b[o], p[o], k[o]
        if not nms:
            return [(NAMES[j], float(a), c.tolist()) for c, a, j in zip(b, p, k)]
        out = []
        for i in range(len(b)):
            if all(k[i] != k[j] or IoU(b[i], b[j]) < iou for j in out):
                out.append(i)
        return [(NAMES[k[i]], float(p[i]), b[i].tolist()) for i in out]


def IoU(a, b):
    x0, y0 = max(a[0], b[0]), max(a[1], b[1])
    x1, y1 = min(a[2], b[2]), min(a[3], b[3])
    i = max(0, x1 - x0) * max(0, y1 - y0)
    return i / ((a[2] - a[0]) * (a[3] - a[1]) + (b[2] - b[0]) * (b[3] - b[1]) - i)


def draw(im, D):
    im = im.copy()
    for n, p, b in D:
        b = [int(v) for v in b]
        cv2.rectangle(im, b[:2], b[2:], (228, 87, 46), 2)
        cv2.putText(im, f'{n} {p:.2f}', (b[0] + 3, b[1] + 18), 0, 0.55, (228, 87, 46), 2)
    return im


if __name__ == '__main__':
    for f in ('/tmp/robotics/C3/room.png',):
        im = cv2.imread(f)[..., ::-1]
        for n in ('nano', 'tiny', 's'):
            y = Yolox(n)
            D = y(im, 0.25)
            print(f[-9:], n, y.S, round(y.t), 'ms cpu', [(a, round(p, 2)) for a, p, _ in D])
        cv2.imwrite(f.replace('.png', '_d.jpg'), draw(im, D)[..., ::-1])
