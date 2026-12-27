import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # the main folder of this package
sys.path[:0] = [ROOT + '/lib', ROOT + '/C3']
import start  # lib/start.py: goes to the main folder, makes the folders for results and temporary files
import sys
from C3_part1_scene import *
from C3_part1_yolox_detector import *
import json

do = do_(sys.argv[1:])
JP = ROOT + '/C3/C3_part1_object_detection.json'
J = json.load(open(JP)) if os.path.exists(JP) else {}
W, H = 800, 500
FV = 55


def views():
    f = '/tmp/robotics/C3/views.npz'
    if not os.path.exists(f):
        q = R3(W, H, FV, 1)
        m = q.m
        r = np.random.default_rng(5)
        lab = np.zeros(m.ngeom, int) - 1
        for i in range(m.ngeom):
            p = m.geom_pos[i]
            c = q.d.geom_xpos[i]
            if (
                abs(c[0] - 2.25) < 0.32
                and abs(c[1] - 0.75) < 0.32
                and c[2] > 0.01
                and m.geom_type[i] != 0
                and tuple(np.round(m.geom_rgba[i][:3], 2)) in ((0.05, 0.54, 0.56), (0.16, 0.20, 0.25))
            ):
                lab[i] = 0
            elif (
                abs(c[0] - 2.95) < 0.32
                and abs(c[1] - 1.62) < 0.32
                and tuple(np.round(m.geom_rgba[i][:3], 2)) in ((0.89, 0.34, 0.18), (0.16, 0.20, 0.25))
                and c[2] > 0.01
            ):
                lab[i] = 1
            elif abs(c[0] - 4.35) < 0.2 and abs(c[1] - 0.15) < 0.2 and c[2] > 0.01:
                lab[i] = 3
            elif abs(c[0] - 2.9) < 0.7 and abs(c[1] - 0.85) < 0.5 and tuple(np.round(m.geom_rgba[i][:3], 2)) in ((0.75, 0.45, 0.22), (0.55, 0.33, 0.16)):
                lab[i] = 2
        print('labels', [int((lab == k).sum()) for k in range(4)])
        im = []
        se = []
        z = []
        po = []
        while len(im) < 40:
            x, y = r.uniform(-0.7, 1.5), r.uniform(-2.0, 1.9)
            a = math.atan2(0.75 - y + r.uniform(-0.5, 0.5), 3.0 - x) + r.uniform(-0.15, 0.15)
            zc = r.uniform(0.5, 1.4)
            if np.hypot(x - 1.85, y + 0.75) < 0.7 or np.hypot(x - 2.25, y - 0.75) < 0.9:
                continue
            q.pose(x, y, a, zc, -0.02 - 0.22 * max(0, zc - 0.7))
            s = q.seg()
            L = np.where(s >= 0, lab[np.clip(s, 0, None)], -1)
            im.append(q.fast())
            se.append(L.astype(np.int8))
            z.append(q.depth().astype(np.float32))
            po.append((x, y, a, zc))
        np.savez(f, im=np.array(im), se=np.array(se), z=np.array(z), po=np.array(po), F=q.f)
    return dict(np.load(f))


CL = {0: 'chair', 1: 'chair', 2: 'dining table', 3: 'potted plant'}


def truth(L, minpx=700):
    o = []
    for k in range(4):
        ys, xs = np.where(L == k)
        if len(ys) >= minpx:
            o.append((CL[k], [xs.min(), ys.min(), xs.max() + 1, ys.max() + 1], k))
    return o


def match(D, T, iou=0.5):
    """best score first; every true thing can be found only once. The limit 0.5 is the one of the lecture"""
    used = set()
    res = []
    for n, p, b in sorted(D, key=lambda d: -d[1]):
        best = -1
        bi = iou
        for i, (tn, tb, _) in enumerate(T):
            if i not in used and tn == n and IoU(b, tb) >= bi:
                best, bi = i, IoU(b, tb)
        if best >= 0:
            used.add(best)
        res.append((p, best >= 0, n))
    return res


KEEP = {'chair', 'dining table', 'potted plant'}


def spoil(im, how, r):
    f = im.astype(np.float32)
    if how == 'dark':
        x = f / 255 * 0.045
        x = r.poisson(x * 200) / 200 + r.normal(size=f.shape) * 0.012
        return np.clip(x * 255 * 7.5, 0, 255).astype(np.uint8)
    if how == 'blur':
        k = np.zeros((41, 41), np.float32)
        cv2.line(k, (4, 14), (36, 26), 1, 1)
        return cv2.filter2D(im, -1, k / k.sum())
    if how == 'glare':
        yy, xx = np.mgrid[0:H, 0:W]
        g_ = np.exp(-(((xx - 470) / 170.0) ** 2 + ((yy - 130) / 130.0) ** 2))
        return np.clip(f * 0.45 + g_[..., None] * 420 + 25, 0, 255).astype(np.uint8)
    if how == 'low contrast':
        return np.clip(f * 0.25 + 165, 0, 255).astype(np.uint8)
    if how == 'upside down':
        return im[::-1, ::-1].copy()
    return im


if do('views'):
    V = views()
    print(V['im'].shape)
    cv2.imwrite('/tmp/robotics/C3/views.jpg', np.vstack([np.hstack([cv2.resize(V['im'][i + j], (320, 200)) for j in range(5)]) for i in (0, 5, 10)])[..., ::-1])
if do('pr'):
    V = views()
    r = np.random.default_rng(0)
    T = [truth(L) for L in V['se']]
    nT = sum(len(t) for t in T)
    J['n_obj'] = nT
    J['n_img'] = len(T)
    J['size'] = {}
    for n in ('nano', 'tiny', 's'):
        y = Yolox(n)
        al = []
        ms = []
        cur = 0
        for im, t in zip(V['im'], T):
            D = [d for d in y(im, 0.02) if d[0] in KEEP]
            al += match(D, t)
            ms.append(y.t)
        al.sort(key=lambda a: -a[0])
        tp = np.cumsum([a[1] for a in al])
        pr = tp / np.arange(1, len(al) + 1)
        rc = tp / nT
        at = lambda c: (sum(1 for a in al if a[0] > c and a[1]), sum(1 for a in al if a[0] > c and not a[1]))
        J['size'][n] = dict(
            ms=float(np.median(ms)),
            px=y.S,
            at={str(c): at(c) for c in (0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8)},
            pr=[(float(a), float(b)) for a, b in zip(rc, pr)][::3],
        )
        print(n, nT, y.S, J['size'][n]['ms'], J['size'][n]['at'])
if do('spoil'):
    V = views()
    r = np.random.default_rng(0)
    T = [truth(L) for L in V['se']]
    nT = sum(len(t) for t in T)
    y = Yolox('s')
    J['spoil'] = {}
    for how in ('good light', 'dark', 'blur', 'glare', 'low contrast', 'upside down'):
        tp = fp = 0
        for im, t in zip(V['im'], T):
            tt = [(a, [W - b[2], H - b[3], W - b[0], H - b[1]], k) for a, b, k in t] if how == 'upside down' else t
            D = [d for d in y(spoil(im, how, r), 0.3) if d[0] in KEEP]
            m = match(D, tt)
            tp += sum(a[1] for a in m)
            fp += sum(not a[1] for a in m)
        J['spoil'][how] = (tp, fp, nT)
        print(how, tp, fp, nT)


LABELS = {}  # places of the labels that are already drawn, for each picture


def lab_(c, b, t, col, sz=24):
    w = c.text(-999, -999, t, sz, col, True)
    y0 = b[1] - 6 if b[1] > 30 else b[1] + 26
    used = LABELS.setdefault(id(c), [])
    for y in [y0 - 31 * i for i in range(5) if y0 - 31 * i > 24] or [y0]:  # move up until the label is free
        if all(b[0] + w + 14 < u[0] or b[0] - 2 > u[1] or abs(y - u[2]) > 30 for u in used):
            break
    used.append((b[0] - 2, b[0] + w + 12, y))
    c.rrect(b[0] - 2, y - 22, w + 14, 29, 4, fill=col)
    c.text(b[0] + 5, y, t, sz, WHITE, True)


def boxes(im, D, sz=24, lw=5):
    c = from_arr(im)
    LABELS.clear()
    for n, p, b in D:
        col = {'chair': SENSE, 'dining table': THINK, 'potted plant': GRN, 'cup': (0.75, 0.47, 0.05)}.get(n, ACT)
        c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 4, stroke=col, lw=lw)
    for n, p, b in D:  # the labels last, so that no box crosses them
        col = {'chair': SENSE, 'dining table': THINK, 'potted plant': GRN, 'cup': (0.75, 0.47, 0.05)}.get(n, ACT)
        lab_(c, b, f'{n} {p*100:.0f}%', col, sz)
    return c


# FIGURE C3_part1_slide32_topic5_q1.jpg
#        C3, part 1: "Four kinds of answers to one picture" | C3.5 Detection and segmentation on a robot | book: topic5_classification.jpg
# FIGURE C3_part1_slide32_topic5_q2.jpg
#        C3, part 1: "Four kinds of answers to one picture" | C3.5 Detection and segmentation on a robot | book: topic5_detection.jpg
#        only this one: python3 C3/C3_part1_object_detection.py four
# FIGURE C3_part1_slide32_topic5_q3.jpg
#        C3, part 1: "Four kinds of answers to one picture" | C3.5 Detection and segmentation on a robot | book: topic5_semantic.jpg
#        only this one: python3 C3/C3_part1_object_detection.py four
# FIGURE C3_part1_slide32_topic5_q4.jpg
#        C3, part 1: "Four kinds of answers to one picture" | C3.5 Detection and segmentation on a robot | book: topic5_instance.jpg
#        only this one: python3 C3/C3_part1_object_detection.py four
if do('four'):
    q = R3(720, 450, 50, 2)
    q.look(np.array([0.75, -1.0, 1.25]), np.array([2.95, 0.85, 0.58]))
    f = '/tmp/robotics/C3/four.npz'
    im = q.rgb()
    q1 = R3(1440, 900, 50, 1)
    q1.look(np.array([0.75, -1.0, 1.25]), np.array([2.95, 0.85, 0.58]))
    s = q1.seg()
    m = q1.m
    V = views()
    lab = np.zeros(m.ngeom, int) - 1
    for i in range(m.ngeom):
        c = q1.d.geom_xpos[i]
        col = tuple(np.round(m.geom_rgba[i][:3], 2))
        if abs(c[0] - 2.25) < 0.32 and abs(c[1] - 0.75) < 0.32 and c[2] > 0.01 and col in ((0.05, 0.54, 0.56), (0.16, 0.20, 0.25)):
            lab[i] = 0
        elif abs(c[0] - 2.95) < 0.32 and abs(c[1] - 1.62) < 0.32 and col in ((0.89, 0.34, 0.18), (0.16, 0.20, 0.25)) and c[2] > 0.01:
            lab[i] = 1
        elif abs(c[0] - 4.35) < 0.2 and abs(c[1] - 0.15) < 0.2 and c[2] > 0.01:
            lab[i] = 3
        elif abs(c[0] - 2.9) < 0.7 and abs(c[1] - 0.85) < 0.5 and col in ((0.75, 0.45, 0.22), (0.55, 0.33, 0.16)):
            lab[i] = 2
        elif c[2] < 0.02 and c[2] > -0.5:
            lab[i] = 5
    L = np.where(s >= 0, lab[np.clip(s, 0, None)], -1)[::2, ::2]
    g_ = (np.dstack([cv2.cvtColor(im, cv2.COLOR_RGB2GRAY)] * 3) * 0.55 + 80).astype(np.uint8)
    T = truth(L)
    np.savez(f, im=im, L=L)
    c = from_arr(im)
    c.rrect(18, 18, 250, 48, 10, fill=INK)
    c.text(34, 52, '“a living room”', 32, WHITE, True)
    wr('C3_part1_slide32_topic5_q1.jpg', c.arr())
    c = from_arr(im)
    LABELS.clear()
    CO = {'chair': SENSE, 'dining table': THINK, 'potted plant': GRN}
    [c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 4, stroke=CO[n], lw=6) for n, b, k in T]
    [lab_(c, b, n, CO[n], 24) for n, b, k in T]
    wr('C3_part1_slide32_topic5_q2.jpg', c.arr())

    def paint(cols):
        a = g_.astype(np.float32)
        [a.__setitem__(L == k, a[L == k] * 0.25 + np.array(v) * 255 * 0.75) for k, v in cols.items()]
        return a.astype(np.uint8)

    wr('C3_part1_slide32_topic5_q3.jpg', paint({0: SENSE, 1: SENSE, 2: THINK, 3: GRN, 5: AMB}))
    wr('C3_part1_slide32_topic5_q4.jpg', paint({0: SENSE, 1: ACT, 2: THINK, 3: GRN}))
    y = Yolox('s')
    D = y(im, 0.25)
    J['real4'] = [(a, p, b) for a, p, b in D]
    print([(a, round(p, 2)) for a, p, _ in D])

# FIGURE C3_part1_slide34_topic5_nms1.jpg
#        C3, part 1: "8400 guesses in one look"; "What a detector learns: fields and loss" | C3.5 Detection and segmentation on a robot, Go deeper | book: topic5_33_boxes.jpg
#        only this one: python3 C3/C3_part1_object_detection.py nms
# FIGURE C3_part1_slide34_topic5_nms2.jpg
#        C3, part 1: "Clean up: one box per thing" | C3.5 Detection and segmentation on a robot | book: topic5_4_boxes.jpg
#        only this one: python3 C3/C3_part1_object_detection.py nms
if do('nms'):
    im = cv2.imread(room_png())[..., ::-1]
    y = Yolox('s')
    A_ = y(im, 0.3, nms=False)
    B_ = y(im, 0.3)
    J['nms'] = (len(A_), len(B_))
    print('nms', J['nms'], [(a, round(p, 2)) for a, p, _ in B_])
    c = from_arr(im)
    [c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 3, stroke=ACT, lw=2.5) for _, _, b in A_]
    wr('C3_part1_slide34_topic5_nms1.jpg', c.arr())
    wr('C3_part1_slide34_topic5_nms2.jpg', boxes(im, B_, 28, 6).arr())

# FIGURE C3_part1_slide36_topic5_thr.gif
#        C3, part 1: "You choose the threshold" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection.py thr
if do('thr'):
    im = cv2.imread(room_png())[..., ::-1]
    y = Yolox('s')
    A_ = y(im, 0.05)
    print([(a, round(p, 2), [round(v) for v in b]) for a, p, b in A_])
    J['thr'] = [(a, round(p, 3), [round(v) for v in b]) for a, p, b in A_]
    OK = [('chair', (200, 185, 344, 470), 0), ('chair', (66, 217, 200, 450), 1), ('dining table', (160, 248, 398, 460), 2), ('potted plant', (432, 262, 508, 383), 3), ('cup', (357, 223, 385, 250), 4)]
    fr = []
    for k in range(76):
        t = 0.05 + 0.85 * (0.5 - 0.5 * c_(2 * pi * k / 76 + pi * 0.62))
        D = [d for d in A_ if d[1] > t]
        c = from_arr(im)
        LABELS.clear()
        gd = [m[1] for m in match(D, OK)]  # the same rule as in the test: D is sorted by the score
        for (n, p, b), g1 in zip(D, gd):
            col = GRN if g1 else ACT
            c.rrect(b[0], b[1], b[2] - b[0], b[3] - b[1], 4, stroke=col, lw=6)
            lab_(c, b, f'{n} {p*100:.0f}%', col, 26)
        a = np.full((700, 960, 3), 255, np.uint8)
        a[:600] = c.arr()
        c = from_arr(a)
        c.rrect(0, 612, 960, 88, 14, fill=LT)
        c.text(20, 650, f'threshold {t*100:.0f}%', 34, INK, True)
        c.rrect(20, 668, 300, 12, 6, fill=LINE)
        c.circ(20 + 300 * t, 674, 12, fill=INK)
        c.text(370, 668, f'found {sum(gd)} of 5', 36, GRN, True)
        c.text(640, 668, f'wrong: {len(gd)-sum(gd)}', 36, ACT if len(gd) - sum(gd) else GRY, True)
        fr.append(c.arr())
    write_gif(fr, GIF + 'C3_part1_slide36_topic5_thr.gif', 12, 96, dither='none')
if do('trap'):
    z = np.load('/tmp/robotics/C3/four.npz')
    q = R3(720, 450, 50, 1)
    q.look(np.array([0.75, -1.0, 1.25]), np.array([2.95, 0.85, 0.58]))
    D = q.depth()
    L = z['L']
    J['trap'] = {}
    for n, b, k in truth(L):
        bx = D[b[1] : b[3], b[0] : b[2]]
        mk = D[L == k]
        w, h = b[2] - b[0], b[3] - b[1]
        ce = D[b[1] + h // 2, b[0] + w // 2]
        J['trap'][f'{n}{k}'] = dict(
            mean=float(bx.mean()), med=float(np.median(bx)), centre=float(ce), mask=float(np.median(mk)), share=float((L[b[1] : b[3], b[0] : b[2]] == k).mean())
        )
        print(n, k, J['trap'][f'{n}{k}'])

# FIGURE C3_part1_slide31_topic5_opener.gif
#        C3, part 1: "What is it, and where?" | C3.5 Detection and segmentation on a robot
#        only this one: python3 C3/C3_part1_object_detection.py o4
if do('o4'):
    q = R3(560, 420, 55, 1)
    y = Yolox('tiny')
    S = 760
    fr = []
    N = 48
    for k in range(N):
        u = 2 * pi * k / N
        q.pose(0.35 + 0.55 * c_(u), -0.35 + 0.7 * s_(u), 0.30 - 0.28 * s_(u), 0.95, -0.10)
        im = q.fast()
        D = [d for d in y(im, 0.35)]
        a = np.zeros((S, S, 3), np.uint8)
        a[:] = DKB
        bi = cv2.resize(im, (740, 555), interpolation=cv2.INTER_CUBIC)
        f = 740 / 560
        bi = boxes(bi, [(n, p, [v * f for v in b]) for n, p, b in D], 27, 6).arr()
        a[100:655, 10:750] = bi
        fr.append(a)
    write_gif(fr, GIF + 'C3_part1_slide31_topic5_opener.gif', 8, 160, dither='none')
    cv2.imwrite('/tmp/robotics/C3/o4.jpg', fr[5][..., ::-1])
json.dump(J, open(JP, 'w'), default=float)
